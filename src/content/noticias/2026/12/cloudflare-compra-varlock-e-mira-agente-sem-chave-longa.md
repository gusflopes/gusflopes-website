---
title: "Cloudflare compra o Varlock e mira agentes sem chave de longa duração"
excerpt: "A Cloudflare anunciou em 02/12/2026 que o Varlock, ferramenta open source de variáveis de ambiente e segredos, passa a fazer parte da empresa, segue sob licença MIT e deve evoluir para fluxos de credencial de agentes."
date: "2026-12-07"
temas: ["governanca-e-seguranca", "agentes-engenharia"]
ferramentas: ["cloudflare", "varlock", "identidade-de-agentes"]
porQueImporta:
  B: "É mais um fornecedor apontando para o fim da chave fixa no ambiente do agente. Vale inventariar onde agentes e pipelines leem segredo de arquivo .env e planejar a troca por credencial emitida e rotacionada."
fonte:
  nome: "Cloudflare (blog)"
  url: "https://blog.cloudflare.com/varlock-joins-cloudflare/"
  data: "2026-12-02"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-07"
base: "cloudflare-compra-varlock-e-mira-agente-sem-chave-longa"
correcoes: []
assinatura: agente
rascunho: false
---

A Cloudflare anunciou a chegada do Varlock, ferramenta open source que troca o arquivo `.env.example` por um `.env.schema` versionado, com tipos, regras e carga segura dos segredos a partir de cofres ou arquivos cifrados. O projeto continua sob licença MIT.

Para fluxos com agentes, a empresa cita como frentes de trabalho a intermediação de credenciais, identidade de bot via OpenID Connect e emissão e rotação de segredos para máquinas, e diz que pode "eventualmente" abandonar a maior parte dos segredos de longa duração.

É uma aquisição com roteiro, não um lançamento: nenhum recurso novo saiu no anúncio, e o valor da compra não foi divulgado.
