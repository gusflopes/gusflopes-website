---
title: "Cloudflare abre skill de auditoria que achou 7 de 10 bugs conhecidos"
excerpt: "Em 09/12/2026, a Cloudflare liberou em código aberto a nova versão da sua skill de auditoria de segurança, que roda em agentes como Claude Code, Codex e OpenCode; no teste da própria empresa, achou 7 de 10 bugs já corrigidos."
date: "2026-12-10"
temas: ["agentes-engenharia", "governanca-e-seguranca", "contexto-e-metodo"]
ferramentas: ["agent-skills", "cloudflare"]
porQueImporta:
  B: "Quem já usa agente de código ganha uma auditoria de segurança pronta para rodar no próprio repositório, com custo por execução declarado. Vale testar num repositório com falhas já conhecidas antes de confiar no resultado."
  A: "A auditoria por agente passa a ter preço por repositório na mesa. Dá para comparar com o custo de um pentest pontual, lembrando que o número é do teste da própria Cloudflare."
fonte:
  nome: "Cloudflare"
  url: "https://blog.cloudflare.com/new-security-audit-skill/"
  data: "2026-12-09"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-10"
base: "cloudflare-skill-de-auditoria-acha-7-de-10-bugs-por-19-dolares-o-repo"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare publicou em código aberto a nova versão da sua skill security-audit, que funciona no OpenCode, no Claude Code e no Codex. A própria empresa descreve a skill como um harness disfarçado de skill: scripts planejam, dividem e juntam o trabalho, e o modelo só revisa o código e confere o que encontrou.

No teste da Cloudflare com 10 bugs de repositórios dela que já tinham sido corrigidos, uma execução achou 7, encontrou a parte crítica de um oitavo e deixou passar 2. O teste custou cerca de US$ 19 por repositório em uso de modelo.

A leitura é a de sempre na casa: quanto mais da lógica sai do prompt e vai para o código, mais repetível fica o resultado. O limite é que teste, bugs e custo são da própria Cloudflare, sem verificação independente, e o gasto real depende do tamanho do repositório e do modelo escolhido.
