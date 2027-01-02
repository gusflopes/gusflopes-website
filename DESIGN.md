---
name: gusflopes.dev — Cidade
description: O quadro da cidade aparece inteiro, fixo atrás da página, e dá a cor. Seções escuras são vidro índigo sobre ele; seções de leitura são folhas claras. A interface só tem neutros e o laranja da marca.
colors:
  noite: "#12243A"
  fundo: "#0B1320"
  azul: "#2B3E59"
  petroleo: "#1F3552"
  branco: "#F6F3EA"
  nevoa: "#DBD6C8"
  ocre: "#C2B7A5"
  ceu: "#BDB5A5"
  papel: "#EFEBE1"
  campo: "#E7E1D3"
  papel-2: "#E3DDCF"
  regua: "#D2CBB9"
  tinta-2: "#54514B"
  ocre-escuro: "#77726A"
  laranja: "#F97316"
  laranja-claro: "#FB923C"
  laranja-forte: "#EE6410"
  laranja-texto: "#A33300"
  erro: "#A3123A"
  erro-claro: "#FFA3B1"
typography:
  display-hero:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "clamp(2.4rem, 4vw, 3.5rem)"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.015em"
  display-hub:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "3.75rem"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.015em"
  titulo-artigo:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "3.1rem"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.012em"
  titulo-secao:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "2.6rem"
    fontWeight: 600
    lineHeight: 1.15
  titulo-card:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "1.45rem"
    fontWeight: 600
    lineHeight: 1.35
  leitura:
    fontFamily: "Literata Variable, Literata, Georgia, serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.72
  ui:
    fontFamily: "Hanken Grotesk Variable, Hanken Grotesk, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  rotulo:
    fontFamily: "Hanken Grotesk Variable, Hanken Grotesk, system-ui, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.12em"
  codigo:
    fontFamily: "JetBrains Mono Variable, JetBrains Mono, ui-monospace, monospace"
    fontSize: "0.82rem"
    fontWeight: 400
    lineHeight: 1.7
rounded:
  none: "0px"
  codigo-inline: "2px"
  avatar: "9999px"
spacing:
  gutter-mobile: "16px"
  gutter-desktop: "24px"
  secao-mobile: "64px"
  secao-desktop: "96px"
  coluna-leitura: "40rem"
  container: "80rem"
components:
  botao:
    backgroundColor: "{colors.laranja}"
    textColor: "{colors.noite}"
    rounded: "{rounded.none}"
    padding: "0 24px"
    height: "48px"
  botao-hover:
    backgroundColor: "{colors.laranja-claro}"
    textColor: "{colors.noite}"
  botao-pressionado:
    backgroundColor: "{colors.laranja-forte}"
    textColor: "{colors.noite}"
  botao-inativo:
    backgroundColor: "{colors.regua}"
    textColor: "{colors.tinta-2}"
  botao-contato:
    backgroundColor: "transparent"
    textColor: "{colors.laranja-claro}"
    rounded: "{rounded.none}"
    height: "40px"
    padding: "0 16px"
  chip-filtro:
    backgroundColor: "transparent"
    textColor: "{colors.tinta-2}"
    rounded: "{rounded.none}"
    height: "32px"
    padding: "0 12px"
  chip-filtro-ativo:
    backgroundColor: "{colors.laranja}"
    textColor: "{colors.noite}"
  vidro:
    backgroundColor: "rgb(18 36 58 / 0.88)"
    textColor: "{colors.nevoa}"
  folha:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.noite}"
    typography: "{typography.leitura}"
    width: "{spacing.coluna-leitura}"
  caixa-newsletter:
    backgroundColor: "{colors.campo}"
    textColor: "{colors.noite}"
    padding: "32px"
---

# gusflopes.dev — Cidade

Direção de 10–11/12/2026. Substitui o Pincelada. Os valores valem como estão em `src/index.css`; se este arquivo e o CSS discordarem, o CSS manda.

## Overview

