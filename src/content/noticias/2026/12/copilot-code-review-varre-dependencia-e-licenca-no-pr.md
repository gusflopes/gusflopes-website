---
title: "Revisão do Copilot passa a checar dependência e licença no PR"
excerpt: "O GitHub pôs em preview pública em 03/12/2026 duas varreduras no Copilot code review: dependência com vulnerabilidade conhecida e licença fora de uma lista padrão, ambas desligadas por padrão."
date: "2026-12-04"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["github-copilot", "github-code-security"]
porQueImporta:
  B: "Onde não há análise de dependências no PR, ligar a varredura é um ganho rápido. Onde já há, compare antes: a checagem consome crédito de IA à parte e ignora a política de licenças da empresa."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "copilot-code-review-varre-dependencia-e-licenca-no-pr"
correcoes: []
assinatura: agente
rascunho: false
---

O Copilot code review ganhou duas varreduras em preview pública, desligadas por padrão. A primeira confere dependência nova ou atualizada no PR contra os alertas revisados da GitHub Advisory Database e comenta com a severidade e a primeira versão corrigida; alertas de baixa severidade não aparecem.

A segunda compara a licença do pacote com uma lista embutida de licenças abertas comuns. Ela não usa a política de licenças definida pela empresa. As duas somam crédito de IA ao que a revisão já consome.

A leitura é que a revisão por IA entra no terreno das ferramentas de análise de composição de software, mas como complemento. Para quem tem regra de licença própria, a lista padrão pode deixar passar o que a empresa proíbe ou barrar o que ela aceita.
