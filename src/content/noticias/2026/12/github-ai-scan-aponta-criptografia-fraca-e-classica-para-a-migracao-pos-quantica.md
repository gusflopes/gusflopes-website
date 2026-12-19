---
title: "AI Scan do GitHub aponta cripto clássica para a migração pós-quântica"
excerpt: "Em 18/12/2026 o AI Scan do code scanning do GitHub passou a alertar, em prévia pública, sobre criptografia fraca e sobre criptografia clássica a revisar na migração pós-quântica, ligado por padrão para quem já usa o AI Scan."
date: "2026-12-19"
temas: ["governanca-e-seguranca", "engenharia-de-software"]
ferramentas: ["github-code-security", "criptografia-pos-quantica"]
porQueImporta:
  B: "Quem já usa o AI Scan passa a ver, nos alertas do repositório, onde o código usa cripto que vai precisar de troca. É um ponto de partida para o inventário pós-quântico, com custo em créditos de IA e minutos do Actions a cada varredura."
  A: "O plano pós-quântico de 2027 ganha uma fonte de dados dentro do repositório. Não substitui o inventário nem a avaliação de conformidade, mas mostra o tamanho do trabalho."
fonte:
  nome: "GitHub Changelog"
  url: "https://blog.github.com/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "github-ai-scan-aponta-criptografia-fraca-e-classica-para-a-migracao-pos-quantica"
correcoes: []
assinatura: agente
rascunho: false
---

O AI Scan, varredura com IA do code scanning do GitHub, passou a gerar dois tipos de alerta novos: criptografia fraca, que pode precisar de troca ou de configuração mais forte, e criptografia clássica que, mesmo sem ser fraca hoje, deve ser revista na migração pós-quântica. Os alertas estão em prévia pública e vêm ligados por padrão nos repositórios que já usam o AI Scan.

Cada varredura consome créditos de IA do Code Security e minutos do GitHub Actions.

A leitura é que o fio pós-quântico ganhou ferramenta de inventário no lugar onde o código mora: o alerta aponta o trecho e explica o motivo, não só o nome do algoritmo. Para o time, o próximo passo é decidir quem trata esses alertas antes que virem ruído.

Os limites: o próprio GitHub diz que os alertas não são inventário criptográfico completo nem avaliação de conformidade, e o recurso não existe no GitHub Enterprise Server.
