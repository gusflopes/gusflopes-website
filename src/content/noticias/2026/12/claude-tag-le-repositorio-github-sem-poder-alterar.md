---
title: "Claude no Slack ganha acesso só de leitura ao repositório do GitHub"
excerpt: "Desde 07/12/2026, admins dos planos Team e Enterprise podem dar ao Claude Tag, o Claude no Slack, acesso somente leitura a um repositório do GitHub, para responder sobre o código sem enviar mudanças."
date: "2026-12-08"
temas: ["governanca-e-seguranca", "contexto-e-metodo"]
ferramentas: ["claude", "claude-tag", "slack", "identidade-de-agentes"]
porQueImporta:
  A: "Suporte e vendas passam a perguntar como o produto funciona direto ao código, sem depender de alguém do time técnico e sem dar ao agente permissão de mudar nada. A decisão de quem vê qual repositório fica com o admin, repositório a repositório."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog/claude-tag-read-only-github-access"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "claude-tag-le-repositorio-github-sem-poder-alterar"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic liberou nos planos Team e Enterprise uma opção de acesso somente leitura para o Claude Tag, o Claude que trabalha dentro do Slack. O admin escolhe "Read-only" por repositório do GitHub, nas configurações da organização.

Com essa permissão, as pessoas de um canal de suporte ou de vendas podem perguntar ao Claude como o código funciona, mas ele não envia mudanças nem abre pull requests, a não ser que outra permissão autorize.

A leitura é de permissão mínima por uso: o contexto técnico chega a quem atende o cliente sem abrir a porta para alteração. É o mesmo princípio de dar a cada agente só o acesso que a tarefa pede.

A fonte não fala de custo adicional.
