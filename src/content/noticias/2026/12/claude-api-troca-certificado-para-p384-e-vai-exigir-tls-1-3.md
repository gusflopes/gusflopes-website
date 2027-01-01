---
title: "Claude API troca certificado para P-384 e vai exigir TLS 1.3"
excerpt: "Em 18/12/2026 a Anthropic avisou que os certificados TLS da Claude API, do Console e do claude.ai passam a usar chaves P-384; cliente ou proxy com TLS 1.2 sem P-384 precisa ligar TLS 1.3 ou P-384, e a API vai exigir TLS 1.3 no futuro."
date: "2026-12-19"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["claude-api"]
porQueImporta:
  B: "Quem quebra primeiro é o proxy corporativo que inspeciona TLS e o app que fixa certificado antigo, não o código. Vale um teste de handshake contra a API agora e a revisão dos pins, antes de virar incidente."
  C: "Na empresa com TI enxuta, o ponto a conferir é o firewall ou proxy que fica entre os usuários e o claude.ai: se ele só fala TLS 1.2 sem P-384, o acesso pode falhar."
fonte:
  nome: "Claude (changelog)"
  url: "https://platform.claude.com/docs/en/release-notes/overview"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "claude-api-troca-certificado-para-p384-e-vai-exigir-tls-1-3"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic avisou nas notas de versão que os certificados TLS da Claude API, do Claude Console e do claude.ai estão mudando para chaves P-384. Segundo a empresa, a maioria dos clientes não precisa fazer nada.

Cliente ou proxy que usa TLS 1.2 sem suporte a P-384 precisa ligar TLS 1.3 (o recomendado) ou P-384. Quem fixa os certificados da Anthropic deve revisar os pins. A empresa também avisou que a Claude API vai exigir TLS 1.3 no futuro.

A leitura é que esse tipo de mudança costuma aparecer como erro de conexão sem explicação, em geral num proxy de inspeção ou num app com certificado fixado. Um teste de handshake hoje evita a investigação depois.

Os limites: a nota não traz data para a troca nem para a exigência de TLS 1.3.
