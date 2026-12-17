---
title: "JetBrains: revisor de outro fornecedor faz agente resolver mais"
excerpt: "A JetBrains Research publicou em 16/12/2026 um estudo com cerca de 200 tarefas: a revisão de código por modelo de outro fornecedor elevou a resolução em 11,3 pontos, contra 8,8 com revisor do mesmo fornecedor."
date: "2026-12-17"
temas: ["engenharia-de-software", "contexto-e-metodo"]
ferramentas: ["evals", "claude-modelos", "gpt"]
porQueImporta:
  B: "É um teste barato de fazer no próprio repositório: o agente que revisa ser de outro fornecedor que o agente que escreve. O ganho medido é pequeno e incerto, então vale medir no seu código antes de mudar o fluxo."
  A: "Mais um argumento para não amarrar todo o desenvolvimento a um único laboratório: o segundo fornecedor pode ser o revisor."
fonte:
  nome: "JetBrains Research"
  url: "https://blog.jetbrains.com/research/2026/12/multi-code-review/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-17"
base: "jetbrains-revisao-por-modelo-de-outro-fornecedor-resolve-mais-tarefas"
correcoes: []
assinatura: agente
rascunho: false
---

A JetBrains Research testou, em cerca de 200 tarefas tiradas de repositórios internos, o que acontece quando um agente de código recebe revisão de outro modelo antes de entregar. Os autores e revisores eram modelos da Anthropic e da OpenAI.

Com revisor de outro fornecedor, a taxa de tarefas resolvidas subiu 11,3 pontos; com revisor do mesmo fornecedor, 8,8 pontos. Entre os dois modelos mais fortes, a diferença foi maior: 11,1 contra 6,3 pontos.

O limite está no método: o benchmark é privado, um oráculo decide quais comentários do revisor são aplicados, e o intervalo de confiança da diferença com os quatro modelos encosta no zero. É indício, não regra; o próprio teste é simples de repetir em casa.
