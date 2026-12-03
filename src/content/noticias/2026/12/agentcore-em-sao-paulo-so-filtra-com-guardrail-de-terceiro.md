---
title: "AgentCore em São Paulo: política só filtra com guardrail de terceiro"
excerpt: "Pela documentação da AWS lida em 03/12/2026, as políticas do Bedrock AgentCore em São Paulo aceitam guardrail de fornecedor terceiro, em disponibilidade geral desde 01/12, mas não o Amazon Bedrock Guardrails."
date: "2026-12-03"
temas: ["governanca-e-seguranca", "agentes-engenharia", "plataformas"]
ferramentas: ["aws-bedrock"]
porQueImporta:
  A: "Filtrar conteúdo na política, em São Paulo, pede contrato com mais um fornecedor, que processa o conteúdo enviado. Inclua esse operador na avaliação de LGPD antes de aprovar o agente."
  B: "O filtro que cai nega a requisição. Trate o limite de uso e a disponibilidade do fornecedor como parte do SLO do agente e teste a falha antes de produção."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-policy-3-p-guardrails/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-guardrails-in-policies.html"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "agentcore-em-sao-paulo-so-filtra-com-guardrail-de-terceiro"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS abriu o AgentCore para guardrails de terceiros, como Netskope, Rubrik e Zscaler, avaliados dentro das políticas que liberam ou negam a ação do agente. Na tabela de regiões da documentação, São Paulo aparece com "sim" para os terceiros e "não" para o Amazon Bedrock Guardrails.

Se a checagem falhar ou o fornecedor não responder, a requisição é negada. É o comportamento seguro, e tem um preço: o agente passa a depender da disponibilidade de mais um serviço.

A leitura é que a região entra no desenho do controle, não só no da latência. O "não" vale para o Bedrock Guardrails dentro das políticas do AgentCore, não para o serviço em si, e a tabela pode mudar: confira no dia em que for decidir.
