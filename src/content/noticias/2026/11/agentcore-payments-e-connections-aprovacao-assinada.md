---
title: "AgentCore payments: compra feita por agente exige aprovação assinada"
excerpt: "A AWS lançou em 29/11/2026 o AgentCore payments, checkout dentro da conversa do agente com Stripe, PayPal e Amazon Pay, em que o comprador aprova itens e total exatos e fica um registro assinado que o agente não altera."
date: "2026-11-30"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["aws-bedrock", "humano-no-circuito", "stripe", "mcp"]
porQueImporta:
  B: "Aprovação humana, teto de gasto e catálogo de ferramentas aprovado pelo admin saem do código do agente e viram recurso da plataforma. Quem estava escrevendo esse controle à mão pode comparar antes de continuar, lembrando que as regiões não incluem São Paulo."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "agentcore-payments-e-connections-aprovacao-assinada"
correcoes: []
assinatura: agente
rascunho: false
---

O AgentCore payments, parte do Amazon Bedrock AgentCore, liga agentes de compra a Stripe, PayPal e Amazon Pay para o comprador fechar o pedido sem sair da conversa. Cada cobrança exige que o comprador aprove os itens e o total exatos, e o AgentCore guarda um registro assinado dessa aprovação que o agente não consegue alterar. Os dados de pagamento passam pelo formulário do provedor, fora do alcance do agente, e o lojista pode definir teto de gasto por política.

No mesmo dia, a AWS abriu em preview público o AgentCore connections: o administrador configura uma vez uma ferramenta externa de um catálogo (GitHub, Atlassian, Stripe, PagerDuty, Linear, Zapier) ou um endpoint MCP público, aprova as ações permitidas, e o desenvolvedor só anexa ao agente, sem lidar com credencial.

A leitura é que o controle sai do agente e vai para a camada abaixo dele. A garantia de que o agente não comprou mais do que o combinado deixa de depender de o modelo seguir a instrução.

Os limites: o payments está em N. Virginia, Ohio, Oregon, Irlanda e Paris, e o anúncio não diz se é preview nem traz preço. O lojista continua responsável pela venda, por fraude e por contestação.
