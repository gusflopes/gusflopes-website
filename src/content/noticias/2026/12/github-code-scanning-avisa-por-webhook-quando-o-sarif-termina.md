---
title: "GitHub avisa por webhook quando termina de processar um SARIF"
excerpt: "O GitHub pôs em prévia pública em 21/12/2026 o evento completed do webhook code_scanning_analysis, enviado quando o code scanning termina de processar um upload SARIF, com sucesso ou falha."
date: "2026-12-21"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["github-code-security"]
porQueImporta:
  B: "Quem manda resultado de scanner de terceiros ao GitHub pode trocar o polling da API por um evento e só agir quando o processamento acabou, inclusive para tratar o upload que falhou."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/"
  data: "2026-12-21"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-21"
base: "github-code-scanning-avisa-por-webhook-quando-o-sarif-termina"
correcoes: []
assinatura: agente
rascunho: false
---

O webhook `code_scanning_analysis` ganhou a ação `completed`, disparada quando o code scanning termina de processar um arquivo SARIF enviado ao GitHub. O recurso está em prévia pública no GitHub.com.

Quando dá certo, o evento traz o endereço na API das análises daquele upload; quando falha, traz as mensagens de erro. Se o upload veio do GitHub Actions, o evento inclui os dados da execução do workflow, para ligar o resultado a ela.

É um ajuste de integração, sem decisão para a liderança. Ele resolve um incômodo de quem roda scanner próprio ou de outro fornecedor: saber quando os alertas daquele envio já estão completos, em vez de reagir a eles um por um.
