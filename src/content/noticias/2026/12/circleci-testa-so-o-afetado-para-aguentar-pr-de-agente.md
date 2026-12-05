---
title: "CircleCI testa só o que o PR afeta para aguentar o volume de agentes"
excerpt: "A CircleCI ampliou em 19/11/2026 o Smarter Testing, que roda só os testes afetados pela mudança e ajusta o número de máquinas por execução; agentes de código podem rodar esses testes localmente antes do push."
date: "2026-12-05"
temas: ["engenharia-de-software", "agentes-engenharia"]
ferramentas: ["circleci"]
porQueImporta:
  B: "Com agente abrindo mais PRs, rodar a suíte inteira a cada commit vira custo. Seleção por impacto é a resposta mais direta; vale medir quanto da suíte o time roda hoje sem necessidade."
fonte:
  nome: "CircleCI (comunicado via SD Times)"
  url: "https://sdtimes.com/software-testing/circleci-expands-smarter-testing-to-power-independent-validation-for-ai-driven-development/"
  data: "2026-11-19"
  tipo: primaria
outrasFontes:
  - nome: "InfoQ"
    url: "https://www.infoq.com/news/2026/12/circleci-ai-testing/"
    data: "2026-12-04"
    tipo: imprensa
apuradoEm: "2026-12-05"
base: "circleci-testa-so-o-afetado-para-aguentar-pr-de-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A CircleCI ampliou o Smarter Testing com seleção de testes por análise de impacto, que roda só os testes afetados pela mudança, e com paralelismo dinâmico, que ajusta o número de máquinas de cada execução. Desenvolvedores e agentes de código podem rodar os testes afetados localmente antes do push.

No comunicado, a Kustomer diz que o custo de rodar os testes caiu um quarto, e a Medallion conta que o volume de pull requests subiu 10 vezes e a suíte de testes cresceu 2,5 vezes.

A leitura é que o gargalo do código feito por agente está passando da escrita para a validação: mais PRs pedem testes mais seletivos, ou a conta de CI acompanha o volume.

Os números são de clientes citados pelo próprio fornecedor, sem método publicado.
