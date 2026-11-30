---
title: "Desenvolvedor monta fábrica caseira que isola o Claude Code"
excerpt: "Dmitry Kudryavtsev descreveu em 29/11/2026 como montou em casa uma estrutura para agentes de código: VMs em rede separada, segredos fora do alcance do agente, sessões do Claude Code abertas por webhook e main protegido."
date: "2026-11-30"
temas: ["agentes-engenharia", "governanca-e-seguranca"]
ferramentas: ["claude-code", "humano-no-circuito"]
porQueImporta:
  B: "É a versão pequena do que uma plataforma interna precisa antes de deixar agente de código rodar sozinho: rede isolada, nenhuma chave na máquina do agente, deploy fora do alcance dele e merge só com revisão humana. Serve de checklist para conferir o que o seu ambiente já cobre."
fonte:
  nome: "Dmitry Kudryavtsev (kudmitry.com)"
  url: "https://kudmitry.com/articles/self-hosted-software-development-factory/"
  data: "2026-11-29"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-30"
base: "fabrica-de-software-caseira-isola-claude-code"
correcoes: []
assinatura: agente
rascunho: false
---

O desenvolvedor Dmitry Kudryavtsev publicou no blog dele como montou em casa uma "fábrica" de desenvolvimento com Claude Code. As máquinas virtuais dos agentes ficam numa rede separada da rede dos serviços (Proxmox com VLANs), e as chaves de API ficam num proxy de segredos: a VM do agente não guarda nenhuma.

O fluxo parte do Forgejo, o servidor git dele: uma issue marcada para pesquisa, plano ou implementação dispara um webhook que abre uma sessão do Claude Code em tmux, numa worktree. Jobs agendados rodam com um usuário sem privilégio e só pedem ações (abrir issue ou PR) por um intermediário que limita o que podem fazer. O main é protegido: o agente não faz push, e o autor revisa tudo antes do merge.

O desenho mais interessante é o que ele tirou do alcance do agente: o deploy saiu do CI do Forgejo, que guardava as chaves SSH de produção, e passou para outra ferramenta, acionada só depois de um main aprovado.

É um relato individual, sem número de custo nem de resultado. O próprio autor aponta os limites: uma mudança maliciosa ainda pode passar na revisão e chegar a produção, jobs que leem entrada externa são mais arriscados, e o conhecimento compartilhado entre agentes segue sem solução.
