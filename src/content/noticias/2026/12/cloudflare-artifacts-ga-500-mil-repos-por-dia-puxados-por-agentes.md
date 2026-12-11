---
title: "Cloudflare Artifacts sai em GA com repositório Git por tarefa de agente"
excerpt: "Em 10/12/2026, a Cloudflare pôs em disponibilidade geral o Artifacts, serviço de repositórios Git sob demanda para plataformas e agentes, inclusive no plano grátis, e disse ter passado de 40 milhões de repositórios."
date: "2026-12-11"
temas: ["agentes-engenharia", "plataformas"]
ferramentas: ["cloudflare", "identidade-de-agentes"]
porQueImporta:
  B: "Em vez de dar ao agente acesso a um repositório grande, cada tarefa ganha o próprio repositório e um token que só abre aquele. É um padrão de isolamento que vale copiar mesmo fora da Cloudflare."
fonte:
  nome: "Cloudflare (blog)"
  url: "https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos/"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "cloudflare-artifacts-ga-500-mil-repos-por-dia-puxados-por-agentes"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare anunciou a disponibilidade geral do Artifacts, serviço que cria repositórios Git sob demanda para plataformas e agentes, para todos os clientes, inclusive os do plano grátis. Segundo a empresa, o serviço já passou de 40 milhões de repositórios, puxado por agentes que abrem um repositório por tarefa.

No desenho da Cloudflare, cada sandbox recebe um token de vida curta preso a um único repositório e a nada mais.

A leitura é de isolamento: o agente trabalha num espaço pequeno, com credencial que não alcança o resto. O número de repositórios é da própria Cloudflare, e o que interessa a quem não usa a plataforma é o padrão, não o volume.