A marca tem uma pintura: a cidade noturna em pinceladas (`docs/referencia-visual/quadro-original.png`). O sistema anterior amostrava as cores dela e gerava telas novas por script. O resultado tinha metade da cor do original e uma paleta grande e apagada. A regra agora é a contrária: **a pintura aparece inteira e dá a cor; a interface não tira cor dela.**

Três camadas, de trás para a frente:

1. **O quadro**, fixo atrás da página inteira (`body::before`, `public/quadro/cidade-1920.webp`; `cidade-2880.webp` em tela grande ou de alta densidade; gerados por `scripts/quadro.mjs`, nas cores originais da pintura).
2. **Vidro**: toda seção escura (`.bg-noite`: cabeçalho, aberturas, simulador, rodapé) é índigo a 88% com desfoque de 18px sobre o quadro. Em quem pede menos transparência (`prefers-reduced-transparency`) o vidro vira índigo sólido.
3. **Folha**: toda seção de leitura é uma superfície clara e opaca (`papel` ou `campo`).

Entre as seções há um **vão** (`--vao`, 8 a 16px) por onde a pintura aparece. Onde uma seção quer mostrar a pintura, ela abre uma **janela** (`.janela`): no desktop a janela é alinhada ao quadro do fundo, como um recorte na folha.

No celular (abaixo de 768px) a tela em pé não comporta o quadro deitado como papel de parede. As seções vão de borda a borda, sem vão, e cada janela enquadra o quadro nela mesma: inteiro na abertura da home, um detalhe diferente nas outras (casas nas portas, reflexos na água no vídeo e no rodapé).

Dois modos de página continuam valendo:

- **Mostrar** (home, hubs, 404): janela para o quadro no topo, título em vidro costurado pelo fio laranja, corpo em folhas.
- **Ler** (artigos, notícias, análises, edições, páginas legais): título em vidro; a folha de leitura fica centrada (até 64rem) com o quadro dos dois lados, e a coluna de texto tem 40rem.

## Colors

A interface tem um escuro, um claro, os textos de cada um e **uma cor: o laranja**. Nenhum tom é amostrado do quadro.

| Token | Valor | Uso | Contraste |
|---|---|---|---|
| `noite` | `#12243A` | vidro (a 88%) e título sobre claro | 13,2:1 no papel |
| `petroleo` | `#1F3552` | bloco escuro sólido, rótulo sobre claro | 10,4:1 no papel |
| `azul` | `#2B3E59` | fio e borda sobre o escuro | decorativo |
| `white` | `#F6F3EA` | título sobre vidro | 9,8:1 no pior caso |
| `nevoa` | `#DBD6C8` | texto sobre vidro | 7,5:1 no pior caso |
| `ocre`, `ceu` | `#C2B7A5`, `#BDB5A5` | rótulo e metadado sobre vidro | 5,5:1 e 5,4:1 no pior caso |
| `papel` | `#EFEBE1` | folha de leitura | |
| `campo` | `#E7E1D3` | folha de destaque | |
| `papel-2`, `regua` | `#E3DDCF`, `#D2CBB9` | código inline, fio decorativo | |
| `tinta-2` | `#54514B` | texto secundário sobre claro | 6,6:1 papel, 6,1:1 campo |
| `ocre-escuro` | `#77726A` | borda de campo de formulário | 4,0:1 papel, 3,3:1 índigo |
| `laranja` | `#F97316` | botão, fios, marcas | texto `noite` sobre ele 5,6:1 |
| `laranja-claro` | `#FB923C` | hover; link e destaque sobre vidro | 4,8:1 no pior caso |
| `laranja-forte` | `#EE6410` | botão pressionado | texto `noite` 4,8:1 |
| `laranja-texto` | `#A33300` | link e foco sobre claro | 5,8:1 papel, 5,3:1 campo |
| `erro`, `erro-claro` | `#A3123A`, `#FFA3B1` | mensagem de erro sobre claro e sobre escuro | |

"Pior caso" é o vidro com branco puro atrás. O quadro quase não tem branco, então o valor real é maior; não foi medido pixel a pixel.

Os nomes dos tokens vêm do sistema anterior (`ocre`, `ceu`, `petroleo` hoje são neutros ou índigo). Renomear para nomes de função está pendente.

