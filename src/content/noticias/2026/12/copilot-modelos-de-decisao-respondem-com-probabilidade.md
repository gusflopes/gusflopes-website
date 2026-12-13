---
title: "Copilot ganha modelos que respondem sim ou não com probabilidade"
excerpt: "O GitHub abriu em 12/12/2026, em preview pública e em todos os planos do Copilot, modelos de decisão: respondem perguntas fechadas com a probabilidade de cada resposta, para roteamento e triagem dentro de scripts e agentes."
date: "2026-12-13"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["github-copilot", "microsoft-copilot-sdk", "gpt"]
porQueImporta:
  B: "Triagem e roteamento deixam de ser uma conversa que o código precisa interpretar: a resposta vem fechada e com um número, e o limiar de confiança vira regra no código, com o humano só abaixo dele. Vale testar num fluxo de classificação que hoje gasta uma rodada inteira de chat."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/"
  data: "2026-12-12"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-13"
base: "copilot-modelos-de-decisao-respondem-com-probabilidade"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub abriu em preview pública os modelos de decisão do Copilot, em todos os planos. Eles respondem perguntas estruturadas (sim ou não, múltipla escolha, nota) e devolvem a probabilidade de cada resposta numa só passada, sem gastar uma rodada de conversa.

No Copilot SDK, uma chamada faz até 32 perguntas sobre o mesmo contexto. No CLI, o modo sem interface recebe o contexto pela entrada padrão e devolve texto curto ou JSONL, pronto para script.

É a separação entre conversar e decidir virando API: o modelo dá a resposta e a confiança, e o código decide o que fazer com cada faixa. Os modelos não aparecem no seletor de modelos, só no uso programático, e o GitHub não informou preço nem consumo de requisições premium na preview.
