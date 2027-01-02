/**
 * Recorta e comprime o quadro da marca a partir da pintura inteira (7680×2160).
 *   node scripts/quadro.mjs <panorama.jpg>
 * A pintura inteira fica fora do Git, em personal-branding/marca-2.0/quadro/.
 *
 * O recorte repete docs/referencia-visual/quadro-original.png (1920×1080), que é a mesma pintura, menor e
 * cerca de 30% mais escura. O site mostra as cores da pintura como ela é (decisão de 01/01/2027); para voltar
 * ao tom escuro, use `TOM = TOM_ESCURO`.
 */
import path from 'node:path';
import sharp from 'sharp';

const RECORTE = { left: 3903, top: 17, width: 3777, height: 2125 };
// Matriz de cor ajustada por mínimos quadrados entre a pintura e o quadro-original.png.
const TOM_ESCURO = {
  matriz: [
    [0.8123, -0.0649, 0.0178],
    [-0.0126, 0.8199, -0.0217],
    [-0.0916, 0.1834, 0.6921],
  ],
  desvio: [-9.1, -11.9, -14],
};
const TOM = null;

const origem = process.argv[2];
if (!origem) throw new Error('uso: node scripts/quadro.mjs <panorama.jpg>');
const raiz = path.resolve(import.meta.dirname, '..');
const tom = (img) => (TOM ? img.recomb(TOM.matriz).linear([1, 1, 1], TOM.desvio) : img);

const recorte = await sharp(origem).extract(RECORTE).toBuffer();
for (const w of [1920, 2880]) {
  await tom(sharp(recorte).resize(w, Math.round((w * 9) / 16))).webp({ quality: 70, effort: 6 }).toFile(path.join(raiz, `public/quadro/cidade-${w}.webp`));
}
// A cidade inteira, para a faixa das imagens de compartilhamento (scripts/tela/render.mjs)
await tom(sharp(origem).resize(3840, 1080)).webp({ quality: 82, effort: 6 }).toFile(path.join(raiz, 'scripts/tela/panorama.webp'));
