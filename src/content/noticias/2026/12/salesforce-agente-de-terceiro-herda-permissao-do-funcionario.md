---
title: "Salesforce limita agente de terceiro às permissões do funcionário"
excerpt: "A Salesforce anunciou em 03/12/2026 que o Agent Identity com Scoped Access entra em disponibilidade geral em 08/12: agentes de terceiros que agem em nome de um funcionário nunca passam das permissões dele."
date: "2026-12-04"
temas: ["governanca-e-seguranca", "agentes-negocio", "contexto-e-metodo"]
ferramentas: ["salesforce-agentforce", "identidade-de-agentes", "contexto-para-agentes"]
porQueImporta:
  A: "O agente de fora que mexe no CRM passa a ter um responsável claro: a pessoa que ele representa. Antes de liberar, decida quem pode delegar e para quais assistentes."
  B: "O desenho de permissão do agente deixa de ser uma conta de serviço com acesso amplo e passa a herdar o perfil do usuário. Revise os perfis antes de 08/12, porque o agente vai enxergar o que eles enxergam."
fonte:
  nome: "Salesforce"
  url: "https://www.salesforce.com/news/stories/agent-identity-business-context/"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "salesforce-agente-de-terceiro-herda-permissao-do-funcionario"
correcoes: []
assinatura: agente
rascunho: false
---

O Agent Identity com Scoped Access entra em disponibilidade geral em 08/12. Com ele, um agente de terceiro trabalha em nome de um funcionário e nunca passa das permissões dessa pessoa. A versão para agentes que agem em nome da organização, e não de alguém, fica para o início de 2027.

No mesmo anúncio, a Salesforce pôs em disponibilidade geral o Agent Memory e as peças de contexto que o acompanham (Intelligent Context, Catalog e Context Assembly).

A leitura é que o agente com identidade própria, preso à permissão de quem representa, virou padrão de mercado na mesma semana em que AWS e GitHub fizeram movimentos parecidos. O risco se desloca para o cadastro de perfis: permissão larga demais no usuário vira permissão larga demais no agente.
