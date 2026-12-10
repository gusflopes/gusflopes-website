---
title: "Copilot code review deixa filtrar comentários por severidade"
excerpt: "Em 09/12/2026, o GitHub liberou para todos o filtro de severidade do Copilot code review: o admin do repositório escolhe receber todos os comentários, só os médios e altos ou só os altos."
date: "2026-12-10"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["github-copilot"]
porQueImporta:
  B: "Quem desligou a revisão automática por excesso de comentário pode religá-la só para o que importa. A configuração é por repositório, então cada time ajusta o próprio limiar."
fonte:
  nome: "GitHub (changelog)"
  url: "https://blog.github.com/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/"
  data: "2026-12-09"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-10"
base: "copilot-code-review-filtra-comentario-por-severidade-ga"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub tornou disponível para todos no github.com o filtro de severidade do Copilot code review. O administrador do repositório escolhe entre três níveis: todos os comentários (o padrão), só os de severidade média e alta, ou só os de severidade alta.

A configuração fica nas opções do repositório, em Copilot e depois Code review; o anúncio não fala em ajuste no nível da organização.

O ruído da revisão automática vira configuração, em vez de motivo para desligar a ferramenta. O que não se sabe é como o Copilot decide a severidade de cada comentário: vale conferir por algumas semanas o que fica de fora antes de subir o filtro.
