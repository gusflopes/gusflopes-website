---
title: "Copilot corrige métricas de agente; números caem sem queda de uso"
excerpt: "O GitHub corrigiu em 11/12/2026 a contagem de uso do agente de nuvem do Copilot, que incluía a revisão de código; as contagens caem a partir dos relatórios de 10/12, e as fases de adoção mudam em janeiro."
date: "2026-12-12"
temas: ["adocao-e-mercado", "engenharia-de-software"]
ferramentas: ["github-copilot"]
porQueImporta:
  A: "O painel de adoção vai mostrar queda em dezembro sem que ninguém tenha usado menos. Não tire conclusão de tendência por 28 dias, e lembre que a régua de 'agent first' muda em janeiro."
  B: "Quem puxa a API de métricas precisa separar os dias antes e depois de 10/12 e tratar a versão v2 das fases de adoção como série nova."
fonte:
  nome: "GitHub (changelog)"
  url: "https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/"
  data: "2026-12-11"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-12"
base: "copilot-metricas-corrigem-contagem-de-agente-e-fases-mudam-em-janeiro"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub corrigiu as métricas de uso do Copilot: a revisão de código deixou de contar como uso do agente de nuvem, e cada revisão passou a contar uma sessão só. As contagens caem a partir dos relatórios de 10/12/2026; os dias anteriores não são recalculados e a cobrança não muda.

Em janeiro mudam as fases de adoção. A fase 3, "agent first", passa a ser o uso do app do Copilot ou da janela de agentes do VS Code, e não a soma de ferramentas da fase 2.

A leitura é que o número de adoção de agente vai cair por mudança de régua, não de uso. Quem compara mês a mês precisa anotar a data da mudança.
