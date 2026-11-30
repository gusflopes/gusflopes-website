---
title: "SageMaker AI optimizer escolhe o modelo a partir de critérios escritos"
excerpt: "A AWS lançou em 29/11/2026 o SageMaker AI optimizer, fluxo conduzido por agente que transforma o caso de uso em critérios de avaliação, compara modelos e monitora a qualidade depois do deploy. Só em duas regiões dos EUA."
date: "2026-11-30"
temas: ["contexto-e-metodo", "modelos"]
ferramentas: ["amazon-sagemaker", "evals"]
porQueImporta:
  B: "A avaliação de modelo deixa de ser um benchmark feito uma vez e vira etapa do fluxo: critério escrito antes da escolha, comparação com o modelo atual e nota contínua em produção. Mesmo para quem não usa SageMaker, é o desenho a copiar; para quem usa, a conta depende do preço, que o anúncio não traz."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-ai-optimizer-agent-guided/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "sagemaker-optimizer-avalia-e-escolhe-modelo-por-criterio"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS anunciou o SageMaker AI optimizer, um fluxo em que um agente transforma a descrição do caso de uso em critérios de avaliação e compara os modelos candidatos, inclusive o que já está em uso, num leaderboard. Se nenhum passa, o agente propõe otimizações (de ajuste de prompt a fine-tuning) e roda as que o time escolher; se algum passa, o SageMaker passa a dar nota a uma amostra do tráfego real e avisa quando a qualidade cai.

O fluxo roda no SageMaker Studio ou de dentro de um agente de código, com Claude, Codex e Kiro citados pela AWS. A ideia é que quem já trabalha no terminal não precise abrir o console para avaliar e trocar o modelo.

A leitura é de método: a escolha de modelo começa por um critério escrito e termina num monitoramento, em vez de terminar no deploy. É o mesmo movimento de outras ferramentas de avaliação, agora dentro de uma plataforma grande, onde a avaliação é parte do caminho padrão e não um projeto à parte.

Os limites: por enquanto só em N. Virginia e Oregon, sem São Paulo. O anúncio não diz o preço nem se o serviço está em preview, e não detalha como o agente gera os critérios nem como dá nota ao tráfego real.
