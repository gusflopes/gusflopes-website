---
title: "AWS CODA: prestador entra na conta do cliente com credencial curta"
excerpt: "A AWS lançou em 16/12/2026 o CODA no IAM: o cliente aprova permissões e prazo de cada pedido do prestador, e cada engenheiro ou agente do prestador recebe credencial curta ligada à própria identidade."
date: "2026-12-17"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["aws-iam", "identidade-de-agentes"]
porQueImporta:
  B: "Quem atende várias contas de clientes ganha um caminho padrão para entrar sem chave fixa, com o acesso de cada pessoa ou agente registrado. Vale comparar com o esquema de papéis cruzados que o time mantém à mão."
  C: "Para a empresa que terceiriza a AWS, é o que pedir ao prestador: acesso com prazo, aprovado por você, revogável a qualquer hora e com o nome de quem entrou no log. Confira antes se o plano de suporte da conta dá direito."
fonte:
  nome: "AWS (What's New)"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-crossorgdelegationaccess/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-17"
base: "aws-coda-prestador-acessa-conta-do-cliente-com-credencial-por-pessoa-ou-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou o Cross Organization Delegation and Access (CODA), recurso do IAM para parceiros, prestadores de serviço gerenciado e times centrais de TI que cuidam de várias contas. O cliente aprova as permissões e a data de fim de cada pedido, e o CODA cria os papéis necessários na conta.

Cada engenheiro ou agente do prestador recebe uma credencial de curta duração ligada à própria identidade. Os dois lados veem a atividade de acesso, e o cliente pode revogar a qualquer momento.

A leitura é que o acesso do prestador deixa de ser uma chave compartilhada e passa a ter dono, prazo e registro, inclusive quando quem entra é um agente. É o mesmo movimento de credencial curta que GitHub e npm vêm fazendo.

O limite: não há custo extra, mas o CODA só vale para quem tem Business Support+, Enterprise Support, Unified Operations ou Partner-Led Support, e é ligado pelo suporte da AWS.
