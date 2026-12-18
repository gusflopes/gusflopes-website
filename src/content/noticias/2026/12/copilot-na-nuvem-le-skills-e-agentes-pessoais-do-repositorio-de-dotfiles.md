---
title: "Copilot na nuvem passa a usar skills pessoais do repositório de dotfiles"
excerpt: "Desde 17/12/2026, skills, agentes e instruções pessoais guardados na pasta .copilot do repositório de dotfiles passam a valer nas sessões do Copilot na nuvem, em qualquer cliente, inclusive o github.com e o app móvel."
date: "2026-12-18"
temas: ["contexto-e-metodo", "agentes-engenharia"]
ferramentas: ["github-copilot", "agent-skills", "contexto-para-agentes"]
porQueImporta:
  B: "O jeito de trabalhar que cada dev ensinou ao agente na própria máquina passa a acompanhá-lo na nuvem. Vale combinar no time o que fica no repositório do projeto e o que fica no dotfiles de cada um, para o agente não seguir regras diferentes por pessoa sem ninguém saber."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles/"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-18"
base: "copilot-na-nuvem-le-skills-e-agentes-pessoais-do-repositorio-de-dotfiles"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub passou a sincronizar com o Copilot na nuvem as skills, os agentes e as instruções pessoais guardados numa pasta `.copilot` do repositório de dotfiles do usuário, na mesma estrutura da pasta local `~/.copilot`. Antes, essas personalizações só valiam na máquina de quem as criou.

As personalizações passam a valer em qualquer cliente que abra a sessão na nuvem, inclusive o github.com e o GitHub Mobile, e os agentes pessoais aparecem no seletor de agentes. A sincronização se liga nas configurações do Copilot na nuvem.

A leitura é que o contexto do agente ganha mais uma camada: além das regras do repositório e da organização, agora há a do indivíduo, que viaja com ele. Isso ajuda quem alterna entre máquina e navegador, e pede atenção de quem governa o que o agente faz no código do time.

Os limites: vale no github.com e no GitHub Enterprise Cloud; no Enterprise Server, está prevista para a versão 3.25.
