---
title: "Amazon lança o Ergo, modelo de pesos abertos para código e agentes"
excerpt: "A Amazon lançou em 01/12/2026 o Ergo, modelo de pesos abertos voltado a engenharia de software e agentes, disponível no Bedrock e para download no Hugging Face."
date: "2026-12-02"
temas: ["modelos", "agentes-engenharia", "custo-e-precificacao"]
ferramentas: ["amazon-ergo", "aws-bedrock", "kiro"]
porQueImporta:
  B: "A comparação que interessa é custo e tempo por tarefa concluída no seu repositório, não o preço do token. O modelo já roda no Bedrock com Kiro, Codex e OpenCode; separe dez tarefas reais e meça contra o que usa hoje."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/amazon-ergo"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS Docs"
    url: "https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html"
    data: "2026-12-01"
    tipo: primaria
  - nome: "Hugging Face (licença)"
    url: "https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "amazon-ergo-modelo-aberto-da-amazon-para-codigo"
correcoes: []
assinatura: agente
rascunho: false
---

A Amazon lançou o Ergo, modelo de raciocínio com pesos abertos para engenharia de software e fluxos com agentes. Ele está no Amazon Bedrock a US$ 1 por milhão de tokens de entrada e US$ 3 de saída no perfil Global, e os pesos podem ser baixados.

Na avaliação interna da Amazon, o Ergo levou em média 14,3 minutos e US$ 1,41 por tarefa de engenharia de software. No mesmo conjunto, a própria Amazon mostra modelos fechados da geração atual com taxa de acerto maior.

A leitura é que a disputa mudou de unidade: de preço por token para custo por tarefa concluída. Um modelo mais barato que erra mais só compensa se a verificação for barata, e isso depende dos testes de cada time.

A licença é própria e gratuita, inclusive para uso comercial, com contrato à parte para negócio grande de modelo como serviço. No Bedrock só há inferência entre regiões: São Paulo pode originar a chamada pelo perfil Global, mas o pedido pode ser processado em outra região.
