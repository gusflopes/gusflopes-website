---
title: "Claude liga escrita no Microsoft 365 e lança painel de segurança"
excerpt: "Em 09/12/2026, a Anthropic pôs o Security Center em GA no Claude Enterprise e começou a ligar, em etapas, as ferramentas de escrita do conector Microsoft 365 nas organizações Team e Enterprise que não as bloquearam."
date: "2026-12-10"
temas: ["governanca-e-seguranca", "agentes-negocio"]
ferramentas: ["claude", "microsoft-365"]
porQueImporta:
  A: "Uma permissão nova pode valer sem decisão de ninguém: se o admin não bloquear, o Claude ganha escrita no Microsoft 365. O Security Center é o lugar para conferir o que está ligado antes disso."
  C: "Quem administra o Claude da empresa deve revisar os conectores agora e decidir quais ferramentas de escrita ficam bloqueadas, antes que o \"Always allow\" de alguém valha numa tarefa agendada."
fonte:
  nome: "Claude (changelog)"
  url: "https://claude.com/changelog/microsoft-365-write-tools-turning-on"
  data: "2026-12-09"
  tipo: primaria
outrasFontes:
  - nome: "Claude (changelog)"
    url: "https://claude.com/changelog/security-center-is-generally-available"
    data: "2026-12-09"
    tipo: primaria
apuradoEm: "2026-12-10"
base: "claude-security-center-ga-e-escrita-do-m365-liga-com-sempre-perguntar"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic começou a ligar, aos poucos, as ferramentas de escrita do conector Microsoft 365 no Claude, no modo "Always ask". A mudança vale para organizações Team e Enterprise que adicionaram o conector antes de 09/11 e não bloquearam essas ferramentas. Se um membro já tinha marcado a ferramenta como "Always allow", o Claude pode usá-la sem perguntar, inclusive no modo de aprovação automática e em algumas tarefas agendadas.

No mesmo dia, o Security Center ficou disponível para todos no Claude Enterprise: uma página que mostra o valor de cada configuração de segurança da organização e, quando há uma opção claramente melhor, o valor recomendado.

O padrão aqui é o que muda sozinho: a permissão nova chega ligada e cabe ao admin desligar. O changelog não lista quais ferramentas de escrita do Microsoft 365 entram, e a própria Anthropic diz que o Security Center segue boas práticas de configuração, não é certificação de conformidade.
