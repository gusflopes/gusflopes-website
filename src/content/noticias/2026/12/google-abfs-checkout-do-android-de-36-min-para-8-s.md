---
title: "Google abre o ABFS, que leva o checkout do Android de 36 min a 8 s"
excerpt: "O Google abriu em 17/11/2026 o código do ABFS, sistema de arquivos para repositórios Git muito grandes que levou o checkout do Android de cerca de 36 minutos para menos de 8 segundos."
date: "2026-12-05"
temas: ["engenharia-de-software"]
ferramentas: ["google-abfs"]
porQueImporta:
  B: "Para quem mantém monorepo grande, o tempo de checkout e build é o que limita quantos agentes rodam em paralelo. O ABFS mostra o caminho de sistema de arquivos virtual com cache compartilhado; o custo é operar o servidor."
fonte:
  nome: "Google for Developers (blog)"
  url: "https://developers.googleblog.com/accelerating-development-for-massive-git-repositories/"
  data: "2026-11-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-05"
base: "google-abfs-checkout-do-android-de-36-min-para-8-s"
correcoes: []
assinatura: agente
rascunho: false
---

O Google publicou como código aberto o ABFS, sistema de arquivos para repositórios Git muito grandes, que troca o checkout local completo por um sistema de arquivos virtual endereçado por conteúdo.

Segundo o Google, o checkout do Android caiu de cerca de 36 minutos para menos de 8 segundos. O sistema também permitiu rodar fluxos com agentes em paralelo, em vários workspaces, com cache compartilhado.

A leitura é que, quando vários agentes trabalham no mesmo repositório, o custo de montar cada cópia do código vira gargalo. O ABFS ataca esse ponto no sistema de arquivos, não no Git.

O limite é o tamanho: o ganho foi medido no Android, um caso extremo, e exige operar a parte de servidor.
