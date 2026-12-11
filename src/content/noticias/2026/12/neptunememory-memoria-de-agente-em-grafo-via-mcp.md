---
title: "AWS abre NeptuneMemory, memória de agente em grafo servida por MCP"
excerpt: "Em 10/12/2026, a AWS lançou o NeptuneMemory, memória de longo prazo para agentes guardada num grafo do Neptune Analytics, de código aberto e servida por MCP para Claude Code, Codex, Cursor e Kiro CLI."
date: "2026-12-11"
temas: ["contexto-e-metodo", "agentes-engenharia"]
ferramentas: ["amazon-neptune", "mcp", "contexto-para-agentes"]
porQueImporta:
  B: "A memória do agente sai do arquivo copiado entre projetos e vira uma base compartilhada que qualquer harness com MCP consulta. Dá para testar no próprio time comparando o consumo de contexto com o que se usa hoje."
  A: "O conhecimento que o time acumula com agentes pode virar infraestrutura da empresa, não arquivo solto. O custo é o do Neptune Analytics, e a economia anunciada é medida pela própria AWS."
fonte:
  nome: "AWS (What's New)"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/neptunememory-amazon-neptune/"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "neptunememory-memoria-de-agente-em-grafo-via-mcp"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou o NeptuneMemory, um sistema de memória de longo prazo para agentes que guarda o conhecimento num grafo do Neptune Analytics. O código é aberto, sob licença Apache 2.0, e roda como servidor MCP, o que o deixa à disposição do Kiro CLI, do Claude Code, do Codex, do Cursor e de outros harnesses compatíveis.

A AWS diz que, em teste interno, a busca no grafo usou até 80 vezes menos tokens de contexto do que carregar o mesmo conhecimento de arquivos markdown. O software não tem taxa: paga-se o Neptune Analytics, num grafo provisionado ou em sessões que escalam a zero quando paradas.

É mais um sinal de que contexto para agentes está virando infraestrutura. O limite é o número: a página não traz método nem verificação independente, e não informa preços nem regiões.
