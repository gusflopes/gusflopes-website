---
title: "AgentCore ganha visão da frota de agentes e quarentena em um clique"
excerpt: "A AWS lançou em 01/12/2026 a visão de frota no Agent Registry, com quarentena de agentes em um clique, e custo estimado por sessão, trace e span no AgentCore, este em preview."
date: "2026-12-02"
temas: ["agentes-engenharia", "governanca-e-seguranca", "custo-e-precificacao"]
ferramentas: ["aws-bedrock", "strands-agents", "evals"]
porQueImporta:
  B: "Custo por span põe dinheiro ao lado de latência e erro no mesmo trace. Para quem tem agente no AgentCore nas regiões do preview, é o jeito de achar a ferramenta ou o passo que encarece a tarefa."
  A: "Quarentena só ajuda se houver regra para acioná-la. Defina quem pode parar um agente em produção e quem autoriza a volta antes do primeiro incidente."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "agentcore-frota-quarentena-e-custo-por-span"
correcoes: []
assinatura: agente
rascunho: false
---

O AWS Agent Registry ganhou a visão de frota, em disponibilidade geral nas regiões onde o Registry existe. O administrador vê os agentes da organização com sinais de risco e pode isolar um agente do AgentCore Runtime com um clique ou uma chamada de API: as sessões em andamento terminam e novas ficam bloqueadas até ele ser liberado.

Em preview, o AgentCore mostra o custo estimado por sessão, trace e span, separado em inferência, computação, memória, gateway e ferramentas. Por enquanto, em Oregon, N. Virginia e Ohio.

A leitura é que faltava ao agente o que todo serviço em produção já tem: inventário, botão de parar e custo por operação. É o que separa o piloto de um sistema com dono.

A quarentena vale para agentes no AgentCore Runtime, não para toda a frota listada. Os custos são estimativas, não a fatura.
