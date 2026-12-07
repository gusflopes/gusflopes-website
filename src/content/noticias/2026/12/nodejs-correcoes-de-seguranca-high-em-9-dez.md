---
title: "Node.js corrige falhas de gravidade alta nas linhas 26, 24 e 22 em 09/12"
excerpt: "O projeto Node.js avisou em 02/12/2026 que lança na quarta, 09/12, versões de segurança das linhas 26.x, 24.x e 22.x, cada uma com ao menos uma falha de gravidade alta (HIGH)."
date: "2026-12-07"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["nodejs"]
porQueImporta:
  B: "É a janela de patch da semana: reserve a quarta (ou o dia seguinte) para atualizar imagens, runtimes e pipelines que usam Node.js. Quem ainda roda versão fora de suporte não recebe correção e precisa de plano de migração."
fonte:
  nome: "Node.js (blog)"
  url: "https://nodejs.org/en/blog/vulnerability/december-2026-security-releases"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-07"
base: "nodejs-correcoes-de-seguranca-high-em-9-dez"
correcoes: []
assinatura: agente
rascunho: false
---

O projeto Node.js publicou o aviso prévio das correções de segurança de dezembro: novas versões das linhas 26.x, 24.x e 22.x saem na quarta, 09/12/2026, ou logo depois.

Nas três linhas, a falha mais grave corrigida tem classificação alta (HIGH). O aviso também lembra que versões em fim de vida são sempre afetadas quando há um release de segurança.

O aviso antecipado ainda não traz a lista de falhas nem os identificadores CVE; os detalhes saem junto com as versões. Até lá, o que dá para fazer é conferir quais serviços e imagens rodam cada linha e quais estão em versão sem suporte.
