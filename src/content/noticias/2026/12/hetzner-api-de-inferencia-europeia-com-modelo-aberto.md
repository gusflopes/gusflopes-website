---
title: "Hetzner abre API de inferência europeia com modelos de pesos abertos"
excerpt: "A Hetzner oferece uma API de inferência compatível com OpenAI e Anthropic, com modelos de pesos abertos em data centers próprios na Europa; a API de gestão entrou em disponibilidade geral em 01/12/2026."
date: "2026-12-02"
temas: ["modelos", "custo-e-precificacao"]
ferramentas: ["hetzner-inference-api"]
porQueImporta:
  B: "Como a interface é compatível, dá para pôr a opção ao lado da atual num teste de roteamento trocando URL e token. Meça a latência a partir do Brasil antes de pensar em uso interativo."
  C: "Teto de gasto por token de acesso é um bom padrão para exigir de qualquer fornecedor de IA. Para dado pessoal, o processamento na Europa ainda pede avaliação de transferência internacional."
fonte:
  nome: "Hetzner"
  url: "https://docs.hetzner.cloud/changelog"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "Hetzner (produto e preços)"
    url: "https://www.hetzner.com/ai/inference-api/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "hetzner-api-de-inferencia-europeia-com-modelo-aberto"
correcoes: []
assinatura: agente
rascunho: false
---

A Hetzner, provedora alemã de infraestrutura, tem agora uma API de inferência com modelos de pesos abertos, compatível com os formatos da OpenAI e da Anthropic. O changelog da empresa registra em 01/12/2026 a disponibilidade geral da API de gestão, que cria tokens e lista modelos.

O GLM 5.3 Flash custa € 0,10 por milhão de tokens de entrada e € 0,40 de saída, sem impostos. Cada token de acesso vem com teto de gasto padrão, e ao atingi-lo a API recusa novas requisições.

A leitura é que inferência de modelo aberto virou item de catálogo de infraestrutura barata, com o limite de gasto ligado desde o início. Para roteamento, é mais uma opção para tarefas que não precisam do modelo de ponta.

A empresa diz que não guarda prompts nem respostas e que os modelos rodam nos próprios data centers, na Europa. A página não oferece região no Brasil.
