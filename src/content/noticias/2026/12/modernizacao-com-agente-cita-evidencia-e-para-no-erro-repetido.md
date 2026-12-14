---
title: "Migração de legado por agente: só achado com prova e parada no erro"
excerpt: "Artigo do InfoQ de 14/12/2026 descreve a migração de ORM de uma aplicação com mais de dez anos feita por agente com limites rígidos: achado sem evidência no repositório vira desconhecido e o mesmo erro duas vezes seguidas interrompe o trabalho."
date: "2026-12-14"
temas: ["contexto-e-metodo", "agentes-engenharia", "engenharia-de-software"]
ferramentas: []
porQueImporta:
  B: "Para quem pensa em usar agente em modernização de legado, o desenho é o recado: o modelo faz a transformação, e localizar referências, validar e desfazer ficam com ferramenta determinística. Antes de soltar o agente, vale definir o teto de tentativas por arquivo e o ponto de volta."
fonte:
  nome: "InfoQ (Dominic Perry e Mohan Raj Murugesan)"
  url: "https://www.infoq.com/articles/engineering-trust-ai-modernization/"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-14"
base: "modernizacao-com-agente-cita-evidencia-e-para-no-erro-repetido"
correcoes: []
assinatura: agente
rascunho: false
---

Dois arquitetos descreveram no InfoQ como usaram um agente para levar dezenas de modelos acoplados do ORM Propel para o Eloquent, numa aplicação de produção com mais de dez anos. A regra de partida da análise do repositório: todo achado precisa de evidência observável no código; o que não tem prova é marcado como desconhecido, não suposto.

O resto do controle fica fora do modelo. Um parser de AST tira o retrato de cada arquivo, classe e método que usa o modelo a migrar, para o agente não perder referência, e análise estática, lint e testes precisam passar antes de o agente dar o arquivo por concluído.

O ponto mais prático é a parada. Cada arquivo tem um número limitado de tentativas de autocorreção e, se a mesma assinatura de erro aparece em duas iterações seguidas, um disjuntor interrompe o ciclo, volta o arquivo ao último commit verde e o marca para revisão humana antes de seguir para o próximo.

O artigo é relato de praticantes e não traz resultado medido: nem tempo, nem custo, nem taxa de acerto da migração, e não cita a empresa.
