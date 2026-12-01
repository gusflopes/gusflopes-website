---
title: "AWS Project C2 usa prova formal para achar bugs que modelos não veem"
excerpt: "A AWS apresentou em 30/11/2026 o Project C2, que combina agentes de IA com raciocínio automatizado para achar bugs, reproduzi-los em teste e propor a correção. Segundo a AWS, foram mais de 800 bugs em 22 projetos open source."
date: "2026-12-01"
temas: ["engenharia-de-software", "agentes-engenharia"]
ferramentas: ["aws-project-c2", "camada-deterministica"]
porQueImporta:
  B: "É a direção para revisar código gerado por IA: em vez de outro modelo opinando sobre o código, uma prova formal confere se o sistema faz o que a documentação diz. Por enquanto é acesso limitado; o que dá para levar já é o critério: bug só conta com teste que o reproduz."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "aws-project-c2-800-bugs-em-22-projetos"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS apresentou o Project C2, que junta agentes de IA e raciocínio automatizado, a parte da computação que usa lógica matemática para provar ou refutar o comportamento de um sistema. O C2 lê o código e a documentação, deduz o que o sistema deveria fazer e tenta provar que ele faz. Quando acha uma divergência confirmada, gera um teste que reproduz o bug, classifica a gravidade e propõe uma correção testada.

Segundo a AWS, o método achou mais de 800 bugs em 22 projetos open source populares, com as correções enviadas aos mantenedores. O acesso está aberto a um número limitado de clientes, por inscrição.

A leitura é a da tese "IA conversa, software calcula" aplicada à qualidade: o modelo propõe, mas quem dá a palavra final é uma verificação determinística. Com o volume de código gerado por agente crescendo, a revisão por outro modelo tende a repetir os mesmos pontos cegos; a prova formal muda o tipo de garantia.

Os números são da própria AWS e não há preço nem data de disponibilidade geral.
