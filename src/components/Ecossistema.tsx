import { ArrowDown, ArrowUpRight } from 'lucide-react';
import { camadas, frentes, numerosHomelab } from '../config/ecossistema';
import { socials } from '../config/site';

/**
 * Proposta design/juice (rodada 2 do Juice, traduzida para os tokens da Pincelada).
 * Creme: as cinco frentes penduradas numa mesma base (o homelab). Noite: o homelab em camadas,
 * de cima (produtos) para baixo (hardware), com os três números e a série no YouTube.
 */
export function Ecossistema() {
  return (
    <>
      <section aria-labelledby="ecossistema-title" className="bg-campo text-tinta px-4 md:px-6 py-16 md:py-24">
        <div className="max-w-6xl mx-auto">
          <p className="rotulo text-laranja-tinta mb-3 flex items-center gap-2">
            <span className="marca" aria-hidden="true" /> O ecossistema
          </p>
          <h2 id="ecossistema-title" className="font-serif text-3xl md:text-[2.6rem] leading-[1.1] mb-10 max-w-[24ch]">
            Um único sistema, cinco frentes sobre a mesma base
          </h2>

          <ul className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3">
            {frentes.map((f) => {
              const conteudo = (
                <>
                  <span className="rotulo text-[0.6875rem] text-tinta/70 flex items-center justify-between gap-2">
                    <span>{f.papel}</span>
                    <span className={`whitespace-nowrap ${f.status === 'no ar' ? 'text-laranja-tinta' : ''}`}>{f.status}</span>
                  </span>
                  <span className="mt-auto pt-8 flex flex-col gap-2 min-h-[6.5rem]">
                    <span className="font-serif text-xl leading-tight">{f.nome}</span>
                    <span className="font-sans text-sm text-tinta/80 leading-snug">{f.linha}</span>
                  </span>
                </>
              );
              return (
                <li key={f.nome} className="min-w-0">
                  {f.href ? (
                    <a
                      href={f.href}
                      className="h-full min-h-44 flex flex-col gap-2 bg-papel border-t-[3px] border-laranja p-5 hover:bg-papel-tom transition-colors"
                    >
                      {conteudo}
                    </a>
                  ) : (
                    <div className="h-full min-h-44 flex flex-col gap-2 bg-papel border-t-[3px] border-tinta/80 p-5">{conteudo}</div>
                  )}
                </li>
              );
            })}
          </ul>

          {/* A base comum: o fio laranja liga as frentes ao homelab. */}
          <div aria-hidden="true" className="hidden lg:block h-8 mx-[10%] border-x-2 border-b-2 border-tinta/70" />
          <a
            href="#homelab-title"
            className="mt-3 lg:mt-0 flex flex-wrap items-center justify-between gap-4 bg-noite text-white border-t-[3px] border-laranja px-6 py-5"
          >
            <span>
              <span className="rotulo text-laranja-claro block mb-1">Base compartilhada</span>
              <span className="font-serif text-lg md:text-xl">O homelab: infraestrutura, dados e agentes rodando em casa</span>
            </span>
            <span className="acao text-laranja-claro">
              Ver as camadas <ArrowDown size={16} aria-hidden="true" />
            </span>
          </a>
        </div>
      </section>

      <section aria-labelledby="homelab-title" className="bg-noite text-white px-4 md:px-6 py-16 md:py-24">
        <div className="max-w-6xl mx-auto">
          <p className="rotulo text-laranja-claro mb-3 flex items-center gap-2">
            <span className="marca" aria-hidden="true" /> O homelab
          </p>
          <h2 id="homelab-title" className="font-serif text-3xl md:text-[2.6rem] leading-[1.1] mb-4 max-w-[26ch] scroll-mt-24">
            Infraestrutura de empresa, em camadas, da base aos produtos
          </h2>
          <p className="font-sans text-lg text-nevoa leading-relaxed max-w-[60ch] mb-10">
            Um cluster K3s em casa, gerido por GitOps, onde rodam os agentes, os dados e os produtos de todas as frentes.
          </p>

          <ol className="border border-linha p-3 md:p-5 flex flex-col gap-2" aria-label="Camadas, do topo à base">
            {camadas.map((c, i) => (
              <li
                key={c.nome}
                className="grid grid-cols-1 md:grid-cols-[11rem_minmax(0,1fr)] gap-3 md:gap-6 items-center bg-white/[0.03] border border-linha px-4 py-4"
              >
                <div>
                  <span className="rotulo text-laranja-claro block">
                    Camada {String(camadas.length - i).padStart(2, '0')}
                    {i === 0 ? ' · topo' : i === camadas.length - 1 ? ' · base' : ''}
                  </span>
                  <span className="font-serif text-xl">{c.nome}</span>
                </div>
                <ul className="flex flex-wrap gap-2">
                  {c.itens.map((item) => (
                    <li key={item} className="font-sans text-sm text-nevoa border border-linha px-3 py-1.5 flex items-center gap-2">
                      <span className="marca" aria-hidden="true" />
                      {item}
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ol>

          <div className="mt-8 pt-6 border-t border-linha flex flex-wrap items-center justify-between gap-6">
            <dl className="flex flex-wrap gap-x-10 gap-y-3">
              {numerosHomelab.map((n) => (
                <div key={n.rotulo} className="flex items-baseline gap-2">
                  <dt className="sr-only">{n.rotulo}</dt>
                  <dd className="font-serif text-3xl text-laranja-claro tabular-nums">{n.valor}</dd>
                  <span className="font-sans text-sm text-bruma" aria-hidden="true">
                    {n.rotulo}
                  </span>
                </div>
              ))}
            </dl>
            <a href={socials.youtube} className="botao whitespace-nowrap">
              Série Configurando meu Home Lab <ArrowUpRight size={18} aria-hidden="true" />
            </a>
          </div>
        </div>
      </section>
    </>
  );
}
