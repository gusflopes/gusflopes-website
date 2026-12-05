/**
 * Ecossistema e homelab (proposta design/juice, 05/12/2026).
 * Estrutura vinda da rodada 2 do Juice; fatos das fichas em ~/work (homelab/fichas/home-lab.md,
 * hub67, hublaw, shelfye). Sem dado de cliente. Status e números são do dono: revisar antes de ir ao ar.
 */
import { comUtm, projetos } from './site';

export interface Frente {
  nome: string;
  papel: string;
  linha: string;
  status: 'no ar' | 'em construção' | 'em ideia' | 'sessões abertas';
  href?: string;
}

export const frentes: Frente[] = [
  { nome: 'hub67.ai', papel: 'Holding', linha: 'Fala como gente, calcula como máquina.', status: 'no ar', href: 'https://hub67.ai' },
  { nome: 'HubLaw', papel: 'Legaltech', linha: 'IA para escritórios de advocacia.', status: 'em construção', href: 'https://hublaw.ai' },
  { nome: 'Shelfye', papel: 'Incubação', linha: 'Ideia em incubação.', status: 'em ideia' },
  { nome: 'Pesquisa', papel: 'P&D', linha: 'Agentes, ferramentas e design, em sessões abertas.', status: 'sessões abertas' },
  {
    nome: projetos.reforma.nome,
    papel: 'Produto',
    linha: 'Diagnóstico e simulação no motor oficial da Receita.',
    status: 'no ar',
    href: comUtm(projetos.reforma.url, projetos.reforma.campanha, 'home-ecossistema'),
  },
];

export interface Camada {
  nome: string;
  itens: string[];
}

/** De cima (o que o público vê) para baixo (o que sustenta). */
export const camadas: Camada[] = [
  { nome: 'Produtos', itens: ['hub67.ai', 'HubLaw', 'Shelfye', 'Pesquisa', 'Simulador da Reforma'] },
  {
    nome: 'Cargas',
    itens: ['Agentes de IA sempre ligados', 'O agente que escreve as Notícias', 'Plataforma de dados', 'Previews por commit'],
  },
  { nome: 'Plataforma', itens: ['Postgres', 'ClickHouse', 'NATS', 'OpenTelemetry', 'Langfuse'] },
  { nome: 'Cluster', itens: ['K3s', 'ArgoCD (GitOps)', 'Tailscale', 'Backup no Cloudflare R2'] },
  { nome: 'Hardware', itens: ['3× Raspberry Pi 5', '1 worker amd64 com GPU'] },
];

export const numerosHomelab = [
  { valor: '4', rotulo: 'nós' },
  { valor: '~20', rotulo: 'aplicações' },
  { valor: '1', rotulo: 'sistema de alertas' },
];
