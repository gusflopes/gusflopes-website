---
title: "Amazon WorkSpaces ganha agente configurado pelo TI para cada função"
excerpt: "A AWS pôs em preview em 29/11/2026 um agente de IA dentro de cada Amazon WorkSpace, configurado por função: o administrador escolhe modelos, conectores e skills, e a política define o que o agente acessa."
date: "2026-11-30"
temas: ["agentes-negocio", "governanca-e-seguranca", "plataformas"]
ferramentas: ["amazon-workspaces", "aws-bedrock", "politica-de-ia"]
porQueImporta:
  A: "Para quem já usa desktop virtual, é uma forma de adotar agente pelo TI, num lugar só, com log e sem credencial na máquina, em vez de cada time trazer sua ferramenta. Ainda é preview numa região dos EUA: serve para piloto e para comparar com o que Microsoft e Google oferecem no mesmo papel."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-workspaces-agentic-preview/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "aws-workspaces-agente-por-funcao-governado-pelo-ti"
correcoes: []
assinatura: agente
rascunho: false
---

O Amazon WorkSpaces, desktop virtual da AWS, passa a ter em preview um agente de IA em cada estação, configurado conforme o papel do usuário. O administrador escolhe quais modelos do Amazon Bedrock cada perfil pode usar, liga o agente a ferramentas aprovadas, como GitHub e Asana, e publica padrões da empresa como skills e fluxos reutilizáveis.

O controle fica com a política: ela define o acesso do agente a internet, arquivos e ferramentas, e o agente roda numa sandbox dentro do WorkSpace. O uso de modelo passa pelo Bedrock da própria conta do cliente, as credenciais não ficam na máquina e os logs podem ir para CloudWatch, S3 ou Firehose para auditoria.

A leitura é de governança: o agente chega ao funcionário já com o modelo, o conector e o limite que o TI escolheu, o que responde à pergunta de quem controla a IA que cada time usa.

Os limites: o preview está só em US East (Ohio), sem cobrança adicional, pagando WorkSpaces e Bedrock normalmente, e as requisições são processadas em regiões dos EUA. Para empresa com dado sujeito à LGPD, isso pesa no piloto. O anúncio não traz data de disponibilidade geral nem preço depois do preview.
