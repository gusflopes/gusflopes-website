/**
 * Recorta e comprime o quadro da marca a partir da pintura inteira (7680×2160).
 *   node scripts/quadro.mjs <panorama.jpg>
 * A pintura inteira fica fora do Git, em personal-branding/marca-2.0/quadro/.
 *
 * O recorte e o tom repetem docs/referencia-visual/quadro-original.png (1920×1080), que é a mesma pintura,
 * menor e cerca de 30% mais escura. `TOM = null` mostra as cores da pintura como ela é.
 */
import path from 'node:path';
import sharp from 'sharp';

const RECORTE = { left: 3903, top: 17, width: 3777, height: 2125 };
const TOM = { ganho: [0.718, 0.725, 0.753], desvio: [-3.9, -3.8, -8.9] };

const origem = process.argv[2];
if (!origem) throw new Error('uso: node scripts/quadro.mjs <panorama.jpg>');
const raiz = path.resolve(import.meta.dirname, '..');
const tom = (img) => (TOM ? img.linear(TOM.ganho, TOM.desvio) : img);

const recorte = await sharp(origem).extract(RECORTE).toBuffer();
for (const w of [1920, 2880]) {
  await tom(sharp(recorte).resize(w, Math.round((w * 9) / 16))).webp({ quality: 70, effort: 6 }).toFile(path.join(raiz, `public/quadro/cidade-${w}.webp`));
}
// A cidade inteira, para a faixa das imagens de compartilhamento (scripts/tela/render.mjs)
await tom(sharp(origem).resize(3840, 1080)).webp({ quality: 82, effort: 6 }).toFile(path.join(raiz, 'scripts/tela/panorama.webp'));
