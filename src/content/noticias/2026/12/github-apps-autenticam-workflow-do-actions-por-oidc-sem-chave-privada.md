---
title: "GitHub Apps aceitam o OIDC do Actions no lugar da chave privada"
excerpt: "Em 18/12/2026 o GitHub abriu em prévia pública a federação de identidade para GitHub Apps: o workflow do Actions troca o token OIDC por um token de instalação de curta duração, sem chave privada guardada em secrets."
date: "2026-12-19"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-apps", "github-actions"]
porQueImporta:
  B: "Quem mantém a CI pode tirar dos secrets a chave privada de longa duração do app e trocar por uma política presa a workflow, repositório e branch. O trabalho é migrar workflow a workflow e só depois apagar o segredo antigo."
  A: "Na semana em que segredo de CI vazado virou incidente, há um caminho oficial para reduzir credencial guardada. Vale pedir ao time de plataforma o inventário de apps que ainda dependem de chave privada no Actions."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-18-github-apps-now-trust-actions-workflows-as-credentials/"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "github-apps-autenticam-workflow-do-actions-por-oidc-sem-chave-privada"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub passou a aceitar workflows do Actions como credencial de GitHub Apps. O workflow apresenta o próprio token OIDC e recebe um token de instalação de curta duração, sem precisar da chave privada do app guardada em secrets. A novidade está em prévia pública.

Cada app aceita até 10 políticas, e cada política confia em um único arquivo de workflow, num repositório e num branch. Para usar, o workflow precisa da ação `actions/create-github-app-token` na versão 3.5.0 ou mais nova.

A leitura é que a chave privada do app, que costuma ficar anos no mesmo secret, deixa de ser necessária para o caso mais comum. O ganho depende de alguém migrar os workflows e depois remover a chave: enquanto ela estiver lá, o risco continua.

Os limites: a prévia vale só para GitHub Apps privados, instaláveis apenas na organização dona, e para workflows dessa mesma organização.
