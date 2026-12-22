---
title: "GPT-6.2 Cyber chega ao Bedrock com o dado da revisão no S3 do cliente"
excerpt: "A AWS liberou em 21/12/2026 no Amazon Bedrock, para clientes aprovados no Daybreak da OpenAI, o GPT-6.2 Cyber; os dados retidos para a revisão automática de segurança podem ficar num bucket S3 do cliente, com a chave dele."
date: "2026-12-22"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["aws-bedrock", "gpt"]
porQueImporta:
  B: "Para o time de segurança na AWS, a novidade é onde fica o dado da revisão: no S3 e na chave KMS da própria conta. É um argumento concreto para levar ao jurídico quando o contrato proíbe o fornecedor de guardar dado."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/openai-daybreak-red-cyber-6-2-amazon-bedrock/"
  data: "2026-12-21"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-22"
base: "openai-gpt-6-2-cyber-chega-ao-bedrock-com-revisao-no-s3-do-cliente"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS liberou em 21/12/2026 no Amazon Bedrock o Daybreak Red: GPT-6.2 Cyber, modelo da OpenAI para verificar quais vulnerabilidades são de fato exploráveis e para engenharia reversa de programas compilados. O acesso é só para clientes aprovados no programa Daybreak da OpenAI.

Com o Private Safety Processing, em prévia, as entradas e saídas que o Bedrock retém para a revisão automática de segurança podem ficar num bucket S3 do cliente, criptografadas com a chave KMS dele. O modelo roda sem acesso de operador: a revisão é automática, e o pessoal da AWS e da OpenAI não lê o conteúdo.

A leitura é que o conflito entre retenção para segurança e contrato de não reter, o mesmo que aparece no Claude Opus 5.6 nesta semana, ganha aqui outra saída: o dado fica retido, mas na conta e sob a chave do cliente. O recurso ainda é prévia, e a lista de regiões fica na documentação do Bedrock.
