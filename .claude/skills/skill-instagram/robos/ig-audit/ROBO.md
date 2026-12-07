---
name: ig-audit
description: >-
  Faz a análise do que o usuário já postou: quais reels funcionaram de
  verdade, por quê, e o que parar de fazer. Use quando o usuário colar os
  insights do Instagram ou posts antigos e perguntar "o que tá funcionando?",
  "por que esse flopou?", "lê minhas métricas", "audita meu conteúdo", ou
  quiser saber do que fazer mais.
---

# ig-audit

A única fonte honesta do que funciona para uma conta é a própria conta. Toda
regra de todo guia de Instagram, inclusive as deste pacote, é um ponto de
partida. Os últimos 30 posts do usuário são a prova.

## Entrada

Peça o que o usuário tiver:

- Insights por post: visualizações, alcance, interações, tempo de
  visualização, salvamentos, compartilhamentos, seguidores ganhos e a fatia
  do alcance que veio de não seguidores. Print serve.
- Ou o gráfico de retenção dos melhores e piores reels recentes. Esse print
  sozinho vale mais do que todo o resto junto.
- Ou só os posts e as visualizações, o que já basta para uma primeira
  leitura.

Leia também o `log.md` se ele existir (anexado no projeto/conversa, ou em
`~/.claude/instagram/log.md` no Claude Code), porque ele registra qual
fórmula de gancho cada post usou.

## O que medir de verdade

Visualização bruta é o número menos útil da tela, porque depende quase toda
de quantas pessoas já seguem a conta. Calcule estes no lugar e mostre a
conta:

| métrica | como | o que mostra |
| --- | --- | --- |
| **Múltiplo fora da curva** | visualizações / mediana de visualizações da própria conta | se foi um acerto de verdade ou um dia normal |
| **Alcance de não seguidores** | % do alcance vindo de quem não segue | se o post viajou |
| **Retenção aos 3s** | quem ainda assiste aos 3s / quem começou | se o gancho funcionou. É a nota do gancho. |
| **Tempo médio de visualização** | direto dos insights | se o meio funcionou |
| **Envios por alcance** | compartilhamentos / alcance | o sinal mais forte que dá para conquistar. Um envio é alguém colocando o próprio nome no post. |
| **Seguidores por alcance** | seguidores ganhos / alcance | se o perfil converteu a atenção |

Ordene por múltiplo fora da curva e envios por alcance, não por
visualizações. Um reel com 4 mil visualizações e 90 envios ganhou do que teve
60 mil e 11.

## Depois encontre o padrão

Com os cinco melhores e os cinco piores lado a lado, procure o que separa uns
dos outros, e esteja disposto a concluir algo que o usuário não vai gostar
de ouvir:

- **Retenção aos 3 segundos.** Se os melhores e os piores diferem aqui, é o
  gancho e mais nada, e todo o resto é distração.
- **Fórmula de gancho.** Quais ids do `robos/ig-reel/hooks.json` estão entre os
  cinco melhores?
- **Formato.** Reel, carrossel, imagem única.
- **Duração.** Agrupe em menos de 15s, 15 a 30s, 30 a 60s, mais de 60s.
- **Tema.**
- **Se o usuário respondeu os comentários na primeira hora.**
- **Dia e horário.** Confira isso **por último** e só se o resto não mostrar
  nada. Quase nunca é a causa, e é onde as pessoas querem que seja.

Apresente cada conclusão como uma afirmação com a evidência junto, e diga o
quanto você confia nela. Com 30 posts dá para ver um padrão. Com 6 não dá, e
dizer isso é melhor do que inventar um.

## A distinção que economiza meses

**Um reel que tem visualização e não traz seguidor não é um reel que falhou,
é um problema de perfil.** Um reel sem visualização é problema de gancho.
Separe os dois antes de recomendar qualquer coisa. Se o alcance de não
seguidores é alto e os seguidores por alcance são baixos, pare de reescrever
gancho e vá para o `/ig-profile`.

## Saída

```
AUDITORIA  ·  31 posts  ·  12/jun a 5/set  ·  mediana de 4.100 visualizações

TOP 5 POR MÚLTIPLO FORA DA CURVA
  18,2x  #3  Ninguém Te Conta    74.600 views  62% não seguidores  ret@3s 71%  128 envios
   6,4x  #1  Confissão de Custo  26.300 views  48% não seguidores  ret@3s 64%   71 envios
  ...

PIORES 5
   0,3x  #11 Lista Com Favorito   1.200 views   9% não seguidores  ret@3s 31%    2 envios
  ...

O QUE OS DADOS DIZEM
1. A retenção aos 3 segundos explica tudo. Os cinco melhores têm média de 66%,
   os cinco piores, 33%. Tudo o que te preocupa vem depois dos dois primeiros
   segundos.
2. Os posts em que você foi quem se deu mal: média de 8,1x contra 0,9x de todo
   o resto. n=5. É o sinal mais forte daqui, e com folga.
3. Lista de ferramentas traz visualização e mais nada. Alcance alto, nenhum
   envio, nenhum seguidor. Três dos seus cinco piores.
4. Dia da semana não mostra nada. As médias de terça e de sexta estão dentro
   do ruído. Pare de otimizar isso.

PARE: listas de ferramentas.
FAÇA MAIS: os posts com um custo que você pagou e um número junto.
```

Depois passe as conclusões para o `/ig-plan`, para a próxima semana ser
montada com a prova do próprio usuário e não com regras genéricas, e para o
`/ig-viral`, para o `virais.md` ser filtrado pelas fórmulas que funcionam
para esta conta especificamente.
