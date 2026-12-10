---
title: "AWS Transform passa a validar o .NET modernizado, ainda sem São Paulo"
excerpt: "Em 09/12/2026, a AWS lançou em preview a validação do AWS Transform para .NET, que confere se a aplicação modernizada se comporta como a original e corrige as diferenças; a região de São Paulo não está na lista."
date: "2026-12-10"
temas: ["agentes-engenharia", "engenharia-de-software"]
ferramentas: ["aws-transform", "dotnet"]
porQueImporta:
  B: "Quem moderniza .NET com agente ganha a parte que costuma ficar para depois: a prova de que o sistema novo responde como o antigo. Vale incluir essa validação no plano de migração, conferindo a região usada."
  A: "Em migração de legado, a pergunta ao fornecedor muda de \"o código compila?\" para \"como você prova que o sistema faz o mesmo que antes?\". Aqui a resposta vem da própria ferramenta, ainda em preview."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/atx-dotnet-validation"
  data: "2026-12-09"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-10"
base: "aws-transform-valida-dotnet-modernizado-sem-sao-paulo"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS lançou em preview uma etapa de validação no AWS Transform para aplicações .NET modernizadas. A ferramenta confere se todo o código original tem equivalente, compara as telas e as respostas da API antes e depois da migração e, quando acha diferença, altera o código para corrigir.

A validação não tem custo adicional, mas a região de São Paulo não está entre as regiões em que ela foi liberada.

A modernização com agente ganha o teste de regressão que o projeto de migração costuma adiar. Os limites: é preview, a validação de telas e de API roda no Visual Studio e só com a opção "Run and validate applications" ligada no início do job.
