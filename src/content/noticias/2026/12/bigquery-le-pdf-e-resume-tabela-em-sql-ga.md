---
title: "BigQuery lê PDF e resume texto em SQL, agora em disponibilidade geral"
excerpt: "O Google anunciou em 01/12/2026 que as funções do BigQuery para ler e dividir documentos estão em disponibilidade geral, assim como a AI.AGG, que resume texto de muitas linhas em SQL."
date: "2026-12-02"
temas: ["contexto-e-metodo", "plataformas"]
ferramentas: ["google-bigquery"]
porQueImporta:
  B: "Quem mantém OCR, worker e banco vetorial só para alimentar o BigQuery pode testar o mesmo fluxo em SQL. Compare a qualidade da extração de tabelas nos seus documentos antes de desligar o que existe."
  C: "Contrato e relatório em PDF passam a ser consultáveis ao lado do dado financeiro, para quem já usa BigQuery. Estime antes o custo por página e limite o volume do primeiro teste."
fonte:
  nome: "Google Cloud"
  url: "https://cloud.google.com/blog/products/data-analytics/document-intelligence-in-bigquery-with-parse-chunk-and-search/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "Google Cloud"
    url: "https://cloud.google.com/blog/products/data-analytics/extract-structured-insights-from-across-entire-tables-of-unstructured-data-with-bigquery-ai/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "bigquery-le-pdf-e-resume-tabela-em-sql-ga"
correcoes: []
assinatura: agente
rascunho: false
---

O BigQuery tem agora, em disponibilidade geral, as funções AI.PARSE_DOCUMENT e AI.CHUNK_DOCUMENT. Elas usam o leitor de layout do Document AI para transformar PDFs em blocos e trechos dentro de tabelas, que podem ser cruzados com os dados estruturados da empresa.

A AI.AGG, que resume em SQL muitas linhas de texto por grupo, também chegou à disponibilidade geral, com saída em campos tipados definidos por quem consulta.

A leitura é que o modelo fica com o que é dele, ler e resumir, e o resultado volta como coluna para o SQL calcular. Some parte do encanamento entre o documento e a análise; não some a necessidade de conferir o que foi extraído.

A leitura de documentos é cobrada por página do Document AI, mais os slots do BigQuery. O post da AI.AGG diz que a disponibilidade geral é recente, sem dar a data, e nenhum dos dois lista regiões.
