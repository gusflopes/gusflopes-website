---
title: "Agent Framework: workflow declarativo só chama host liberado no .NET"
excerpt: "Em 08/12/2026, a Microsoft avisou que os workflows declarativos do Agent Framework para .NET passam a chamar só os hosts listados pela aplicação, com redirecionamento e cookies desligados, e que quem atualizar precisa mudar a configuração dos handlers."
date: "2026-12-09"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["microsoft-agent-framework", "mcp"]
porQueImporta:
  B: "Quem tem workflow declarativo chamando API ou servidor MCP precisa montar a lista de hosts antes de atualizar o pacote: lista vazia bloqueia tudo. A lista não força HTTPS nem barra IP privado, então essa checagem continua com o time."
fonte:
  nome: "Microsoft (blog do Agent Framework)"
  url: "https://devblogs.microsoft.com/agent-framework/upgrade-your-declarative-workflows-for-safer-more-reliable-outbound-requests/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "agent-framework-workflow-declarativo-so-chama-host-liberado"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft mudou a forma como os workflows declarativos do Agent Framework fazem chamadas HTTP e a ferramentas MCP. No .NET, a versão 1.29.0 exige uma lista de hosts e portas permitidos: o que estiver fora dela é bloqueado, e uma lista vazia bloqueia todas as chamadas.

O handler também passa a recusar configurações com redirecionamento automático ou cookies ligados. A Microsoft pede que quem usa esses recursos ajuste a configuração dos handlers na atualização; o pacote de Python mudou a forma de criar o handler de MCP, mas o aviso não fala de lista de hosts nele.

A leitura é que o "agente só fala com quem foi aprovado" deixa de ser boa prática e vira padrão do framework. O custo é a migração: quem atualizar sem ler as notas tende a ver o workflow parar na primeira chamada externa.
