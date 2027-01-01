---
title: "Agente de dados do GitHub aprende fora da conversa e acerta mais"
excerpt: "O GitHub contou em 22/12/2026 que o Qubot, agente interno de análise de dados feito com o Copilot, passou a montar o próprio contexto em ciclos noturnos e semanais; nas perguntas difíceis, o acerto subiu cerca de 20 pontos percentuais."
date: "2026-12-23"
temas: ["contexto-e-metodo", "agentes-engenharia"]
ferramentas: ["github-copilot", "agent-skills"]
porQueImporta:
  B: "Quem mantém um agente interno pode copiar o desenho: um processo agendado que transforma consultas já validadas pelo time em contexto e outro que lê os logs de sessão e propõe correção por pull request, em vez de alguém reescrever as instruções à mão."
  A: "O ganho veio do contexto que a empresa já produz, não de um modelo novo. A pergunta para o time de dados é quem é dono desse contexto e quem revisa o que o agente propõe mudar nele."
fonte:
  nome: "GitHub (blog)"
  url: "https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/"
  data: "2026-12-22"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-23"
base: "github-qubot-aprende-entre-requisicoes-e-acerta-20-pontos-a-mais"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub publicou em 22/12/2026 a segunda parte da história do Qubot, o agente interno que responde perguntas sobre o armazém de dados da empresa. A novidade são dois ciclos que rodam fora das requisições: um diário, que filtra as consultas que os funcionários escreveram e deram certo, tira as quase duplicadas e as descreve em linguagem comum para o agente achá-las pela intenção; e um semanal, em que uma automação do Copilot lê os logs de sessão do Qubot, acha falhas recorrentes e abre um pull request com a correção em skills, instruções ou no catálogo de dados.

Na avaliação offline do próprio GitHub, com a biblioteca de consultas ligada, o acerto nas perguntas difíceis subiu cerca de 20 pontos percentuais em relação à versão sem o recurso, sem aumento relevante no tempo de resposta.

A leitura é que contexto para agente deixa de ser um documento escrito uma vez e vira um processo, com filtro e com mudança passando por pull request. O número é de um experimento interno, sem método detalhado no texto, e o post não descreve quem aprova os pull requests antes do merge.
