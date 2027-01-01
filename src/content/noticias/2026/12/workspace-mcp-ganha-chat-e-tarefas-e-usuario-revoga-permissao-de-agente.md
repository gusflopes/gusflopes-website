---
title: "MCP do Workspace ganha Chat e Tasks; usuário revoga permissão de agente"
excerpt: "Em 18/12/2026 o Google acrescentou ao MCP e à CLI do Workspace 3 ferramentas do Tasks e 5 do Chat para agentes de terceiros; no Workspace Studio, o usuário passou a ver o histórico de aprovações e a revogar o \"sempre permitir\"."
date: "2026-12-19"
temas: ["agentes-negocio", "governanca-e-seguranca"]
ferramentas: ["google-workspace", "mcp", "humano-no-circuito"]
porQueImporta:
  C: "Agente de terceiro agora pode criar conversa e mudar quem está num espaço do Chat. O controle que importa é o \"sempre permitir\": onde o Studio está desligado, o usuário não tem esse lugar para revogar e só sobra a expiração de 90 dias."
  A: "Permissão dada a agente externo passa a ter histórico e revogação pelo próprio usuário. Vale incluir esse ponto na política de uso de agentes ligados ao Workspace."
fonte:
  nome: "Google Workspace Updates"
  url: "http://workspaceupdates.googleblog.com/2026/12/new-workspace-mcp-and-cli-updates-and-workspace-studio-approval-controls.html"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "workspace-mcp-ganha-chat-e-tarefas-e-usuario-revoga-permissao-de-agente"
correcoes: []
assinatura: agente
rascunho: false
---

O Google acrescentou ao servidor MCP e à CLI do Workspace 3 ferramentas do Tasks e 5 do Chat, usadas por agentes de IA de terceiros. No Chat, elas incluem criar espaço ou conversa, adicionar e remover membro e mudar o papel de um membro.

No Workspace Studio, o usuário passou a ver o histórico das aprovações que deu a ferramentas MCP de terceiros e a revogar, a qualquer momento, as permissões salvas como "sempre permitir". Essas permissões continuam expirando sozinhas em 90 dias.

A leitura é que o agente externo ganha poder de mexer na estrutura da comunicação, não só de ler mensagens. Por isso a revogação importa mais do que a lista de ferramentas.

Os limites: onde o administrador desligou ou restringiu o Workspace Studio, ou a edição não o inclui, o usuário não vê nem revoga as permissões por ali; pode tirar o acesso do app nas conexões da conta Google.
