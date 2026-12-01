---
title: "GKE passa a autorizar agente por ferramenta MCP, fora do código"
excerpt: "O Google Cloud levou em 30/11/2026 a governança de agentes ao GKE: cada agente ganha identidade e registro, e o Agent Gateway permite ou nega cada ferramenta MCP na rede, com ingress e egress em preview."
date: "2026-12-01"
temas: ["governanca-e-seguranca", "agentes-engenharia", "plataformas"]
ferramentas: ["google-kubernetes-engine", "mcp", "identidade-de-agentes"]
porQueImporta:
  B: "A permissão do agente desce ao nível da chamada de ferramenta e sai do código do agente: o agente não consegue mudar a própria regra. O caminho de adoção que o Google sugere serve em qualquer plataforma: liga a política em modo de teste, lê nos logs o que teria sido bloqueado e só então passa a bloquear."
fonte:
  nome: "Google Cloud Blog"
  url: "https://cloud.google.com/blog/products/networking/govern-ai-agents-for-gke-with-agent-gateway/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "gke-governa-agente-por-ferramenta-mcp"
correcoes: []
assinatura: agente
rascunho: false
---

O Google Cloud estendeu ao GKE a governança de agentes. Com um rótulo e duas anotações no Deployment, cada agente recebe uma identidade SPIFFE com certificado de vida curta e entra automaticamente no Agent Registry. A partir daí, as políticas citam agentes, servidores MCP e ferramentas pelo nome: o exemplo do post libera só a consulta de status de pedido e faz o gateway recusar o cancelamento antes de a chamada chegar ao servidor MCP.

O controle fica fora do pod, no Agent Gateway, que cobre o tráfego que chega ao agente, o que sai do cluster e o que circula dentro dele. O tráfego de entrada e o de saída estão em preview; o interno, em preview fechado. Exige GKE 1.37.1-gke.1697000 ou superior, em regiões selecionadas.

A leitura é que a regra "este agente só lê" deixa de depender de quem escreveu o agente e passa a ser aplicada pela infraestrutura, do mesmo jeito que se faz com permissão de serviço. O post separa bem as duas camadas: o controle de acesso decide se o agente pode chamar a ferramenta, e o Model Armor confere o que entra e sai da chamada.

O post não traz preço nem a lista de regiões.
