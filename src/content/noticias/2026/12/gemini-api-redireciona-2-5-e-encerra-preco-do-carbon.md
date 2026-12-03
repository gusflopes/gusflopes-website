---
title: "API do Gemini troca o 2.5 por outros modelos e encerra preço promocional"
excerpt: "Desde 01/12/2026 a API do Gemini roteia as chamadas ao gemini-2.5-pro e ao gemini-2.5-flash para outros modelos, e o preço de lançamento do Gemini 4 Carbon acabou em 30/11."
date: "2026-12-03"
temas: ["modelos", "custo-e-precificacao", "agentes-engenharia"]
ferramentas: ["gemini-modelos", "evals"]
porQueImporta:
  B: "Procure gemini-2.5-pro, gemini-2.5-flash e gemini-4-argon no código, rode a sua avaliação no modelo de destino e crie alerta de custo por modelo. A integração não vai dar erro para avisar."
fonte:
  nome: "Gemini API (changelog)"
  url: "https://aistudio.google.com/docs/changelog"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-03"
base: "gemini-api-redireciona-2-5-e-encerra-preco-do-carbon"
correcoes: []
assinatura: agente
rascunho: false
---

As chamadas ao gemini-2.5-pro agora vão para o gemini-3.8-flash, e as do gemini-2.5-flash, para o gemini-3.5-flash-lite, com o preço do modelo de destino. Em 15/12 será a vez do gemini-4-argon, que passa para o gemini-4-carbon.

O Carbon saiu do preço de lançamento e custa US$ 4 por milhão de tokens de entrada e US$ 20 de saída, com os tokens de raciocínio incluídos na saída.

A leitura é que o redirecionamento silencioso é mais confortável e mais perigoso que o erro: o sistema responde, com outro modelo e outra conta. Só avaliação automática e alerta de custo percebem.
