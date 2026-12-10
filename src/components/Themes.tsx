import type { FundoResponsivo } from '../lib/imagens';

/**
 * "Confiar em quem escreve": a revelação da fonte — o quadro original da marca na largura da janela
 * (a única aparição), costurado pelo fio à faixa do texto (nunca atrás dele). O texto e as cinco
 * áreas ficam no creme #FDEED9 (o claro quente da Shelfye): a noite do quadro desemboca
 * num campo de luz, como o céu claro do alto-esquerdo dele. Cada área abre com uma marca laranja.
 */
export function Themes({ fundo }: { fundo: FundoResponsivo }) {
  const themes = [
    {
      title: "Domínio & Arquitetura",
      description: "DDD, arquitetura de software e .NET para traduzir regras de negócio complexas em sistemas claros, resilientes e preparados para evoluir."
    },
    {
      title: "Dados & IA Aplicada",
      description: "Data Mesh, agentes e IA aplicada com contexto, governança e propósito. Tecnologia emergente tratada como capacidade de negócio, não como demonstração."
    },
    {
      title: "Fluxo & Entrega",
      description: "DevOps e DORA Metrics para tornar o trabalho visível, reduzir atritos e melhorar continuamente a capacidade de entregar software com qualidade."
    },
    {
      title: "Estratégia & Governança",
      description: "Decisões tecnológicas conectadas a valor, risco e sustentabilidade. Uma perspectiva formada também por Direito, Contabilidade e Gestão Financeira."
    },
    {
      title: "Times & Plataformas",
      description: "Team Topologies e Platform Engineering para criar limites claros, reduzir carga cognitiva e dar mais autonomia aos times de produto."
    }
  ];

  return (
    <section id="about" aria-labelledby="about-title" className="bg-campo">
      {/* A revelação da fonte: o quadro original, inteiro na largura da janela (a única vez que ele
          aparece), com o fio por baixo. Todas as telas do site nascem da amplitude dele. */}
      <figure className="h-[42vw] min-h-[220px] max-h-[600px] overflow-hidden">
        <picture>
          <source type="image/avif" srcSet={fundo.avif} sizes="100vw" />
          <source type="image/webp" srcSet={fundo.webp} sizes="100vw" />
          <img
            src={fundo.src}
            alt=""
            width={fundo.width}
            height={fundo.height}
            loading="lazy"
            decoding="async"
            className="w-full h-full object-cover object-[50%_40%]"
          />
        </picture>
      </figure>
      <div className="fio papel bg-campo px-4 md:px-6 py-14 md:py-20">
        <div className="max-w-7xl mx-auto">
          <div className="grid lg:grid-cols-12 gap-6 lg:gap-12 mb-14 md:mb-20">
            <h2 id="about-title" className="capitulo lg:col-span-5 font-serif text-3xl md:text-5xl leading-[1.08] tracking-[-0.01em] text-noite">
              Engenharia é mais do que código
            </h2>
            <div className="lg:col-span-7">
              <p className="font-sans text-lg text-noite leading-relaxed max-w-[60ch]">
                Minha trajetória entre <strong className="font-semibold text-noite underline decoration-laranja decoration-[3px] underline-offset-[5px]">Direito, Contabilidade, gestão e tecnologia</strong> moldou uma visão sistêmica da engenharia de software.
                Analiso domínio, arquitetura, times e fluxo de entrega como partes do mesmo problema: criar capacidade para o negócio evoluir.
              </p>
            </div>
          </div>

          <ul className="grid md:grid-cols-2 lg:grid-cols-3 gap-x-10">
            {themes.map((theme) => (
              <li key={theme.title} className="border-t border-petroleo pb-6 md:pb-8">
                <span className="block h-1 w-1/2 bg-laranja -mt-px mb-5 md:mb-6" aria-hidden="true" />
                <h3 className="font-serif text-xl md:text-[1.4rem] text-noite mb-3 leading-tight">{theme.title}</h3>
                <p className="font-sans text-base text-tinta-2 leading-relaxed">{theme.description}</p>
              </li>
            ))}
            {/* A sexta casa: onde as cinco áreas se aplicam hoje. Mesma régua das outras (fio inteiro
                em laranja), sem título e sem campo chapado: a frase em itálico fecha a grade. */}
            <li className="border-t border-petroleo pb-6 md:pb-8">
              <span className="block h-1 w-full bg-laranja -mt-px mb-5 md:mb-6" aria-hidden="true" />
              <p className="font-serif italic text-lg md:text-[1.2rem] text-noite leading-snug max-w-[34ch]">
                Hoje, aplico essa perspectiva como líder técnico de precificação no mais completo ecossistema de mobilidade do Brasil.
              </p>
            </li>
          </ul>
        </div>
      </div>
    </section>
  );
}
