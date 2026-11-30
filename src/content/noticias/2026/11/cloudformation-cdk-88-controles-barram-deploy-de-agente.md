---
title: "CloudFormation e CDK ganham 88 controles que barram deploy arriscado"
excerpt: "A AWS somou em 30/11/2026 88 controles proativos gerenciados ao CloudFormation e ao CDK, feitos para pegar erro de deploy de pessoas e de agentes de IA. Os de proteção de dados já vêm ligados em modo de aviso em todas as contas."
date: "2026-11-30"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["aws-cloudformation", "camada-deterministica"]
porQueImporta:
  B: "Onde um agente roda cdk deploy, a proteção contra apagar dado em uso passa a ser regra no pipeline, não pedido no prompt. A decisão desta semana é quais controles sobem de aviso para bloqueio nas contas em que agente tem permissão de deploy."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/cloudformation-cdk-proactive-controls/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "cloudformation-cdk-88-controles-barram-deploy-de-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS anunciou em 30/11/2026 88 controles proativos gerenciados para o CloudFormation e o CDK, voltados a proteção de dados e continuidade do negócio. O texto cita desenvolvedores e agentes de IA entre quem comete os erros que os controles querem evitar, como remover uma tabela DynamoDB que ainda recebe tráfego.

Os controles de proteção de dados que conferem se o recurso ainda está em uso já vêm ligados em modo Warn em todas as contas: o achado aparece no console, na API e na saída do cdk deploy, mas o deploy segue. No modo Fail, o deploy para antes de qualquer recurso mudar. Não há custo adicional, e vale em todas as regiões com CloudFormation, exceto China; São Paulo está incluída.

A leitura é que a guarda contra o agente que apaga produção é determinística e fica fora do modelo. O padrão em Warn só registra; quem quer barrar de fato precisa ligar o Fail, conta a conta ou pela organização inteira com StackSets. O anúncio não diz quantos dos 88 controles vêm ligados por padrão nem traz a lista completa.
