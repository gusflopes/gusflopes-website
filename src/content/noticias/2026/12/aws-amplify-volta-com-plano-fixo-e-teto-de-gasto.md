---
title: "AWS relança o Amplify com plano fixo e uso extra desligado por padrão"
excerpt: "A AWS relançou em 30/11/2026 o Amplify como serviço único de hospedagem, banco PostgreSQL, login e API de dados, com planos mensais fixos e sem cobrança por usuário."
date: "2026-12-02"
temas: ["engenharia-de-software", "custo-e-precificacao", "agentes-engenharia"]
ferramentas: ["aws-amplify", "agent-skills"]
porQueImporta:
  B: "O app que o agente de código gera ganha destino na AWS sem costurar três fornecedores. Antes de migrar, confira o que pausa quando a franquia acaba: para um sistema em produção, parar pode custar mais que pagar o excedente."
  D: "Se um prestador monta seu sistema na AWS, pergunte se cabe num plano fixo e o que acontece quando o limite é atingido. O teto evita a conta surpresa, mas o site pode pausar."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps/"
  data: "2026-11-30"
  tipo: primaria
outrasFontes:
  - nome: "AWS (preços)"
    url: "https://aws.amazon.com/amplify/pricing/"
    data: "2026-11-30"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "aws-amplify-volta-com-plano-fixo-e-teto-de-gasto"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS relançou o Amplify como um serviço só, com hospedagem, banco PostgreSQL, autenticação e API de dados gerada automaticamente. O deploy pode ser feito por agente de código, pela CLI ou pelo console, e os ambientes de preview têm banco próprio.

Os planos custam US$ 0, US$ 20 e US$ 45 por mês, sem cobrança por usuário. O uso extra vem desligado: quando a franquia acaba, o recurso pausa; quem liga o excedente pode definir um teto.

A leitura é que a AWS responde ao motivo que afasta desenvolvedor solo e empresa pequena: o medo da fatura aberta. O preço previsível troca o risco de custo pelo risco de parada, e essa troca precisa ser escolhida, não descoberta.

O plano cobre só o Amplify; S3, Bedrock e outros serviços são cobrados à parte. São Paulo não está entre as 9 regiões do lançamento.
