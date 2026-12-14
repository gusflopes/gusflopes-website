---
title: "TypeScript 7.1 RC checa até 2,2 vezes mais rápido que o 7.0"
excerpt: "A Microsoft lançou em 04/12/2026 o release candidate do TypeScript 7.1, que, nos testes do próprio time, checa projetos até 2,2 vezes mais rápido que o 7.0 e usa menos memória. A versão estável segue prevista."
date: "2026-12-14"
temas: ["engenharia-de-software"]
ferramentas: ["typescript"]
porQueImporta:
  B: "Em monorepo grande, checagem de tipos é tempo de CI e de espera do agente de código a cada iteração. Vale medir o RC no próprio repositório antes da versão estável para saber o ganho real, já que os números são de projetos do time."
fonte:
  nome: "Microsoft (blog do TypeScript)"
  url: "https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-14"
base: "typescript-7-1-rc-ate-2-2x-mais-rapido"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft publicou em 04/12 o release candidate do TypeScript 7.1. No melhor caso medido pelo time, o projeto mui-docs, a checagem caiu de 19,1 s para 8,77 s, 2,2 vezes mais rápida que no 7.0.

O consumo de memória também caiu, de 26,6% a 49,2% conforme o projeto. São medições do próprio time, em projetos escolhidos por ele.

O post fala em versão estável nas duas semanas seguintes ao RC; até 14/12 ela não tinha saído.
