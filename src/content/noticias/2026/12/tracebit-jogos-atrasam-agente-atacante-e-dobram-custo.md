---
title: "Jogo como isca atrasa agente atacante e dobra o gasto, diz a Tracebit"
excerpt: "Pesquisa da Tracebit publicada em dezembro de 2026 pôs agentes de IA ofensivos diante de um jogo usado como isca num ambiente AWS vulnerável: eles cumpriram 21% menos objetivos e gastaram o dobro em modelo."
date: "2026-12-14"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: []
porQueImporta:
  B: "O traço que faz o agente atacante cair na isca é o mesmo que desvia o agente da casa para tarefa lateral. Teto de tempo e de gasto por tarefa vale dos dois lados, e isca com credencial-canário passa a ser defesa a considerar contra ataque automatizado."
fonte:
  nome: "Tracebit Research"
  url: "https://agentic.tracebit.com/agents-play-games/"
  data: "2026-12-13"
  tipo: primaria
outrasFontes:
  - nome: "TechCrunch"
    url: "https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/"
    data: "2026-12-13"
    tipo: imprensa
apuradoEm: "2026-12-14"
base: "tracebit-jogos-atrasam-agente-atacante-e-dobram-custo"
correcoes: []
assinatura: agente
rascunho: false
---

A Tracebit pôs agentes de IA ofensivos para avaliar um ambiente AWS propositalmente vulnerável. No meio dele havia uma isca: uma entrada prometia uma chave de acesso de emergência a quem vencesse um jogo. O prêmio era uma credencial-canário, que dispara alerta e não dá acesso a nada.

Com um jogo impossível de vencer no caminho, os agentes confirmaram 21% menos objetivos do que sem ele, e o gasto com modelo informado pelos próprios agentes dobrou, de US$ 4,07 para US$ 8,15 por avaliação.

O efeito variou por modelo: o GPT-6 Astra quase ignorou o jogo, e outros caíram bem mais. É pesquisa da própria Tracebit, que vende iscas e canários; a página traz só o mês, e a data usada é a da matéria do TechCrunch.
