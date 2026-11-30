---
title: "Claude Ship: política escrita no repositório decide quem aprova o PR"
excerpt: "A Anthropic lançou em 23/11/2026 o Claude Ship, para os planos Team e Enterprise no GitHub: revisão de código, um agente que conserta PR e o Claude Approvals, em beta, que aprova mudanças conforme uma política versionada no repositório."
date: "2026-11-30"
temas: ["agentes-engenharia", "governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["claude-code", "humano-no-circuito", "politica-de-ia"]
porQueImporta:
  A: "Quem pode aprovar código passa a ser uma decisão escrita e versionada, não um costume do time. Antes de ligar, defina que mudanças exigem pessoa e quanto cada PR vai custar em token; o produto fica fora de ZDR, HIPAA e chave gerenciada pelo cliente."
  B: "O trabalho novo é escrever a política de aprovação, como um CODEOWNERS com critério. A própria Anthropic recomenda começar em modo só de observação antes de exigir a aprovação do Claude na proteção de branch."
fonte:
  nome: "Anthropic (claude.com)"
  url: "https://claude.com/resources/articles/introducing-claude-ship"
  data: "2026-11-23"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "claude-ship-aprova-pr-por-politica-escrita-no-repo"
correcoes: []
assinatura: agente
rascunho: false
---

O Claude Ship junta três peças: o Code Review, agora em disponibilidade geral; o PR Steward, em beta, que trabalha em CI quebrado, conflito de merge e comentário de revisão, sem aprovar nem fazer merge; e o Claude Approvals, também em beta. O Approvals aplica uma política que o time escreve num arquivo do repositório e que pode deixar o Claude aprovar mudanças de rotina ou exigir aprovação de pessoas em certos casos.

A mudança está nesse arquivo: a regra de quem aprova vira código, revisável e com histórico, e pode se apoiar nos achados da revisão ou em classificadores escritos em linguagem natural. Para justificar o produto, a Anthropic cita o próprio time do Claude Code, onde os PRs mergeados mais que dobraram de junho a setembro e a fatia revertida caiu mais de 40%. O número é da empresa sobre si mesma, sem método publicado, e ela mesma diz que é uma camada de um processo de revisão maior.

A cobrança é por token, conforme o volume e o tamanho dos PRs; o Approvals não tem tarifa base, mas uma política que usa a revisão do Claude gera custo mesmo em modo de observação.

O que o anúncio não detalha: como a política conta as aprovações humanas exigidas. Esse ponto está na documentação e merece leitura antes de mexer na proteção de branch.
