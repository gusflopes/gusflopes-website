---
title: "Agente do Copilot SDK autentica como GitHub App, sem token de pessoa"
excerpt: "O GitHub pôs em disponibilidade geral em 03/12/2026 a autenticação servidor a servidor do Copilot: serviços e agentes feitos com o Copilot SDK usam token curto de GitHub App, sem credencial de usuário."
date: "2026-12-04"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["github-copilot", "identidade-de-agentes"]
porQueImporta:
  B: "Agente interno rodando com o token pessoal de um dev pode migrar para um GitHub App com dono, orçamento e botão de desligar. Comece pelos que rodam em CI ou em servidor."
  A: "O gasto de IA dos agentes internos passa a cair na organização e sob as mesmas políticas de modelo e orçamento, em vez de se espalhar pelas contas das pessoas."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "copilot-sdk-agente-autentica-como-github-app-ga"
correcoes: []
assinatura: agente
rascunho: false
---

Serviços e agentes construídos com o Copilot SDK agora podem chamar o Copilot com tokens curtos de instalação de um GitHub App, em nome da organização, sem depender da credencial de um usuário logado.

O uso é atribuído e cobrado na organização onde o app está instalado, e as políticas de modelo, os orçamentos e os controles de gasto continuam valendo. Suspender ou desinstalar o app corta o acesso.

A leitura é que o agente ganha identidade de máquina com dono, em vez de herdar o acesso de quem o configurou. É o mesmo desenho que AWS e Salesforce adotaram nesta semana: cada agente com identidade própria e um jeito simples de desligá-lo.
