---
title: "Gemini 4 Live mantém a conversa enquanto consulta o sistema"
excerpt: "O Google lançou em 02/12/2026 o Gemini 4 Live, modelo de voz que responde ao usuário enquanto executa chamadas de ferramenta em paralelo, e o Gemini 4 Live Translate, de tradução ao vivo."
date: "2026-12-03"
temas: ["modelos", "agentes-negocio"]
ferramentas: ["gemini-modelos"]
porQueImporta:
  B: "Teste com a sua ferramenta mais lenta, em português e no telefone. Meça o tempo até a resposta certa, não só até a primeira sílaba, e deixe cálculo e regra no sistema que o modelo chama."
fonte:
  nome: "Google"
  url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "Gemini API (changelog)"
    url: "https://aistudio.google.com/docs/changelog"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "gemini-4-live-consulta-sistema-enquanto-fala"
correcoes: []
assinatura: agente
rascunho: false
---

Quando o pedido exige várias consultas por trás, o Gemini 4 Live avisa o usuário e segue a conversa enquanto conclui o trabalho. O Google informa latência inicial de 0,39 segundo, medida por ele mesmo, e preço por token igual ao do Gemini 3.8 Live.

O modelo está em liberação no AI Studio e na Live API. A versão para empresas é prometida para "em breve", sem data.

A leitura é que o agente de voz deixa de ficar mudo enquanto procura o pedido, que é onde o atendimento costuma quebrar. A fala melhora; a resposta continua dependendo do sistema consultado.
