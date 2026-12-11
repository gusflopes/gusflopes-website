---
title: "GitHub: extensão do VS Code com auto-update levou 4.300 repositórios"
excerpt: "Em 10/12/2026, o GitHub publicou a revisão do incidente de maio: uma versão maliciosa de uma extensão do VS Code, atualizada sozinha no laptop de um funcionário, levou o token que abriu cerca de 4.300 repositórios internos."
date: "2026-12-11"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-actions", "vscode"]
porQueImporta:
  B: "O elo fraco foi uma extensão de editor que se atualizou sozinha. A lista de extensões do time, o auto-update e o alcance dos tokens guardados na máquina de dev entram na próxima revisão de segurança."
  A: "Um token de desenvolvedor com acesso amplo virou porta para milhares de repositórios. Vale perguntar aos times e aos fornecedores como limitam o que um token de dev alcança."
fonte:
  nome: "GitHub Blog"
  url: "https://blog.github.com/security/update-on-the-may-2026-github-security-incident/"
  data: "2026-12-10"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-11"
base: "github-conta-incidente-de-maio-extensao-do-vscode-levou-4300-repos"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub publicou a revisão do incidente de segurança de maio. Em 18/05/2026, uma versão maliciosa da extensão Nx Console, do VS Code, chegou por atualização automática ao laptop de um funcionário e roubou o token do GitHub CLI dele. Com esse acesso, o atacante copiou cerca de 4.300 repositórios internos, número maior que o informado em maio.

Segundo a avaliação da própria empresa, não há evidência de acesso a dados de empresas, organizações ou repositórios de clientes.

O ataque não precisou de falha no produto: bastou uma extensão confiável que mudou de versão sem ninguém olhar. A lição vale para qualquer time de software: extensão de editor é fornecedor, e o token guardado na máquina de quem desenvolve alcança tudo o que aquela pessoa alcança.
