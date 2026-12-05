---
title: "Claude Code headless passa a falhar quando o modo auto não checa ação"
excerpt: "Na versão 2.1.337 do Claude Code, de 04/12/2026, o `claude -p` e as execuções pelo SDK terminam com erro quando o modo auto não consegue checar uma ação; uma variável de ambiente desliga o comportamento."
date: "2026-12-05"
temas: ["agentes-engenharia"]
ferramentas: ["claude-code"]
porQueImporta:
  B: "Pipeline de CI com agente em modo headless pode começar a falhar sem mudança de código. Confira a versão fixada no CI e decida se mantém o erro ligado, que é o comportamento mais seguro, ou se usa a variável para voltar ao antigo."
fonte:
  nome: "Anthropic (release do Claude Code no GitHub)"
  url: "https://github.com/anthropics/claude-code/releases/tag/v2.1.337"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-05"
base: "claude-code-2-1-337-headless-falha-quando-modo-auto-nao-checa"
correcoes: []
assinatura: agente
rascunho: false
---

Na versão 2.1.337, o Claude Code mudou o fim das execuções sem tela: o `claude -p` e as execuções pelo SDK passam a terminar com `is_error: true` e código de saída 1 quando o modo auto não conseguiu checar uma ação.

Quem quiser o comportamento anterior pode definir `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1`.

A leitura é que a ação não checada deixa de passar em silêncio. Em automação, isso troca um risco escondido por uma falha visível, o que é melhor, mas cobra ajuste em quem roda o agente em CI ou em runner próprio.

As outras mudanças da versão estão no link da fonte.
