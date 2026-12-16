---
title: "AWS Cost Categories reparte o gasto do Bedrock por modelo e por time"
excerpt: "A AWS passou a aceitar em 15/12/2026 os atributos do Amazon Bedrock, como modelo e provedor, nas regras do Cost Categories, para atribuir o gasto com IA aos times no Cost Explorer e no Budgets, sem custo adicional."
date: "2026-12-16"
temas: ["custo-e-precificacao"]
ferramentas: ["aws-billing", "aws-bedrock"]
porQueImporta:
  B: "O rateio do gasto com modelos por time sai da planilha e entra na ferramenta de custo que o financeiro já usa. Dá para montar orçamento e alerta por modelo antes de liberar novos casos de uso."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-cost-categories-amazon-bedrock/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "aws-cost-categories-reparte-gasto-do-bedrock-por-modelo-e-time"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS passou a aceitar os atributos do Amazon Bedrock nas regras do AWS Cost Categories: modelo, provedor do modelo, tipo de inferência e recurso usado. Com isso, o gasto de cada modelo pode ser atribuído ao time que o consome.

As categorias aparecem no Cost Explorer, no AWS Budgets e no relatório de custo e uso. O recurso não tem custo adicional e vale em todas as regiões, menos GovCloud e China.

A leitura é que o showback do gasto com IA deixa de ser um trabalho à parte. A mesma regra que separa contas e tags agora separa, por exemplo, quanto cada área gasta com cada modelo.

O limite: a ferramenta reparte o que já foi gasto; teto por usuário e bloqueio antes da chamada ficam em outros serviços da AWS.
