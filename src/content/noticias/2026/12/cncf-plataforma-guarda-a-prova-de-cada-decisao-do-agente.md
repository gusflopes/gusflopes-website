---
title: "CNCF mostra plataforma que guarda a prova de cada decisão do agente"
excerpt: "Num post de 15/12/2026 no blog da CNCF, dois embaixadores mostram uma seguradora fictícia no Kubernetes em que o agente paga sinistro sozinho até € 6 mil e cada camada da plataforma registra a decisão em OpenTelemetry."
date: "2026-12-16"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["camada-deterministica", "identidade-de-agentes", "opentelemetry", "kubernetes"]
porQueImporta:
  B: "O limite de autonomia do agente fica numa regra da plataforma, não no prompt, e cada recusa deixa registro com a identidade de quem pediu. É o desenho que responde, meses depois, por que um pagamento foi barrado."
fonte:
  nome: "CNCF"
  url: "https://www.cncf.io/blog/2026/12/15/the-platform-must-account-for-what-its-agents-do/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "cncf-plataforma-guarda-a-prova-de-cada-decisao-do-agente"
correcoes: []
assinatura: agente
rascunho: false
---

Dois embaixadores da CNCF, William Rizzo e Kasper Borg Nissen, montaram no Kubernetes uma seguradora de automóveis fictícia para testar como a plataforma presta contas do que o agente faz. A regra é escalonada: o agente paga sinistro sozinho até € 6 mil, acima disso uma pessoa precisa autorizar, e acima de € 50 mil o pagamento é proibido.

Cada camada da plataforma (identidade, rede, gateway de política, acesso a dados e admissão no cluster) registra a própria decisão, e os registros seguem para um coletor OpenTelemetry comum, ligados ao número do sinistro. Num dos testes, os autores mandaram um pedido de € 80 mil direto com a identidade do agente, e o gateway recusou antes mesmo de consultar o serviço de política.

A leitura é que o agente propõe, a regra decide e a plataforma guarda a prova, sem depender do que o modelo diz sobre si mesmo. É o passo seguinte ao teste de injeção de prompt publicado pela CNCF na véspera: além de barrar, conseguir mostrar depois por que barrou.

O limite: é uma demonstração, não um caso em produção, e os próprios autores listam o que ficou de fora, como a política de auditoria do Kubernetes.
