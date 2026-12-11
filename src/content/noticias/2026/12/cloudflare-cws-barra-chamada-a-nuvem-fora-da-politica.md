---
title: "Cloudflare barra chamada à AWS e ao Google Cloud fora da política"
excerpt: "Em 10/12/2026, a Cloudflare abriu em beta o Cloud Workload Security, um proxy instalado no ambiente do cliente que confere cada chamada de API à AWS, ao Google Cloud e à Cloudflare e bloqueia a que viola a política."
date: "2026-12-11"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["cloudflare", "camada-deterministica"]
porQueImporta:
  B: "A regra de nuvem deixa de ser alerta depois do deploy e passa a barrar a chamada antes de o recurso existir, venha ela de pessoa, pipeline ou agente. Vale testar com uma política simples e ver o que ela teria barrado."
  A: "Com agentes mexendo em infraestrutura, a política escrita passa a ser aplicada no caminho da chamada. É uma pergunta a fazer ao time de nuvem: hoje, o que impede um recurso fora da regra de ser criado?"
fonte:
  nome: "Cloudflare (blog)"
  url: "https://blog.cloudflare.com/introducing-cloud-workload-security/"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "cloudflare-cws-barra-chamada-a-nuvem-fora-da-politica"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare abriu em beta, para todos os clientes, o Cloud Workload Security. É um proxy instalado no próprio ambiente do cliente que confere cada chamada de API à AWS, ao Google Cloud e à Cloudflare contra políticas escritas em Rego, a linguagem do Open Policy Agent, e bloqueia a que viola a regra antes de ela ter efeito.

A checagem vale para quem implanta por linha de comando, Terraform, SDK ou pipeline e também para as chamadas que as aplicações fazem em execução.

A leitura é a da camada determinística: a regra sai do relatório de conformidade e passa a valer no caminho da chamada, o que serve tanto para gente quanto para agente. O post não traz preço e não cita o Azure.
