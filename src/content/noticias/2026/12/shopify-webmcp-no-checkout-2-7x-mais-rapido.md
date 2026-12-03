---
title: "Shopify mede WebMCP no checkout 2,7 vezes mais rápido que navegador"
excerpt: "Em texto de 01/12/2026, a Shopify diz que o WebMCP no checkout foi 2,7 vezes mais rápido e 58% mais barato que a automação de navegador, em benchmark próprio."
date: "2026-12-03"
temas: ["contexto-e-metodo", "agentes-negocio"]
ferramentas: ["webmcp", "shopify", "agente-no-navegador"]
porQueImporta:
  B: "Se agente já visita o seu site, comece por uma ferramenta declarada na página para a tarefa mais comum e meça contra o agente que clica na tela."
  C: "Quem usa loja pronta pode perguntar à plataforma se ela já oferece ferramentas a agentes e quem confirma a compra no fim."
fonte:
  nome: "Shopify Engineering"
  url: "https://shopify.engineering/webmcp"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-03"
base: "shopify-webmcp-no-checkout-2-7x-mais-rapido"
correcoes: []
assinatura: agente
rascunho: false
---

No WebMCP, a própria página registra ferramentas que o agente chama direto, em vez de olhar a tela e adivinhar onde clicar. No teste da Shopify, foram 60 tentativas concluídas em 60, contra 56 em 60 da automação de navegador.

No checkout, a confirmação do pedido continua com o comprador.

A leitura é que site que oferece contrato ao agente custa menos e erra menos que site que só oferece tela. O número é da própria Shopify, com amostra pequena, e o post não detalha o método. Segundo a empresa, no Chrome e no Edge o recurso ainda está em fase de teste (origin trial).
