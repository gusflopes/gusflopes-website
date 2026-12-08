---
title: "Claude Code 2.1.339 avisa que a checagem do modo auto vai acabar"
excerpt: "A versão 2.1.339 do Claude Code, de 07/12/2026, avisa a quem conecta direto ou por gateway que a checagem de segurança embutida do modo auto está acabando, e muda o runner auto-hospedado em Kubernetes."
date: "2026-12-08"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["claude-code"]
porQueImporta:
  B: "Quem usa gateway próprio ou conexão direta vai perder uma camada de checagem que vinha pronta e precisa planejar a substituta, no servidor ou em hooks. Quem roda o runner em Kubernetes deve revisar a configuração montada e as variáveis do script antes de atualizar."
fonte:
  nome: "Anthropic (release do Claude Code no GitHub)"
  url: "https://github.com/anthropics/claude-code/releases/tag/v2.1.339"
  data: "2026-12-07"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-08"
base: "claude-code-2-1-339-runner-proprio-e-fim-da-checagem-do-modo-auto"
correcoes: []
assinatura: agente
rascunho: false
---

A versão 2.1.339 do Claude Code passou a mostrar um aviso de que a checagem de segurança embutida do modo auto está acabando. O aviso aparece nas sessões que se conectam à Anthropic direto ou por um gateway e que não recebem a checagem no servidor, que é a que substitui a embutida.

A mesma versão traz uma mudança que quebra compatibilidade no runner auto-hospedado: a configuração montada em modo somente leitura a partir de um ConfigMap ou Secret do Kubernetes passa a ser lida de outro jeito, e a nota pede revisar configurações, regras, hooks e variáveis antes de atualizar.

A leitura é que a governança do modo auto está saindo do cliente e indo para o servidor. Para quem passa pela Anthropic sem intermediário, nada muda; para quem pôs um gateway no meio, a checagem passa a ser responsabilidade de quem opera o gateway.

O changelog não diz quando a checagem embutida deixa de existir. As outras mudanças da versão estão no link da fonte.
