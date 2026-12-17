---
title: "Redis: invasor usou token do GitHub para plantar workflow"
excerpt: "A Redis informou em 16/12/2026 que, dois dias antes, um invasor usou tokens comprometidos do GitHub para pôr workflows maliciosos em repositórios da empresa e levou backups de 26 bancos do plano de entrada."
date: "2026-12-17"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-actions"]
porQueImporta:
  B: "O caminho foi token do GitHub e workflow do Actions, o mesmo de outros ataques recentes. Vale revisar quais tokens de longa duração ainda existem e tirar chave de assinatura de dentro do runner, como a Redis fez."
  C: "Quem instala o Redis pelos pacotes oficiais (packages.redis.io) precisa trocar a chave de verificação antes da próxima atualização. É tarefa para pedir ao time ou ao prestador que cuida dos servidores."
fonte:
  nome: "Redis"
  url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-17"
base: "redis-invasor-usou-token-do-github-para-plantar-workflow-e-levar-backups"
correcoes: []
assinatura: agente
rascunho: false
---

Em 14/12, um invasor usou tokens comprometidos do GitHub para adicionar workflows maliciosos a repositórios públicos e internos da Redis. Os workflows rodaram nos sistemas de build e teste e expuseram credenciais. Segundo a empresa, o invasor também levou 8,4 MB de backups de 26 bancos de dados do plano de entrada, vendidos por serviços de terceiros; os donos foram avisados.

Na resposta, a Redis trocou a chave que assina os pacotes do Redis de código aberto e passou a gerar as assinaturas no AWS KMS, fora do GitHub Actions. Quem instala ou atualiza pelo packages.redis.io precisa remover a chave antiga e configurar a nova.

A leitura é que o pipeline virou a porta de entrada: quem tem um token do GitHub consegue escrever um workflow, e o workflow roda com as credenciais do projeto. A medida da Redis, tirar a chave de assinatura do runner, é a que qualquer time pode copiar.

O limite: a investigação segue. Até 16/12, a empresa não tinha confirmado adulteração de pacotes nem de imagens de contêiner.
