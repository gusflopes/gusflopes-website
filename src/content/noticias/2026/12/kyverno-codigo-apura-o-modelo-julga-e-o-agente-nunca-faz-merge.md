---
title: "Kyverno monta assistente em que o código apura e o agente não faz merge"
excerpt: "O blog da CNCF contou em 23/12/2026 como o Kyverno criou um assistente para quem mantém o projeto: um motor determinístico levanta os fatos antes de o modelo ler qualquer linha, e o merge é barrado fora do agente."
date: "2026-12-24"
temas: ["agentes-engenharia", "contexto-e-metodo", "governanca-e-seguranca"]
ferramentas: ["camada-deterministica", "nvidia-openshell", "kubernetes"]
porQueImporta:
  B: "É um desenho para copiar em time com mais pull requests do que gente para revisar: calcule dependência, conflito e ordem de merge em código, entregue isso pronto ao modelo e ponha a proibição no proxy, não no prompt."
fonte:
  nome: "CNCF (blog, relato de Suhaani Agarwal)"
  url: "https://www.cncf.io/blog/2026/12/23/fighting-maintainer-fatigue-in-kyverno-automation-first-ai-second-and-an-openshell-sandbox-around-it-all/"
  data: "2026-12-23"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-24"
base: "kyverno-codigo-apura-o-modelo-julga-e-o-agente-nunca-faz-merge"
correcoes: []
assinatura: agente
rascunho: false
---

O Kyverno, motor de políticas da CNCF, tinha 333 pull requests abertos quando a autora do projeto escreveu o relato publicado em 23/12/2026. Para ajudar os mantenedores a decidir o que revisar primeiro, ela montou um assistente em que um motor determinístico calcula o que cada mudança toca, onde uma colide com a outra e em que ordem podem entrar. Só depois o modelo opina, e a pessoa decide.

O limite também fica fora do modelo. O agente roda num sandbox OpenShell, e o proxy recusa o merge mesmo que ele tente. Se um comentário malicioso numa issue enganar o modelo, a regra continua valendo, porque não depende dele.

O relato é de quem construiu a ferramenta e ainda não traz medida de tempo poupado nem de acerto das recomendações. O código está aberto, no repositório kyverno/assistant.
