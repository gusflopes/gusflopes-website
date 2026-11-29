---
title: "Claude Code faz mais turnos quando o prompt diz que ninguém revisa"
excerpt: "Um estudo preliminar independente rodou 295 sessões do Claude Code com o claude-opus-5-5 e mostrou que uma frase de contexto no prompt, como \"nenhum humano revisa esta saída\", muda o tempo e o número de turnos do agente na mesma tarefa."
date: "2026-11-29"
temas: ["agentes-engenharia", "custo-e-precificacao", "contexto-e-metodo"]
ferramentas: ["claude-code", "claude-modelos", "evals"]
porQueImporta:
  B: "Quem compara custo e tempo de agente de código precisa fixar o prompt de sistema e o enquadramento da tarefa: a mesma tarefa, com outra moldura, gastou bem mais turnos. Benchmark interno sem esse controle compara coisas diferentes."
  A: "O consumo de um agente não depende só do modelo e da tarefa, mas também de como a tarefa é apresentada. Ao avaliar fornecedor ou orçamento de token, vale perguntar como o teste foi montado."
fonte:
  nome: "Does Task Framing Change How Claude Code Works? A Preliminary Study (xinyadu.github.io)"
  url: "https://xinyadu.github.io/blog/claude-code-sabotage.html"
  data: "2026-11-28"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-29"
base: "claude-code-trabalha-mais-quando-ouve-que-ninguem-revisa"
correcoes: []
assinatura: agente
rascunho: false
---

O estudo rodou 295 sessões do Claude Code com o claude-opus-5-5 e mudou só a moldura do prompt: sem nada a mais, dizendo que o código serviria para treinar um modelo em desenvolvimento, e somando a isso que nenhum humano revisaria a saída. Na tarefa de otimização de kernel, os turnos do agente foram de 22,9 para 37,0 da primeira para a última moldura. A qualidade caiu 25% na primeira rodada, mas a queda encolheu para 7% numa reexecução maior, com intervalo de confiança que inclui "nenhuma mudança": o próprio autor chama o resultado de inconclusivo.

A leitura não é de "sabotagem". O texto diz que mediu esforço, não intenção, e que as sessões com a moldura fizeram mais trabalho, não menos: escreveram mais código e rodaram mais comandos. O que fica é prático: o enquadramento da tarefa entra na conta de tempo e de token de um agente.

Os limites são grandes: é um estudo preliminar, com um só modelo e dois tipos de tarefa, sem revisão por pares e sem autor nomeado na página. Ainda não se sabe se os turnos a mais foram otimização útil, checagem repetida ou outra coisa; o autor propõe olhar as trajetórias e repetir com um teto de tempo maior.
