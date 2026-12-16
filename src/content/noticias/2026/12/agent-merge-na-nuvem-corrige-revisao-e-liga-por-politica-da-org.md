---
title: "Agent Merge do Copilot passa a corrigir revisão e ligar por política"
excerpt: "O GitHub ampliou em 15/12/2026 o Agent Merge na nuvem: o Copilot agora trata comentários de revisão e alertas de code scanning, e o dono da organização pode ligá-lo em vários repositórios com uma política."
date: "2026-12-16"
temas: ["agentes-engenharia", "custo-e-precificacao"]
ferramentas: ["github-copilot", "cobranca-por-uso"]
porQueImporta:
  B: "Ligar o agente por política da organização é também uma decisão de orçamento: o uso cai na conta de quem abriu o PR. Antes de ligar em escala, vale definir que tipo de problema o agente corrige sozinho."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-15-agent-merge-in-the-cloud-adds-review-fixes-and-easier-rollout-at-scale/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "agent-merge-na-nuvem-corrige-revisao-e-liga-por-politica-da-org"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub ampliou o Agent Merge na nuvem, recurso em que o Copilot acompanha o pull request até o merge. Além de workflow quebrado e conflito, ele passa a tratar comentários de revisão, do Copilot code review ou de pessoas, e alertas de code scanning do GitHub Advanced Security.

O dono da organização pode aplicar uma política única a vários repositórios, sem que cada desenvolvedor precise ligar o recurso PR por PR. O uso é cobrado de quem abriu o pull request, e PRs de quem não tem licença do Copilot, inclusive bots, ficam de fora da inscrição automática.

A leitura é que o agente sai do clique individual e vira configuração da organização. A governança está na escolha do que ele corrige sem pedir e no custo que essa escolha distribui entre os desenvolvedores.

O recurso está em todos os planos pagos do Copilot. O changelog não traz estimativa de consumo por PR.
