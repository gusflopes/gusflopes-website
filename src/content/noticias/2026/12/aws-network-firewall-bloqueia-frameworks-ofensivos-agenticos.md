---
title: "AWS Network Firewall passa a bloquear frameworks de ataque agênticos"
excerpt: "A AWS incluiu em 14/12/2026, nas regras gerenciadas de active threat defense do Network Firewall, indicadores de comprometimento de frameworks ofensivos agênticos como HexStrike, PentAGI e Strix."
date: "2026-12-15"
temas: ["governanca-e-seguranca"]
ferramentas: ["aws-network-firewall", "artex"]
porQueImporta:
  B: "Quem já usa a regra gerenciada não precisa mexer em nada. O recado é outro: ataque conduzido por agente já tem categoria própria nas defesas, e vale conferir se o tráfego das suas VPCs passa pelo firewall."
fonte:
  nome: "AWS What's New"
  url: "https://aws.amazon.com/about-aws/whats-new/2026/12/aws-network-firewall-agentic-offensive-frameworks"
  data: "2026-12-14"
  tipo: primaria
outrasFontes: []
apuradoEm: "2026-12-15"
base: "aws-network-firewall-bloqueia-frameworks-ofensivos-agenticos"
correcoes: []
assinatura: agente
rascunho: false
---

A AWS acrescentou ao grupo de regras gerenciadas de active threat defense do Network Firewall os indicadores de comprometimento de frameworks ofensivos agênticos, entre eles ARTEX, HexStrike, PentAGI e Strix. Com isso, o firewall bloqueia o tráfego de e para a infraestrutura ligada a essas ferramentas.

As regras de active threat defense vêm ligadas por padrão nas políticas do Network Firewall, e o cliente não precisa atualizar nada. A mudança vale em todas as regiões onde o serviço existe, incluindo GovCloud e China.

O atacante automatizado ganhou categoria própria na regra do firewall. A AWS não informa quantos ataques desse tipo viu.
