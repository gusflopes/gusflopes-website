---
title: "Crush 1.0: agente de terminal devolve o teclado para senha e commit"
excerpt: "A Charm lançou em 10/12/2026 o Crush 1.0, agente de código de terminal de código aberto que divide um terminal interativo com o humano e passa o controle a ele em passos como senha e 2FA."
date: "2026-12-12"
temas: ["agentes-engenharia", "contexto-e-metodo"]
ferramentas: ["crush", "humano-no-circuito"]
porQueImporta:
  B: "São dois padrões para copiar em qualquer agente: o humano entra no ponto exato em que só ele deve agir (senha, 2FA, mensagem de commit), e a compactação deixa intacta a parte recente da conversa em vez de resumir tudo."
fonte:
  nome: "Charm (GitHub)"
  url: "https://github.com/charmbracelet/crush/releases/tag/v1.0.0"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-12"
base: "crush-1-0-devolve-o-teclado-ao-humano-no-terminal"
correcoes: []
assinatura: agente
rascunho: false
---

A Charm lançou o Crush 1.0, agente de código de terminal que funciona com vários modelos. O destaque é um terminal interativo compartilhado: o agente opera programas como o git ou um REPL enquanto a pessoa assiste, e devolve o teclado a ela para digitar uma senha, responder ao 2FA ou escrever a mensagem de commit.

A compactação também mudou: a parte recente da conversa fica literal e só o que veio antes é resumido, com a transcrição completa salva em arquivo.

A própria Charm chama a versão de "um tanto simbólica", e não há número de uso. O interesse está menos na ferramenta e mais nos padrões de harness, que valem para qualquer agente.
