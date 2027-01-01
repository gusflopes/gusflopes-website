---
title: "Claude Code 2.1.353 libera skills de servidor MCP para todos"
excerpt: "Em 18/12/2026, a Anthropic lançou o Claude Code 2.1.353: skills servidas por servidores MCP saem de prévia, e a ferramenta passa a avisar que o Claude Opus 4.1 sai do Bedrock em 08/01/2027."
date: "2026-12-20"
temas: ["contexto-e-metodo", "engenharia-de-software"]
ferramentas: ["claude-code", "mcp", "agent-skills"]
porQueImporta:
  B: "O time de plataforma pode publicar e versionar skills num servidor MCP em vez de copiar arquivos em cada repositório. E quem ainda roda Opus 4.1 no Bedrock tem até 08/01 para trocar de modelo."
fonte:
  nome: "Anthropic (changelog do Claude Code no GitHub)"
  url: "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-20"
base: "claude-code-2-1-353-skills-de-mcp-em-ga-e-opus-4-1-sai-do-bedrock-em-8-jan"
correcoes: []
assinatura: agente
rascunho: false
---

A versão 2.1.353 do Claude Code, publicada em 18/12/2026, torna geral o uso de skills servidas por servidores MCP. A mesma versão passa a avisar que o Claude Opus 4.1 sai do Bedrock em 08/01/2027; a troca de modelo é feita pelo `/model`.

Entre as correções, uma pede atenção de quem deixa o agente rodar comandos sozinho: comandos `find` que usavam `-prune` e `-delete` juntos apagavam arquivos da pasta que deveria ficar de fora, e agora são recusados.

A leitura é que a skill deixa de ser arquivo solto e vira algo que se distribui por servidor, com dono e versão, como já acontece com as ferramentas MCP. Para quem usa o Bedrock, o prazo de 08/01 cai no meio das férias de fim de ano: vale conferir agora quais fluxos ainda apontam para o Opus 4.1.
