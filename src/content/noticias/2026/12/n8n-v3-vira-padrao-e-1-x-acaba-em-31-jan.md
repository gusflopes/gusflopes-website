---
title: "n8n v3 vira a versão padrão, e o suporte à 1.x acaba em 31/01/2027"
excerpt: "Desde 01/12/2026 a v3 é a versão padrão do n8n no Cloud, no Docker Hub e no GitHub. A 2.x recebe só correções até pelo menos 01/12/2027, e a 1.x perde suporte em 31/01/2027."
date: "2026-12-03"
temas: ["agentes-negocio", "plataformas"]
ferramentas: ["n8n", "humano-no-circuito"]
porQueImporta:
  B: "Confira hoje a tag do Docker: latest e stable já apontam para a v3. Fixe uma 2.x até o relatório de migração ficar limpo e faça backup antes de subir."
  C: "Pergunte a quem cuida do seu n8n qual versão está rodando. Se for 1.x, a migração precisa de data antes do fim de janeiro."
fonte:
  nome: "n8n"
  url: "https://blog.n8n.io/n8n-v3-is-here/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "n8n (fluxos que se corrigem)"
    url: "https://blog.n8n.io/introducing-self-healing-workflows/"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "n8n-v3-vira-padrao-e-1-x-acaba-em-31-jan"
correcoes: []
assinatura: agente
rascunho: false
---

A v3 é agora a versão estável do n8n. No Cloud, ninguém muda de versão principal automaticamente. No self-hosted, quem atualiza sozinho pela tag latest ou stable já cai na v3.

A 2.x segue com correções críticas e de segurança, e recurso novo só sai na v3. O fim do suporte à 1.x foi adiado em um mês.

Também está em preview o conserto de fluxos por IA: o assistente investiga a falha e prepara a mudança, mas não publica nada sozinho. A leitura é que esse é um bom modelo de agente com dono: diff na mesa e uma pessoa que aprova.
