---
title: "Claude Opus 5.6 chega com retenção de dados para quem não tem ZDR"
excerpt: "A Anthropic lançou em 21/12/2026 o Claude Opus 5.6 e o Sonnet 5.6 pelo preço dos antecessores; sem retenção zero (ZDR), os dados ficam guardados 30 dias, e Copilot e Claude Code mudam o padrão por causa disso."
date: "2026-12-22"
temas: ["governanca-e-seguranca", "modelos"]
ferramentas: ["claude-modelos", "github-copilot", "claude-code"]
porQueImporta:
  A: "A troca de modelo virou troca de condição contratual. Se a empresa tem cláusula de não retenção, alguém precisa decidir, com o jurídico, se o Opus 5.6 entra e por qual caminho, antes que a ferramenta mude o padrão sozinha."
  B: "Quem usa Claude Code ou Copilot deve fixar a versão do modelo em vez de seguir o alias e conferir se a organização tem ZDR confirmado; sem isso, o Opus padrão passa a ser um que exige retenção."
fonte:
  nome: "Anthropic"
  url: "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
  data: "2026-12-21"
  tipo: primaria
outrasFontes:
  - nome: "GitHub (changelog)"
    url: "https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/"
    data: "2026-12-21"
    tipo: primaria
  - nome: "Anthropic (changelog do Claude Code no GitHub)"
    url: "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"
    data: "2026-12-21"
    tipo: primaria
apuradoEm: "2026-12-22"
base: "claude-opus-5-6-exige-retencao-de-dados-de-quem-nao-tem-zdr"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic lançou em 21/12/2026 o Claude Opus 5.6 e o Claude Sonnet 5.6, pelo mesmo preço dos antecessores: US$ 4 e US$ 20 por milhão de tokens de entrada e saída no Opus, US$ 2 e US$ 10 no Sonnet. Fora dos clientes enterprise com retenção zero de dados (ZDR), os dados ficam guardados por 30 dias, e a Anthropic diz que usa essa retenção para detectar ataques que se espalham por várias sessões.

As ferramentas de código já mudaram o comportamento. No GitHub Copilot, o Opus 5.6 vem desligado para organizações sem ZDR até o administrador ler o aviso de retenção e ligar a política. No Claude Code, a versão 2.1.354 fez do Opus que exige retenção o padrão, salvo para quem tem ZDR confirmado; quem quiser ficar no Opus 5.5 precisa fixar o modelo.

A leitura é que, a partir deste lançamento, escolher modelo deixa de ser só uma questão de qualidade e preço: entra também onde o dado fica e por quanto tempo. A pergunta para a semana é quem na empresa aprova a troca de modelo e se o aviso de retenção passou pelo jurídico.
