---
title: "Claude Managed Agents chega ao Bedrock em preview, com São Paulo"
excerpt: "A AWS colocou em preview, em 01/12/2026, o Claude Managed Agents for Amazon Bedrock, serviço de agentes do Claude feito pela Anthropic e operado pela AWS, em 14 regiões, entre elas São Paulo."
date: "2026-12-02"
temas: ["agentes-engenharia", "plataformas"]
ferramentas: ["aws-bedrock", "claude-api"]
porQueImporta:
  B: "Dá para testar agente de longa duração do Claude com permissão por sessão no IAM, sem montar o harness. Leia antes a página de limitações: a API e os endpoints podem mudar até a disponibilidade geral."
  A: "A escolha deixa de ser só de modelo e passa a ser de harness, dentro do contrato da AWS. Vale pesar a conveniência contra a dependência de um agente gerenciado por fornecedor."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock.html"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "bedrock-claude-managed-agents-em-preview"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS abriu em preview o Claude Managed Agents for Amazon Bedrock. O serviço foi construído pela Anthropic e é operado pela AWS; serve para agentes de longa duração, que planejam, escrevem e rodam código e chamam ferramentas. As ferramentas e o código rodam na conta do cliente, com acesso por agente e por sessão controlado no IAM.

Não há cobrança adicional pelo serviço: paga-se o modelo e os recursos da AWS que o agente usar. São 14 regiões, e a documentação lista São Paulo (sa-east-1).

A leitura é que a nuvem vira o lugar onde roda o harness de cada fabricante de modelo. Para quem já tem contrato e controles na AWS, cai o atrito de aprovar um fornecedor novo.

Ter endpoint em São Paulo não é promessa de residência: as páginas dizem que os dados do agente ficam na AWS, mas não afirmam que a inferência do Claude acontece no Brasil. Quem tem essa exigência precisa perguntar à AWS.
