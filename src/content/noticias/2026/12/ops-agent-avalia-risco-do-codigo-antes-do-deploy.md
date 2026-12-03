---
title: "AWS Ops Agent avalia o risco do código antes do deploy, agora em GA"
excerpt: "A análise de risco de mudança de código do AWS Ops Agent entrou em disponibilidade geral em 02/12/2026: revisa o pull request contra o que o agente aprendeu da produção. É gratuita até 02/02/2027."
date: "2026-12-03"
temas: ["engenharia-de-software", "agentes-engenharia", "custo-e-precificacao"]
ferramentas: ["aws-ops-agent"]
porQueImporta:
  B: "Use o período gratuito para comparar os achados com os seus incidentes e decidir, por branch, onde vale a verificação completa e onde a análise estática basta."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes:
  - nome: "AWS (preços)"
    url: "https://aws.amazon.com/ops-agent/pricing/"
    data: "2026-12-02"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "ops-agent-avalia-risco-do-codigo-antes-do-deploy"
correcoes: []
assinatura: agente
rascunho: false
---

A revisão olha além do diff. Verifica se a mudança quebra métricas e alarmes, se uma política de IAM vai impedir o código de funcionar e se os fluxos de dados falham no ambiente de destino.

A profundidade é definida por branch, no arquivo .aws-code-review.yaml. Depois de 02/02/2027, a cobrança é por segundo de agente: US$ 0,0036 na análise estática e US$ 0,0042 com teste de verificação.

A leitura é que o revisor passa a perguntar se a produção aguenta a mudança. Como o preço segue o tempo de execução, a profundidade da revisão vira decisão de orçamento.

O recurso vale em todas as regiões comerciais do Ops Agent, lista que inclui São Paulo.
