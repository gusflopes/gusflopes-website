---
title: "S3 permite definir o Intelligent-Tiering como classe padrão do bucket"
excerpt: "Desde 29/11/2026 um bucket S3 de uso geral pode ter o Intelligent-Tiering como classe padrão: objeto enviado sem classe definida vai para ela, sem mudar o código."
date: "2026-12-02"
temas: ["custo-e-precificacao", "plataformas"]
ferramentas: ["amazon-s3"]
porQueImporta:
  A: "É uma alavanca de FinOps que não depende da fila de desenvolvimento. Peça ao time a lista dos buckets que ainda gravam em S3 Standard por omissão e a simulação do custo antes de trocar."
  B: "A configuração pega só o envio sem cabeçalho de classe; o que define a classe no código segue como está. Confira o perfil dos objetos e a página de preços da classe antes de aplicar em tudo."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-intelligent-tiering-default-storage-class/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "s3-intelligent-tiering-vira-classe-padrao-do-bucket"
correcoes: []
assinatura: agente
rascunho: false
---

O Amazon S3 passou a aceitar o Intelligent-Tiering como classe de armazenamento padrão em buckets de uso geral. Um PUT sem cabeçalho de classe grava o objeto nela em vez do S3 Standard; requisições que definem a classe continuam iguais.

A mudança é feita pelo console, pela CLI ou pelo SDK, sem tocar no código de upload. Segundo a AWS, vale em todas as regiões e não tem cobrança além do preço normal da classe.

A leitura é que a economia de armazenamento deixa de depender de cada aplicação e vira decisão central da plataforma. Não é novidade de IA, mas é a ação de custo mais barata entre os anúncios da semana.

O ganho depende do padrão de acesso e do tamanho dos objetos. O anúncio não traz estimativa por perfil de uso; a conta precisa ser feita com o inventário de cada bucket.
