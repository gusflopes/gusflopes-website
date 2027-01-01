---
title: "GitLab.com aceita chave SSH pós-quântica com OpenSSH 10.6"
excerpt: "Em 18/12/2026 o GitLab.com passou a aceitar chaves SSH híbridas pós-quânticas (ssh-mldsa44-ed25519) para push, pull e assinatura de commit, com OpenSSH 10.6 ou mais novo; o OpenSSH do macOS é antigo demais."
date: "2026-12-19"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["gitlab", "openssh", "criptografia-pos-quantica"]
porQueImporta:
  B: "Quem usa GitLab já pode trocar a chave SSH por uma pós-quântica. No Mac, o passo prático é instalar um OpenSSH novo antes de gerar a chave: a versão do sistema gera um formato que o GitLab recusa."
fonte:
  nome: "GitLab (blog)"
  url: "https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "gitlab-com-aceita-chave-ssh-pos-quantica-com-openssh-10-6"
correcoes: []
assinatura: agente
rascunho: false
---

O GitLab.com passou a aceitar chaves SSH do tipo `ssh-mldsa44-ed25519`, que combinam o algoritmo pós-quântico ML-DSA com o Ed25519 clássico. A chave vale para push e pull por SSH e para assinar commits.

Para gerar e usar a chave é preciso o OpenSSH 10.6 ou mais novo. O OpenSSH que vem no macOS é antigo demais: ele cria a chave num formato experimental que o GitLab recusa, e a saída é instalar uma versão nova, por exemplo pelo Homebrew.

A leitura é que uma forja grande fecha o SSH de ponta a ponta com algoritmo pós-quântico, já que a troca de chaves pós-quântica é padrão no OpenSSH desde a versão 10.0. Para o time, a migração é de máquina em máquina, começando pelo cliente.

Os limites: o tipo de chave não está disponível em modo FIPS.
