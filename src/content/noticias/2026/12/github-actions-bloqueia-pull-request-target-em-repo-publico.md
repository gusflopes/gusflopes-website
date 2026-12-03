---
title: "GitHub anuncia início do bloqueio de pull_request_target em 02/12"
excerpt: "O GitHub anunciou que, a partir de 02/12/2026, o Actions bloqueia por padrão workflows com pull_request_target em repositórios públicos afetados, salvo quando uma política de eventos os permitir."
date: "2026-12-03"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["github-actions"]
porQueImporta:
  B: "Quem mantém repositório público com bot, rótulo automático ou agente de revisão em PR de fork deve abrir o Policy insights e decidir, workflow por workflow, se o gatilho ainda é necessário."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "GitHub Changelog"
    url: "https://blog.github.com/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/"
    data: "2026-11-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "github-actions-bloqueia-pull-request-target-em-repo-publico"
correcoes: []
assinatura: agente
rascunho: false
---

Em lembrete publicado no changelog, o GitHub manteve a data de 02/12/2026 para começar a bloquear por padrão o pull_request_target em repositórios públicos afetados. Repositórios privados e internos ficam fora.

O gatilho roda no contexto do repositório de destino e pode acessar os segredos dele. Se o workflow executa código não confiável de um fork, esses segredos ficam expostos.

A leitura é que o padrão inseguro vira exceção declarada. Liberar o gatilho para tudo desfaz o ganho: o melhor é permitir só os arquivos de workflow que dependem dele.

O changelog anuncia o início da aplicação; não confirma que todos os repositórios afetados já estejam bloqueados. Confira o seu no Policy insights.
