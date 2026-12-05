---
title: "GitHub Apps novos só terão token de usuário que expira em 8 horas"
excerpt: "A partir de 05/01/2027, GitHub Apps e OAuth apps registrados no GitHub.com e no GHE.com só poderão usar token de usuário que expira em 8 horas, anunciou o GitHub em 04/12/2026."
date: "2026-12-05"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-apps", "identidade-de-agentes"]
porQueImporta:
  B: "Integração interna ou agente que autentica como app precisa do fluxo de renovação por refresh token antes de registrar app novo a partir de 05/01. Apps e tokens já existentes não mudam."
  C: "Se um fornecedor vai criar uma integração com o GitHub da empresa depois de 05/01, pergunte se ela já renova o token sozinha, ou o acesso cai a cada 8 horas."
fonte:
  nome: "GitHub (changelog)"
  url: "https://github.blog/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-05"
base: "github-apps-novos-so-com-token-que-expira-em-8h"
correcoes: []
assinatura: agente
rascunho: false
---

A partir de 5 de janeiro de 2027, quem registrar um GitHub App ou um OAuth app no GitHub.com ou no GHE.com não poderá mais desligar a expiração do token de usuário.

O token desses apps novos vale 8 horas, e o app usa o refresh token para obter outro sem pedir novo login. Tokens emitidos antes dessa data não são afetados.

A leitura é que credencial curta vira o padrão também para integrações e agentes que agem em nome de uma pessoa. Token sem validade vale até ser revogado; com 8 horas, um vazamento tem prazo.
