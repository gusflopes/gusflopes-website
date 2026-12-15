---
title: "Claude Enterprise ganha API para publicar e reverter plugins"
excerpt: "A Anthropic liberou em 14/12/2026 a Plugins API para organizações elegíveis do Claude Enterprise: com uma chave da Admin API, a empresa publica plugins, escolhe a versão que os membros recebem e volta à anterior se algo quebrar."
date: "2026-12-15"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["claude", "agent-skills"]
porQueImporta:
  B: "Plugin e skill passam a seguir a esteira de release: versão, revisão antes de liberar e reversão pelo pipeline. Vale tratar o repositório de plugins como código, com dono e aprovação."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog/plugins-api-is-generally-available"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "claude-plugins-api-ga-pipeline-publica-e-reverte-plugin"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic tornou geral a Plugins API do Claude Enterprise. Com uma chave da Admin API, a organização lista e publica plugins e versões e define quem pode usar cada um.

A empresa escolhe qual versão os membros recebem e, se um lançamento der problema, volta todos para a versão anterior. Também dá para baixar os arquivos de uma versão para revisar antes de liberar e conferir o conteúdo de um marketplace Git antes de conectá-lo.

Na prática, plugin deixa de ser instalação manual e vira artefato de release, com o mesmo ciclo do resto do software. O limite: vale só para organizações elegíveis do Claude Enterprise, e a página não detalha o critério.
