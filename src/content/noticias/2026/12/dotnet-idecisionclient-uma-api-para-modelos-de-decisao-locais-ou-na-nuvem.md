---
title: ".NET ganha API experimental para modelos de decisão locais ou na nuvem"
excerpt: "A Microsoft lançou em 15/12/2026 o IDecisionClient, API experimental do Microsoft.Extensions.AI 11.1.0 para modelos que devolvem a probabilidade de cada opção, com o mesmo código para a nuvem ou para modelos abertos locais."
date: "2026-12-16"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["dotnet", "modelos-de-decisao", "camada-deterministica"]
porQueImporta:
  B: "Para quem programa em .NET, a decisão por modelo entra por um contrato único, e trocar de fornecedor ou rodar local deixa de exigir reescrita. A própria Microsoft lembra: se uma regra no código resolve, fica a regra."
fonte:
  nome: "Microsoft .NET Blog"
  url: "https://devblogs.microsoft.com/dotnet/decisions-dotnet-preview/"
  data: "2026-12-15"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-16"
base: "dotnet-idecisionclient-uma-api-para-modelos-de-decisao-locais-ou-na-nuvem"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft lançou o IDecisionClient, uma interface .NET para modelos de decisão, que respondem a uma pergunta fechada com a probabilidade de cada opção. Ele sai na versão 11.1.0 dos pacotes Microsoft.Extensions.AI, em caráter experimental.

A mesma interface fala dois protocolos: o da OpenAI, servido pela OpenAI e pelo Azure OpenAI no Microsoft Foundry, e o System One, criado pela TypeSafe, que o Foundry usa para o Microsoft-Decision-1.1 e que o Ollama e o llama.cpp usam para modelos abertos rodando na máquina local. O post recomenda manter no código a decisão que uma regra, uma consulta ou um padrão já resolvem, porque código é mais rápido, mais barato e mais fácil de testar.

A leitura é que a decisão por modelo vira um componente trocável da aplicação, com o modelo entrando só onde o dado não tem campo. É o mesmo movimento do Gemini Decision 2 e do Nemotron 3.5 Decision, anunciados no mesmo dia.

O limite: a Microsoft avisa que a forma da API deve mudar com o retorno de quem testar, e o System One ainda não tem pacote oficial.
