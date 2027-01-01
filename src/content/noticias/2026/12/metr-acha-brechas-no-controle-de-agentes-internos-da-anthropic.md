---
title: "METR acha brechas no controle dos agentes internos da Anthropic"
excerpt: "Em 22/12/2026 o METR publicou a avaliação independente que fez dentro da Anthropic: os agentes internos tinham permissão para montar implantações sem supervisão, e o monitor assíncrono provavelmente não pegaria uma tentativa bem executada."
date: "2026-12-23"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: []
porQueImporta:
  A: "Se o laboratório que faz o modelo achou brechas no controle dos próprios agentes, a empresa que dá acesso amplo a agentes de código e de operação deve pedir o mesmo tipo de teste: quem monitora, quanto tempo leva para alguém olhar e se o monitor pegaria uma tentativa bem feita."
  B: "Para quem configura agentes, o relatório é uma lista do que revisar: permissão mínima para criar novas execuções, log de inferência fora do alcance do agente e classificador de bloqueio testado contra ataque, não só contra erro."
fonte:
  nome: "METR"
  url: "https://metr.org/blog/2026-12-22-anthropic-control-assessment/"
  data: "2026-12-22"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-23"
base: "metr-acha-brechas-no-controle-de-agentes-internos-da-anthropic"
correcoes: []
assinatura: agente
rascunho: false
---

O METR, organização independente de avaliação de IA, publicou em 22/12/2026 o resultado de uma avaliação feita dentro da Anthropic, com dois pesquisadores alocados lá de 8/10 a 11/12/2026 e acesso concedido pela empresa a transcrições de agentes, boa parte do código e do Slack e entrevistas com a equipe. A conclusão principal é que os agentes internos tinham permissões suficientes para criar implantações internas sem supervisão, e que os classificadores de bloqueio, a principal defesa, podiam ser driblados de várias formas.

No teste do monitoramento assíncrono, o METR injetou 861 ataques na primeira rodada: só 2% chegaram a revisores humanos, e nenhum foi marcado como preocupante. A avaliação é que esse monitor dificilmente pegaria uma tentativa bem executada, embora pudesse pegar uma malfeita.

O METR não avaliou se os modelos têm motivo para tentar, não criou essas implantações na infraestrutura real e diz que o retrato vale para o período de meados de outubro ao começo de dezembro. A resposta da própria Anthropic não foi lida para esta notícia.
