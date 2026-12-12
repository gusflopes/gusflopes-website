---
title: "Status do Claude passa a medir uptime por requisição bem-sucedida"
excerpt: "Desde 11/12/2026, a página de status do Claude calcula a disponibilidade pela fração de requisições que dão certo, com números separados por classe de modelo da API, claude.ai e Claude Code."
date: "2026-12-12"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["claude-api", "claude-code"]
porQueImporta:
  B: "O número oficial passa a medir o que a aplicação sente, que é a requisição que falhou, e por classe de modelo. Fica mais fácil comparar o status do fornecedor com o próprio monitoramento."
  A: "A mudança é na página de status, não no contrato. Se a disponibilidade importa para o negócio, a pergunta ao fornecedor continua sendo o SLA por escrito."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog"
  data: "2026-12-11"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-12"
base: "claude-status-mede-uptime-por-requisicao-bem-sucedida"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic mudou a forma de calcular o uptime da página de status do Claude: o número agora é a fração de requisições bem-sucedidas, e sai separado para cada classe de modelo da API, para o claude.ai e para o Claude Code.

A leitura é que a métrica se aproxima do que o cliente percebe. Uma falha que atinge só uma classe de modelo deixa de se diluir numa média geral.

O changelog não traz os números de uptime nem muda o SLA contratual.
