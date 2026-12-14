---
title: "Claude Enterprise estende auditoria e métricas aos novos projetos"
excerpt: "Em 30/11/2026 a Anthropic passou a cobrir os novos projetos do Claude Enterprise na Compliance API e na Analytics API, ambas em beta, incluindo as sessões remotas desses projetos."
date: "2026-12-14"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["claude", "claude-api"]
porQueImporta:
  A: "Quem adotou o Claude Enterprise e começou a usar os novos projetos já pode auditar e medir esse uso pelas APIs. Vale pedir à TI que inclua os projetos no que já vai para o sistema de auditoria."
fonte:
  nome: "Anthropic (notas de versão da Claude Platform)"
  url: "https://platform.claude.com/docs/en/release-notes/overview"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-14"
base: "claude-enterprise-auditoria-cobre-projetos-novos"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic informou em 30/11 que a Compliance API do Claude Enterprise passou a cobrir a nova experiência de projetos, em beta: os endpoints de projeto devolvem esses projetos e os de sessão remota devolvem as sessões deles, com um filtro novo por projeto.

No mesmo dia, a Analytics API passou a reportar o uso diário dos novos projetos, também em beta e só no Enterprise. O endpoint antigo de projetos segue mostrando apenas os projetos clássicos.

Na prática, quem só lê o endpoint antigo deixa de ver o uso dos projetos novos.
