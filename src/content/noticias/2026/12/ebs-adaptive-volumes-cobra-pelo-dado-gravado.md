---
title: "EBS Adaptive Volumes cobram pelo dado gravado, não pelo disco todo"
excerpt: "A AWS lançou em 30/11/2026 os volumes gp3a e io2a do EBS, que cobram pelo dado efetivamente gravado. Segundo a AWS, o gp3a sai até 50% mais barato que o gp3 em volumes acima de 250 GB."
date: "2026-12-01"
temas: ["custo-e-precificacao", "plataformas"]
ferramentas: ["amazon-ebs"]
porQueImporta:
  B: "É corte de custo de armazenamento sem mexer na aplicação: a conversão do gp3 para o gp3a é feita sem parar o volume. Vale para bancos e volumes grandes com muito espaço vazio; volume pequeno, como o de boot, continua melhor no gp3."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-adaptive-volumes"
  data: "2026-11-30"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-01"
base: "ebs-adaptive-volumes-cobra-pelo-dado-gravado"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou os EBS Adaptive Volumes, em duas versões: gp3a, de uso geral, e io2a, para aplicações com muita leitura e escrita. A diferença está na cobrança: paga-se pelo dado efetivamente gravado no volume, e não pelo tamanho reservado, e o desempenho é contratado e cobrado à parte. Segundo a AWS, o gp3a reduz o custo de armazenamento em até 50% frente ao gp3 em volumes acima de 250 GB.

Os volumes atuais podem ser convertidos sem parada pelo Elastic Volumes, e o Compute Optimizer aponta quais cargas sairiam mais baratas no novo tipo.

A leitura é de FinOps, não de IA: disco provisionado "com folga" é um dos desperdícios mais comuns em nuvem, e o novo modelo tira o custo dessa folga. A conta muda com o perfil de uso; o gp3a não inclui o desempenho básico que vem no gp3, então volume pequeno ou muito cheio pode não compensar.

A AWS diz que os volumes estão na maioria das regiões, sem citar São Paulo no anúncio.
