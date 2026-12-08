---
title: "Agentes hospedados do Foundry rodam no AKS do cliente, em preview"
excerpt: "Em 07/12/2026, a Microsoft pôs em preview pública a opção de rodar os agentes hospedados do Foundry Agent Service no cluster AKS do próprio cliente, com cobrança dos agentes começando ainda na preview."
date: "2026-12-08"
temas: ["agentes-engenharia", "plataformas", "custo-e-precificacao"]
ferramentas: ["microsoft-foundry", "azure-kubernetes-service"]
porQueImporta:
  A: "O custo do AKS corre desde o primeiro dia e a cobrança dos agentes começa antes da disponibilidade geral, com preço ainda não anunciado. Entrar na preview é assumir um gasto sem teto conhecido."
  B: "O agente gerido passa a rodar na rede e na identidade da empresa, e o time de plataforma assume o cluster, a rede e a configuração de identidade. É controle a mais e operação a mais."
fonte:
  nome: "Microsoft (blog do Foundry)"
  url: "https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview/"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "foundry-agente-hospedado-roda-no-seu-aks-preview"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft abriu em preview pública uma nova forma de implantar os agentes hospedados do Foundry Agent Service: no cluster AKS operado pelo próprio cliente. O Foundry continua gerindo e roteando as chamadas aos agentes; o processamento roda no cluster do cliente.

Na cobrança, o cluster é cobrado nas tarifas normais do Azure desde o dia da implantação. A dos agentes hospedados não começa na abertura da preview, mas vai começar ainda durante ela, e não na disponibilidade geral; a Microsoft diz que anuncia o preço antes.

A leitura é que o agente gerido se aproxima do dado e da rede da empresa, que é o que pede quem tem restrição de onde o processamento acontece. O preço em aberto é o ponto a acompanhar.
