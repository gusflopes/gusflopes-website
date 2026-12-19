---
title: "Anthropic abre Rattle, linguagem com prova de correção até o binário"
excerpt: "Em 17/12/2026 a Anthropic abriu no GitHub, como prévia de pesquisa sem manutenção, o Rattle, linguagem parecida com Rust em que contratos e provas acompanham o código até o executável x86; o projeto não tem auditoria de segurança."
date: "2026-12-19"
temas: ["engenharia-de-software", "contexto-e-metodo"]
ferramentas: ["anthropic-rattle"]
porQueImporta:
  B: "É pesquisa, não ferramenta para adotar: o próprio repositório pede para não usar em produção. Para quem acompanha código escrito por modelo, mostra uma direção possível, em que o modelo propõe e um verificador formal confere."
fonte:
  nome: "GitHub (anthropics/rattle)"
  url: "https://github.com/anthropics/rattle"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "anthropic-abre-rattle-linguagem-com-prova-de-correcao-ate-o-binario"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic publicou no GitHub o Rattle, uma linguagem parecida com Rust em que cada função leva contratos (o que exige e o que garante) e as provas desses contratos acompanham o código até o executável x86-64 para Linux.

O projeto saiu como prévia de pesquisa, sem manutenção e sem aceitar contribuições, sob a licença Apache 2.0.

A leitura é que prova formal aparece como contrapeso a código escrito por modelo: em vez de confiar no teste, o compilador exige a prova. É uma direção de pesquisa, não uma prática para o time levar para o projeto agora.

Os limites: o repositório avisa que o Rattle não tem auditoria de segurança, tem falhas conhecidas e não deve ser usado em produção nem para verificar código não confiável.
