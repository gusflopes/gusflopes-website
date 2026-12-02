---
title: "AWS Greenlight aplica regras que o agente não vê nem altera"
excerpt: "A AWS lançou em preview, em 01/12/2026, o Greenlight, serviço que transforma regras escritas em linguagem natural em checagens determinísticas, executadas fora do agente antes de cada ação."
date: "2026-12-02"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-greenlight", "camada-deterministica", "strands-agents", "claude-code"]
porQueImporta:
  B: "A regra de negócio sai do prompt e vai para um ponto de controle que bloqueia a ação. Comece listando as ações do seu agente que movem dinheiro, dado ou acesso: são elas que pedem checagem determinística, com ou sem o Greenlight."
  A: "Muda a pergunta de auditoria: em vez de \"o agente foi instruído a não fazer\", \"o que impede o agente de fazer\". Vale levar essa pergunta a qualquer fornecedor de agente."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "aws-greenlight-regra-que-o-agente-nao-muda"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS colocou em preview o AWS Greenlight, serviço de raciocínio automatizado para agentes. A organização descreve as regras em linguagem natural, ou deixa o serviço rascunhá-las a partir de procedimentos, e o Greenlight as converte em regras determinísticas. Elas rodam num motor fora do harness, que o agente não vê nem altera, e cada ação é checada antes de executar.

Para quem desenvolve, o serviço aparece como power do Kiro e como plugin do Claude Code e do Codex. As políticas são aplicadas no AgentCore Gateway e no Strands Box, sandbox de agentes de código aberto.

A leitura é a tese "IA conversa, software calcula" aplicada à governança: o modelo conversa e propõe, o software determinístico decide o que pode. A prova matemática vale para a regra escrita; se a regra estiver errada ou incompleta, o agente a cumprirá do mesmo jeito. A revisão humana muda de lugar, da ação para a regra.

São Paulo não está entre as regiões listadas no preview, e as páginas não informam preço. As empresas citadas descrevem planos e usos em andamento, sem resultado medido.
