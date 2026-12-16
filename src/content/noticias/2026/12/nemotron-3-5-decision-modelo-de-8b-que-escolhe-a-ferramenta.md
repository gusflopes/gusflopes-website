---
title: "Nvidia anuncia modelo aberto de 8 bilhões feito só para decidir"
excerpt: "A Nvidia anunciou em 01/12/2026 o Nemotron 3.5 Decision, modelo de pesos abertos para escolher entre opções definidas, como classificar um chamado ou selecionar a ferramenta, previsto para meados de dezembro."
date: "2026-12-02"
temas: ["modelos", "agentes-engenharia"]
ferramentas: ["nvidia-nemotron"]
porQueImporta:
  B: "Mapeie onde seu agente usa um modelo grande para escolher entre opções fechadas. Esses pontos já têm histórico para virar conjunto de treino e teste, e são os primeiros candidatos a um modelo pequeno."
fonte:
  nome: "NVIDIA"
  url: "https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "TechCrunch"
    url: "https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model/"
    data: "2026-12-15"
    tipo: imprensa
apuradoEm: "2026-12-16"
base: "nemotron-3-5-decision-modelo-de-8b-que-escolhe-a-ferramenta"
correcoes: []
assinatura: agente
rascunho: false
---

A Nvidia anunciou o Nemotron 3.5 Decision, modelo compacto de 8 bilhões de parâmetros com pesos abertos. Ele não foi feito para conversar: escolhe entre opções definidas, como a categoria de um chamado, o modelo ou a ferramenta a usar, e avalia quando passar o caso a um modelo maior ou a uma pessoa.

O modelo pode ser ajustado com exemplos do próprio fluxo da empresa e rodar em infraestrutura própria ou na nuvem. A liberação está prevista para meados de dezembro.

A leitura é que a decisão de rota sai do modelo caro e vira componente treinável. Salesforce e AWS mostraram movimentos parecidos nas últimas semanas. O ganho possível é custo e tempo de resposta; o trabalho é manter o conjunto de exemplos em dia quando as opções mudam.

Ainda não há o que testar. O comunicado não nomeia a licença nem traz medição específica deste modelo. **Atualização em 16/12/2026:** segundo o TechCrunch, a Nvidia liberou o modelo em 15/12, de graça no Hugging Face, com instruções para pós-treiná-lo com os dados do próprio cliente. A empresa cita CrowdStrike, Docusign, SAP, ServiceNow e Thoughtworks entre os que já o usam. A licença segue sem ser nomeada na reportagem.
