---
title: "AWS Credential Daemon tira a chave do disco do desenvolvedor"
excerpt: "A AWS abriu em preview, em 01/12/2026, o AWS Credential Daemon (credsd), open source, que guarda credenciais cifradas com chave em hardware e entrega acesso temporário ao CLI, a ferramentas e a agentes de IA."
date: "2026-12-03"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["aws-credential-daemon", "identidade-de-agentes"]
porQueImporta:
  B: "O agente de código roda com o seu usuário e lê o que está no seu disco. Faça o inventário das chaves em texto aberto e dê credencial e role próprias ao agente, com ou sem o credsd."
fonte:
  nome: "AWS"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-credential-daemon/"
  data: "2026-12-01"
  tipo: primaria
outrasFontes:
  - nome: "GitHub (aws/credential-daemon)"
    url: "https://github.com/aws/credential-daemon"
    data: "2026-12-01"
    tipo: primaria
apuradoEm: "2026-12-03"
base: "aws-credential-daemon-tira-chave-do-disco"
correcoes: []
assinatura: agente
rascunho: false
---

O credsd é um serviço local que tira as credenciais da AWS de arquivos em texto aberto e as sela com uma chave guardada no hardware da máquina. Quem precisa de acesso recebe credencial temporária, e cada entrega fica num registro local.

O código é aberto, sob licença Apache 2.0, e a preview roda em macOS e Linux.

A leitura é que há dois passos, e este é o primeiro. O README avisa que identificar localmente qual processo pediu a credencial é melhor esforço: para separar o agente da pessoa no CloudTrail, é preciso criar credencial e role próprias.

É pré-lançamento: comandos e formato podem mudar sem caminho de migração, e o Windows ainda não tem suporte pleno.
