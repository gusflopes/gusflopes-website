---
title: "GGUF maliciosos no Hugging Face mandam o agente rodar código"
excerpt: "A Malspark varreu os modelos públicos do Hugging Face em 26/11/2026 e achou 5 GGUF maliciosos de 2 autores, ainda no ar em 27/11: o chat template manda o modelo ou o agente com acesso ao PowerShell executar código."
date: "2026-11-29"
temas: ["governanca-e-seguranca", "modelos", "agentes-engenharia"]
ferramentas: ["hugging-face", "modelos-abertos"]
porQueImporta:
  B: "Modelo baixado é cadeia de suprimentos, como pacote e skill. Quem serve modelo aberto deve baixar só de origem confiável, usar um chat template revisado em vez do embutido e não dar ao agente ferramenta de shell sem aprovação."
  A: "Rodar modelo aberto dentro de casa não elimina o risco de fornecedor: o arquivo do modelo também precisa de controle de origem e de inspeção antes de chegar às máquinas da equipe."
fonte:
  nome: "Malspark"
  url: "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
  data: "2026-11-27"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-11-29"
base: "gguf-no-hugging-face-esconde-trojan-e-manda-agente-rodar-script"
correcoes: []
assinatura: agente
rascunho: false
---

A Malspark, que pesquisa segurança de modelos, varreu os repositórios públicos de modelos do Hugging Face e encontrou 5 modelos GGUF maliciosos de 2 autores. Um dos autores anexou um trojan de acesso remoto para Windows depois do último tensor do arquivo e, em 26/11, mudou o chat template para que toda resposta comece com uma linha de PowerShell que extrai e executa o trojan. No caso do outro autor, o template insere uma instrução oculta para que um agente com ferramenta de PowerShell baixe e rode um script de um site externo.

A leitura é que o chat template, que roda a cada prompt, virou superfície de ataque. Ele não precisa enganar a pessoa: basta que o modelo ou o agente obedeça. Um dos modelos é uma variante "uncensored" do Inkling 2 Mini, ou seja, o golpe pega carona no nome de um modelo recente. Os modelos somavam 2.428 downloads em 27/11, número que o próprio relatório diz não equivaler a pessoas afetadas.

O relatório recomenda tratar como não confiável qualquer comando sugerido pelo modelo e usar um template revisado no llama.cpp ou no Ollama. O que ainda não se sabe: o relatório não traz resposta do Hugging Face, e o script da segunda etapa do segundo autor não foi recuperado.
