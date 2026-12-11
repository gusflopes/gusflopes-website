import type { FundoResponsivo } from '../lib/imagens';

/**
 * Imagem de fundo decorativa com <picture> (AVIF → WebP).
 * No mobile fica `absolute` (sem parallax: bg-fixed não funciona no iOS e força repaint);
 * a partir de md vira `fixed` dentro de um pai com clip-path, reproduzindo o parallax.
 */
export function FundoPicture(_: { fundo: FundoResponsivo; priority?: boolean }) {
  // Direção "cidade": o quadro já está fixo atrás da página; aqui basta deixar a janela aberta.
  return <span aria-hidden="true" className="janela absolute inset-0" />;
}
