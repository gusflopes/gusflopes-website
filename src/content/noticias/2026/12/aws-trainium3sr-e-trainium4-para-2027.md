---
title: "Amazon separa leitura e geração em chips distintos com o Trainium3SR"
excerpt: "A Amazon apresentou em 01/12/2026 o Trainium3SR, sistema que junta o Trainium3 a um chip com SRAM para gerar tokens mais rápido, e prevê o Trainium4 para o segundo semestre de 2027."
date: "2026-12-02"
temas: ["plataformas", "modelos"]
ferramentas: ["aws-trainium", "nvidia-gpus"]
porQueImporta:
  B: "Em agente de código, boa parte da espera é geração de token. Não há o que configurar agora; vale acompanhar quais modelos do Bedrock passam a rodar nesse hardware e se a velocidade vem com preço diferente."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "aws-trainium3sr-e-trainium4-para-2027"
correcoes: []
assinatura: agente
rascunho: false
---

A Amazon apresentou o Trainium3SR, sistema de inferência em dois chips: o Trainium3 lê o prompt, e um chip novo, com memória SRAM, gera a resposta. Nele, o modelo Ergo chega a até 2.200 tokens de saída por segundo, segundo a empresa. O acesso está em preview limitado.

O Trainium4 está previsto para o segundo semestre de 2027.

A leitura é que a velocidade de resposta virou produto: ler um contexto grande e escrever a saída têm gargalos diferentes, e tratar cada um no seu chip é a aposta para baratear e acelerar agentes que fazem muitas chamadas.

Os números são da Amazon, e a página não informa preço. O efeito para o cliente depende de quando outros modelos do Bedrock forem levados ao novo hardware.
