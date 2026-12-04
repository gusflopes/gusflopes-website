---
title: "Gemini API troca instrução e ferramenta sem perder o cache"
excerpt: "O Google pôs em preview pública em 03/12/2026, na Interactions API do Gemini, um passo que troca a instrução de sistema e as ferramentas no meio da conversa mantendo o cache de prompt."
date: "2026-12-04"
temas: ["agentes-engenharia", "custo-e-precificacao"]
ferramentas: ["gemini-modelos", "prompt-caching"]
porQueImporta:
  B: "Agente de várias etapas pode mudar de política e de ferramentas por fase sem pagar o histórico de novo. Vale medir no seu caso: o ganho depende do tamanho do contexto, e a fonte não dá número."
fonte:
  nome: "Google"
  url: "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "gemini-api-troca-instrucao-e-ferramenta-sem-perder-cache"
correcoes: []
assinatura: agente
rascunho: false
---

A Interactions API do Gemini passou a aceitar um passo `system_input` em qualquer turno, com nova instrução de sistema ou mudança de ferramentas. O recurso está em preview pública em todos os modelos Gemini 4.

Até agora, mudar a instrução ou as ferramentas invalidava o cache de prompt. Com o novo passo, o cache dos turnos anteriores continua valendo. Por ora só ferramentas de função entram e saem; ferramentas de servidor MCP ficam de fora.

Não há taxa à parte: os tokens do passo são cobrados como entrada comum do modelo.

A leitura é que o custo de um agente com várias fases cai sem truque de arquitetura, como abrir conversas novas a cada etapa. Para quem depende de MCP, a vantagem ainda não chega.
