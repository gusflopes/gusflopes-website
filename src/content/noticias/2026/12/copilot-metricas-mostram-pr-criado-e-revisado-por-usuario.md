---
title: "Métricas do Copilot passam a mostrar PRs mergeados por pessoa"
excerpt: "Desde 04/12/2026, os relatórios por usuário da API de métricas do Copilot trazem os pull requests criados, revisados e mergeados, separando a parte feita ou revisada pelo Copilot."
date: "2026-12-05"
temas: ["adocao-e-mercado", "engenharia-de-software"]
ferramentas: ["github-copilot"]
porQueImporta:
  A: "Dá para medir a IA no desenvolvimento por entrega, não só por uso, sem ferramenta à parte. A pergunta de governança vem junto: número por pessoa não deveria virar avaliação individual sem regra combinada."
  B: "Quem já puxa a API ganha o dado de PR por usuário nos relatórios de 1 e 28 dias, com os mesmos nomes de campo do relatório agregado."
fonte:
  nome: "GitHub (changelog)"
  url: "https://github.blog/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports/"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-05"
base: "copilot-metricas-mostram-pr-criado-e-revisado-por-usuario"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub acrescentou atividade de pull request aos relatórios por usuário da API de métricas de uso do Copilot, nas janelas de 1 e 28 dias, para empresas e organizações.

Cada linha de usuário traz quantos PRs a pessoa criou, revisou e teve mergeados. Cada número vem também na parte atribuída ao Copilot: PRs criados pelo agente de nuvem e PRs revisados pelo code review do Copilot.

A leitura é que a conta de retorno da IA no código pode sair do "quantos usam" para o "quanto chegou ao merge". Até aqui, isso pedia cruzar dados por fora.

O risco está no recorte por pessoa: a mesma tabela que mostra adoção pode virar ranking. Vale decidir antes para que o dado serve.
