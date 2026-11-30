---
title: "Bedrock Guardrails passa a olhar a sessão e a chamada de ferramenta"
excerpt: "O Amazon Bedrock Guardrails ganhou em 29/11/2026, em preview fechado, guardrails com estado: avaliam cada pedido com o system prompt e o histórico da sessão e podem barrar uma chamada de ferramenta antes de ela rodar."
date: "2026-11-30"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-bedrock", "humano-no-circuito"]
porQueImporta:
  B: "Injeção indireta, escondida no resultado de uma ferramenta ou espalhada em vários turnos, é o ataque que o filtro por mensagem não pega. Quem roda agente no Bedrock ganha um ponto de checagem antes da ferramenta executar, com a opção de pedir confirmação ao usuário; por ora, só pedindo acesso."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/bedrock-guardrails-stateful-guardrails-preview/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "bedrock-guardrails-olham-a-sessao-e-a-chamada-de-ferramenta"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou em 29/11/2026, em preview fechado, os guardrails com estado do Amazon Bedrock Guardrails, pensados para assistentes de vários turnos e agentes. Em vez de avaliar só a mensagem atual, eles recebem o system prompt e o histórico da sessão, pela API InvokeGuardrailChecks.

São duas checagens. Uma procura ataque de prompt espalhado em vários turnos ou escondido em resultado de ferramenta. A outra revisa pedidos e chamadas de ferramenta em busca de domínio ou IP malicioso, comando que expõe credencial ou escala privilégio e chamada que fere um princípio de segurança dado o que já aconteceu na sessão; rodando antes da ferramenta, a aplicação pode bloquear, pedir confirmação ou só registrar.

A leitura é que o guardrail sai da borda da conversa e chega ao ponto em que o agente age. Os limites pesam: o acesso é só para clientes liberados, em N. Virginia e Oregon, sem São Paulo, e o anúncio não traz preço nem taxa de acerto das checagens.