O laranja segue o compromisso de marca do `PRODUCT.md`: aparece em detalhes pela página inteira (fio, marca, filete de capítulo, estado ativo), não só no botão.

## Typography

Sem mudança. Literata (títulos e leitura), Hanken Grotesk (interface e rótulos), JetBrains Mono só em código. Escala no frontmatter.

## Layout

- Container de 80rem; coluna de leitura de 40rem; folha de leitura até 64rem.
- `main#conteudo` tem `padding: var(--vao)` e cada seção filha tem `margin-top: var(--vao)`. Em páginas claras, todo bloco filho do `main` sem fundo próprio recebe `papel`.
- Um vidro dentro de outro não soma: o de dentro fica transparente.

## Elevation & Depth

Sem sombra. A profundidade vem das três camadas (quadro, vidro, folha) e do vão entre as seções. O desfoque só existe no vidro.

## Shapes

Canto reto em tudo (`rounded.none`), exceto código inline (2px) e avatar.

## Components

- **Janela** (`TelaPicture`, `FundoPicture`): bloco transparente que mostra o quadro. Mantém a proporção da tela que substituiu, para não mexer no layout. Decorativa (`aria-hidden`).
- **Abertura** (`Hero`, `AberturaHub`, cabeçalho de artigo): janela em cima ou ao lado, fio laranja, título em vidro.
- **Fio** (`.fio`): régua laranja de 3px que costura a janela ao vidro. **Fio vivo**: mostra 12% em repouso e se estende no hover ou foco.
- **Botão** (`.botao`): laranja com texto `noite`, 48px, canto reto. Estados: hover `laranja-claro`, pressionado `laranja-forte`, inativo `regua` com texto `tinta-2`, foco com anel.
- **Campo de formulário**: borda `ocre-escuro`, placeholder `tinta-2`, anel de foco; erro em `erro` ou `erro-claro` com `role="alert"`.
- **Marca** (`.marca`): quadrado laranja de 8px antes de rótulo ou metadado. **Filete de capítulo**: régua laranja curta sob cada H2 da leitura.
- **Coluna de leitura** (`.leitura`): Literata 17/18px sobre `papel`; link `laranja-texto` sublinhado; a margem do texto é um fio laranja de 2px, sem pintura.
- **Bloco sólido** (`bg-petroleo`): bloco escuro opaco dentro de uma folha ("Como posso ajudar").
- **Navegação**: cabeçalho em vidro, fixo; link ativo com régua laranja.

## Do's and Don'ts

- **Faça** mostrar o quadro inteiro ou em recorte grande. Uma janela é uma abertura, não uma textura.
- **Faça** pôr todo texto sobre vidro ou folha. Nunca direto sobre a pintura.
- **Faça** manter um detalhe laranja estrutural em cada seção.
- **Faça** conferir o contraste sobre o vidro pelo pior caso (branco atrás).
- **Não** amostre cor do quadro para a interface, nem crie tom de apoio (petróleo, ocre, terracota, cerúleo).
- **Não** pique o quadro em tiras, padrões, lombadas ou fundos repetidos, nem gere pintura nova por script para as páginas.
- **Não** baixe a opacidade do vidro: a 72% o metadado e o link laranja ficam abaixo de 4,5:1.
- **Não** use uma segunda cor de ação, sombra, canto arredondado ou gradiente de texto.
- **Não** use `#F97316` como texto sobre claro (2,4:1); para texto use `laranja-texto`.

## Pendências

- `scripts/tela/` ainda roda no build e gera as telas antigas (22 MB); as páginas não usam mais. As imagens de compartilhamento já saem do quadro (`scripts/tela/panorama.webp`), então só falta remover o gerador.
- Não testado em aparelho (só em 390×844 no Chrome). iPad usa o quadro fixo, que o Safari do iOS pode não respeitar nas janelas.
- Custo do desfoque em máquinas fracas não medido.
- Renomear tokens para nomes de função; atualizar a seção de cor do `PRODUCT.md`, que ainda cita os claros antigos.
