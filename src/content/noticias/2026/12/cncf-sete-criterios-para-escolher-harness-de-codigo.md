---
title: "Blog da CNCF propõe 7 critérios para escolher harness de código"
excerpt: "Um post da comunidade no blog da CNCF, de 07/12/2026, compara oito harnesses de agente de código, do Claude Code ao Copilot CLI, e propõe sete critérios de escolha, entre eles o custo de sair."
date: "2026-12-08"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["claude-code", "mcp", "kubernetes"]
porQueImporta:
  B: "É um checklist pronto para a decisão de qual ferramenta de agente adotar, com a pergunta que costuma faltar: se o time trocasse amanhã, o que teria de refazer? AGENTS.md e MCP aparecem como a parte que sobrevive à troca."
fonte:
  nome: "CNCF (blog, post da comunidade)"
  url: "https://www.cncf.io/blog/2026/12/07/choosing-a-vendor-neutral-ai-coding-harness/"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "cncf-sete-criterios-para-escolher-harness-de-codigo"
correcoes: []
assinatura: agente
rascunho: false
---

Julien Semaan, da Kubex e líder técnico do grupo de experiência do desenvolvedor da CNCF (TAG DevEx), publicou no blog da fundação uma comparação de oito harnesses de agente de código: Claude Code, Codex, OpenCode, Pi, Goose CLI, Cline, Cursor CLI e Copilot CLI. O texto é marcado como post da comunidade, não como posição oficial da CNCF.

A proposta é escolher "com um plano de saída", por sete critérios: independência de provedor, acesso a modelos e cobrança, propriedade e governança do projeto, interoperabilidade (convenções como AGENTS.md e configuração de MCP), controle de execução, automação e custo de saída.

A leitura é que a escolha do harness virou decisão de dependência de fornecedor, e o custo de sair é o critério que separa a ferramenta da plataforma. O contexto escrito em formato aberto é o que o time leva junto se trocar.

O post é um retrato, não um ranking; a matriz detalhada por ferramenta está num PDF ligado no texto.
