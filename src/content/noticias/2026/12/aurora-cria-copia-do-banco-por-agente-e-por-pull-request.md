---
title: "Aurora cria cópia do banco por agente e por pull request, em preview"
excerpt: "A AWS abriu em 02/12/2026 a preview de branches no Aurora PostgreSQL: cada desenvolvedor, agente de código ou pull request pode receber uma cópia isolada do banco de produção para testar migração, ainda sem São Paulo."
date: "2026-12-03"
temas: ["agentes-engenharia", "engenharia-de-software", "plataformas"]
ferramentas: ["amazon-aurora"]
porQueImporta:
  B: "Agente que altera esquema precisa de banco descartável, não do staging compartilhado. Antes de abrir o acesso, configure o mascaramento no cluster de origem: o branch herda a regra que existir."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-branching-limitations.html"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "aurora-cria-copia-do-banco-por-agente-e-por-pull-request"
correcoes: []
assinatura: agente
rascunho: false
---

O Aurora PostgreSQL ganhou branches de banco. Cada cópia é isolada, grava só o que muda e não afeta a produção. Não há taxa pelo branch: paga-se a computação serverless usada e o dado alterado.

Todo branch nasce com prazo de expiração obrigatório, de 1 hora a 90 dias, o que evita o ambiente de teste esquecido.

A leitura é que o gargalo do agente de código saiu da escrita e foi para o ambiente de teste. O cuidado é o dado: a cópia vem da produção e herda as políticas de acesso e de mascaramento do cluster; sem mascaramento lá, o dado real chega ao agente.

É preview, para a versão 17 ou superior, em Ohio, Frankfurt e Mumbai, sem SLA e sem backup automático do branch.
