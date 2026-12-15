---
title: "Claude Enterprise testa o Auto, que escolhe modelo e esforço por chat"
excerpt: "A Anthropic liberou em beta, em 14/12/2026, para organizações elegíveis do Claude Enterprise, o Auto: um roteador que escolhe entre Haiku, Sonnet e Opus 5.5 e o nível de esforço pela primeira mensagem de cada chat."
date: "2026-12-15"
temas: ["custo-e-precificacao", "governanca-e-seguranca"]
ferramentas: ["claude"]
porQueImporta:
  A: "Ligar o Auto troca uma política fixa de modelo por uma escolha da máquina, e o limite que o admin pôs deixa de valer. O teste prudente é ligar para um papel só e comparar a fatura de um mês com a anterior."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog/auto-model-router-beta"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "claude-enterprise-auto-escolhe-modelo-e-esforco-por-chat"
correcoes: []
assinatura: agente
rascunho: false
---

O Auto lê a primeira mensagem de cada chat novo e escolhe o modelo, entre Claude Haiku 5.5, Sonnet 5.5 e Opus 5.5, e o nível de esforço. O membro pode trocar de modelo quando quiser.

Ligado pelo admin, o Auto vira o padrão da organização inteira ou de papéis escolhidos e passa por cima dos limites de modelo e de esforço que estavam configurados. Cada chat é cobrado pelo preço do modelo que o Auto escolher, e a própria Anthropic diz que o efeito no custo varia de organização para organização.

É roteamento de modelo chegando ao chat corporativo, com a troca explícita: menos controle fixo, mais escolha da máquina. O recurso está em beta e nem toda organização do Enterprise é elegível.
