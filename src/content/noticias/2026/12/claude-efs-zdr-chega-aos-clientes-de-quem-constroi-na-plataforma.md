---
title: "Quem constrói sobre o Claude já pode oferecer retenção zero ao cliente"
excerpt: "Desde 17/12/2026, em beta pública, empresas que constroem produtos na Claude Platform podem oferecer retenção zero de dados com o Enterprise Frontier Safeguards aos próprios clientes, com o log de segurança guardado fora da Anthropic."
date: "2026-12-18"
temas: ["governanca-e-seguranca", "plataformas"]
ferramentas: ["claude-api", "politica-de-ia", "identidade-de-agentes"]
porQueImporta:
  A: "Ao contratar um produto feito sobre o Claude, dá para pedir retenção zero e perguntar quem guarda o log de segurança e quem revisa os casos marcados: o fornecedor ou a sua própria empresa."
  B: "Quem vende produto sobre o Claude para banco, escritório ou saúde ganha resposta de contrato para a objeção do dado, mas passa a ter de decidir quem cuida do bucket e da revisão dos alertas."
fonte:
  nome: "Claude (artigo)"
  url: "https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards"
  data: "2026-12-17"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-18"
base: "claude-efs-zdr-chega-aos-clientes-de-quem-constroi-na-plataforma"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic abriu em beta pública a possibilidade de quem constrói produtos sobre o Claude oferecer retenção zero de dados (ZDR) aos próprios clientes, com o monitoramento automático de segurança do Enterprise Frontier Safeguards. Até aqui, o EFS com ZDR servia ao uso interno da empresa contratante.

Os dados do monitoramento ficam numa conta de nuvem do cliente ou do construtor (Amazon S3 ou Google Cloud Storage), e a Anthropic diz que não guarda nem revisa entradas e saídas. Cada cliente final ganha um identificador próprio, para que um abuso restrinja só aquele cliente, não a organização inteira.

A leitura é que a objeção "meu dado fica lá" deixa de depender de confiança e passa a ser desenho de contrato. A escolha que sobra é operacional: quem paga e guarda o bucket, e quem revisa os casos de segurança que o sistema abrir.

Os limites: é beta, e tanto a empresa quanto o cliente precisam ser elegíveis; o armazenamento é cobrado pela nuvem do dono do bucket.
