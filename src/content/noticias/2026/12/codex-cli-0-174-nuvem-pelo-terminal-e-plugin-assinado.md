---
title: "Codex CLI 0.174 abre tarefa na nuvem e confere assinatura de plugin"
excerpt: "A OpenAI lançou em 04/12/2026 o Codex CLI 0.174.0: o terminal passa a abrir conversas na nuvem, o modo não interativo respeita as aprovações configuradas e plugins remotos têm a assinatura conferida."
date: "2026-12-14"
temas: ["agentes-engenharia"]
ferramentas: ["codex"]
porQueImporta:
  B: "Quem roda o Codex em script ou CI ganha duas correções de segurança: o codex exec deixa de passar por cima das aprovações e plugin remoto só instala com assinatura conferida. Vale revisar a política de aprovação antes de atualizar."
fonte:
  nome: "OpenAI (changelog do Codex)"
  url: "https://learn.chatgpt.com/docs/changelog"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-14"
base: "codex-cli-0-174-nuvem-pelo-terminal-e-plugin-assinado"
correcoes: []
assinatura: agente
rascunho: false
---

A versão 0.174.0 do Codex CLI, de 04/12, permite abrir uma conversa na nuvem direto do terminal com codex --cloud e retomá-la com codex resume --cloud.

Duas mudanças são de segurança. O codex exec, modo usado em script, passa a respeitar as aprovações configuradas em conversas novas e herda a política salva ao retomar. E a instalação ou atualização de plugin remoto confere o resumo e a assinatura do pacote antes de extrair os arquivos.
