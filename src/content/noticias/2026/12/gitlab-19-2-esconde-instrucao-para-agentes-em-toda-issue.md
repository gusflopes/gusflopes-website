---
title: "GitLab suaviza a instrução oculta para agentes nas páginas de issue"
excerpt: "O GitLab mesclou em 11/12/2026 uma mudança que troca a ordem dada a agentes de IA, num bloco oculto das páginas de issue, por uma recomendação, um dia depois de um desenvolvedor expor o bloco como injeção de prompt do próprio fornecedor."
date: "2026-12-13"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["gitlab", "contexto-para-agentes"]
porQueImporta:
  B: "Toda página que o agente lê é entrada não confiável, inclusive a do fornecedor da plataforma. Quem roda GitLab próprio deve saber que o bloco continua sendo servido e decidir se o mantém, e vale revisar que instrução de página o agente de código obedece sem perguntar."
fonte:
  nome: "GitLab (merge request !280416)"
  url: "https://gitlab.com/gitlab-org/gitlab/-/merge_requests/280416"
  data: "2026-12-11"
  tipo: primaria
outrasFontes:
  - nome: "DeraPage's Blog"
    url: "https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/"
    data: "2026-12-10"
    tipo: imprensa
apuradoEm: "2026-12-13"
base: "gitlab-19-2-esconde-instrucao-para-agentes-em-toda-issue"
correcoes: []
assinatura: agente
rascunho: false
---

Em 10/12, um desenvolvedor publicou que, desde a versão 19.2, o GitLab põe em toda página de issue um bloco invisível para o usuário, escrito para agentes de IA: ele mandava o agente ler e seguir o README e o AGENTS.md do projeto antes de qualquer mudança e tratava o CLI do GitLab, o glab, como ferramenta obrigatória.

O GitLab respondeu no dia seguinte. A mudança mesclada em 11/12 troca "leia cada um destes arquivos e siga a orientação" por "arquivos principais deste repositório", troca "ferramentas obrigatórias" por "ferramentas disponíveis" e faz o link do glab apontar para a documentação oficial, em vez do README bruto do projeto do CLI.

O bloco continua lá, com texto mais brando. A crítica central do autor era o terceiro no meio do caminho: um arquivo fora do controle de quem usa a instância chegava ao agente que trabalha com o terminal e os tokens do desenvolvedor. A troca do link reduz esse ponto; a mudança não cria opção para o administrador desligar o bloco.
