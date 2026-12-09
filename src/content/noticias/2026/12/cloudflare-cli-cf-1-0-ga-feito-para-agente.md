---
title: "Cloudflare põe o CLI cf 1.0 em GA, com saída em JSON e dry-run"
excerpt: "Em 08/12/2026, a Cloudflare tornou geral o CLI cf 1.0, agora o padrão recomendado para todos os projetos, com comandos gerados do schema da API, saída em JSON e prévia de cada requisição."
date: "2026-12-09"
temas: ["engenharia-de-software", "contexto-e-metodo"]
ferramentas: ["cloudflare"]
porQueImporta:
  B: "Um CLI que responde em JSON e mostra a requisição antes de enviar é o que um agente consegue operar sem adivinhar. Vale migrar scripts e pipelines e usar o mesmo desenho nas ferramentas internas do time."
  C: "Quem tem projeto na Cloudflare ganha um caminho de migração do Wrangler com prévia antes de mudar. Convém pedir ao prestador o plano e o teste com o dry-run."
fonte:
  nome: "Cloudflare (changelog)"
  url: "https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "cloudflare-cli-cf-1-0-ga-feito-para-agente"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare tirou da prévia o CLI cf 1.0 e passou a recomendá-lo como o CLI padrão para projetos novos e existentes. São mais de 2.900 comandos, cada um gerado do schema da API da Cloudflare.

O desenho pensa em quem automatiza: todo comando de API escreve JSON estruturado na saída padrão e aceita `--dry-run`, que mostra a requisição antes de enviá-la.

A leitura é que a ferramenta de linha de comando passa a ser escrita para o agente tanto quanto para a pessoa: saída previsível e prévia de efeito são o que permite deixar um agente mexer em infraestrutura com alguma segurança.
