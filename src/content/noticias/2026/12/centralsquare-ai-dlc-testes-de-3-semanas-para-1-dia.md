---
title: "CentralSquare reduz testes de 3 semanas para 1 dia com agentes"
excerpt: "Em caso publicado pela AWS em 08/12/2026, a CentralSquare, que faz software para governos locais, relata que escrever os testes de um app de pagamento caiu de cerca de 3 semanas para 1 dia com Kiro e Claude Code."
date: "2026-12-09"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["kiro", "claude-code", "aws-bedrock", "mcp"]
porQueImporta:
  B: "O ganho relatado vem de ligar os agentes ao sistema de DevOps por MCP, não de prompt melhor. Para o time de engenharia, o investimento que conta é o contexto que o agente enxerga."
  A: "É um caso de fornecedor, medido em workshop e sem método publicado. Serve de hipótese para um piloto próprio, com a mesma métrica antes e depois, não de promessa de produtividade."
fonte:
  nome: "AWS (blog de Machine Learning)"
  url: "https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "centralsquare-ai-dlc-testes-de-3-semanas-para-1-dia"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS publicou o caso da CentralSquare Technologies, empresa de software cujos sistemas atendem governos locais, inclusive em segurança pública. As equipes usaram o ciclo de desenvolvimento orientado por IA da AWS em workshops práticos, com Kiro e Claude Code (rodando modelos Claude no Amazon Bedrock) ligados ao sistema de DevOps da empresa por MCP.

Segundo a tabela de resultados do caso, escrever os testes de uma aplicação de pagamento levou 1 dia, contra cerca de 3 semanas antes. O número é da AWS e da cliente, observado nos workshops, sem método de medição descrito.

A leitura é que o ganho aparece quando o agente tem acesso ao mesmo contexto do time (repositório, pipeline, tickets), e não só ao editor. Para software crítico, fica a pergunta que o caso não responde: quanto da revisão humana dos testes gerados entrou nesse 1 dia.
