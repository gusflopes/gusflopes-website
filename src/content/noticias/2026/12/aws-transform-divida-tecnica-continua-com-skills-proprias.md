---
title: "AWS Transform transforma dívida técnica em rotina com skills da casa"
excerpt: "A AWS ampliou em 30/11/2026 o AWS Transform: a modernização contínua varre os repositórios em agenda e abre pull requests usando mais de 40 skills da AWS e as que cada time de plataforma escreve."
date: "2026-12-01"
temas: ["agentes-engenharia", "engenharia-de-software", "contexto-e-metodo"]
ferramentas: ["aws-transform", "agent-skills", "kiro", "mcp"]
porQueImporta:
  B: "É o padrão skill da casa mais agente que executa, vindo de um fornecedor grande: o time de plataforma escreve o próprio padrão de atualização uma vez e o agente abre o PR em cada repositório, que o dev revisa como qualquer outro. Dá para começar pelo caso mais repetido, como a mesma biblioteca em dezenas de repositórios."
  A: "A atualização de dependência e de runtime deixa de ser projeto anual com orçamento próprio e vira custo de rotina. A AWS cita o Itaú Unibanco, que planejou a migração de 2.200 servidores VMware com a ferramenta; o número é da própria AWS."
fonte:
  nome: "AWS Blog"
  url: "https://aws.amazon.com/blogs/migration-and-modernization/get-modern-stay-modern-with-aws-transform/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "aws-transform-divida-tecnica-continua-com-skills-proprias"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS ampliou o AWS Transform no re:Invent em duas frentes. Na migração, a ferramenta vai além de mover VMs do VMware: dimensiona armazenamento e computação, migra redes e load balancers e revisa a landing zone antes de implantar. Na modernização, o AWS Transform – continuous modernization roda como rotina no pipeline: varre os repositórios atrás de dependências velhas, vulnerabilidades e problemas de código, agrupa os achados e abre pull requests validados, repetindo a varredura diária, semanal ou mensalmente.

As correções usam mais de 40 skills de transformação mantidas pela AWS, para Java, Python, Node.js, Spring Boot e SDKs da AWS, e as skills que cada time de plataforma escreve com os próprios padrões. Segundo a AWS, o Itaú Unibanco planejou a migração de 2.200 servidores VMware "em dias em vez de meses".

A leitura é que a dívida técnica deixa de ser campanha periódica e vira processo contínuo, com o humano no papel de revisar e aprovar. O ponto mais copiável não é a ferramenta, e sim o formato: o padrão da empresa escrito como skill, que qualquer agente pode executar.

O post não diz status, regiões nem preço das novidades, e os números de clientes são da própria AWS.
