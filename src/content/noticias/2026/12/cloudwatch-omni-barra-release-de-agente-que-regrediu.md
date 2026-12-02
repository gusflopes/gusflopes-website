---
title: "CloudWatch Omni reprova no CI o agente que piorou entre versões"
excerpt: "O Amazon CloudWatch Omni ganhou em 01/12/2026 os experimentos de agente, que testam a nova versão contra casos e avaliadores do time e devolvem aprovado ou reprovado antes do release."
date: "2026-12-02"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["amazon-cloudwatch", "evals"]
porQueImporta:
  B: "A regra útil é a mais simples: caso que passava e deixou de passar reprova o build. Dá para adotá-la hoje com qualquer ferramenta, começando por um conjunto pequeno de casos tirados de erros reais."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "cloudwatch-omni-barra-release-de-agente-que-regrediu"
correcoes: []
assinatura: agente
rascunho: false
---

O CloudWatch Omni passou a ter experimentos de agente. O time roda a nova versão contra os próprios conjuntos de dados, cada caso recebe nota dos avaliadores e o resultado é aprovado ou reprovado. Uma regra pode reprovar a execução quando um caso que passou da última vez agora falha.

A checagem entra na esteira de CI com um comando e vale para agentes no AgentCore Runtime ou em qualquer endpoint HTTPS. Também chegou, em preview, o custo estimado por agente, modelo e sessão.

A leitura é que avaliação deixa de ser relatório e vira portão de release, como teste automatizado. O valor está no conjunto de casos, que nenhuma ferramenta entrega pronto: ele precisa vir do negócio e crescer a cada falha encontrada.

O custo estimado cobre só modelos do Amazon Bedrock. A página remete à lista de regiões do CloudWatch Omni e não traz preço.
