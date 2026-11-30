---
title: "AWS Transform: agente refaz mainframe e presta conta por requisito"
excerpt: "A AWS lançou em preview em 29/11/2026 um agente de build no AWS Transform for mainframe que constrói a aplicação modernizada a partir de requisitos aprovados e entrega um relatório de cobertura por requisito."
date: "2026-11-30"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["aws-transform", "mcp", "claude-code", "codex"]
porQueImporta:
  A: "Em projeto de modernização de legado, o medo é perder regra de negócio no caminho. Um relatório que mostra cada requisito como testado ou pendente de decisão é o que dá para cobrar do fornecedor ou do time; vale pedir esse tipo de evidência mesmo fora da AWS."
  B: "O build pode ser disparado do agente de código que o time já usa, inclusive Claude Code e Codex, via MCP. O trabalho de engenharia desloca para escrever requisitos testáveis, porque é deles que saem os testes de aceite."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/aws-transform-mainframe-build-agent/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "aws-transform-mainframe-agente-de-build-com-cobertura-por-requisito"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS Transform for mainframe ganhou, em preview, um agente de build que constrói a aplicação modernizada a partir dos requisitos aprovados pelos arquitetos, de uma função de negócio ou da aplicação inteira. O build pode começar no web app do Transform ou em qualquer agente de código com MCP; o anúncio cita Kiro, Claude Code, OpenAI Codex, Cursor e Devin.

Os agentes constroem em paralelo e testam cada mudança contra testes de aceite derivados dos requisitos. A entrega vai para um bucket S3 com um relatório de cobertura: cada requisito aparece como implementado e testado, com link para o código, ou volta ao time como decisão a tomar.

A leitura tem dois lados. Para quem vive de legado, como banco e seguradora, o risco do projeto passa a ser medido requisito a requisito, e não só no fim. E a AWS aceita o agente de código do concorrente como executor do próprio serviço, o que mostra o MCP virando porta de entrada padrão.

Os limites: é preview, sem custo adicional, nas regiões onde o Transform for mainframe já existe. O anúncio não diz quanto do código gerado precisa de revisão humana, nem como os requisitos são extraídos do sistema antigo.
