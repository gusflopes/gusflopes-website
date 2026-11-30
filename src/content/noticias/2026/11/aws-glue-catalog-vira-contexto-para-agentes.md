---
title: "Glue Data Catalog ganha busca por significado e contexto para agentes"
excerpt: "A AWS pôs em disponibilidade geral em 29/11/2026 a busca semântica e a anotação de metadados no Glue Data Catalog, com glossário, queries de exemplo e links para skills de agente guardados ao lado das tabelas."
date: "2026-11-30"
temas: ["contexto-e-metodo", "plataformas"]
ferramentas: ["contexto-para-agentes", "aws-glue-data-catalog", "amazon-sagemaker"]
porQueImporta:
  B: "O contexto que o agente precisa para consultar dados (o que a coluna significa, que query é a certa) passa a morar no catálogo, consultável por API e por SQL. Para quem já está na AWS, é candidato a substituir a pasta de prompts com descrições de tabela; falta saber o preço por requisição."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "aws-glue-catalog-vira-contexto-para-agentes"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS Glue Data Catalog agora ingere metadados de dados espalhados pela conta (S3, bancos operacionais, streams, modelos e índices vetoriais) e deixa o time anotar cada conjunto com contexto de negócio: glossários, campos customizados e links para recursos como skills de agente e queries de exemplo. Uma API nova de busca devolve resultados por significado, não só por palavra-chave. Tudo fica em tabelas Apache Iceberg gerenciadas, que podem ser consultadas por SQL.

No mesmo dia, a AWS anunciou o lineage no catálogo, que registra o que cada job leu e produziu até o nível de coluna, em eventos OpenLineage, ligado por padrão no SageMaker AI e em versões do EMR e do Glue.

A leitura é que o catálogo de dados quer ser a camada de contexto do agente. Em vez de cada time descrever tabelas dentro do prompt, a descrição, o exemplo e a skill ficam junto do dado, com dono e histórico.

Os limites: a busca e a anotação estão em 32 regiões comerciais, com cobrança por requisição de busca, leitura e escrita e pelo armazenamento do metadado; o anúncio não traz os valores nem a lista de regiões, então não dá para confirmar São Paulo por ele.
