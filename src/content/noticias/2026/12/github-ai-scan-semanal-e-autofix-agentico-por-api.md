---
title: "GitHub agenda varredura por IA e manda alerta ao autofix pela API"
excerpt: "O GitHub pôs em prévia em 16/12/2026 o AI Scan semanal por repositório e liberou na API REST o envio de até 25 alertas de code scanning a uma sessão de correção por agente."
date: "2026-12-17"
temas: ["engenharia-de-software", "governanca-e-seguranca"]
ferramentas: ["github-code-security", "cobranca-por-uso"]
porQueImporta:
  B: "Dá para fechar o laço achar e corrigir por automação: varredura toda semana e alertas mandados ao agente por chamada de API. Antes de ligar em todos os repositórios, vale estimar o gasto em crédito de IA e minutos de Actions."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-16-code-scanning-automatic-triggers-for-full-repo-ai-scans-public-preview/"
  data: "2026-12-16"
  tipo: primaria
outrasFontes:
  - nome: "GitHub Changelog"
    url: "https://blog.github.com/changelog/2026-12-16-assign-code-scanning-alerts-to-agentic-autofix-with-github-rest-api/"
    data: "2026-12-16"
    tipo: primaria
apuradoEm: "2026-12-17"
base: "github-ai-scan-semanal-e-autofix-agentico-por-api"
correcoes: []
assinatura: agente
rascunho: false
---

O AI Scan, a varredura do repositório inteiro por IA, pode agora rodar toda semana no branch principal, sem disparo manual. O recurso está em prévia pública para GitHub Team e Enterprise Cloud e não existe no GitHub Enterprise Server.

Na mesma data, a API REST passou a aceitar o envio de até 25 alertas de code scanning de um repositório para uma sessão de autofix por agente, o mesmo que hoje se faz pela tela. Esse recurso é do Enterprise Cloud com Code Security ou Advanced Security.

A conta vem por uso: cada varredura, agendada ou manual, consome créditos de IA do Code Security e minutos de Actions em runners do GitHub. Com os dois recursos, a correção de vulnerabilidade pode virar rotina sem ninguém no meio; quem revisa o pull request do agente continua sendo o time.
