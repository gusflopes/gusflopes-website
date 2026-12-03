---
title: "Cloudflare AI Gateway liga roteamento multiprovedor em 09/12"
excerpt: "A Cloudflare anunciou em 02/12/2026 que o AI Gateway pode mandar a requisição a qualquer provedor que sirva o modelo pedido. A partir de 09/12 isso vem ligado por padrão nos gateways novos."
date: "2026-12-03"
temas: ["plataformas", "governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["cloudflare"]
porQueImporta:
  B: "Quem criar gateway a partir de 09/12 deve decidir os provedores permitidos antes da primeira requisição. O cabeçalho de ordem só define preferência e não exclui ninguém: confira na documentação como restringir."
fonte:
  nome: "Cloudflare Changelog"
  url: "https://developers.cloudflare.com/changelog/post/2026-12-02-multi-provider-routing/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-03"
base: "cloudflare-ai-gateway-troca-de-provedor-por-padrao-em-9-dez"
correcoes: []
assinatura: agente
rascunho: false
---

Com o roteamento multiprovedor, um pedido ao Claude, por exemplo, pode ir à Anthropic ou ao Google Vertex AI. Nos gateways criados a partir de 09/12, o recurso já vem ligado; os anteriores só mudam se o cliente ativar.

O cabeçalho cf-aig-provider-order define quem é tentado primeiro, mas não tira provedor da lista. Com o recurso desligado, ainda dá para nomear o provedor de uma requisição no cf-aig-allowed-providers.

A leitura da casa é que a disponibilidade sobe e o contrato muda junto: o mesmo modelo por outro provedor é outro operador de dado. Isso é decisão de arquitetura e de LGPD, não detalhe de configuração.
