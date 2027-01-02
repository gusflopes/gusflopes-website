/**
 * Rasterização das telas (sharp/librsvg) e composições com texto: OG 1200×630 e capas do Substack.
 * O texto entra sempre numa faixa sólida, nunca sobre a textura.
 */
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';
import sharp from 'sharp';
import { pintar, CORES } from './pincel.mjs';
import { PAPEIS } from './config.mjs';
import { woffParaSfnt } from './woff.mjs';

const require = createRequire(import.meta.url);

/** Fontes estáticas do @fontsource (WOFF 1) convertidas para TTF num cache local. */
const FONTES = {
  literata: { pacote: '@fontsource/literata', arquivo: (p) => `literata-latin-${p}-normal.woff`, nome: { 400: 'Literata', 500: 'Literata Medium', 600: 'Literata SemiBold', 700: 'Literata, Bold' } },
  hanken: { pacote: '@fontsource/hanken-grotesk', arquivo: (p) => `hanken-grotesk-latin-${p}-normal.woff`, nome: { 400: 'Hanken Grotesk', 500: 'Hanken Grotesk Medium', 600: 'Hanken Grotesk SemiBold', 700: 'Hanken Grotesk, Bold' } },
};
const CACHE = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../../node_modules/.cache/gusflopes-telas');

export function fonte(familia, peso) {
  const f = FONTES[familia];
  const dir = path.join(CACHE, 'fontes');
  const ttf = path.join(dir, `${familia}-${peso}.ttf`);
  if (!fs.existsSync(ttf)) {
    const pkg = path.dirname(require.resolve(`${f.pacote}/package.json`));
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(ttf, woffParaSfnt(fs.readFileSync(path.join(pkg, 'files', f.arquivo(peso)))));
  }
  // vírgula final: o Pango lê o nome inteiro como família ("Literata SemiBold"), sem tratar "SemiBold" como peso.
  // O 700 é exceção: no arquivo a família é "Hanken Grotesk" e o peso é Bold; sem a vírgula no meio, cai na fonte do sistema.
  const nome = f.nome[peso];
  return { arquivo: ttf, descricao: nome.includes(',') ? nome : `${nome},` };
}

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

/** Texto → PNG transparente (Pango). `px` é o tamanho em pixels (dpi 72). */
// A altura natural da linha da Literata/Hanken no Pango é ~1,25 × o corpo; line_height é fator sobre ela.
export async function texto({ conteudo, familia = 'literata', peso = 600, px = 48, cor = '#ffffff', largura, entrelinha = 1.15, espacamento = 0, alinhamento = 'left' }) {
  const f = fonte(familia, peso);
  const ls = espacamento ? ` letter_spacing="${Math.round(espacamento * px * 1024)}"` : '';
  const { data, info } = await sharp({
    text: {
      text: `<span foreground="${cor}" font_size="${px}pt" line_height="${(entrelinha / 1.25).toFixed(3)}"${ls}>${esc(conteudo)}</span>`,
      font: f.descricao,
      fontfile: f.arquivo,
      width: largura,
      dpi: 72,
      rgba: true,
      align: alinhamento,
      wrap: 'word',
    },
  })
    .png()
    .toBuffer({ resolveWithObject: true });
  return { input: data, width: info.width, height: info.height };
}

/** Título que cabe em `maxLinhas` (e em `alturaMax`, se houver): tenta tamanhos decrescentes. */
export async function tituloQueCabe({ conteudo, largura, tamanhos, maxLinhas, alturaMax = Infinity, ...rest }) {
  for (const px of tamanhos) {
    const t = await texto({ conteudo, largura, px, ...rest });
    if (t.height <= px * (rest.entrelinha ?? 1.15) * maxLinhas + px * 0.5 && t.height <= alturaMax) return { ...t, px };
  }
  const px = tamanhos.at(-1);
  return { ...(await texto({ conteudo, largura, px, ...rest })), px };
}

const cru = (r) => sharp(r.data, { raw: { width: r.width, height: r.height, channels: r.canais ?? 3 } });

/**
 * Uma janela de um papel (scripts/tela/config.mjs) pintada para um arquivo de `larguraArquivo` px.
 * A escala sai da janela: o traço fica com a mesma espessura em px de tela em qualquer formato.
 */
export function janelaRaw({ semente, papel, janela, larguraArquivo, material, params }) {
  const P = PAPEIS[papel];
  const j = typeof janela === 'string' ? P.janelas[janela] : janela;
  return pintar({ semente, mestre: P.mestre, janela: j, janelas: Object.values(P.janelas), escala: larguraArquivo / j.w, material, params });
}
export const janelaSharp = (o) => cru(janelaRaw(o));

