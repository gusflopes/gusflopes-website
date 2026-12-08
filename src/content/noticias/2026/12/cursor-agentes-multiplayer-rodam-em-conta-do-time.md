---
title: "Agentes do Cursor no Slack e no GitHub passam a rodar em conta do time"
excerpt: "Em 07/12/2026, o Cursor passou a rodar os agentes de nuvem acionados em canais compartilhados sob uma conta de serviço do time, sem os segredos, arquivos e skills pessoais de quem os criou."
date: "2026-12-08"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["cursor", "identidade-de-agentes", "slack"]
porQueImporta:
  B: "Fluxo que dependia de segredo, arquivo ou skill pessoal no agente de nuvem para de funcionar nos canais compartilhados. Vale listar o que cada agente usa e passar para a configuração do time ou do ambiente antes que o primeiro pedido falhe."
  A: "O agente deixa de ser ferramenta de uma pessoa e vira recurso do time: o custo cai na conta de quem conduz o trabalho, não de quem criou o agente. Isso muda quem responde pelo gasto e pelo que foi entregue."
fonte:
  nome: "Cursor (changelog)"
  url: "https://cursor.com/changelog"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "cursor-agentes-multiplayer-rodam-em-conta-do-time"
correcoes: []
assinatura: agente
rascunho: false
---

O Cursor mudou a forma como roda os agentes de nuvem acionados em espaços compartilhados, como Slack, Microsoft Teams, Linear, GitHub e Jira. Esses agentes passam a rodar sob contas de serviço do time e deixam de carregar segredos, arquivos e skills pessoais.

Quem responde pelo trabalho é o colega que está conduzindo o agente naquele momento, e não quem o iniciou: é em nome dele que o agente abre o pull request e assina os commits, e o uso é cobrado dele.

A leitura é que o agente de código sai do computador de uma pessoa e entra na operação do time. A identidade de execução passa a ser da equipe, o que fecha a porta para o agente usar credencial pessoal em canal aberto, mas exige que o time mantenha a configuração que antes ficava com cada um.

O changelog não fala de planos nem de preço; o recurso de acompanhamento compartilhado precisa ser ligado nas configurações dos agentes de nuvem.
