---
title: "Pausa do desenvolvedor custa 23% da conta de Claude, mede a Requesty"
excerpt: "Análise da Requesty publicada em 01/12/2026, com 30 dias de tráfego de agentes de código, mostra que refazer cache expirado custou 23,1% da conta de Claude e 9,3% da de GPT."
date: "2026-12-02"
temas: ["custo-e-precificacao", "agentes-engenharia"]
ferramentas: ["claude-api", "claude-code", "prompt-caching"]
porQueImporta:
  B: "Conte nos seus logs os turnos depois de 5 minutos parados em que a leitura de cache cai e a escrita dispara. Esse é o custo da pausa, e ele se trata no harness antes de trocar de modelo."
  A: "Comparar modelos só pelo preço do token esconde uma linha do orçamento. Peça a comparação em dias reais de trabalho, com as pausas de quem revisa código."
fonte:
  nome: "Requesty"
  url: "https://www.requesty.ai/blog/claude-5-minute-prompt-cache"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "cache-de-5-min-custa-23pct-da-conta-do-claude-em-agentes"
correcoes: []
assinatura: agente
rascunho: false
---

A Requesty, que vende um gateway de modelos, analisou o tráfego de agentes de código que passou por ela entre 24/10 e 22/11/2026. Refazer caches de prompt que expiraram enquanto o desenvolvedor estava parado custou 23,1% da conta de Claude, contra 9,3% da de GPT.

A diferença está nas pausas de 5 a 30 minutos, que pesaram 15,2% no Claude e 0,8% no GPT. A explicação da empresa é o tempo de vida padrão do cache, de 5 minutos em um e de pelo menos 30 no outro.

A leitura é que o custo do agente depende de um parâmetro que não aparece na tabela de preços. Revisar um diff com calma, que é o que se quer de quem supervisiona agente, vira escrita cara no turno seguinte. Configurar o cache pelo ritmo do time é decisão de engenharia e de orçamento.

Os números valem para o tráfego da Requesty, que tem interesse comercial no tema e não informa o total de sessões. Servem como hipótese para medir em casa, não como média do mercado.
