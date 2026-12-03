---
title: "Aurora testa chave e restauração por cliente em banco compartilhado"
excerpt: "A AWS abriu em 02/12/2026 a preview dos data groups no Aurora PostgreSQL, que dão a cada cliente de um SaaS chave KMS própria e restauração separada dentro do mesmo cluster."
date: "2026-12-03"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["amazon-aurora"]
porQueImporta:
  B: "Quem opera SaaS em banco compartilhado pode listar os clientes que pedem chave ou restauração própria e medir quanto custa atendê-los hoje. A preview ainda não serve para produção."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-aurora-data-groups/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-03"
base: "aurora-data-groups-chave-e-restauracao-por-cliente"
correcoes: []
assinatura: agente
rascunho: false
---

Com os data groups, cada cliente de um sistema multi-inquilino pode ter a própria chave de criptografia e ser restaurado sozinho, sem voltar o cluster inteiro. Segundo a AWS, também dá para movê-lo de cluster em segundos, sem mudar a aplicação.

A leitura é que a escolha clássica entre um banco por cliente, mais caro, e um banco só, sem controle individual, pode ganhar um meio-termo.

Por enquanto é para acompanhar: funciona só no PostgreSQL 19 beta 4, no ambiente de preview do RDS em Ohio.
