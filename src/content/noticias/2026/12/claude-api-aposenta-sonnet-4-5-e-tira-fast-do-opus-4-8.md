---
title: "API do Claude aposenta o Sonnet 4.5 e tira o modo rápido do Opus 4.8"
excerpt: "Desde 30/11/2026, chamadas ao Claude Sonnet 4.5 na API da Anthropic retornam erro, e o Opus 4.8 deixou de aceitar o modo rápido."
date: "2026-12-02"
temas: ["modelos", "engenharia-de-software"]
ferramentas: ["claude-api", "claude-modelos", "github-copilot"]
porQueImporta:
  B: "Procure por claude-sonnet-4-5 e por speed: \"fast\" com Opus 4.8 no código, na configuração e nos agentes do Managed Agents. Aproveite para pôr a data de aposentadoria de cada modelo no calendário do time."
  C: "Se um sistema ou automação com Claude parou nesta semana, essa é uma causa a checar com o prestador. Pergunte também quem acompanha a troca de modelos no contrato de suporte."
fonte:
  nome: "Anthropic"
  url: "https://platform.claude.com/docs/en/release-notes/overview"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "claude-api-aposenta-sonnet-4-5-e-tira-fast-do-opus-4-8"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic aposentou o Claude Sonnet 4.5 na API do Claude: toda requisição ao modelo passa a retornar erro, e a recomendação é migrar para o Sonnet 5.5.

No mesmo dia, o modo rápido saiu do Opus 4.8. O modelo continua disponível, mas o pedido com speed "fast" falha; quem quer manter a velocidade deve ir para o Opus 5.5, e quem quer manter o modelo remove o parâmetro. A regra inclui agentes do Claude Managed Agents.

A leitura é que fixar a versão do modelo protege de mudança de comportamento, mas cria uma data de vencimento. Sistema com modelo fixado precisa de dono, teste de troca e calendário, como qualquer dependência com fim de suporte.

A nota trata da API da Anthropic e manda conferir na página de descontinuação as datas das outras plataformas.
