---
title: "Certificado com CA P-256 tem prazo: Chrome recusa a partir de 15/03"
excerpt: "A Cloudflare informou em 11/12/2026 que vai reemitir até 15/01/2027 os certificados que gerencia, por causa do prazo dos navegadores para deixar de confiar em CAs com chave P-256."
date: "2026-12-12"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["criptografia-pos-quantica", "cloudflare"]
porQueImporta:
  B: "Quem usa certificado gerenciado pela Cloudflare não precisa fazer nada; quem sobe certificado próprio precisa saber de qual CA ele vem e trocá-lo antes de 23/02/2027. O inventário de certificados, inclusive os da origem, vira tarefa de janeiro."
  A: "É uma migração com data marcada que provavelmente não está no orçamento. Pergunte ao time e aos fornecedores de hospedagem se algum certificado em uso depende de CA P-256."
fonte:
  nome: "Cloudflare"
  url: "https://blog.cloudflare.com/pq-your-domain/"
  data: "2026-12-11"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-12"
base: "chrome-recusa-ca-p256-em-15-mar-e-cloudflare-reemite-ate-15-jan"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare vai reemitir até 15/01/2027 os certificados que ela gerencia na conexão entre o visitante e a sua rede. O motivo é o calendário dos navegadores, que vão deixar de confiar em autoridades certificadoras com chave P-256.

Segundo a Cloudflare, o Windows deixa de confiar nessas CAs em 23/02/2027, e o Chrome e o Edge passam a recusar essas cadeias em 15/03/2027. Quem sobe certificado próprio pode ter de trocá-lo até 23/02.

A leitura é que a migração de criptografia deixou de ser plano para o fim da década e ganhou data no calendário. As datas vêm do post da Cloudflare, que cita os programas de raiz dos navegadores; as páginas desses programas não foram conferidas aqui.
