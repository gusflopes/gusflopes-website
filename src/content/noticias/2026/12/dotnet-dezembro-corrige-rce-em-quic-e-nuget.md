---
title: ".NET de dezembro corrige execução remota no QUIC e no NuGet"
excerpt: "Em 08/12/2026, a Microsoft lançou o .NET 11.0.1 e o .NET 10.0.16 com correções de execução remota de código no .NET, no Microsoft QUIC e no cliente NuGet do SDK 10. O .NET 8 e o 9 não recebem mais correção."
date: "2026-12-09"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["dotnet"]
porQueImporta:
  B: "É o primeiro pacote mensal com execução remota corrigida só no 10 e no 11. Aplicação que ficou no .NET 8 ou 9 segue exposta, e o inventário de versões vira a primeira tarefa."
  C: "Se a empresa tem sistema em .NET feito por terceiros, vale perguntar ao prestador em qual versão ele roda e quando atualiza."
fonte:
  nome: "Microsoft (blog do .NET)"
  url: "https://devblogs.microsoft.com/dotnet/dotnet-and-dotnet-framework-december-2026-servicing-updates/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "dotnet-dezembro-corrige-rce-em-quic-e-nuget"
correcoes: []
assinatura: agente
rascunho: false
---

A Microsoft publicou as atualizações de dezembro do .NET: as versões 11.0.1 e 10.0.16. O pacote corrige falhas de execução remota de código no próprio .NET, no Microsoft QUIC e no cliente NuGet do SDK do .NET 10.

O aviso lembra que o .NET 8 e o .NET 9 chegaram ao fim do suporte em 10/11/2026 e não recebem mais correções de segurança.

A leitura é de inventário: a correção existe, mas só para quem já está no 10 ou no 11. A gravidade de cada falha está nos boletins da Microsoft ligados ao aviso, e ainda não foi lida aqui.