/**
 * Tela avulsa de `largura`×`altura` px de arquivo, com `escala` px de arquivo por px de tela
 * (kit do Substack, estudo). Sem papel: a mestre é a própria tela.
 */
export function telaSharp({ semente, largura, altura, escala = 1, material, params }) {
  const w = Math.round(largura / escala);
  const h = Math.round(altura / escala);
  return cru(pintar({ semente, mestre: [w, h], escala, material, params })).resize(largura, altura);
}

/**
 * Composição "trecho do quadro + faixa sólida com título" — OG do site (faixa azul-escuro) e capa do
 * Substack (faixa papel). O fio laranja separa a pintura da faixa, como na home. O logo assina embaixo.
 */
const NOITE = '#12243A'; // --color-noite do site; CORES.noite é a tinta da pintura
/** A pintura da marca inteira (3840×1080), feita por scripts/quadro.mjs. */
const PANORAMA = new URL('./panorama.webp', import.meta.url).pathname;
/** Recorte largo da cidade: cada texto mostra um trecho (semente = slug); sem semente, a cidade inteira. */
function trechoDoQuadro(semente, largura, altura) {
  const w = semente ? 2400 : 3840;
  const h = Math.round((w * altura) / largura);
  const sorteio = semente ? crypto.createHash('sha1').update(semente).digest().readUInt32BE(0) / 2 ** 32 : 0;
  return sharp(PANORAMA).extract({ left: Math.round((3840 - w) * sorteio), top: Math.round((930 - h) * (semente ? 0.8 : 1)), width: w, height: h }).resize(largura, altura);
}
const logoArquivo = (tema) => new URL(`../../src/assets/logo-${tema}.svg`, import.meta.url).pathname;

export async function capaComTitulo({ semente, titulo, rotulo, largura = 1200, altura = 630, tema = 'noite' }) {
  const claro = tema === 'papel';
  const fundo = claro ? CORES.papel : NOITE;
  const corTitulo = claro ? NOITE : '#F6F3EA';
  const corRotulo = claro ? '#C2410C' : CORES.laranjaClaro;
  const s = largura / 1200;
  const margem = Math.round(64 * s);
  const fio = Math.max(4, Math.round(5 * s));
  const alturaTela = Math.round(altura * 0.4);
  const larguraTexto = largura - margem * 2;
  const topoFaixa = alturaTela + fio;
  const gap = Math.round(18 * s);
  const alturaLogo = Math.round(38 * s);
  const topoLogo = Math.round(altura - margem * 0.7 - alturaLogo);
  // o título fica entre o fio e o logo, com o rótulo acima e folga dos dois lados
  const alturaMax = topoLogo - topoFaixa - margem * 0.75 - (rotulo ? 24 * s + gap : 0);

  const [tela, rot, tit, logo] = await Promise.all([
    trechoDoQuadro(semente, largura, alturaTela).png().toBuffer(),
    rotulo ? texto({ conteudo: rotulo.toUpperCase(), familia: 'hanken', peso: 700, px: Math.round(21 * s), cor: corRotulo, espacamento: 0.12 }) : null,
    tituloQueCabe({ conteudo: titulo, largura: larguraTexto, tamanhos: [58, 52, 46, 40].map((n) => Math.round(n * s)), maxLinhas: 3, alturaMax, familia: 'literata', peso: 600, cor: corTitulo, entrelinha: 1.12 }),
    sharp(logoArquivo(claro ? 'papel' : 'noite'), { density: 300 }).resize({ height: alturaLogo }).png().toBuffer(),
  ]);

  const camadas = [
    { input: tela, top: 0, left: 0 },
    { input: { create: { width: largura, height: fio, channels: 4, background: CORES.laranja } }, top: alturaTela, left: 0 },
  ];
  // bloco de texto centrado verticalmente na faixa, logo ancorado embaixo
  const blocoAltura = (rot ? rot.height + gap : 0) + tit.height;
  let y = Math.round(topoFaixa + Math.max(margem * 0.4, (topoLogo - topoFaixa - blocoAltura) / 2));
  if (rot) {
    camadas.push({ input: rot.input, top: y, left: margem });
    y += rot.height + gap;
  }
  camadas.push({ input: tit.input, top: y, left: margem });
  camadas.push({ input: logo, top: topoLogo, left: margem });

  return sharp({ create: { width: largura, height: altura, channels: 4, background: fundo } }).composite(camadas);
}
