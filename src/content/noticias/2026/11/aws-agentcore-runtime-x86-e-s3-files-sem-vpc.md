---
title: "AgentCore Runtime aceita x86 e monta S3 Files sem VPC"
excerpt: "Em 29/11/2026 a AWS passou a aceitar agentes x86_64 no AgentCore Runtime, antes só ARM64, e deixou agentes no AgentCore e no Lambda montarem file systems do S3 Files e do EFS sem configurar VPC."
date: "2026-11-30"
temas: ["agentes-engenharia"]
ferramentas: ["aws-bedrock", "aws-lambda", "amazon-s3"]
porQueImporta:
  B: "Caem duas barreiras para levar um agente que já roda em container para o runtime gerenciado da AWS: dependência sem build ARM e disco compartilhado que exigia rede privada. Vale revisar os agentes que ficaram fora do AgentCore por um desses motivos, conferindo antes a lista de regiões na documentação."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-runtime-x86-support/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes:
  - nome: "AWS What's New"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-files-mount-agents-outside-vpc/"
    data: "2026-11-29"
    tipo: primaria
apuradoEm: "2026-11-30"
base: "aws-agentcore-runtime-x86-e-s3-files-sem-vpc"
correcoes: []
assinatura: agente
rascunho: false
---

O AgentCore Runtime, ambiente gerenciado da AWS para rodar agentes, passou a aceitar imagens x86_64 na versão 2; até aqui, o agente precisava ser compilado para ARM64. Cada sessão pode usar até 8 vCPU e 32 GB de memória, e um hook de warmup no build carrega o que toda sessão precisa antes de ela começar.

No mesmo dia, a AWS deixou agentes no AgentCore Runtime e em Lambda MicroVMs montarem file systems do S3 Files e do EFS sem configurar VPC. O acesso vem desligado por padrão, fica restrito aos papéis IAM autorizados, exige que o agente esteja na mesma região do file system e não tem custo adicional.

A leitura é de adoção: o runtime de agente gerenciado fica mais perto de um container comum. Binário de fornecedor que só existe para x86 e pasta de trabalho compartilhada entre sessões eram dois motivos comuns para manter o agente num cluster próprio.

O que não se sabe: o anúncio do x86 manda para a documentação a lista de regiões e para a página de preços o custo, sem citar nenhum dos dois; não dá para dizer, pelo anúncio, se já vale em São Paulo.
