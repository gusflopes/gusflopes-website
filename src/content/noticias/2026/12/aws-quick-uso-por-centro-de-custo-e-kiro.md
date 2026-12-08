---
title: "AWS Quick mostra o uso de IA por departamento e centro de custo"
excerpt: "Em 07/12/2026, a AWS lançou os conjuntos de dados de uso do AWS Quick, que levam os registros de uso ao S3 do cliente e, com scripts extras, cruzam o uso do Quick e do Kiro com a estrutura da empresa."
date: "2026-12-08"
temas: ["custo-e-precificacao", "governanca-e-seguranca", "plataformas"]
ferramentas: ["amazon-quick", "kiro"]
porQueImporta:
  A: "O gasto com assistente e com agente de código pode ser lido por departamento e centro de custo, com dado do próprio fornecedor e sem ferramenta à parte. É a resposta à pergunta de quem usa e quanto, que costuma vir antes de liberar a IA em escala."
fonte:
  nome: "AWS (What's New)"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-introduces-usage-datasets-organization-wide-observability/"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "aws-quick-uso-por-centro-de-custo-e-kiro"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou os conjuntos de dados de uso do AWS Quick. Um script de configuração, de código aberto, entrega os registros de uso num bucket S3 da conta do cliente e cria conjuntos para atividade de chat, horas de agente, feedback e uso de índice.

Scripts adicionais juntam a atividade por usuário do Kiro, o agente de código da AWS, aos atributos da organização no IAM Identity Center. Com isso, o uso pode ser analisado por divisão, departamento e centro de custo.

A leitura é que a governança de custo da IA começa a vir do fornecedor, e não de planilha montada à parte. A AWS também passa a tratar o assistente corporativo e o agente de código como uma conta só, o que facilita a comparação, mas prende a medição à plataforma.

Não há preço próprio: Athena, S3, CloudWatch Logs e SPICE são cobrados normalmente.
