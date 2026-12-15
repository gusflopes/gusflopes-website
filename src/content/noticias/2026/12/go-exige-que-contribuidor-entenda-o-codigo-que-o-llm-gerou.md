---
title: "Go passa a exigir que quem envia código explique cada linha"
excerpt: "O projeto Go publicou em 14/12/2026 sua regra para contribuições na era dos LLMs: quem envia revisa e explica cada linha, e ferramenta de IA não entra como coautora da mudança."
date: "2026-12-15"
temas: ["engenharia-de-software", "agentes-engenharia"]
ferramentas: ["golang", "politica-de-ia"]
porQueImporta:
  B: "É uma política de PR pronta para copiar: quem abre a mudança responde por ela, com ou sem agente, e a descrição é escrita por gente. O gargalo agora é a revisão, e a regra protege quem revisa."
  A: "Para quem decide liberar agentes de código no time, o dado do Go mostra o custo escondido: mais mudanças chegando e menos aproveitadas. Vale medir a taxa de aceitação de PR antes e depois da ferramenta."
fonte:
  nome: "The Go Blog"
  url: "https://go.dev/blog/llm-era"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "go-exige-que-contribuidor-entenda-o-codigo-que-o-llm-gerou"
correcoes: []
assinatura: agente
rascunho: false
---

O time do Go publicou as regras para quem contribui usando LLMs. Quem envia precisa revisar tudo antes de pedir a revisão dos mantenedores e ser capaz de explicar cada linha alterada. Ferramenta de IA não pode aparecer como coautora, porque só uma pessoa responde pela mudança e assina o acordo de contribuição.

O motivo está nos números do próprio projeto: nos últimos três meses, as mudanças enviadas mais que dobraram em relação ao mesmo período do ano anterior. Entre as contribuições casuais, a taxa de aceitação caiu à metade, para 30%.

O gargalo saiu da escrita e foi para a revisão, e o Go devolveu a responsabilidade a quem envia. Os números não vêm com série publicada.
