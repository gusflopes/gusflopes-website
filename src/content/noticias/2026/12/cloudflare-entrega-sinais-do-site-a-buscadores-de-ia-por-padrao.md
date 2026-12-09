---
title: "Cloudflare passa sinais dos sites a buscadores de IA por padrão"
excerpt: "Desde 08/12/2026, sites novos na Cloudflare entram com o 'Share site and page insights' ligado, que repassa metadados das páginas a serviços de busca e de IA; os sites existentes entram em 15/01/2027."
date: "2026-12-09"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["cloudflare"]
porQueImporta:
  C: "Quem tem site na Cloudflare tem até 15/01/2027 para decidir se os metadados das páginas vão para buscadores e serviços de IA. É uma pergunta para fazer ao prestador do site agora, não depois."
  A: "É uma configuração ligada por padrão que mexe em como a marca aparece em busca por IA. Alguém na empresa precisa ser o dono dessa decisão."
fonte:
  nome: "Cloudflare (blog)"
  url: "https://blog.cloudflare.com/ai-discovery/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "cloudflare-entrega-sinais-do-site-a-buscadores-de-ia-por-padrao"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare criou a configuração "Share site and page insights", que repassa a serviços de busca e de IA sinais sobre as páginas de um site: se existem, se carregam, se mudaram e o interesse agregado. O conteúdo da página não vai junto, e nada identifica o visitante.

Os sites novos entram com a opção ligada desde o cadastro, a partir de 08/12/2026. Os sites existentes, de todos os planos, começam a enviar os sinais em 15/01/2027; quem desligar antes disso não compartilha nada.

A leitura é que a indexação por IA virou padrão de fábrica na infraestrutura do site. A decisão de participar ou não continua com o dono do site, mas agora com prazo.
