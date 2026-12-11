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
      title: "Agentes & Contexto",
      description: "Agentes de IA com contexto bem modelado: regras, dados e limites do negócio descritos de um jeito que o agente consegue usar."
    },
    {
      title: "MCP & Ferramentas",
      description: "Servidores MCP e skills que ligam o agente aos sistemas da empresa. IA conversa, software calcula: a conta fica com o código, não com o modelo."
    },
    {
      title: "Verificação & Revisão",
      description: "Avaliações, testes e code review para o que o agente produz. O que muda na verificação quando o agente entra no time."
    },
    {
      title: "Custo & Governança",
      description: "Observabilidade de agentes para saber quanto custa cada execução, o que o agente pode fazer e que registro fica para quem audita."
    },
    {
      title: "Arquitetura & Domínio",
      description: "DDD, sistemas orientados a eventos e .NET para domínios cheios de regra, como precificação. É a base em que os agentes se apoiam."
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
                Antes da tecnologia, atuei em <strong className="font-semibold text-noite underline decoration-laranja decoration-[3px] underline-offset-[5px]">Direito Tributário e Contabilidade</strong>. Por isso fico à vontade em domínios cheios de regra, como precificação, tributos e finanças, e na parte que mais falta aos projetos de IA: transformar um processo de negócio em algo que um agente executa e alguém consegue auditar.
                Hoje aplico isso como líder técnico de precificação no mais completo ecossistema de mobilidade do{"\u00A0"}Brasil.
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
            {/* A sexta casa: o laboratório, onde as cinco áreas são testadas. Mesma régua das outras (fio inteiro
                em laranja), sem título e sem campo chapado: a frase em itálico fecha a grade. */}
            <li className="border-t border-petroleo pb-6 md:pb-8">
              <span className="block h-1 w-full bg-laranja -mt-px mb-5 md:mb-6" aria-hidden="true" />
              <p className="font-serif italic text-lg md:text-[1.2rem] text-noite leading-snug max-w-[34ch]">
                Testo cada ideia antes no meu laboratório: um homelab Kubernetes com Claude Code como servidor, observabilidade de agentes e dados em Postgres e ClickHouse.
              </p>
            </li>
          </ul>
        </div>
      </div>
    </section>
  );
}
