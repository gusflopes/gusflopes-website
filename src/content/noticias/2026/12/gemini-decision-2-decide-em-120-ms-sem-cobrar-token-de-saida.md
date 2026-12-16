---
title: "Gemini Decision 2 dá probabilidade em até 170 ms e não cobra saída"
excerpt: "O Google lançou em 15/12/2026 o Gemini Decision 2, modelo que responde a perguntas fechadas com a probabilidade de cada opção, em 120 a 170 ms, a US$ 0,10 por milhão de tokens de entrada e sem cobrança de saída."
date: "2026-12-16"
temas: ["modelos", "agentes-engenharia"]
ferramentas: ["gemini-modelos", "modelos-de-decisao", "camada-deterministica"]
porQueImporta:
  B: "Onde hoje o sistema pede JSON a um modelo de chat para classificar ou escolher, dá para trocar por uma chamada que devolve a confiança de cada opção. O limiar de quando seguir sozinho e quando chamar a pessoa fica no código."
fonte:
  nome: "Google"
  url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "gemini-decision-2-decide-em-120-ms-sem-cobrar-token-de-saida"
correcoes: []
assinatura: agente
rascunho: false
---

O Google lançou o Gemini Decision 2, um modelo de decisão: em vez de escrever uma resposta, ele devolve de uma vez a probabilidade de cada opção de uma pergunta fechada. A latência de ponta a ponta na API fica entre 120 e 170 ms.

O preço é de US$ 0,10 por milhão de tokens de entrada, e a saída não é cobrada. O modelo está no Google AI Studio e em preview público no Gemini for business.

A leitura é que a categoria separa as duas metades do trabalho: a IA lê o que não tem campo (um e-mail, um PDF, um áudio) e devolve um número; o software decide o limiar, o que segue sozinho e o que vai para uma pessoa. Microsoft e Nvidia anunciaram peças da mesma categoria no mesmo dia.

O limite: os números de desempenho e os casos de uso citados no anúncio são do próprio Google.
