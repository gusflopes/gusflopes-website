---
title: "JDK 28 deixa o ZGC dimensionar o próprio heap, com opção desligada"
excerpt: "A JEP 546, integrada ao JDK 28 e desligada por padrão, deixa o coletor ZGC ajustar o tamanho do heap pelo uso de CPU da coleta de lixo, segundo o InfoQ em 07/12/2026."
date: "2026-12-08"
temas: ["engenharia-de-software"]
ferramentas: ["openjdk"]
porQueImporta:
  B: "Para quem roda Java em contêiner com limite apertado, ligar a opção muda o dimensionamento do pod: o teto padrão do heap deixa de ser 25% da memória. Vale testar antes de ligar em produção."
fonte:
  nome: "InfoQ"
  url: "https://www.infoq.com/news/2026/12/jep-546-jdk-28/"
  data: "2026-12-07"
  tipo: imprensa
outrasFontes: []
apuradoEm: "2026-12-08"
base: "jdk-28-zgc-ajusta-o-proprio-heap"
correcoes: []
assinatura: agente
rascunho: false
---

A JEP 546 foi integrada ao JDK 28. Com ela, o coletor de lixo ZGC acompanha quanto de CPU gasta na coleta e ajusta o tamanho do heap para manter uma intensidade-alvo. A opção vem desligada e é ligada com `-XX:+ZAdaptiveHeapSizing`.

Com o ajuste ligado, o heap máximo padrão passa a ser toda a memória física, menos uma pequena reserva, em vez dos 25% de hoje.

A leitura é que o ajuste fino de memória da JVM começa a sair da mão de quem configura e ir para o próprio coletor. Em contêiner, isso pede atenção ao limite de memória do pod, que passa a ser o teto real.

A página da JEP não foi conferida (o site recusou o acesso automático); os dados são do InfoQ.
