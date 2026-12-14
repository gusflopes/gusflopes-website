---
title: "Mistral marca texto gerado: ligado no Vibe, opcional na API"
excerpt: "A Mistral lançou em 02/12/2026 a marcação de conteúdo gerado em toda a plataforma, com marca-d'água estatística nos tokens e metadados C2PA, sempre ligada no Vibe e desligada por padrão na API e no Studio."
date: "2026-12-14"
temas: ["governanca-e-seguranca", "regulacao"]
ferramentas: ["mistral-ai"]
porQueImporta:
  A: "Se a empresa precisa provar o que foi gerado por IA, a marcação existe mas depende de quem liga: na API e no Studio vem desligada. A decisão de ativar, e de guardar a prova, passa a ser da empresa, não do fornecedor."
fonte:
  nome: "Mistral AI"
  url: "https://mistral.ai/news/content-authenticity/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-14"
base: "mistral-marca-dagua-ligada-no-vibe-desligada-na-api"
correcoes: []
assinatura: agente
rascunho: false
---

A Mistral passou a marcar o que seus modelos geram de duas formas independentes: um sinal estatístico imperceptível embutido nos tokens e, nos arquivos, metadados assinados no padrão C2PA.

No Vibe, a marcação fica sempre ligada, exceto em OCR e transcrição. Na API ela vem desligada e é pedida por parâmetro em cada chamada; no Studio, o administrador enterprise liga para a organização. Para conferir, há uma API de detecção e a página pública mistral.ai/verify.

A própria Mistral diz que a detecção é estatística, erra para os dois lados e é mais confiável em textos longos.
