---
title: "Claude libera bloqueio do app móvel e de arquivos por rótulo do Purview"
excerpt: "A Anthropic liberou em 02/12/2026, para todos, o controle que deixa donos de planos Team e Enterprise restringir o acesso pelos apps móveis do Claude e o bloqueio de arquivos e e-mails por rótulo do Microsoft Purview."
date: "2026-12-07"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["claude", "microsoft-purview"]
porQueImporta:
  A: "O rótulo de sensibilidade que a empresa já mantém no Microsoft 365 passa a valer para o Claude sem projeto novo. Vale pedir à TI para ativar e testar o que é bloqueado antes de liberar o conector a mais gente."
  C: "Quem compra o Claude para a empresa ganha dois controles para colocar na política de uso: celular liberado ou não, e quais rótulos o Claude não lê."
fonte:
  nome: "Anthropic (changelog do Claude)"
  url: "https://claude.com/changelog"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-07"
base: "claude-admin-bloqueia-app-mobile-e-rotulo-purview-ga"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic tornou disponível para todos (GA) um controle para donos de organizações nos planos Team e Enterprise: eles podem restringir ou bloquear o acesso à organização pelos apps móveis do Claude.

No mesmo dia, o bloqueio por rótulo de sensibilidade também saiu do teste. No conector do Microsoft 365 e no Claude para Word, Excel, PowerPoint e Outlook, o Claude deixa de ler conteúdo marcado com os rótulos do Microsoft Purview que a organização bloquear.

O limite está no texto da própria Anthropic: o bloqueio por rótulo funciona "em regime de melhor esforço" (best-effort), sem garantia de cobertura total.
