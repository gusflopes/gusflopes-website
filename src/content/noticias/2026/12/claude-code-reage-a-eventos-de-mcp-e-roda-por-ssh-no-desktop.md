---
title: "Claude Code testa eventos de MCP e roda por SSH no Claude Desktop"
excerpt: "A Anthropic pôs em beta, em 15/12/2026, os eventos de MCP no Claude Code e tornou GA as sessões SSH na aba Code do Claude Desktop, que rodam o agente numa máquina gerenciada pelo cliente."
date: "2026-12-16"
temas: ["agentes-engenharia"]
ferramentas: ["claude-code", "mcp"]
porQueImporta:
  B: "O agente de código começa a reagir a evento em vez de esperar o prompt, e pode rodar na máquina onde estão o dado e o ambiente da empresa. Como ele executa comandos com a sua conta, vale limitar a máquinas confiáveis."
fonte:
  nome: "Claude (changelog)"
  url: "https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available"
  data: "2026-12-15"
  tipo: primaria
outrasFontes:
  - nome: "Claude (changelog)"
    url: "https://claude.com/changelog"
    data: "2026-12-15"
    tipo: primaria
apuradoEm: "2026-12-16"
base: "claude-code-reage-a-eventos-de-mcp-e-roda-por-ssh-no-desktop"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic pôs em beta os eventos de MCP no Claude Code: um teste para o agente reagir a eventos enviados por servidores MCP, e não só a pedidos digitados. O changelog é curto, e a empresa pede retorno de quem usar.

No mesmo dia, as sessões SSH na aba Code do Claude Desktop ficaram disponíveis para todos. A sessão roda o Claude Code numa máquina remota gerenciada pelo próprio cliente, com Linux, macOS ou Windows, nos planos Pro, Max, Ultra, Team e Enterprise.

A leitura é que o agente de código caminha para ser acionado por sistemas e para rodar perto do código e dos dados da empresa, e não só no notebook de quem pede.

O limite: os eventos de MCP são teste, sem documentação detalhada no changelog. Nas sessões SSH, o agente executa comandos com a conta do usuário, e a Anthropic recomenda usar só máquinas confiáveis.
