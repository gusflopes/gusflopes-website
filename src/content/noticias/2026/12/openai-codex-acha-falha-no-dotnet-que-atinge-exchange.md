---
title: "Codex ajuda a achar falha no .NET que abria o Exchange sem login"
excerpt: "Em 08/12/2026, a OpenAI relatou que um pesquisador da Searchlight Cyber usou o Codex para achar uma falha no .NET para Windows que, no Exchange Server testado, permitia executar código sem login; a Microsoft já publicou a correção."
date: "2026-12-09"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["codex", "dotnet"]
porQueImporta:
  A: "Quem mantém Exchange ou SharePoint no próprio servidor deve confirmar com o time ou o prestador que a atualização de segurança da Microsoft foi aplicada. A OpenAI diz que a falha vai além desses produtos e alcança o .NET Framework instalado no Windows."
  B: "O time de infraestrutura precisa mapear onde há versões afetadas do .NET Framework, não só nos servidores de Exchange e SharePoint. E o caso mostra a IA encurtando o tempo entre achar uma falha e explorá-la."
fonte:
  nome: "OpenAI"
  url: "https://openai.com/index/vulnerability-response-with-ai/"
  data: "2026-12-08"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-09"
base: "openai-codex-acha-falha-no-dotnet-que-atinge-exchange"
correcoes: []
assinatura: agente
rascunho: false
---

Segundo a OpenAI, Adam Kues, da equipe de pesquisa da Searchlight Cyber, usou o Codex e modelos da OpenAI para achar uma vulnerabilidade grave no .NET para Windows. No Exchange Server testado, um atacante conseguia executar código sem fazer login.

A falha foi reportada à Microsoft e à CISA, a agência de cibersegurança dos EUA, e a Microsoft já publicou a atualização de segurança. A OpenAI afirma que o problema vai além do Exchange e do SharePoint e alcança o .NET Framework instalado em ambientes Windows.

A leitura tem dois lados. Para quem opera servidor próprio, o recado é aplicar a correção e conferir onde há .NET Framework afetado. Para o mercado, o caso é contado pela OpenAI, parte interessada em mostrar o Codex achando falhas, e o boletim da Microsoft com o detalhe técnico não foi lido nesta apuração.
