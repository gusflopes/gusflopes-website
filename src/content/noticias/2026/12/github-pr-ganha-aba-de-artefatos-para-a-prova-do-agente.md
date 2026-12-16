---
title: "Pull request do GitHub ganha aba de artefatos para a prova do agente"
excerpt: "O GitHub abriu em preview público, em 15/12/2026, a aba Artifacts do pull request, onde pessoas, apps e agentes anexam relatórios em Markdown ou HTML ligados a um commit."
date: "2026-12-16"
temas: ["engenharia-de-software", "agentes-engenharia"]
ferramentas: ["github-copilot", "contexto-para-agentes", "mcp"]
porQueImporta:
  B: "Quando o agente escreve boa parte do código, o revisor precisa de evidência (teste rodado, tela comparada, medição), não de mais diff. A aba dá um lugar fixo para essa prova, e o próximo agente consegue lê-la."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "github-pr-ganha-aba-de-artefatos-para-a-prova-do-agente"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub abriu em preview público a aba Artifacts no pull request. Nela, pessoas, apps e agentes anexam análises em Markdown (com imagem e vídeo) ou em HTML interativo, e cada artefato pode ficar ligado a um commit específico.

A publicação é feita pela API REST, por uma extensão do `gh` ou pelo GitHub MCP Server a partir da versão 2.3.0, que deixa agentes lerem e escreverem artefatos. O Copilot code review passa a publicar ali o resumo da revisão, apontando onde o revisor deve olhar.

A leitura é que a revisão de código ganha um lugar para a prova do que o agente fez, separado da conversa do PR. O mesmo arquivo serve depois de contexto para outro agente investigar uma regressão.

O limite: está em preview, ligado pelo próprio usuário na aba Feature Preview, e pode mudar até a versão final.
