---
title: "Athena ganha motor DuckDB e promete consulta até 50% mais barata"
excerpt: "A AWS colocou em preview, em 01/12/2026, o Amazon Athena sobre DuckDB, com consultas até duas vezes mais rápidas e até 50% mais baratas em grandes volumes, segundo a empresa."
date: "2026-12-02"
temas: ["custo-e-precificacao", "plataformas"]
ferramentas: ["amazon-athena"]
porQueImporta:
  B: "Se um agente analista consulta seu data lake, separe as consultas dele e rode o mesmo conjunto num workgroup de teste. O número que decide é o custo por pergunta respondida, não por consulta."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "About Amazon"
    url: "https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "athena-com-duckdb-ate-50pct-mais-barato-para-agente"
correcoes: []
assinatura: agente
rascunho: false
---

O Amazon Athena ganhou, em preview, um motor baseado no DuckDB, banco analítico open source. A AWS fala em consultas até duas vezes mais rápidas que no Athena versão 3 e em custo até 50% menor; esse corte vale para consultas de 100 GB ou mais, segundo o texto da empresa.

Uma extensão aberta do DuckDB permite escrever o SQL no notebook e rodá-lo no Athena quando o volume pede.

A leitura é que o agente mudou o perfil de uso do data lake: ele faz muitas consultas exploratórias antes de responder, e o preço de cada uma vira custo do agente. O ganho prometido está nos volumes grandes; a exploração costuma ser feita de consultas pequenas, e é aí que vale medir.

É preview, com números da AWS, em cinco regiões dos EUA, da Europa e da Ásia, sem São Paulo.
