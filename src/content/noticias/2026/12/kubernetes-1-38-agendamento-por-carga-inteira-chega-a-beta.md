---
title: "Kubernetes 1.38 põe em beta todo o agendamento por carga inteira"
excerpt: "No Kubernetes 1.38, de 17/12/2026, o agendamento por topologia e a API CompositePodGroup chegaram a beta, e com isso todo o núcleo do agendamento por carga, usado em treino de IA e lotes, está em beta pela primeira vez."
date: "2026-12-18"
temas: ["plataformas", "engenharia-de-software"]
ferramentas: ["kubernetes"]
porQueImporta:
  B: "Quem roda treino ou inferência de IA em cluster próprio pode testar o agendamento de grupos de pods sem depender só de agendadores de terceiros. Para produção, a recomendação é esperar: o GA ficou para a 1.39 e tudo vem desligado."
fonte:
  nome: "Kubernetes Blog"
  url: "https://kubernetes.io/blog/2026/12/17/kubernetes-v1-38-workload-aware-scheduling/"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-18"
base: "kubernetes-1-38-agendamento-por-carga-inteira-chega-a-beta"
correcoes: []
assinatura: agente
rascunho: false
---

O Kubernetes 1.38 levou a beta o agendamento por topologia e a API CompositePodGroup. Com o gang scheduling e a preempção por carga inteira, que já estavam em beta, todo o núcleo do agendamento por carga (workload-aware scheduling) chega a beta pela primeira vez.

Todos os feature gates dessas funções seguem desligados por padrão. O plano era levar parte do núcleo a GA nesta versão, mas o trabalho na preempção não terminou, e o GA passou a ser previsto para a 1.39.

A leitura é que o Kubernetes está trazendo para o agendador padrão o que cargas de IA precisam: subir um grupo de pods inteiro ou nenhum. A integração com Job também chegou a beta; com Deployment, entrou em alfa.
