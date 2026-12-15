---
title: "npm vai expirar token que dispensa 2FA a partir de 28/02/2027"
excerpt: "O npm anunciou em 14/12/2026 que pretende expirar, em 28/02/2027, todos os tokens granulares que dispensam 2FA e têm permissão de publicação direta. Quem publica pelo CI deve migrar para trusted publishing."
date: "2026-12-15"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["npm"]
porQueImporta:
  B: "Todo pipeline que publica pacote npm com token fixo tem prazo. Levante agora quais repositórios usam esse token e migre para trusted publishing, que dispensa segredo de longa duração no CI."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "npm-encerra-token-que-dispensa-2fa-em-28-fev-2027"
correcoes: []
assinatura: agente
rascunho: false
---

O npm vai encerrar a publicação direta com tokens granulares que dispensam a autenticação em dois fatores. A meta é 28/02/2027: nessa data, todos esses tokens com permissão de publicação direta expiram automaticamente. O npm diz que está "mirando" a data, então ela ainda pode mudar.

Quem publica direto do CI deve passar para o trusted publishing. Quem precisa manter o token tem a publicação em etapas, em que um mantenedor aprova cada versão com 2FA. A publicação direta feita com 2FA continua valendo.

O recado para a cadeia de suprimento é direto: credencial longa guardada no CI está com os dias contados, e a troca é por identidade do próprio pipeline.
