---
title: "OpenAI chega ao 2º milhão de PRs em seis meses e refaz o git"
excerpt: "Na QCon AI New York 2026, Jason Zhou, da OpenAI, contou que o segundo milhão de pull requests da empresa veio em cerca de seis meses, contra seis anos do primeiro, e que o tráfego de agentes obrigou a refazer o controle de versão."
date: "2026-12-20"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["codex", "humano-no-circuito"]
porQueImporta:
  B: "Com agente escrevendo código, a fila trava depois dele: revisão, merge, teste e deploy. Antes de ampliar o uso, vale medir a taxa de sucesso de merge e o tempo de revisão, porque é ali que o volume novo aparece primeiro."
  A: "Comprar mais agente não acelera a entrega se o resto da esteira não acompanha. A pergunta para o time é onde o trabalho espera hoje e quem responde quando algo que passou sem humano quebrar."
fonte:
  nome: "InfoQ"
  url: "https://www.infoq.com/news/2026/12/openai-software-factory/"
  data: "2026-12-19"
  tipo: imprensa
outrasFontes: []
apuradoEm: "2026-12-20"
base: "openai-segundo-milhao-de-prs-em-6-meses-e-git-refeito-para-agentes"
correcoes: []
assinatura: agente
rascunho: false
---

Na QCon AI New York 2026, Jason Zhou, da OpenAI, contou que a empresa levou cerca de seis anos para chegar ao primeiro milhão de pull requests e cerca de seis meses para chegar ao segundo. O relato é da InfoQ, publicado em 19/12; os números são da própria OpenAI, ditos no palco.

Segundo Zhou, o tráfego gerado por agentes derrubou a taxa de sucesso de merge para menos de 90%, e um time pequeno refez o controle de versão da empresa em dez semanas para dar conta do volume.

A leitura é que o gargalo saiu do código: quando o agente escreve mais, quem sofre é a revisão, o servidor git e a esteira de testes. O próprio Zhou admitiu exagero nas lições que tirou disso, e o vídeo da palestra ainda não foi publicado, então o caso vale como sinal de onde olhar, não como receita.
