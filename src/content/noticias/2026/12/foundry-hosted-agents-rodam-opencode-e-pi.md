---
title: "Foundry mostra Pi e OpenCode rodando como agentes hospedados"
excerpt: "Em 08/12/2026, o blog do Microsoft Foundry mostrou como rodar os harnesses de código Pi e OpenCode como agentes hospedados, cada agente com identidade própria no Entra e cada sessão com sandbox e pasta pessoal persistente."
date: "2026-12-09"
temas: ["agentes-engenharia", "plataformas"]
ferramentas: ["microsoft-foundry", "microsoft-entra", "identidade-de-agentes"]
porQueImporta:
  B: "Dá para usar um harness aberto dentro da governança do Azure, com identidade por agente. O cuidado é a configuração: com quem envia arquivo sem confiança, ela precisa ficar fora da pasta pessoal da sessão."
fonte:
  nome: "Microsoft (blog do Foundry)"
  url: "https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "foundry-hosted-agents-rodam-opencode-e-pi"
correcoes: []
assinatura: agente
rascunho: false
---

O blog do Microsoft Foundry publicou um guia para rodar dois harnesses de código abertos, o Pi e o OpenCode, como agentes hospedados do Foundry. Cada agente recebe a própria identidade de agente no Microsoft Entra, e cada sessão roda numa sandbox própria, com a pasta pessoal ($HOME) preservada entre parar e retomar.

O texto traz um alerta: o OpenCode aplica um `opencode.json` enviado para essa pasta por cima da configuração do adaptador. Com quem envia arquivos sem confiança, a recomendação é manter a configuração do harness fora dela.

É um guia técnico: não diz se os agentes hospedados estão em preview ou disponíveis em geral, nem fala de preço. A leitura é que o Foundry quer ser o lugar onde o harness escolhido pelo time roda com identidade e isolamento da empresa.
