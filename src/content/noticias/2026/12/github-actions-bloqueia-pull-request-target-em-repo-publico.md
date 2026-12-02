---
title: "GitHub Actions bloqueia pull_request_target em repositório público"
excerpt: "O GitHub marcou para 02/12/2026 o bloqueio por padrão do gatilho pull_request_target em repositórios públicos, salvo quando uma política de eventos do Actions o permitir."
date: "2026-12-02"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["github-actions"]
porQueImporta:
  B: "Quem mantém repositório público com bot, rótulo automático ou agente de revisão em PR de fork deve abrir o Policy insights e decidir, workflow por workflow, se o gatilho ainda é necessário."
fonte:
  nome: "GitHub Changelog"
  url: "https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/"
  data: "2026-11-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "github-actions-bloqueia-pull-request-target-em-repo-publico"
correcoes: []
assinatura: agente
rascunho: true
---

[CONFIRMAR: vigência. Em 02/12/2026, às 08h de Brasília, a documentação do GitHub ainda dizia que a política padrão roda em modo de avaliação, e o changelog não tinha entrada confirmando o bloqueio.]

Pelo changelog de 02/11/2026, o GitHub Actions passa a bloquear por padrão, em 02/12/2026, os eventos pull_request_target em todos os repositórios públicos, a menos que uma política de eventos do Actions os permita. Repositórios privados e internos e o GitHub Enterprise Server ficam fora.

O gatilho roda no contexto do repositório de destino e pode acessar os segredos dele; se o workflow executa código não confiável de um fork, esses segredos ficam expostos.

A leitura é que o padrão inseguro vira exceção declarada. Liberar o gatilho para tudo desfaz o ganho: o melhor é permitir só os arquivos de workflow que dependem dele.
