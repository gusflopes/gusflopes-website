---
title: "API do GitHub abre os tokens por modelo; relatório ganha coluna"
excerpt: "Em 02/12/2026 a API de uso de créditos de IA do GitHub passou a devolver seis contagens de tokens por modelo, e os relatórios de uso ganharam a coluna user_id, que desloca as colunas seguintes."
date: "2026-12-03"
temas: ["custo-e-precificacao", "engenharia-de-software"]
ferramentas: ["github-copilot", "cobranca-por-uso"]
porQueImporta:
  B: "Três tarefas de dezembro: ler o relatório pelo nome da coluna, exportar o histórico com mais de 24 meses antes de 01/01/2027 e montar o custo por modelo com o cache separado."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "GitHub Changelog (user_id)"
    url: "https://blog.github.com/changelog/2026-12-02-usage-reports-now-include-a-user-id-column/"
    data: "2026-12-02"
    tipo: primaria
  - nome: "GitHub Changelog (24 meses)"
    url: "https://blog.github.com/changelog/2026-12-02-billing-usage-report-api-limited-to-the-past-24-months/"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "github-api-mostra-tokens-por-modelo-e-muda-coluna-do-csv"
correcoes: []
assinatura: agente
rascunho: false
---

A API de cobrança do GitHub agora mostra os tokens por trás dos créditos de IA, por modelo, incluindo o que foi lido e gravado em cache. As contagens valem, em geral, para o uso a partir de 01/12/2026 e não trazem preço nem desconto.

Os relatórios com nome de usuário ganharam a coluna user_id ao lado dele. Script que lê por posição quebra ou, pior, lê a coluna errada.

A leitura é que o custo do agente de código começa a ser auditável sem planilha manual. A partir de 01/01/2027, a API do relatório de cobrança devolve só os últimos 24 meses: quem quer série histórica precisa guardá-la.
