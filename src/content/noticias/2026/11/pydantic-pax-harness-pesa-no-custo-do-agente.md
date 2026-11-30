---
title: "Pydantic lança o Pax e diz que o harness pesa no custo do agente"
excerpt: "A Pydantic lançou em beta, em 25/11/2026, o Pax, agente de código de terminal feito sobre o Pydantic AI Harness. No benchmark da própria empresa, com o mesmo modelo, o Pax custou bem menos que o Codex por rodada."
date: "2026-11-30"
temas: ["agentes-engenharia", "custo-e-precificacao"]
ferramentas: ["pydantic-ai", "codex", "claude-code"]
porQueImporta:
  B: "Se o harness muda o custo por tarefa tanto quanto o modelo, a comparação de agentes de código precisa fixar um e variar o outro. Vale medir custo por tarefa no próprio repositório antes de trocar de ferramenta ou de modelo, e não decidir pelo número de um fornecedor."
fonte:
  nome: "Pydantic"
  url: "https://pydantic.dev/articles/pax-harness-beta"
  data: "2026-11-25"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "pydantic-pax-harness-pesa-no-custo-do-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A Pydantic colocou em beta o Pax, agente de código para o terminal construído sobre o Pydantic AI Harness, o SDK da empresa para montar agentes. No Pax tudo é plugin, e ele pode rodar um agente próprio feito em Pydantic AI no lugar do padrão.

O anúncio vem com um benchmark da própria Pydantic, o SWE81, de 81 tarefas. Com o GPT-6.2 Sol, a empresa diz que o Pax fez 64,7 pontos a US$ 9,21 por rodada, contra 60,1 a US$ 21,05 do Codex. Com o Claude Opus 5.5, a diferença quase some: 61,2 a US$ 24,61, contra 60,4 a US$ 25,10 do Claude Code.

A leitura que interessa não é qual ferramenta ganhou, e sim que, no mesmo modelo, a camada em volta dele (como lê arquivos, quantas vezes chama o modelo, quanto contexto manda) pode mudar o custo por tarefa mais do que a nota. No Opus, quase não mudou; no Sol, o custo caiu para menos da metade.

Os limites são grandes: o benchmark é do fornecedor, os números vêm de uma rodada única em novembro, o Pax rodou o Sol no modo de autonomia máxima e, com o corretor padrão, todas as notas caem. A Pydantic promete a metodologia completa e novas rodadas só no lançamento da versão 1.0. Pax e Harness estão em beta.
