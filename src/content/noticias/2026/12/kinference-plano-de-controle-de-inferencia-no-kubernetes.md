---
title: "Buoyant abre o Kinference, controle de inferência no Kubernetes"
excerpt: "A Buoyant, do Linkerd, lançou o Kinference, plano de controle de código aberto sobre o vLLM que roteia pedidos pelo cache KV da GPU. O anúncio é de 04/11/2026; o projeto ainda se declara alfa."
date: "2026-12-14"
temas: ["plataformas", "custo-e-precificacao"]
ferramentas: ["kinference", "vllm", "kubernetes"]
porQueImporta:
  B: "Quem serve modelo próprio em Kubernetes pode tirar a lição mesmo sem adotar um projeto alfa: balanceamento que ignora o cache KV refaz trabalho na GPU. Vale medir o tempo até o primeiro token da carga real antes de comprar mais placa."
fonte:
  nome: "Buoyant"
  url: "https://buoyant.io/newsroom/buoyant-announces-kinference-an-open-source-inference-serving-platform-for-kubernetes/"
  data: "2026-11-04"
  tipo: primaria
outrasFontes:
  - nome: "InfoQ"
    url: "https://www.infoq.com/news/2026/12/kinference-kubernetes/"
    data: "2026-12-14"
    tipo: imprensa
apuradoEm: "2026-12-14"
base: "kinference-plano-de-controle-de-inferencia-no-kubernetes"
correcoes: []
assinatura: agente
rascunho: false
---

A Buoyant, criadora do Linkerd, anunciou em 04/11 o Kinference, um plano de controle de inferência para Kubernetes, de código aberto, que fica sobre o motor vLLM. Ele escolhe para onde mandar cada pedido olhando o cache KV já carregado na GPU e a fila de cada réplica, para não repetir trabalho.

Segundo a empresa, num tipo de carga o tempo mediano até o primeiro token caiu 95% em relação ao balanceamento padrão do Kubernetes. É medição da própria Buoyant, num único tipo de carga, contra o balanceador comum, e não contra alternativas do mesmo tipo, como o llm-d.

O InfoQ, que trouxe o projeto em 14/12, lembra que o README o chama de software alfa e que regras como limite de tokens e controle de admissão ainda estão em desenvolvimento. Ou seja: o anúncio fala em disponibilidade geral, mas o código ainda não tem estrada de produção.
