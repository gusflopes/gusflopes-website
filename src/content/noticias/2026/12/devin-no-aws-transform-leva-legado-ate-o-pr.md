---
title: "Devin entra no AWS Transform e entrega a modernização em pull requests"
excerpt: "A Cognition lançou em 02/12/2026 o Devin no AWS Transform: ele propõe um plano no chat da modernização, espera a aprovação e entrega pull requests com diff, testes e capturas de tela."
date: "2026-12-03"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["devin", "aws-transform", "humano-no-circuito"]
porQueImporta:
  B: "Antes de conectar o repositório, responda em que máquina o código roda: o Devin edita e testa na nuvem dele. Exija no seu fluxo a mesma evidência por PR, com qualquer agente."
fonte:
  nome: "Cognition (Devin)"
  url: "https://devin.ai/blog/devin-in-aws-transform"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "Amazon Press Center"
    url: "https://press.aboutamazon.com/aws/2026/12/cognition-launches-devin-in-aws-transform-to-help-enterprises-modernize-more-software-at-scale"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "devin-no-aws-transform-leva-legado-ate-o-pr"
correcoes: []
assinatura: agente
rascunho: false
---

Depois que o AWS Transform moderniza o código, o Devin assume o trecho até a produção. Cada pull request vira uma tarefa de revisão, com diff, status do CI e resultado dos testes.

O merge acontece no controle de versão do cliente, e o deploy é autorizado à parte. O orquestrador roda na conta AWS do cliente, mas o código é editado e testado na máquina em nuvem do Devin, que não recebe credencial da AWS.

A leitura é que modernizar o código não é pôr em produção, e o agente está sendo vendido justamente para esse intervalo. Plano aprovado e evidência por PR são o que torna a entrega revisável. As fontes não informam preço nem as regiões da integração.
