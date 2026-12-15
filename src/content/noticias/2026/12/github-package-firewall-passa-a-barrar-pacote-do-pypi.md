---
title: "Package firewall do GitHub passa a checar pacotes do PyPI"
excerpt: "O GitHub estendeu em 14/12/2026 o package firewall do GitHub Enterprise Cloud aos pacotes Python do PyPI, em preview pública e gratuita durante o preview; antes, ele cobria só o npm."
date: "2026-12-15"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-enterprise-cloud", "pypi", "npm"]
porQueImporta:
  B: "Agente de código instala dependência sem perguntar, e o filtro na saída para o registro público é onde a regra pega todo mundo, gente e agente. Com o preview gratuito, dá para testar uma política de idade mínima de pacote sem custo."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "github-package-firewall-passa-a-barrar-pacote-do-pypi"
correcoes: []
assinatura: agente
rascunho: false
---

O package firewall do GitHub Enterprise Cloud agora cobre pacotes Python do PyPI, além do npm. O suporte está em preview pública e é gratuito durante o preview.

O gerenciador de pacotes passa a apontar para o endpoint da empresa, e cada pacote é checado contra a política antes de instalar; o que não passa é bloqueado. A política pode barrar pacote com alerta de malware, com vulnerabilidade acima de uma severidade, com idade abaixo de um mínimo ou com atestado rebaixado.

Com agente de código instalando dependência por conta própria, o ponto de controle que não depende de quem pede o pacote é a saída para o registro. O limite é o plano: vale só para o GitHub Enterprise Cloud.
