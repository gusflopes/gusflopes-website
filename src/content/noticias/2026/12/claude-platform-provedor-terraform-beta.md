---
title: "Claude Platform ganha provedor Terraform oficial, em beta"
excerpt: "A Anthropic lançou em beta, em 03/12/2026, o provedor Terraform da Claude Platform, que gerencia como código workspaces, contas de serviço, identidade federada e os recursos do Claude Managed Agents."
date: "2026-12-06"
temas: ["agentes-engenharia", "plataformas"]
ferramentas: ["claude-api", "terraform"]
porQueImporta:
  B: "Agente, workspace e identidade de serviço do Claude podem passar pelo mesmo plan e apply do resto da infraestrutura, com revisão em PR. Por ser beta, fixe a versão do provedor antes de levar para produção."
  A: "Configuração de agente deixa de ser clique no console e ganha histórico e revisão. É o que a auditoria vai pedir quando os agentes saírem do piloto."
fonte:
  nome: "Claude (changelog)"
  url: "https://claude.com/changelog/manage-claude-platform-with-terraform"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-06"
base: "claude-platform-provedor-terraform-beta"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic publicou em beta o provedor Terraform oficial da Claude Platform, `anthropics/anthropic` no Terraform Registry. Ele gerencia workspaces, service accounts e emissores e regras de Workload Identity Federation, além dos recursos do Claude Managed Agents: agents, environments, vaults e skills.

A leitura é que o agente gerenciado passa a ser tratado como recurso de plataforma, com o mesmo fluxo de revisão e histórico de rede, banco e permissões.

O limite está no próprio anúncio: durante o beta, os tipos de recurso e os argumentos podem mudar. O texto também não diz quais recursos funcionam quando o Claude é contratado por outra nuvem.
