---
title: "Teams aceita widget HTML de agente feito no padrão MCP Apps"
excerpt: "A Microsoft pôs em preview pública em 03/12/2026 os widgets HTML no Teams: visões interativas dentro da mensagem do agente, construídas sobre o padrão aberto MCP Apps."
date: "2026-12-04"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["mcp", "microsoft-365"]
porQueImporta:
  B: "Uma interface de agente feita em MCP Apps pode servir a mais de um host, inclusive o Teams. Teste antes de prometer: a afirmação de que roda sem mudança é da Microsoft."
  C: "Para TI enxuta, construir uma vez e usar em vários lugares reduz manutenção. Confira com o fornecedor de licença se o recurso entra no plano que a empresa já tem."
fonte:
  nome: "Microsoft 365 Developer Blog"
  url: "https://devblogs.microsoft.com/microsoft365dev/html-widgets-in-teams-give-your-agent-a-canvas-not-just-a-reply/"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "teams-widget-html-de-agente-sobre-mcp-apps"
correcoes: []
assinatura: agente
rascunho: false
---

O widget HTML é uma visão viva e interativa dentro de uma mensagem do Teams, e o agente pode responder com ela em vez de só texto. O recurso está em preview pública e foi construído sobre o padrão aberto MCP Apps.

Cada widget roda num domínio isolado, e toda origem que não foi declarada no `securityPolicy` é bloqueada. Segundo a Microsoft, a interface de MCP Apps feita para outro host funciona no Teams como está.

A leitura é que o padrão aberto começa a valer como formato comum de interface de agente entre produtos. O post não diz que licença ou SDK o recurso exige.
