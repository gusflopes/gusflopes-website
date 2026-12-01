---
title: "Mistral abre modelo que busca em imagem, vídeo e texto numa GPU só"
excerpt: "A Mistral lançou em 30/11/2026 o Mistral Multimodal Embed (\"Clipstral\"), modelo de embedding com 1,24 bilhão de parâmetros que põe imagem, vídeo e texto multilíngue no mesmo espaço, com pesos abertos sob Apache 2.0."
date: "2026-12-01"
temas: ["modelos", "contexto-e-metodo"]
ferramentas: ["modelos-abertos", "hugging-face"]
porQueImporta:
  B: "Busca em acervo de foto e vídeo, como catálogo, vistoria ou treinamento gravado, passa a caber num modelo aberto rodando dentro de casa, sem mandar o dado para uma API. Vale testar com o próprio acervo em português antes de confiar nos benchmarks, que são da Mistral."
fonte:
  nome: "Mistral AI"
  url: "https://mistral.ai/news/mistral-multimodal-embed/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "mistral-clipstral-embedding-multimodal-aberto"
correcoes: []
assinatura: agente
rascunho: false
---

A Mistral lançou o Mistral Multimodal Embed, apelidado de Clipstral: um modelo de embedding que coloca imagens, vídeos curtos e texto em vários idiomas no mesmo espaço vetorial. Na prática, uma frase escrita encontra a foto ou o trecho de vídeo que corresponde a ela. O modelo tem 1,24 bilhão de parâmetros, os pesos e o código de inferência estão no Hugging Face sob licença Apache 2.0, e ele roda numa única GPU H100 ou H200.

A leitura é de custo e de dado: busca multimodal costumava depender de API de terceiro ou de modelo grande. Com licença permissiva e uma GPU, dá para indexar um acervo interno sem que as imagens saiam da empresa.

Os limites: os resultados de qualidade são da própria Mistral, o anúncio não cita o português nominalmente e não informa preço para quem preferir usar por API.
