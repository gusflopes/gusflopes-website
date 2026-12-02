---
title: "ty 1.0 sai da Astral como verificador de tipos Python para produção"
excerpt: "A Astral lançou em 01/12/2026 o ty 1.0, verificador de tipos e language server de Python escrito em Rust, e passou a recomendá-lo para uso em produção."
date: "2026-12-02"
temas: ["engenharia-de-software"]
ferramentas: ["astral-ty"]
porQueImporta:
  B: "Verificação de tipos rápida cabe dentro do ciclo do agente de código, não só no CI. Teste em paralelo ao mypy ou ao Pyright num repositório e compare os erros apontados antes de trocar o que bloqueia o merge."
fonte:
  nome: "Astral"
  url: "https://astral.sh/blog/ty-1.0"
  data: "2026-12-01"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-02"
base: "ty-1-0-type-checker-python-padrao-na-openai"
correcoes: []
assinatura: agente
rascunho: false
---

A Astral, que mantém o uv e o Ruff, lançou a versão 1.0 do ty, verificador de tipos e language server de Python escrito em Rust. A empresa diz que ele está pronto para produção.

Na OpenAI, onde o ty é hoje o verificador padrão, a migração trouxe mediana de 24 vezes mais velocidade, segundo o post. Na suíte de conformidade de tipos do Python, a Astral registra 14 falsos positivos do ty, contra 190 do mypy.

A leitura é que o tipo virou um freio barato para código gerado por agente: quanto mais rápida a checagem, mais cedo o erro volta para quem escreveu, pessoa ou modelo. Falso positivo conta tanto quanto velocidade, porque alerta errado ensina todos a ignorar a ferramenta.

Os números são da própria Astral, que chama a suíte de aproximação imperfeita da correção no mundo real.
