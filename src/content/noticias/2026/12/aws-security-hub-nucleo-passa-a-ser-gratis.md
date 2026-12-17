---
title: "AWS Security Hub passa a ter núcleo sem custo; inventário de IA é pago"
excerpt: "A AWS passou a oferecer em 16/12/2026, sem custo adicional, o núcleo do Security Hub: reunir achados de segurança entre contas e regiões, painel, regras de automação e chamados no Jira e no ServiceNow."
date: "2026-12-17"
temas: ["governanca-e-seguranca", "custo-e-precificacao"]
ferramentas: ["aws-security-hub"]
porQueImporta:
  B: "Dá para ligar o painel único de achados sem o plano Essentials. O que interessa para governar agente, o inventário de IA, continua no plano pago."
  C: "Para a TI enxuta na AWS, a visão consolidada de segurança deixou de ser custo extra. Os serviços que geram os achados (GuardDuty, Inspector, Macie) continuam pagos."
fonte:
  nome: "AWS (What's New)"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/security-hub-core-capabilities-no-cost/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-17"
base: "aws-security-hub-nucleo-passa-a-ser-gratis"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS Security Hub passou a ter um conjunto básico sem custo adicional, sem exigir o plano Essentials. Ele reúne os achados do GuardDuty, do Inspector, do Security Hub CSPM e do Macie entre contas e regiões, e traz painel, regras de automação e abertura de chamados no Jira Cloud e no ServiceNow.

Ficam no Essentials, pago, a correlação de achados em caminhos de ataque, os planos de correção, o inventário de recursos e de IA, o SBOM e as integrações com Azure e Google Cloud. Quem já assina o Essentials não muda nada.

A leitura é que o painel deixou de ser o produto; o que a AWS cobra é a camada que liga os achados e mostra o que está rodando, inclusive a IA.
