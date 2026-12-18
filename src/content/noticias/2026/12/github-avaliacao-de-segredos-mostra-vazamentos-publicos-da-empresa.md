---
title: "GitHub mostra à empresa quantos segredos dela vazaram em código público"
excerpt: "Desde 17/12/2026, a avaliação de risco de segredos do GitHub Enterprise Cloud mostra quantos segredos vazados em repositórios públicos o monitoramento atribuiu à empresa, mesmo sem o Secret Protection contratado."
date: "2026-12-18"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-code-security", "github-enterprise-cloud"]
porQueImporta:
  B: "Quem administra o GitHub da empresa passa a ver um número que antes ficava invisível: chave e token do time expostos fora da organização. Vale rodar a avaliação e tratar o número como fila de rotação de credenciais."
  A: "É um indicador simples para levar à diretoria sobre o risco de credencial exposta, sem contratar nada a mais para enxergar."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-17-secret-risk-assessments-show-enterprise-public-leaks/"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-18"
base: "github-avaliacao-de-segredos-mostra-vazamentos-publicos-da-empresa"
correcoes: []
assinatura: agente
rascunho: false
---

A avaliação de risco de segredos do GitHub passou a incluir a contagem de segredos vazados em repositórios públicos que o monitoramento do GitHub atribuiu à empresa. O número aparece mesmo para quem não contrata o GitHub Secret Protection.

Só administradores com permissão no nível de enterprise veem o dado; administradores de organização e gestores de segurança continuam vendo a avaliação, mas sem essa contagem. O recurso está disponível para clientes do GitHub Enterprise Cloud.

A leitura é que o vazamento fora de casa, em repositório pessoal ou público, entra no painel da empresa. Com agentes e scripts usando cada vez mais tokens, saber quantos já estão expostos é o primeiro passo para encurtar a vida deles.

O changelog não detalha como o GitHub atribui cada segredo à empresa.
