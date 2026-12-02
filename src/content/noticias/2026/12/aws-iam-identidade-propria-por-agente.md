---
title: "AWS IAM passa a dar identidade própria a cada agente, em preview"
excerpt: "A AWS colocou em preview, em 01/12/2026, identidades verificáveis por agente ou workload no IAM, no padrão SPIFFE, com credenciais curtas renovadas automaticamente."
date: "2026-12-02"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-iam", "identidade-de-agentes", "aws-bedrock"]
porQueImporta:
  B: "O agente deixa de aparecer no log só com o papel que assumiu. Para quem roda em EKS ou AgentCore, vale testar no preview a política por identidade e conferir o que muda no CloudTrail."
  A: "Sem identidade própria não há como responder qual agente fez o quê. É critério para incluir já na política de agentes, qualquer que seja a nuvem."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/eks-supports-iam-for-agents-preview/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "aws-iam-identidade-propria-por-agente"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS IAM ganhou, em preview, identidade verificável por agente e por workload. O papel do IAM continua definindo o que pode ser feito; a identidade mostra qual agente fez cada requisição, pode ser usada em política e fica registrada no CloudTrail.

As identidades seguem o padrão SPIFFE. A AWS só emite cada uma depois que o serviço que roda o workload comprova o que ele é, e as credenciais são de curta duração e se renovam sozinhas. Funciona com EKS, AgentCore Runtime e AgentCore Gateway.

A leitura é que identidade de agente virou peça básica de plataforma, não projeto especial. O padrão aberto importa porque a mesma identidade serve para falar com APIs próprias e de terceiros, sem segredo guardado.

É preview. No EKS não há cobrança adicional; para o restante, a página não informa preço.
