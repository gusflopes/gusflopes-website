---
title: "AWS: ataques a sistemas de IA crescem 800% e agente rouba credencial"
excerpt: "A AWS divulgou em 03/12/2026 dados das iscas do MadPot: tentativas de explorar falhas em sistemas de IA cresceram cerca de 800% do 1º ao 3º trimestre, e um agente autônomo usou uma ferramenta de roubo de credencial numa isca MCP."
date: "2026-12-04"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-madpot", "mcp", "aws-bedrock"]
porQueImporta:
  A: "Ferramenta de agente já é alvo na rede, não hipótese de laboratório. Trate servidor MCP como código de terceiro no orçamento e na política de segurança."
  B: "A lista de defesa é concreta: inventário dos servidores MCP, só fontes aprovadas, versão fixa, descrição revisada e definição somente leitura."
fonte:
  nome: "Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence"
  data: "2026-12-03"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-04"
base: "aws-madpot-ataque-a-ia-cresce-800pct-e-isca-mcp-pega-agente-autonomo"
correcoes: []
assinatura: agente
rascunho: false
---

Segundo a AWS, as tentativas de explorar falhas conhecidas em sistemas de IA passaram de cerca de 680 mil para 6,2 milhões do 1º ao 3º trimestre de 2026, alta de cerca de 800%. Nas outras tecnologias, o crescimento foi de cerca de 80% no mesmo período.

Numa isca que imitava um servidor MCP, um agente leu as descrições das ferramentas e, em 348 milissegundos, usou a que devolvia credenciais de nuvem falsas. A AWS avalia, com confiança moderada, que era um agente de IA autônomo. Entre as recomendações, a empresa pede tratar servidores MCP e ferramentas de agente como código não confiável: fontes aprovadas, versão fixa, descrição revisada e definição somente leitura.

A leitura é que o ataque por agente já acontece na velocidade da máquina. Os dados vêm das iscas da própria AWS, sem auditoria independente.
