---
title: "Claude Enterprise passa a checar arquivo enviado antes de guardá-lo"
excerpt: "Desde 04/12/2026, em beta, os Inference hooks do Claude Enterprise deixam o servidor de segurança da empresa permitir ou negar alguns arquivos enviados no claude.ai antes de serem guardados."
date: "2026-12-05"
temas: ["governanca-e-seguranca"]
ferramentas: ["claude", "microsoft-purview", "politica-de-ia"]
porQueImporta:
  A: "Para quem segura a liberação de upload no Claude por medo de vazamento, a regra de dados da empresa passa a valer antes de o arquivo entrar. Vale pedir à segurança um teste em beta antes de mudar a política."
  B: "É mais um endpoint que o time de segurança opera e que fica no caminho do usuário: decida antes o que acontece quando ele cai, bloquear ou deixar passar."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-05"
base: "claude-enterprise-hook-checa-arquivo-antes-de-guardar"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic pôs em beta a checagem de arquivos dos Inference hooks, recurso das organizações do Claude Enterprise que liga o Claude a um servidor de segurança da própria empresa.

Com a novidade, esse servidor pode permitir ou negar alguns arquivos que os membros enviam no claude.ai, e a decisão vem antes de o Claude guardar o arquivo.

A leitura é que a prevenção de vazamento sai do depois (auditar o que entrou) para o antes (barrar o que não pode entrar). É o controle que costuma faltar para a área de segurança aceitar o envio de arquivos.

O limite é o alcance: a checagem cobre só parte dos envios e só o claude.ai, e está em beta. O que fica de fora está na documentação da Anthropic.
