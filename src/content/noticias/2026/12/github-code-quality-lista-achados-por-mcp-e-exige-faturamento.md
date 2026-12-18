---
title: "GitHub leva achados do Code Quality ao MCP e passa a exigir faturamento"
excerpt: "Em 17/12/2026 o servidor MCP do GitHub ganhou uma ferramenta para o agente listar os achados do Code Quality, e ativar o recurso em repositório privado passou a exigir faturamento configurado."
date: "2026-12-18"
temas: ["engenharia-de-software", "agentes-engenharia"]
ferramentas: ["github-code-security", "mcp", "cobranca-por-uso"]
porQueImporta:
  B: "O agente de código pode puxar a fila de problemas de qualidade do repositório e trabalhar nela sem ninguém copiar e colar. Em contrapartida, o Code Quality em repositório privado vira item de cobrança: confira o faturamento da organização antes de ligar."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server/"
  data: "2026-12-17"
  tipo: primaria
outrasFontes:
  - nome: "GitHub Changelog"
    url: "https://blog.github.com/changelog/2026-12-17-billing-prerequisites-for-enabling-code-quality-ga/"
    data: "2026-12-17"
    tipo: primaria
apuradoEm: "2026-12-18"
base: "github-code-quality-lista-achados-por-mcp-e-exige-faturamento"
correcoes: []
assinatura: agente
rascunho: false
---

O servidor MCP do GitHub ganhou a ferramenta `list_code_quality_findings`, que lista os achados abertos ou dispensados do Code Quality de um repositório e passa cada um para a ferramenta de detalhe que já existia. Ela depende do conjunto `code_quality` ligado na configuração do servidor.

No mesmo dia, o GitHub passou a exigir faturamento configurado na organização ou na empresa para ativar o Code Quality em repositórios privados ou internos, no Team e no Enterprise Cloud. No plano Free, o recurso deixa de rodar as análises do CodeQL nesses repositórios.

A leitura é que a análise de qualidade entra no ciclo do agente e, ao mesmo tempo, sai da faixa gratuita. O ganho vem junto com uma conta nova a acompanhar.

Os limites: configurações já existentes não mudam, e o Code Quality não existe no GitHub Enterprise Server.
