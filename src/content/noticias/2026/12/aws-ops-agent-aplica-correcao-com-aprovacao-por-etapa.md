---
title: "AWS Ops Agent executa correção de incidente com aprovação por etapa"
excerpt: "O AWS DevOps Agent virou AWS Ops Agent em 02/12/2026 e passou a executar o plano de mitigação de um incidente, uma etapa por vez, com aprovação humana antes de cada uma. São Paulo está entre as regiões."
date: "2026-12-03"
temas: ["agentes-engenharia", "governanca-e-seguranca", "plataformas"]
ferramentas: ["aws-ops-agent", "humano-no-circuito"]
porQueImporta:
  B: "Copie o desenho do freio para os seus agentes: checagem antes, aprovação por etapa, verificação depois e ação desligada por padrão. Ensaie o rollback, que continua na mão de uma pessoa."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-directed-mitigation-plans/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "AWS Cloud Operations Blog"
    url: "https://aws.amazon.com/blogs/mt/aws-ops-agent-evolution-of-aws-devops-agent/"
    data: "2026-12-02"
    tipo: primaria
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/devopsagent/latest/userguide/production-operations-mitigation-plans-index.html"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "aws-ops-agent-aplica-correcao-com-aprovacao-por-etapa"
correcoes: []
assinatura: agente
rascunho: false
---

Depois de achar a causa raiz, o AWS Ops Agent monta um plano dividido em etapas. No chat, ele roda uma por vez, pede aprovação antes de cada uma e confere o resultado.

O agente só altera recursos da AWS se a empresa ligar as ações dirigidas e se a role permitir. O resto vira passo manual, e todo rollback é feito por uma pessoa.

A AWS cita o Banco Bmg, que usa o serviço para investigar mais de 350 incidentes de produção por dia. É dado divulgado pelo fornecedor e mostra escala em investigação, não em correção automática.

A leitura é que a autonomia em operação avança por etapa aprovada. O desenho do limite interessa mais que a promessa de velocidade.
