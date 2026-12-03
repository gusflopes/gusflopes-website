---
title: "Amazon EBS ganha disco com cópia síncrona em outra zona"
excerpt: "O Amazon EBS passou a oferecer, em 30/11/2026, volumes multi-AZ (gp3 e io2), em que o dado é gravado de forma síncrona em duas zonas de disponibilidade. O failover é acionado pelo cliente."
date: "2026-12-03"
temas: ["plataformas"]
ferramentas: ["amazon-ebs"]
porQueImporta:
  C: "Para o ERP que roda numa VM só, é a cópia do disco em outra zona sem montar replicação. Escreva e ensaie o roteiro de failover: alguém precisa acionar e ter máquina na outra zona."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-multi-az-volumes/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes:
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/ebs/latest/userguide/ebs-multi-az-volumes.html"
    data: "2026-11-30"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "ebs-multi-az-disco-com-copia-sincrona-em-outra-zona"
correcoes: []
assinatura: agente
rascunho: false
---

O EBS sempre replicou o dado dentro de uma zona. Nos volumes multi-AZ, cada gravação vai também para uma segunda zona, escolhida pelo cliente.

O failover não é automático: começa com uma chamada de API e, segundo a documentação, foi projetado para terminar em menos de 10 segundos em 99% das vezes. Esse tempo é só o do volume, não o da aplicação.

A leitura é que perda zero de dado não vira retorno rápido sem roteiro testado. São Paulo não aparece na lista de regiões sem o recurso; confirme no console, e a conta, na página de preços.
