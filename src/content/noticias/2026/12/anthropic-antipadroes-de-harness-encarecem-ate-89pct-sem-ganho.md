---
title: "Anthropic: revisor em toda chamada encarece agente em 89% sem ganho"
excerpt: "Em 08/12/2026, a Anthropic publicou um guia do que tirar do harness de agentes: no benchmark dela, um revisor em toda chamada de ferramenta quase dobrou o custo por ticket sem melhorar o acerto."
date: "2026-12-11"
temas: ["agentes-engenharia", "contexto-e-metodo", "custo-e-precificacao"]
ferramentas: ["claude-code", "agent-skills", "claude-api"]
porQueImporta:
  B: "Revisor em toda chamada, delegação obrigatória e instrução em caixa alta podem estar custando caro sem ajudar o modelo atual. Vale medir custo e acerto antes e depois de tirar cada peça do harness."
  A: "Parte do gasto com agentes pode vir do andaime montado para modelos antigos, não do modelo. É uma pergunta a fazer ao time ou ao fornecedor antes de aumentar o orçamento."
fonte:
  nome: "Claude (blog)"
  url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "anthropic-antipadroes-de-harness-encarecem-ate-89pct-sem-ganho"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic publicou em 08/12 um guia sobre padrões de harness que ajudavam modelos antigos e hoje atrapalham. No benchmark de suporte da própria empresa, pôr um revisor para conferir toda chamada de ferramenta subiu o custo por ticket em cerca de 89% sem melhorar o acerto. A empresa conta ainda que o Claude Code cortou mais de 80% do próprio prompt de sistema sem perda medida nas avaliações de código.

Junto com o texto vieram dois comandos de auditoria na skill claude-api: o harness-audit, que procura esses padrões no código do harness, e o prompt-audit, que revisa prompts, descrições de ferramentas e skills.

A leitura é que o harness também envelhece: o que compensava a fraqueza de um modelo vira custo fixo no seguinte. O limite está no teste, que é pequeno e da própria Anthropic, com padrões plantados por ela; o efeito em cada operação só aparece medindo na própria carga.
