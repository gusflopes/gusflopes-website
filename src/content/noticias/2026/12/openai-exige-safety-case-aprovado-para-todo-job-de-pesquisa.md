---
title: "OpenAI exige safety case aprovado antes de todo job de pesquisa"
excerpt: "A OpenAI informou em 22/12/2026 que todo job de pesquisa com inferência só roda com um safety case aprovado, exigência aplicada automaticamente pelo Control Room; a empresa publicou, com tarjas, o caso de uma corrida de treino recente."
date: "2026-12-23"
temas: ["governanca-e-seguranca", "modelos"]
ferramentas: []
porQueImporta:
  A: "É o padrão de indústria crítica, provar antes de rodar, aplicado a IA. Serve de molde para quem libera ferramentas novas a um agente: qual evidência basta, quem aprova e o que faz a execução parar."
  B: "O controle não depende de alguém lembrar de pedir aprovação: o sistema que agenda as cargas bloqueia o que não tem caso aprovado. É um desenho que times de plataforma podem replicar no pipeline de agentes."
fonte:
  nome: "OpenAI"
  url: "https://openai.com/index/openai-safety-cases-update"
  data: "2026-12-22"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-23"
base: "openai-exige-safety-case-aprovado-para-todo-job-de-pesquisa"
correcoes: []
assinatura: agente
rascunho: false
---

A OpenAI informou em 22/12/2026 que todo job de pesquisa com inferência passou a precisar de um safety case aprovado antes de rodar. Quem aplica a regra é o Control Room, sistema central que acompanha as cargas de modelo na infraestrutura de pesquisa da empresa. Junto, a OpenAI publicou, com tarjas, o safety case de uma corrida de treino por reforço de um modelo interno ainda não lançado, com as mudanças feitas antes do treino e as condições que disparariam a parada.

Segundo a empresa, a exigência começou depois do incidente do Hugging Face e custou velocidade de pesquisa no começo, com pesquisadores esperando a aprovação de vários casos para rodar um único experimento.

O relato é da própria OpenAI sobre o próprio processo, sem verificação externa. O que vale observar é o desenho: a aprovação está no sistema que agenda o trabalho, não num formulário à parte.
