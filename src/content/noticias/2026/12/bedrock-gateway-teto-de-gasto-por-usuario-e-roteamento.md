---
title: "Bedrock Gateway põe teto de gasto por usuário e corta ao atingir"
excerpt: "A AWS anunciou em 01/12/2026, em preview fechado, o Bedrock Gateway, que aplica limite em dólar por usuário ou grupo antes de a requisição chegar ao modelo, e um roteador que escolhe o modelo a cada pedido."
date: "2026-12-02"
temas: ["custo-e-precificacao", "governanca-e-seguranca", "plataformas"]
ferramentas: ["aws-bedrock", "cobranca-por-uso"]
porQueImporta:
  A: "O limite por pessoa passa a ser barreira, não relatório do mês seguinte. Enquanto o preview é fechado, vale definir quem teria qual teto e o que acontece quando um time para no meio do mês. Essa regra é da empresa, não da ferramenta."
  B: "O roteador pode rodar em modo de teste sobre o tráfego real antes da troca. Tenha o próprio conjunto de avaliação pronto, porque a economia só vale se a qualidade da resposta se mantiver no seu caso."
fonte:
  nome: "About Amazon"
  url: "https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "AWS"
    url: "https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-02"
base: "bedrock-gateway-teto-de-gasto-por-usuario-e-roteamento"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS anunciou o Bedrock Gateway e o roteamento inteligente do Bedrock, os dois em preview fechado. No Gateway, a empresa define um limite em dólar por usuário, grupo ou papel do IAM; atingido o limite, a requisição para antes de chegar ao modelo. O roteador escolhe, a cada pedido, um modelo da mesma família conforme a dificuldade da tarefa.

Segundo a AWS, os primeiros resultados mostram qualidade comparável com custo de inferência 40% a 50% menor do que usar sempre o modelo mais capaz da família. O número é do fornecedor e compara com o cenário mais caro; quem já separa tarefa simples de tarefa difícil parte de uma base menor.

A leitura é que o controle de gasto com IA sai da planilha e entra no caminho da requisição. Isso resolve a conta que estoura, mas cria uma decisão de operação: quem aumenta o teto, com que critério e em quanto tempo.

As páginas não informam preço, regiões nem data de disponibilidade geral.
