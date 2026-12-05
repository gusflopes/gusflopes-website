# design/juice — teste do Juice (tryjuice.ai), 05/12/2026

Propostas geradas pela API do Juice (`juice-1`) para um gusflopes.dev que mostra o ecossistema e o homelab.
Avaliação completa e prompts: `~/work/research/juice-design/README.md`.

| Pasta | Geração | O que é |
|---|---|---|
| `propostas/a` | rodada 1, prompt aberto | minimalista claro, homelab escuro em mapa de nós |
| `propostas/b` | rodada 1 | escuro, matriz de pontos, foto de estufa sem relação |
| `propostas/c` | rodada 1 | "Entre o Código e o Negócio" (trocou o slogan), blocos coloridos |
| `propostas/d` | rodada 2, com captura do site atual + referência à `a` | fiel à Pincelada: ecossistema sobre a base e homelab em camadas |

Abra com `pnpm dev` + um servidor estático (`npx serve docs/design-juice/propostas`), não estão em `public/` para não irem ao ar.
As imagens geradas foram baixadas, exceto o retrato que a `a` gerou por IA e rotulou como "Gustavo Lopes" (descartado).

Implementado no código: `src/components/Ecossistema.tsx` + `src/config/ecossistema.ts`, na home entre Eixos e o vídeo, a partir da `d`.
