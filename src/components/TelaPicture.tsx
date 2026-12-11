import type { Tela } from '../lib/telas';

interface TelaPictureProps {
  tela: Tela;
  /** Atributo sizes do srcset (ex.: "(min-width: 1024px) 50vw, 100vw"). */
  sizes: string;
  className?: string;
  /** Primeira dobra: carrega cedo e com prioridade (LCP). */
  priority?: boolean;
  /** A tela é decorativa por padrão: o título vem ao lado, em texto. */
  alt?: string;
}

/**
 * Janela para o quadro (direção "cidade"): no lugar da tela gerada, um bloco transparente pelo qual
 * se vê o quadro fixo da página. Mantém a proporção da tela original para não mexer no layout.
 */
export function TelaPicture({ tela, className = '' }: TelaPictureProps) {
  return <span aria-hidden="true" className={`janela ${className}`} style={{ aspectRatio: `${tela.width} / ${tela.height}` }} />;
}
