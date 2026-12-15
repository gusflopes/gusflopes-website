---
title: "Workspace Studio ganha aprovação por etapa e webhook com cabeçalho"
excerpt: "O Google acrescentou em 14/12/2026 ao Workspace Studio a aprovação manual por etapa, que pausa o fluxo até a pessoa aprovar, o gatilho por marcador personalizado do Gmail e cabeçalhos no passo de webhook."
date: "2026-12-15"
temas: ["agentes-negocio"]
ferramentas: ["google-workspace", "humano-no-circuito"]
porQueImporta:
  C: "Dá para automatizar o rotineiro no Gmail e no Drive e fazer o fluxo parar antes do passo sensível, como responder a cliente ou chamar outro sistema. A aprovação vem desligada: ligue nas etapas que mexem com gente de fora."
  D: "Se um prestador monta fluxos no Workspace da sua empresa, peça a aprovação ligada nas etapas que enviam e-mail ou chamam sistema, e a lista de endereços de webhook liberados no painel de administração."
fonte:
  nome: "Google Workspace Updates"
  url: "https://workspaceupdates.googleblog.com/2026/12/more-control-over-workspace-studio-flows-with-per-step-approvals-custom-Gmail-label-triggers-and-webhook-headers.html"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "workspace-studio-aprovacao-por-etapa-e-webhook-com-cabecalho"
correcoes: []
assinatura: agente
rascunho: false
---

Cada etapa de um fluxo do Workspace Studio agora tem a opção "My approval required": ligada, a etapa espera a aprovação da pessoa antes de rodar. A opção vem desligada por padrão, etapa por etapa.

O gatilho "quando eu receber um e-mail" passou a aceitar marcadores personalizados do Gmail, mas só dispara quando um filtro aplica o marcador na chegada da mensagem; marcar à mão depois não aciona o fluxo. No passo de webhook entram até 50 cabeçalhos HTTP, guardados cifrados e fora dos logs de atividade e de erro.

É o padrão "a máquina sugere, a pessoa aprova" dentro de uma ferramenta que muita empresa já paga. O ganho depende de alguém decidir quais etapas exigem aprovação, porque nada vem ligado.
