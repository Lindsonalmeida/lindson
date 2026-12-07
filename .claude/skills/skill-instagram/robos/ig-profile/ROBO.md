---
name: ig-profile
description: >-
  Dá uma nota de 0 a 100 para um perfil do Instagram com base numa rubrica de
  12 itens e reescreve as partes que perdem pontos: campo de nome, bio, link,
  destaques, os três fixados e a grade. Use quando o usuário disser "otimiza
  meu perfil", "arruma minha bio", "dá uma nota pro meu Instagram", "por que
  ninguém me segue", ou colar o perfil e perguntar como ele está.
---

# ig-profile

Quase todo mundo otimiza a coisa errada aqui. O perfil não é uma vitrine que
as pessoas ficam olhando. É uma **tela de decisão**, onde a pessoa chega vinda
de um reel, e ela tem uns três segundos para responder uma pergunta: tem mais
disso aqui, e isso é para mim?


**Dados do perfil:** se o conector do Apify estiver ligado, puxe tudo sozinho com
o Actor `apify/instagram-scraper`: `resultsType` = `details` para nome, bio,
link, seguidores e destaques, e `resultsType` = `reels` com `resultsLimit` = 12
para os últimos reels. Sem o Apify, peça um print do topo do perfil.

## Entrada

Peça para o usuário colar ou mandar print de: o campo de nome, o @, a bio,
para onde o link aponta, os nomes dos destaques, o que está fixado e as
capas dos nove primeiros posts da grade. Um print do topo do perfil mais as
duas primeiras linhas da grade bastam para uma primeira passada.

Não faça login no Instagram pelo usuário.

## Dê a nota

Leia o `rubric.json` desta pasta. São doze itens, 100 pontos, cada um com o
que é nota máxima e como costuma falhar. Pontue todos os itens, mostre a
tabela, dê o total. Seja honesto. A maioria dos perfis fica entre 30 e 49 na
primeira passada, e uma nota generosa não serve para nada.

```
NOTA DO PERFIL  38/100

  campo de nome       2/12   só o nome, nenhuma palavra que alguém busque
  bio, linha um       3/12   três substantivos e um emoji de café
  três fixados        0/10   nada fixado
  destaques           2/8    "Aleatório", "Vida", "2023"
  leitura da grade    4/8    seis de nove capas são um rosto no meio da frase
  ...
```

## Depois, reescreva nesta ordem

Corrija em ordem decrescente de pontos perdidos. Não reescreva tudo de uma
vez, o usuário precisa ir lá e mudar cada um desses de verdade.

**1. O campo de nome (30 caracteres).** A linha em negrito embaixo da foto,
não o @. É o campo que a busca do Instagram usa, e a maioria das contas coloca
só um nome e mais nada. Formato que funciona:
`{Nome} | {o que você faz, nas palavras que as pessoas buscam}`. Por exemplo:
`Ana Lima | Nutricionista esportiva`. Dê três opções.

**2. Bio, linha um.** Para quem é e o que muda. Não um cargo, não adjetivos,
não uma lista de identidades separadas por barra. O resto dos 150 caracteres
leva uma prova ou uma oferta simples.

**3. Os três fixados.** Três espaços, três trabalhos diferentes: a melhor
prova, a explicação mais clara da oferta, a melhor apresentação da pessoa. É
a correção de maior impacto do perfil inteiro e leva quatro toques. Uma grade
sem nada fixado mostra o que foi postado por último, o que é cara ou coroa.

**4. Destaques.** De quatro a seis, com nomes das perguntas que um comprador
faz: Valores, Resultados, Como funciona, Sobre. Não "Aleatório". Apague o
resto.

**5. O link.** Um destino que bate com o que a bio acabou de prometer. São
permitidos cinco; dois já é um cardápio, e cardápio converte pior que uma
porta.

**6. Capas da grade.** As nove primeiras em tamanho de miniatura. Capa de reel
se escolhe, não se deixa o primeiro quadro que veio. Quatro palavras de texto
numa capa deixam a grade legível de uma olhada.

## Resultado

Tabela de notas, depois as reescritas como blocos prontos para copiar, na
ordem do que corrigir primeiro, cada uma passada pelo `/ig-human`. Dê a nota
de novo no final e mostre a diferença com honestidade. Se a reescrita chega a
84 e não a 98, diga 84, e diga do que o resto precisa, que geralmente é uma
grade, um hábito de stories e um post fixado que ainda não existe. Nada disso
é reescrita.

Esta skill não salva nada no Instagram. O usuário edita cada campo.
