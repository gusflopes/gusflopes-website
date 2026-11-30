---
title: "AWS abre ferramenta que pontua em qual nuvem rodar cada carga"
excerpt: "A AWS publicou em 29/11/2026 o Multicloud Placement Advisor, ferramenta open source que dá nota à escolha de nuvem para cada carga, pesando lock-in, concentração, custo e compliance. Vem do maior fornecedor do mercado."
date: "2026-11-30"
temas: ["plataformas", "governanca-e-seguranca"]
ferramentas: ["multicloud-placement-advisor"]
porQueImporta:
  A: "Dá um roteiro para a pergunta que o conselho e o jurídico fazem sobre dependência de um só fornecedor de nuvem: quais riscos pesar e com que peso. Use as perguntas como checklist, mas trate a nota com cautela: quem fez a régua também vende a nuvem."
  B: "É um método explicável para decidir onde cada carga roda, com pesos definidos pelo cliente. Antes de usar o resultado, vale abrir o código e conferir como os pesos e as perguntas tratam as outras nuvens."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/multicloud-placement-advisor/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "aws-multicloud-placement-advisor-open-source"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS publicou o Multicloud Placement Advisor, ferramenta open source sob licença Apache 2.0 que dá nota a onde cada carga de trabalho deve rodar entre os provedores de nuvem. A empresa diz que ela trata cinco riscos: viés na decisão, lock-in e portabilidade, exposição financeira, concentração e compliance.

O cliente define pesos para seus critérios e responde a perguntas sobre portabilidade da carga e capacidade do time; a nota sai de um método de decisão multicritério com teste estatístico de significância. Um modelo no Bedrock ajuda a responder o questionário, e a AWS diz que o raciocínio, as entradas e as contas ficam auditáveis.

A leitura é dupla. De um lado, transforma uma conversa que costuma ser de preferência ou de contrato em critérios escritos, que dá para apresentar e contestar. De outro, a régua vem do maior fornecedor de nuvem, e a neutralidade só se confere no código: nas perguntas, nos pesos padrão e no que a ferramenta considera portável.

Os limites: não abrimos o repositório, então não dá para dizer como a ferramenta trata as outras nuvens nem se a camada de IA exige conta na AWS. O anúncio não fala de custo do Bedrock nem de regiões.
