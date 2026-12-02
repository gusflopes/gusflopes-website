---
title: "AWS Context entra em GA e dá aos agentes um grafo dos dados da empresa"
excerpt: "O AWS Context ficou disponível para todos em 01/12/2026: monta um grafo com termos, regras e relações dos dados da empresa e o entrega a agentes por ferramentas MCP."
date: "2026-12-02"
temas: ["contexto-e-metodo", "agentes-engenharia", "plataformas"]
ferramentas: ["aws-context", "contexto-para-agentes", "mcp"]
porQueImporta:
  B: "Definição de métrica, regra de cálculo e dono do dado viram insumo do agente, não documentação esquecida. Antes da ferramenta, vale escolher um domínio e escrever as perguntas com resposta certa: sem isso não há como medir se o contexto melhorou algo."
  A: "Se o agente erra por não entender o dado, trocar de modelo não resolve. A pergunta para o próximo projeto é quanto do orçamento vai para contexto e avaliação, e não só para licença."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "aws-context-ga-grafo-de-contexto-para-agentes"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS Context chegou à disponibilidade geral. O serviço liga fontes de dados e documentos, monta um grafo com o significado dos termos, a forma de calcular os números e as regras que valem, e o expõe por ferramentas MCP. Criar e guardar grafos sobre os serviços de dados da própria AWS listados no anúncio não tem custo; os conectores de Snowflake e Databricks estão em preview.

A AWS cita o BBVA, que testou o serviço na análise de risco de crédito: segundo o banco, a precisão do agente foi de 54% para 89% no teste inicial e chegou a 97% depois de correções.

A leitura é que o ganho veio da regra de negócio e da correção de especialista, não de um modelo novo. É o trabalho de camada semântica voltando à engenharia de dados, agora com o agente como consumidor.

O resultado é depoimento de cliente publicado pelo fornecedor, sem descrição do método. O serviço está em N. Virginia, Oregon e Irlanda, sem São Paulo.
