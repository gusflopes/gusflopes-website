---
title: "Copilot testa chamada de ferramenta por programa, desligada por padrão"
excerpt: "Em 10/12/2026, o GitHub abriu em preview pública, desligada por padrão, a chamada de ferramenta programática no Copilot: o modelo escreve um programa curto em JavaScript que encadeia as chamadas e devolve só o resultado."
date: "2026-12-11"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["github-copilot"]
porQueImporta:
  B: "Em tarefa previsível, o encadeamento de ferramentas sai das idas e vindas ao modelo e vira código, e só o resultado volta ao contexto. Vale ligar num fluxo conhecido e comparar o consumo antes de usar em geral."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "copilot-chamada-de-ferramenta-por-programa-em-preview"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub abriu em preview pública a chamada de ferramenta programática no Copilot. Em vez de voltar ao modelo depois de cada chamada, o modelo escreve um programa curto em JavaScript que encadeia chamadas dependentes, percorre listas e filtra saídas grandes antes de devolver o resultado. O recurso vale para todos os planos, mas vem desligado e precisa ser ativado no CLI, no app, no VS Code ou no SDK.

O programa roda num ambiente JavaScript restrito do próprio Copilot, e cada chamada que ele faz continua passando pelas permissões, pelos hooks e pelo sandbox já configurados.

É o mesmo movimento de tirar lógica do prompt e pôr em código para ganhar repetição e gastar menos contexto. O GitHub não publicou número de economia, então o ganho real depende de medir no próprio fluxo.
