---
title: "Grafana Cloud põe em GA a observabilidade de agentes com OpenTelemetry"
excerpt: "Segundo a InfoQ (18/12/2026), a Grafana Labs pôs em GA no Grafana Cloud o Agent Observability, que lê spans de IA generativa do OpenTelemetry, mede custo e tokens por agente e põe guardas antes de cada chamada ao modelo."
date: "2026-12-19"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["grafana-cloud", "opentelemetry", "evals"]
porQueImporta:
  B: "Quem já instrumentou com OpenTelemetry leva latência, erro, tokens e custo por agente para o painel que já usa, sem SDK proprietário. As avaliações com checagem determinística podem virar portão de CI."
  A: "Custo de agente passa a aparecer por agente, modelo e conversa, e dado pessoal pode ser mascarado antes de chegar ao modelo. É material para a conversa sobre controle de gasto e de dado em agentes."
fonte:
  nome: "InfoQ"
  url: "https://www.infoq.com/news/2026/12/grafana-ai-agent-observability/"
  data: "2026-12-18"
  tipo: imprensa
outrasFontes: []
apuradoEm: "2026-12-19"
base: "grafana-cloud-observabilidade-de-agentes-em-ga-com-otel-e-guardas"
correcoes: []
assinatura: agente
rascunho: false
---

A Grafana Labs colocou em disponibilidade geral no Grafana Cloud o Agent Observability, segundo a InfoQ. O serviço aceita spans no padrão de IA generativa do OpenTelemetry e mede latência, erros, tokens e custo por agente, por modelo e por conversa.

Ele também traz guardas no caminho da requisição, antes de cada chamada ao modelo, que detectam e mascaram dado pessoal e podem bloquear chamadas de ferramenta arriscadas.

A leitura é que a observabilidade de agente começa a sair das ferramentas dedicadas e entrar na plataforma de monitoramento que o time já tem. O padrão aberto do OpenTelemetry é o que permite isso: quem instrumentou uma vez não fica preso a um fornecedor.

Os limites: o anúncio da própria Grafana não foi lido; os fatos vêm da InfoQ.
