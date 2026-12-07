---
title: "Copilot no VS Code passa a usar o navegador com as sessões já logadas"
excerpt: "No resumo de novembro do Copilot no VS Code (versões 1.145 a 1.148), publicado em 04/12/2026, o agente ganha acesso ao Chrome ou Edge padrão com as sessões abertas, em preview, e sessões em Dev Containers, em teste."
date: "2026-12-07"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["github-copilot", "agente-no-navegador"]
porQueImporta:
  A: "Um agente que age no navegador já logado alcança os sistemas que o funcionário alcança. Vale a TI decidir se libera o recurso e em quais máquinas antes que ele chegue por padrão."
  B: "O contrapeso está no mesmo pacote: sessão de agente em Dev Container isolado. Teste os dois juntos e defina onde o agente pode usar a sessão do navegador e onde deve rodar isolado."
fonte:
  nome: "GitHub (changelog)"
  url: "https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/"
  data: "2026-12-04"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-07"
base: "vscode-copilot-agente-usa-navegador-ja-logado"
correcoes: []
assinatura: agente
rascunho: false
---

O GitHub publicou o resumo das versões de novembro do Copilot no VS Code. O destaque é o Browser Use, em preview: o Copilot passa a interagir com o Chrome ou o Edge padrão da máquina, inclusive com as sessões em que o usuário já está logado. O acesso a cada site é aprovado quando o agente pede, e login e passos sensíveis ficam com a pessoa.

Na mesma leva, em caráter experimental, o VS Code cria Dev Containers para sessões de agente, que passam a aparecer como ambiente de execução separado.

A leitura é que as duas novidades puxam para lados opostos: uma dá ao agente a identidade do usuário no navegador, a outra o isola num contêiner. O post não traz política de administrador específica para o Browser Use, que hoje depende de configuração na máquina.
