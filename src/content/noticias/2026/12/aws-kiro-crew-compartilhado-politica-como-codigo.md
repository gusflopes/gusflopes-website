---
title: "Kiro Crew vira agente do time, com orçamento e política em código"
excerpt: "A AWS apresentou em 30/11/2026 o Kiro Crew compartilhado, um agente de código do time inteiro com identidade e orçamento próprios, e a Kiro Governance Language, que define em código quais modelos e servidores MCP os agentes podem usar."
date: "2026-12-01"
temas: ["agentes-engenharia", "governanca-e-seguranca", "custo-e-precificacao"]
ferramentas: ["kiro", "mcp", "politica-de-ia", "identidade-de-agentes"]
porQueImporta:
  B: "É o desenho de uma plataforma interna de agentes saindo pronto de um fornecedor: agente com conta, permissão e orçamento próprios, e a lista de modelos e MCPs liberados num arquivo versionado. Mesmo fora do Kiro, vale copiar a estrutura: quem é o dono do agente, quanto ele pode gastar e onde a regra fica escrita."
  A: "Custo e permissão passam a ser por agente, e a política de uso vira algo que se audita. A telemetria de uso e custo sai sem prompt nem código, o que facilita mostrar o gasto sem abrir o conteúdo do trabalho."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "aws-kiro-crew-compartilhado-politica-como-codigo"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS apresentou no re:Invent o Kiro Crew compartilhado: em vez de um agente de código por desenvolvedor, o time trabalha com um agente comum, com memória, skills e agenda compartilhadas. Segundo a AWS, cada crew trabalha com identidade, contas, permissões e orçamento de inferência próprios, e pode rodar em agenda ou quando algo acontece, como um pull request novo.

Junto veio a Kiro Governance Language, parte do gerenciamento enterprise que entrou em disponibilidade geral: o administrador escreve em código quais modelos, ferramentas e servidores MCP os agentes podem usar no IDE, no CLI, na web e no Crew, para a empresa toda ou por grupo. Os dados de uso e custo saem em OpenTelemetry, sem prompt, resposta nem código.

A leitura é que o agente de código deixa de ser ferramenta pessoal e passa a ser um membro do time com dono e limite de gasto. A correção que um desenvolvedor faz vira skill de todos, o que é bom para a consistência e exige o mesmo cuidado de revisão que um repositório compartilhado.

O que falta: a AWS não diz se o Crew compartilhado está em disponibilidade geral ou em preview, nem quanto custa.
