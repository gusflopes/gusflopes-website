---
title: "Google põe um juiz em cada chamada de ferramenta do agente"
excerpt: "O Google publicou em 23/11/2026 as semantic governance policies, em preview no Agent Gateway: um modelo-juiz confere se o usuário pediu cada ação do agente. No teste do Google, o sucesso de ataques caiu de 48,7% para 0,9%."
date: "2026-12-01"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["identidade-de-agentes", "gemini-modelos"]
porQueImporta:
  B: "É um padrão de controle com custo e benefício medidos, que se replica em qualquer gateway: antes de executar, um juiz compara a chamada com o pedido do usuário. O roteiro é o mesmo de outras políticas: rodar em modo de teste, ler os veredictos nos logs e só depois bloquear."
  A: "O número é bom, mas veio de ataques fixos, não adaptados à defesa; o próprio Google cita um teste do NIST em que ataque adaptado elevou o sucesso de 11% para 81%. Serve como camada, não como garantia."
fonte:
  nome: "Google Developers Blog"
  url: "https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/"
  data: "2026-11-23"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "google-semantic-governance-juiz-por-chamada-de-ferramenta"
correcoes: []
assinatura: agente
rascunho: false
---

O Google publicou as semantic governance policies, em preview na Gemini platform para agentes atrás do Agent Gateway. Antes de cada chamada de ferramenta, um modelo-juiz compara a ação proposta com as políticas escritas em linguagem natural e com o que o usuário de fato pediu. O alvo é a injeção indireta de prompt, em que instruções escondidas num documento ou resposta de ferramenta desviam o agente.

No teste do Google com o benchmark AgentDojo, o sucesso dos ataques caiu de 48,7% para 0,9%, e a utilidade nas tarefas sem ataque caiu 2,6 pontos percentuais.

A leitura é que o controle saiu do prompt do agente e foi para uma etapa separada, com custo medido. O próprio post registra os limites: os ataques do teste não foram adaptados à defesa, o juiz também pode ser manipulado, e a manipulação só de texto, sem chamada de ferramenta, fica fora do alcance.

O post não informa preço nem data de disponibilidade geral.
