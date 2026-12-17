---
title: "GitHub CLI passa a usar token que expira em todo novo login"
excerpt: "A partir da versão 2.108, lançada em 16/12/2026, o GitHub CLI pede token OAuth de curta duração em todo novo login e o renova sozinho; quem já está logado continua com o token antigo até sair e entrar de novo."
date: "2026-12-17"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-cli", "identidade-de-agentes"]
porQueImporta:
  B: "O token de longa duração que agentes e scripts usam no terminal é o próximo a sair. Vale fazer logout e login nas máquinas do time e revisar script que guarda cópia do token: ele deve pedir `gh auth token` na hora."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-16-github-cli-expiring-tokens-by-default-for-new-logins-ga/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-17"
base: "gh-cli-passa-a-usar-token-que-expira-por-padrao"
correcoes: []
assinatura: agente
rascunho: false
---

Desde a versão 2.108, o `gh auth login` pelo navegador pede, por padrão, um token OAuth de curta duração, e o CLI o renova automaticamente quando precisa. Até aqui, o token que expira era opcional.

Credenciais antigas não mudam sozinhas: o GitHub recomenda sair e entrar de novo. A mudança vale no github.com, no ghe.com e no GitHub Enterprise Server 3.23 ou mais novo; versões anteriores do GHES continuam recebendo token que não expira.

A leitura é que o token fixo no terminal, onde hoje também rodam agentes de código, está saindo de cena. Script que salva uma cópia do token vai quebrar quando ele expirar; o caminho indicado é buscar o token na hora de usar.
