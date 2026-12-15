---
title: "AWS abre framework que põe o limite de gasto dentro do agente"
excerpt: "A AWS publicou em 07/12/2026, sob licença Apache 2.0, o Agent Tokenomics Framework: uma referência para o Bedrock AgentCore com Strands em que cotas por usuário, teto por agente e orçamento por sessão são checados a cada turno."
date: "2026-12-15"
temas: ["custo-e-precificacao", "agentes-engenharia"]
ferramentas: ["strands-agents", "aws-bedrock", "prompt-caching"]
porQueImporta:
  B: "Quem roda agente usado por muita gente precisa do limite no código do agente, não só no alarme da fatura. Mesmo fora da AWS, o desenho (plano de uso checado a cada turno e parada limpa) serve de checklist para o seu harness."
fonte:
  nome: "AWS Open Source Blog"
  url: "https://aws.amazon.com/blogs/opensource/introducing-agent-tokenomics-framework-govern-and-optimize-agentic-ai-costs-on-amazon-bedrock-agentcore/"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "aws-tokenomics-cota-por-usuario-checada-antes-de-cada-chamada-ao-modelo"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS abriu, sob licença Apache 2.0, o Agent Tokenomics Framework, uma implementação de referência para controlar e explicar o gasto de tokens de agentes. O administrador escreve planos de uso que o agente aplica a cada turno: cotas diárias e mensais por usuário, limite por minuto, teto por agente e orçamento por sessão.

Quando um limite estoura, o agente encerra a execução sem quebrar e mostra qual regra valeu. A implementação está presa ao Bedrock AgentCore e ao SDK Strands; a AWS diz que os padrões valem em outros ambientes e aceita contribuições para portá-los.

A leitura é a de sempre na casa: a regra de custo é código, o modelo só pede. O que chega horas depois na fatura não segura um agente em laço. Os números de economia citados no post são de um parceiro, não uma medição da AWS.
