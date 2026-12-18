---
title: "Workspace passa a enviar log de auditoria direto ao Cloud Logging"
excerpt: "Desde 17/12/2026, o administrador do Google Workspace pode enviar em quase tempo real os eventos de auditoria de apps como Gmail, Drive e Chat para um projeto do Google Cloud Logging, e dali para um SIEM."
date: "2026-12-18"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["google-workspace"]
porQueImporta:
  C: "Quem responde por TI e conformidade ganha um caminho direto para guardar e cruzar o log do Workspace com o resto da segurança, com retenção e região escolhidas. Vale ligar logo: o envio não traz o histórico anterior."
fonte:
  nome: "Google Workspace Updates"
  url: "https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-18"
base: "workspace-manda-log-de-auditoria-direto-ao-cloud-logging"
correcoes: []
assinatura: agente
rascunho: false
---

O Google passou a permitir que o administrador do Workspace envie os eventos de auditoria de apps escolhidos, como Gmail, Drive e Chat, para um projeto do Cloud Logging. Lá, a retenção, a região e a chave de criptografia podem ser configuradas, e os eventos podem seguir para um SIEM de terceiros.

O envio vem desligado e é ligado por domínio pelo superadministrador. Só os eventos gerados depois de ligado são enviados: o histórico anterior não vai.

A leitura é que o log do Workspace, onde cada vez mais agentes leem e-mail e documentos, deixa de ficar preso no console do administrador e entra no mesmo lugar do resto da trilha de segurança.

Os limites: só nas edições Enterprise Standard e Plus, Education Standard e Plus, Frontline Plus e Enterprise Essentials Plus; ingestão e armazenamento são cobrados no projeto do Google Cloud, que precisa ter faturamento.
