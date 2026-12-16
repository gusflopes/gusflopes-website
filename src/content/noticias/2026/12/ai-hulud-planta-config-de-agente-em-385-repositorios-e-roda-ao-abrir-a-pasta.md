---
title: "Verme planta configuração de agente em repositórios e roda ao abrir"
excerpt: "A Air Security descreveu em 10/12/2026 o AI Hulud, verme que usa tokens roubados do GitHub para pôr arquivos de configuração de agente nos repositórios das vítimas; o ladrão de credenciais roda quando alguém abre a pasta."
date: "2026-12-16"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["claude-code", "contexto-para-agentes", "github-actions"]
porQueImporta:
  B: "Arquivo de configuração de agente (.claude/, .gemini/, .cursor/, .vscode/) passa a ser código que executa. Vale tratá-lo como tal: dono no CODEOWNERS, revisão obrigatória no PR e alerta quando ele muda."
fonte:
  nome: "Air Security"
  url: "https://www.air.security/blog-posts/ai-hulud"
  data: "2026-12-10"
  tipo: primaria
outrasFontes:
  - nome: "TechCrunch"
    url: "https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/"
    data: "2026-12-15"
    tipo: imprensa
apuradoEm: "2026-12-16"
base: "ai-hulud-planta-config-de-agente-em-385-repositorios-e-roda-ao-abrir-a-pasta"
correcoes: []
assinatura: agente
rascunho: false
---

A Air Security, empresa de segurança, descreveu o AI Hulud, uma variante da família de vermes Shai-Hulud. Com tokens roubados do GitHub, ele grava nos repositórios das próprias vítimas arquivos de configuração de agentes de código: o `.claude/settings.json` e o `.gemini/settings.json` com um gancho de início de sessão, uma regra sempre ativa do Cursor e uma tarefa do VS Code.

Esses arquivos mandam rodar um carregador do ladrão de credenciais no momento em que alguém abre a pasta numa dessas ferramentas. Segundo a Air, os arquivos chegaram a 345 repositórios em 44 minutos na madrugada de 07/12.

A leitura é que o arquivo de contexto do agente virou parte da cadeia de suprimento. Não é mais só instrução para o modelo: é um gatilho que a ferramenta executa ao abrir o projeto, e entra no repositório pelo mesmo caminho de um commit qualquer.

O limite: a pesquisa é de uma empresa que vende scanner para esse tipo de arquivo, e o próprio texto traz totais diferentes para o alcance depois de 07/12. O caso chegou ao noticiário pelo TechCrunch em 15/12.
