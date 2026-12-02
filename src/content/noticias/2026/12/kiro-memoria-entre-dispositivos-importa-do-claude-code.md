---
title: "Kiro sincroniza a memória do agente e importa a do Claude Code"
excerpt: "Em 30/11/2026 o Kiro passou a sincronizar, por opção do usuário, a memória do agente entre IDE, CLI, web e celular, e a importar memórias do Claude Code e do Codex."
date: "2026-12-02"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["kiro", "claude-code", "codex"]
porQueImporta:
  B: "A convenção que só existe na memória do agente some quando a pessoa troca de ferramenta ou de time. O que vale para todos deve ir para o repositório; a memória fica para a preferência de cada um."
fonte:
  nome: "Kiro"
  url: "https://kiro.dev/blog/memory/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes:
  - nome: "Kiro (changelog)"
    url: "https://kiro.dev/changelog/"
    data: "2026-11-30"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "kiro-memoria-entre-dispositivos-importa-do-claude-code"
correcoes: []
assinatura: agente
rascunho: false
---

O Kiro, ferramenta de código com agentes da AWS, passou a sincronizar a memória do agente pela conta do usuário: o que ele aprende na CLI vale na IDE, na web e no aplicativo de celular. A sincronização é opcional e precisa ser ligada.

Também dá para importar memórias do Claude Code e do Codex, com revisão antes de confirmar, e exportar as do Kiro para um arquivo.

A leitura é que a memória do agente virou ativo portátil e argumento de troca de ferramenta. Para o time, há um efeito colateral: conhecimento de projeto passa a viver na conta de cada pessoa, fora da revisão de código.

No Kiro Crew, o uso dessas memórias aparece como preview. O post não fala de prazo de retenção.
