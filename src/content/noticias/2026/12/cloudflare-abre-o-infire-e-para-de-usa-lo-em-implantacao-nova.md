---
title: "Cloudflare abre o código do Infire e deixa de usá-lo em projeto novo"
excerpt: "A Cloudflare abriu em 11/12/2026 o código do Infire, seu motor de inferência em Rust, como implementação de referência, e disse que ele não será usado em novas implantações do Workers AI."
date: "2026-12-12"
temas: ["engenharia-de-software", "plataformas"]
ferramentas: ["infire", "cloudflare"]
porQueImporta:
  B: "É material de estudo, não peça para adotar: um motor de inferência real, com prefill e decode separados, que a própria dona considera uma geração atrás. Mostra também que manter motor próprio ficou caro até para um provedor grande."
fonte:
  nome: "Cloudflare"
  url: "https://blog.cloudflare.com/open-sourcing-infire/"
  data: "2026-12-11"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-12"
base: "cloudflare-abre-o-infire-e-para-de-usa-lo-em-implantacao-nova"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare abriu o código do Infire, o motor de inferência em Rust que criou para o Workers AI, como implementação de referência. Ele separa as fases de prefill e decode em servidores diferentes e foi testado com o Kimi K2.7 Code.

A própria empresa diz que o Infire está uma geração atrás de outros motores e que não será usado em novas implantações do Workers AI.

A leitura é que até um provedor grande desiste de manter motor de inferência próprio quando o mercado anda nesse ritmo. Os números de desempenho do post vêm de benchmarks internos da Cloudflare.
