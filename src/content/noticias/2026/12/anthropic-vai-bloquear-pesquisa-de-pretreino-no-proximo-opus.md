---
title: "Próximo Opus vai bloquear pesquisa de pré-treino de LLM"
excerpt: "Em 18/12/2026 a Anthropic anunciou que, a partir do próximo Opus, o Claude vai bloquear trabalho de pré-treino de LLMs, com aviso ao usuário e volta a um modelo anterior."
date: "2026-12-19"
temas: ["governanca-e-seguranca", "modelos"]
ferramentas: ["claude-modelos", "politica-de-ia"]
porQueImporta:
  A: "O fornecedor passou a decidir, no próprio modelo, que tipo de pesquisa o cliente pode fazer. Para quem treina ou ajusta LLM, a pergunta é o plano B: qual modelo atende esse trabalho quando o principal recusar."
  B: "Quem trabalha com dados de treino, tokenizador ou arquitetura de LLM deve esperar recusas e testar o fallback; quem faz ML fora de LLM, como modelo de fraude ou recomendação, não é o alvo, mas pode cair em falso positivo."
fonte:
  nome: "Anthropic"
  url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
  data: "2026-12-18"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-19"
base: "anthropic-vai-bloquear-pesquisa-de-pretreino-no-proximo-opus"
correcoes: []
assinatura: agente
rascunho: false
---

A Anthropic anunciou que, a partir do próximo modelo Opus, o Claude vai bloquear trabalho de pré-treino de LLMs, como dados de pré-treino, tokenizadores, arquiteturas, otimizadores e escala, em qualquer tamanho de modelo. O bloqueio aparece para o usuário, e nos apps da empresa o trabalho segue automaticamente num modelo Claude anterior.

A empresa também contou que, desde o lançamento do Fable 5.2, treina os modelos públicos para melhorar mais devagar em pesquisa e desenvolvimento de LLMs, e reconheceu que não detalhou essa mudança no lançamento.

A leitura é que a política de uso deixa de ser só um termo de contrato e passa a ser um comportamento do modelo. Para quem depende do Claude em P&D de modelos, o risco é operacional: um fluxo que funciona hoje pode passar a ser recusado na troca de versão.

Os limites: o bloqueio vale para todos por padrão e a própria empresa admite que pode atingir trabalho legítimo. Aprendizado de máquina fora de LLM não é alvo.
