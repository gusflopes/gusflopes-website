---
title: "App do Copilot abre PR no Azure Repos e leva até o merge"
excerpt: "A Microsoft pôs em preview pública, em 19/11/2026, a integração do Azure DevOps com o app do GitHub Copilot: agentes criam branch, commit e pull request em repositórios do Azure Repos, e o Agent Merge acompanha o PR até o merge."
date: "2026-12-15"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["github-copilot", "azure-devops"]
porQueImporta:
  B: "Quem ficou no Azure Repos ganha o agente sem migrar para o GitHub. Antes de ligar o Agent Merge, confira na política de branch o que conta como pronto, porque é ela que libera o merge feito pelo agente."
fonte:
  nome: "Azure DevOps Blog"
  url: "https://devblogs.microsoft.com/devops/azure-devops-integration-with-the-github-copilot-app-public-preview/"
  data: "2026-11-19"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "copilot-app-trabalha-no-azure-repos-e-faz-merge-sozinho"
correcoes: []
assinatura: agente
rascunho: false
---

O app do GitHub Copilot passou a se conectar a repositórios do Azure Repos. Os agentes criam branch, fazem as mudanças, commitam e abrem o pull request, com várias sessões em paralelo.

Com o Agent Merge ligado num PR, o agente acompanha o andamento, responde aos comentários de revisão, trabalha nas falhas de CI e faz o merge quando tudo está pronto. A integração está em preview e é ativada à mão, nas configurações experimentais do app.

Para quem não migrou para o GitHub, é o mesmo fluxo de agente sem trocar de plataforma. O post não fala do Azure DevOps Server, só do serviço na nuvem.
