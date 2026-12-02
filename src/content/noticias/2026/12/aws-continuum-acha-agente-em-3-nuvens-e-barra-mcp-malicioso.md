---
title: "AWS Continuum procura agentes não registrados em três nuvens"
excerpt: "A AWS ampliou em 01/12/2026 o Continuum com inventário de agentes em AWS, Azure e Google Cloud, em preview fechado, e bloqueio de pacotes e servidores MCP maliciosos, em preview público."
date: "2026-12-02"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-continuum", "mcp", "agent-skills"]
porQueImporta:
  A: "Agente criado sem registro vira achado de segurança. Antes de contratar ferramenta, vale pedir aos times a lista do que já roda: o tamanho da diferença entre a lista e a realidade é o risco a tratar."
  B: "Servidor MCP e skill entram na mesma checagem dos pacotes open source. Quem instala por conta própria na estação deve esperar que isso passe a ter lista de bloqueio."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/"
    data: "2026-12-01"
    tipo: primaria
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-software-supply-chain-preview/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "aws-continuum-acha-agente-em-3-nuvens-e-barra-mcp-malicioso"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS anunciou novas frentes do Continuum, seu serviço de segurança autônoma. O Continuum for agents, em preview fechado, monta um inventário dos agentes que rodam em AWS, Azure e Google Cloud, inclusive os que ninguém registrou, e aponta acesso além do necessário para a função de cada um.

O Continuum for software supply chain verifica pacotes open source, skills de agente e servidores MCP antes da instalação e bloqueia os maliciosos. O bloqueio está em preview público, cobrado por avaliação de pacote.

A leitura é que o conector do agente passou a ser tratado como dependência de software, com o mesmo risco de cadeia de suprimentos. O inventário multinuvem responde a outra lacuna: não dá para governar o agente que ninguém sabe que existe.

São previews, em regiões dos EUA e da Europa, sem São Paulo na lista. As páginas não trazem resultado medido em cliente.
