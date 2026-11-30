---
title: "CloudWatch Observations entrega anomalias para o agente investigar"
excerpt: "O Amazon CloudWatch lançou em 29/11/2026, em preview e sem custo adicional, o Observations: detecta anomalias sem limiar configurado, aponta a causa provável e deixa Kiro, Claude Code, Cursor e Codex começarem a investigação dali."
date: "2026-11-30"
temas: ["agentes-engenharia"]
ferramentas: ["amazon-cloudwatch", "claude-code"]
porQueImporta:
  B: "A observabilidade passa a ser preparada para o agente de código consumir, não só para a pessoa olhar o painel. Antes de ligar, o time precisa decidir até onde o agente vai sozinho a partir de uma observação: investigar, propor correção ou abrir o PR."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "cloudwatch-observations-anomalia-para-o-agente-investigar"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou em 29/11/2026, em preview e sem custo adicional, o Amazon CloudWatch Observations. Ele aprende o comportamento normal de cada serviço e de cada agente de IA e aponta anomalias sem que alguém configure limiar ou regra, como latência que sobe aos poucos ou erro numa área sem monitoramento.

As anomalias relacionadas são agrupadas pela dependência entre serviços, pelo contexto do código no GitHub e pelos deploys recentes, e cada observação vem ranqueada por risco, com a causa provável e o que checar em seguida. Kiro, Claude Code, Cursor e Codex podem começar a investigação a partir delas; a AWS afirma que isso gasta menos tokens do que partir da telemetria bruta, sem dar número.

Os limites: o recurso depende do CloudWatch Omni, e o anúncio remete as regiões a uma página à parte, sem dizer se São Paulo está incluída. Também não há medida pública de quantas observações são falso positivo.
