---
title: "Microsoft detalha como o agente durável evita repetir trabalho feito"
excerpt: "A Microsoft explicou em 01/12/2026 as decisões por trás da versão geral da extensão Durable Task do Agent Framework, para .NET e Python, que guarda o estado do agente fora do processo."
date: "2026-12-02"
temas: ["agentes-engenharia"]
ferramentas: ["microsoft-agent-framework"]
porQueImporta:
  B: "Guardar o histórico da conversa não prova que a ação terminou. Revise o que seu agente faz quando o processo cai no meio de uma chamada: cada ferramenta que cria ou cobra algo precisa da própria checagem de idempotência."
fonte:
  nome: "Microsoft DevBlogs"
  url: "https://devblogs.microsoft.com/agent-framework/engineering-durable-ai-agents-for-production-design-decisions-behind-ga/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "agent-framework-durable-ga-sessao-de-agente-que-sobrevive-a-deploy"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft publicou as decisões de projeto da extensão Durable Task do Microsoft Agent Framework, que chegou à disponibilidade geral para .NET e Python. Com ela, o progresso do agente fica salvo fora do processo e sobrevive a reinício.

A principal mudança é separar o histórico da conversa do registro de que uma requisição terminou. Assim, podar mensagens antigas não faz um pedido concluído rodar de novo. A extensão também foi desenhada para atualizar de v1 para v2 sem parada e sem criar outra Task Hub.

A leitura é que agente de longa duração é problema clássico de sistema distribuído: repetição, estado e deploy. O texto vale mesmo para quem usa outra pilha, porque admite o limite do mecanismo: se a ferramenta abriu o chamado e a falha veio antes de salvar o turno, só a idempotência da própria ferramenta evita o duplicado.

O post diz que a disponibilidade geral é recente, sem informar a data, e não trata do preço do Durable Task Scheduler.
