---
title: "Claude Code passa a barrar MCP local e impor hooks da empresa"
excerpt: "Nas versões 2.1.335 e 2.1.336, de 03/12/2026, o Claude Code para servidores MCP locais quando o console da empresa os proíbe e aplica hooks e status line definidos pela organização."
date: "2026-12-04"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["claude-code", "mcp", "politica-de-ia"]
porQueImporta:
  B: "Quem administra a frota ganha um interruptor central para MCP de origem desconhecida. Monte a allowlist com os servidores que o time já usa antes de desligar a opção, ou o trabalho para."
  A: "A política de uso de IA no desenvolvimento deixa de depender da configuração de cada máquina e passa a valer pelo console, o que dá para auditar."
fonte:
  nome: "Anthropic (changelog do Claude Code)"
  url: "https://code.claude.com/docs/en/changelog.md"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "claude-code-console-barra-mcp-local-e-impoe-hooks"
correcoes: []
assinatura: agente
rascunho: false
---

Na versão 2.1.335, o Claude Code de uma organização gerida pelo Enterprise Admin Console da Anthropic passou a parar servidores MCP locais quando a opção "Allow local MCP servers" está desligada, salvo os que estão na allowlist do administrador.

A 2.1.336, do mesmo dia, acrescentou hooks e status line às configurações que a organização aplica a partir do console, inclusive os hooks já salvos lá.

A leitura é que o controle do que o agente de código pode chamar sai da máquina do desenvolvedor e vai para quem administra a conta. MCP local é a porta mais fácil para ferramenta sem revisão; com o interruptor no console, a regra passa a ser imposta, e não só recomendada.

O efeito vale só para organizações geridas pelo console; quem usa o Claude Code com configuração local continua decidindo máquina a máquina.
