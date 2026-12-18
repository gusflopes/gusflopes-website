---
title: "Android ganha API que decide no celular e só chama a nuvem na dúvida"
excerpt: "O Google lançou em alfa a ML Kit Decisions API, que responde sim/não, escolhe entre opções ou dá nota sobre texto e imagem no próprio aparelho, com probabilidade calibrada para o app saber quando escalar para a nuvem."
date: "2026-12-18"
temas: ["modelos", "agentes-engenharia"]
ferramentas: ["modelos-de-decisao", "camada-deterministica", "google-ml-kit"]
porQueImporta:
  B: "Em app Android, a triagem que hoje vai inteira para um LLM na nuvem pode virar um filtro local: decide no aparelho o que é claro e só paga token e latência no que vier com confiança baixa."
fonte:
  nome: "Android Developers Blog"
  url: "https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api"
  data: "2026-12-08"
  tipo: primaria
outrasFontes:
  - nome: "InfoQ"
    url: "https://www.infoq.com/news/2026/12/google-ml-kit-decisions-alpha/"
    data: "2026-12-17"
    tipo: imprensa
apuradoEm: "2026-12-18"
base: "ml-kit-decisions-decide-no-celular-e-so-escala-para-a-nuvem-na-duvida"
correcoes: []
assinatura: agente
rascunho: false
---

A ML Kit Decisions API, em alfa, roda sobre o Gemini Nano 4 no Android e oferece três tipos de pergunta: sim ou não, escolha entre opções e nota numa escala. Cada resposta vem com probabilidade calibrada e um índice de confiança, sem o modelo gerar texto.

Segundo o Google, uma decisão simples sobre texto leva menos de algumas centenas de milissegundos na maioria dos aparelhos compatíveis. O próprio post sugere o uso como porteiro: decidir no celular e mandar ao Gemini na nuvem só o que vier ambíguo.

A leitura é que o padrão "a IA classifica, o software decide" desce para o aparelho. Para quem tem app com triagem de mensagens, conferência de foto ou roteamento de tela, a conta de nuvem e a latência passam a depender só dos casos difíceis.

Os limites: é alfa, roda só com o app em primeiro plano e só em aparelhos com Gemini Nano 4; nos demais, o app precisa de regra ou da nuvem como alternativa.
