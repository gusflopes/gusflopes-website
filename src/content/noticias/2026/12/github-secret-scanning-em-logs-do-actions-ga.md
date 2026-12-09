---
title: "GitHub passa a alertar credencial vazada em log do Actions"
excerpt: "Em 08/12/2026, o GitHub tornou geral o secret scanning nos logs de workflow do Actions, para Enterprise Cloud com Secret Protection ou Advanced Security; o recurso vem desligado."
date: "2026-12-09"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-actions", "github-code-security", "github-enterprise-cloud"]
porQueImporta:
  B: "Log de CI é um dos lugares onde credencial mais vaza, e agente no pipeline escreve mais log. O recurso só ajuda se o enterprise owner ligar, e o alerta não apaga nada: rotacionar a chave continua sendo trabalho do time."
  A: "Quem paga o GitHub Enterprise com Secret Protection já tem essa proteção no contrato, mas ela vem desligada. Vale perguntar ao time se está ligada."
fonte:
  nome: "GitHub (changelog)"
  url: "https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "github-secret-scanning-em-logs-do-actions-ga"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub tirou da prévia os alertas de secret scanning nos logs de workflow do Actions. O recurso vale para clientes do GitHub Enterprise Cloud com Secret Protection ou Advanced Security.

A política vem desligada: um enterprise owner precisa ativá-la nas configurações de Advanced Security da empresa. O alerta não remove a credencial do log; o GitHub recomenda rotacioná-la e olhar as outras execuções do mesmo workflow.

A leitura é que o pipeline virou superfície de vazamento que precisa de vigilância própria, ainda mais com agentes rodando nele. O recurso existe; o que falta, na maioria das empresas, é alguém ligar.
