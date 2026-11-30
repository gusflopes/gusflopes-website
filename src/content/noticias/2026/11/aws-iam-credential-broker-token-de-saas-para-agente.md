---
title: "IAM Credential Broker: agente da AWS acessa SaaS sem guardar segredo"
excerpt: "A AWS abriu em 29/11/2026 o preview do IAM Credential Broker, que entrega a apps e agentes tokens de vida curta para Snowflake, Databricks, Salesforce, Azure e GCP via o provedor de identidade da empresa, sem o segredo no código."
date: "2026-11-30"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["identidade-de-agentes", "aws-iam"]
porQueImporta:
  B: "Muda o desenho de como o agente fala com Snowflake, Salesforce e afins: sai a chave de longa duração em variável de ambiente, entra o token curto emitido pelo broker. Vale testar no preview o fluxo em nome do usuário antes de construir o próprio cofre de OAuth."
  A: "É a peça que faltava para a regra de que todo agente tem dono e permissão também fora da AWS: o agente que age por alguém fica com o acesso daquela pessoa no sistema externo. Ainda é preview, sem SLA, então serve para piloto, não para produção crítica."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "aws-iam-credential-broker-token-de-saas-para-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS colocou em preview público o IAM Credential Broker, serviço que obtém credenciais de sistemas externos para aplicações e agentes pelo provedor de identidade que a empresa já usa, como Okta, Entra ID ou Auth0. O código recebe só um token de acesso de vida curta, renovado em segundo plano; a credencial fica guardada no broker.

O serviço cobre três fluxos OAuth: máquina a máquina, delegado pelo usuário e em nome de outro (token exchange). É esse último que interessa para agentes: o agente que trabalha para uma pessoa chega ao Salesforce ou ao Snowflake com o acesso dela, e não com uma conta de serviço que enxerga tudo.

A leitura é que identidade de agente fora da nuvem do fornecedor começa a virar serviço gerenciado, em vez de código que cada time escreve e mantém. Até aqui, ligar um agente a um SaaS costumava significar um segredo guardado em algum lugar do deploy.

Os limites: é preview, sem custo nesta fase e em todas as regiões comerciais, o que inclui São Paulo. O anúncio não diz quanto vai custar depois nem quando sai a versão geral; o re:Invent, de 30/11 a 04/12, pode trazer esse detalhe.
