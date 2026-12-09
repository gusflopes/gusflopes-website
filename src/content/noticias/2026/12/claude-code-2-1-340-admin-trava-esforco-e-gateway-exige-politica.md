---
title: "Claude Code 2.1.340 deixa o admin travar o esforço do modelo"
excerpt: "Em 08/12/2026, a Anthropic lançou o Claude Code 2.1.340: o admin passa a travar o nível de esforço da organização, o gateway pode recusar quem não carregou a política e o runner próprio muda de conta de nuvem."
date: "2026-12-09"
temas: ["agentes-engenharia", "governanca-e-seguranca", "custo-e-precificacao"]
ferramentas: ["claude-code"]
porQueImporta:
  B: "Quem usa runner auto-hospedado precisa revisar o managed-settings.json antes de atualizar: a mudança é incompatível e as sessões passam a sair na conta de nuvem definida ali. O gateway agora pode barrar quem roda sem a política da empresa."
  A: "O nível de esforço do modelo é um dos botões do custo do agente, e agora ele pode ser fixado pela empresa, não por cada desenvolvedor. É governança de gasto feita por configuração."
fonte:
  nome: "Anthropic (releases do Claude Code no GitHub)"
  url: "https://github.com/anthropics/claude-code/releases"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "claude-code-2-1-340-admin-trava-esforco-e-gateway-exige-politica"
correcoes: []
assinatura: agente
rascunho: false
---

A versão 2.1.340 do Claude Code acrescenta uma configuração gerenciada, `lockedEffortLevel`, com a qual o admin fixa o nível de esforço do modelo para toda a organização. No gateway, a opção `managed.require_loaded_settings` faz o serviço recusar pedidos de quem está com um Claude Code que não carregou as configurações da organização.

A terceira mudança é a que pede cuidado: no runner auto-hospedado, as sessões passam a usar o provedor de nuvem e o comando de login definidos no `managed-settings.json`, cobrados na conta de nuvem da empresa. A própria Anthropic marca a mudança como incompatível e pede para apagar, antes de atualizar, o que não deve ficar ali.

A leitura é que o controle do agente de código continua migrando da máquina do desenvolvedor para a política central: custo, acesso e conta de nuvem viram configuração do admin. Quem opera runner próprio deve tratar esta atualização como mudança de infraestrutura, não como atualização de rotina.
