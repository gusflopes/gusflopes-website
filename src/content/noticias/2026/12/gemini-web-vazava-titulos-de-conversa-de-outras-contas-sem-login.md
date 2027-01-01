---
title: "Gemini na web expunha títulos de conversa de outras contas sem login"
excerpt: "O pesquisador Paul Koeck publicou em 19/12/2026 que o app web do Gemini entregava a qualquer cliente sem login os títulos e IDs de conversas de outras contas durante tarefas longas. O Google corrigiu a falha em 19/11."
date: "2026-12-21"
temas: ["governanca-e-seguranca"]
ferramentas: ["gemini"]
porQueImporta:
  B: "O controle de acesso pode existir e ainda assim vazar se a notificação de cada usuário for marcada como pública. Teste de autorização em feed de eventos e notificações em tempo real precisa incluir um cliente sem login escutando o canal."
fonte:
  nome: "Paul Koeck"
  url: "https://paul.koeck.dev/writeups/gemini-chat-titles"
  data: "2026-12-19"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-21"
base: "gemini-web-vazava-titulos-de-conversa-de-outras-contas-sem-login"
correcoes: []
assinatura: agente
rascunho: false
---

Enquanto uma tarefa longa do Gemini rodava, o serviço de eventos do app web mandava o título e o ID da conversa a qualquer cliente que pedisse aquele canal, com ou sem login. Segundo o pesquisador, a causa era a notificação de cada usuário estar marcada como pública. O texto das conversas não vazava, só o título, o ID e um identificador estável do usuário, sem o nome.

Ele reportou ao Google em 07/09, o Google marcou a correção em 19/11 e o programa de recompensas pagou US$ 31.337. O relato é do próprio pesquisador; o Google não publicou nota.

A falha já está corrigida, então o caso serve de exemplo, não de alerta. O título de uma conversa costuma dizer muito sobre o que a pessoa pediu à IA, e é dado que pouca gente trata como sensível.
