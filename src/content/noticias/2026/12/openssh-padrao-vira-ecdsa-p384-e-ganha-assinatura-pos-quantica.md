---
title: "OpenSSH troca chave padrão para ECDSA P-384 e testa assinatura híbrida"
excerpt: "Em commits de 03 e 05/12/2026, o OpenSSH trocou o tipo de chave padrão do ssh-keygen de Ed25519 para ECDSA P-384 e acrescentou a assinatura composta ML-DSA-87 + ECDSA P-384, ainda desligada por padrão."
date: "2026-12-06"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["openssh", "criptografia-pos-quantica"]
porQueImporta:
  B: "Quando o próximo release chegar, quem roda ssh-keygen sem -t passa a gerar ECDSA P-384. Vale inventariar as chaves de deploy e de CI e conferir se servidores e ferramentas antigas aceitam o novo tipo."
fonte:
  nome: "OpenSSH (GitHub)"
  url: "https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8"
  data: "2026-12-03"
  tipo: primaria
outrasFontes:
  - nome: "OpenSSH (GitHub)"
    url: "https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94"
    data: "2026-12-05"
    tipo: primaria
apuradoEm: "2026-12-06"
base: "openssh-padrao-vira-ecdsa-p384-e-ganha-assinatura-pos-quantica"
correcoes: []
assinatura: agente
rascunho: false
---

No código-fonte do OpenSSH, um commit de 03/12 muda o tipo de chave que o ssh-keygen gera por padrão: sai Ed25519 e entra ECDSA na curva NIST P-384. Em 05/12, outro commit acrescentou a assinatura composta ML-DSA-87 + ECDSA P-384 (`ssh-mldsa87-p384`), que combina um algoritmo pós-quântico com um clássico e ainda não fica ligada por padrão.

São commits, não um release: a mudança chega a quem usa SSH quando sair a próxima versão e as distribuições a adotarem.

O commit não explica o motivo da troca do padrão. A leitura é só a de efeito prático: é a primeira mudança no SSH do dia a dia que aponta para a transição pós-quântica.
