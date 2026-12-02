---
title: "AWS mostra gasto com IA por usuário e cria orçamento sem custo extra"
excerpt: "O AWS Billing and Cost Management ganhou em 01/12/2026 um painel do gasto com Bedrock, Quick e Kiro e orçamentos de IA com alerta, sem custo adicional."
date: "2026-12-02"
temas: ["custo-e-precificacao", "governanca-e-seguranca"]
ferramentas: ["aws-billing", "aws-bedrock", "kiro", "amazon-quick"]
porQueImporta:
  A: "Dá para responder \"quem gasta com IA e em quê\" sem comprar ferramenta de FinOps. A ação é combinar, antes do primeiro alerta, quem recebe o aviso e o que faz com ele."
  C: "Empresa pequena na AWS ganha aviso antes da fatura. Peça ao prestador que ligue o painel e um orçamento mensal na conta, e pergunte se o bloqueio do Bedrock faz sentido no seu caso."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "aws-painel-e-orcamento-de-gasto-com-ia-sem-custo"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS acrescentou governança de custo de IA ao Billing and Cost Management. O painel mostra, em minutos, o gasto em Amazon Bedrock, AWS Quick e Kiro por conta, região, serviço, modelo e principal do IAM, além de usuário e grupo do IAM Identity Center.

Os orçamentos podem ser diários, semanais ou mensais, com alertas; por usuário e grupo, ainda em preview. O bloqueio de gasto novo, no lançamento, vale só para o Bedrock e no nível da conta.

A leitura é que medir e avisar ficou fácil, e barrar continua grosso: cortar a conta inteira para o time que estourou e para o que não estourou. Quem precisa de limite por pessoa tem de esperar o Bedrock Gateway, anunciado no mesmo dia em preview fechado.

O recurso está em todas as regiões comerciais, segundo a AWS, fora GovCloud e China. Ele cobre só os três serviços citados: ferramentas de IA contratadas fora da AWS não aparecem.
