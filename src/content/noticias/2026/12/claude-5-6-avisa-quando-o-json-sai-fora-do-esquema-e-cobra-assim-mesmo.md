---
title: "Claude 5.6 avisa quando o JSON sai fora do esquema, e cobra a resposta"
excerpt: "Nas notas de versão de 21/12/2026, a Anthropic avisa que, em casos raros, a saída estruturada dos modelos posteriores ao Claude 5.5 pode não seguir o esquema pedido. A API devolve um stop_reason próprio, e a resposta é cobrada."
date: "2026-12-24"
temas: ["agentes-engenharia", "contexto-e-metodo", "modelos"]
ferramentas: ["claude-api", "claude-modelos", "camada-deterministica"]
porQueImporta:
  B: "Quem vai do Claude 5.5 para o 5.6 precisa conferir o stop_reason antes de ler o JSON ou rodar uma ferramenta. Falta também decidir no código quem repete o pedido e para quem vai o caso que falha duas vezes."
fonte:
  nome: "Anthropic (notas de versão da Claude Platform)"
  url: "https://platform.claude.com/docs/en/release-notes/overview"
  data: "2026-12-21"
  tipo: primaria
outrasFontes:
  - nome: "Notebookcheck"
    url: "https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html"
    data: "2026-12-22"
    tipo: imprensa
apuradoEm: "2026-12-24"
base: "claude-5-6-avisa-quando-o-json-sai-fora-do-esquema-e-cobra-assim-mesmo"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic incluiu nas notas de versão de 21/12/2026, junto com o lançamento do Opus 5.6 e do Sonnet 5.6, um aviso para quem usa saída estruturada ou ferramenta em modo estrito: em casos raros, nos modelos posteriores ao Claude 5.5, a resposta pode não bater com o esquema e parar com o motivo `schema_enforcement_failed`. Segundo a [página de solução de problemas](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting), lida em 24/12, a API responde com status 200 e cobra a resposta, e o SDK não repete o pedido sozinho.

Na prática, status 200 deixa de bastar como sinal de resposta válida. A orientação da empresa é descartar a resposta que falhou, repetir o pedido a partir do próprio código e, se falhar de novo, registrar ou mandar para uma pessoa. A conferência fica no software, que é o lugar dela.

Parte da imprensa escreveu que a garantia de JSON acabou. A documentação fala em casos raros e não publica a taxa de falha, então vale medir no próprio uso antes de migrar.
