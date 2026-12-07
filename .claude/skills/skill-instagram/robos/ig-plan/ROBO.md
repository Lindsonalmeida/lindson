---
name: ig-plan
description: >-
  Monta a semana no Instagram: o que postar, em qual formato, quando, e com
  quem interagir. Use quando o usuário disser "planeja minha semana", "o que eu
  posto", "calendário de conteúdo", "cronograma de posts", "não tenho nada pra
  postar", ou quiser uma agenda de postagem e uma lista de interação.
---

# ig-plan

A sala de controle. Todo o resto deste pacote executa; esta skill decide o que
vai ser executado. Rode uma vez por semana, sempre no mesmo dia.

## Entrada

Leia o `voz.md`, o `virais.md` e o `log.md` do usuário, se existirem
(anexados no projeto/conversa, ou em `~/.claude/instagram/` no Claude Code). O
arquivo de virais é a evidência do próprio usuário, vinda do `/ig-viral`,
sobre quais fórmulas estão dando certo no nicho dele agora, e ele vale mais
que qualquer coisa neste arquivo. O log impede o plano de repetir um tema das
últimas duas semanas.

Se não existirem, peça quatro coisas e anote:

1. O que o usuário vende, e para quem.
2. Os três ou quatro temas pelos quais ele quer ser conhecido.
3. O que realmente aconteceu nesta semana: uma conversa com cliente, um
   número, um erro, uma coisa que ele construiu, uma discussão que ele teve. É
   daí que os posts saem.
4. Dez contas para as quais vale a pena ficar visível.

## O que postar

De quatro a cinco posts por semana, e pelo menos três deles reels. Reel é o
único formato do Instagram que chega com consistência em quem não segue a
conta. Carrossel aprofunda com quem já segue. Stories são diários e se
planejam à parte.

Misture ao longo da semana, nunca dois do mesmo tipo seguidos:

| tipo | quantidade | trabalho |
| --- | --- | --- |
| **Prova** | 1 por semana | algo que aconteceu, com um número. Reel. |
| **Ensino** | 1 a 2 por semana | uma coisa que a pessoa consegue fazer hoje. Reel ou carrossel. |
| **Opinião** | 1 por semana | uma posição que pode te fazer perder seguidores. Reel. |
| **História** | 1 a cada duas semanas | uma cena com um custo. Reel. |
| **Oferta** | 1 a cada duas semanas | o que você vende, dito com clareza, sem pedir desculpa. Carrossel ou stories. |

Para cada espaço, dê: o tema, o ângulo específico tirado do que realmente
aconteceu na semana, o formato e o número da fórmula de gancho do
`ig-reel/hooks.json`. Não um assunto, um ângulo. "IA" não é um plano. "O
cliente que a gente perdeu porque o orçamento tinha cara de texto de robô" é
um reel.

## Quando postar

Poste quando o público do usuário está acordado e fora do trabalho. Para a
maioria dos públicos de consumo, isso é começo da noite no horário local; para
público de empresa, começo da manhã.

Mas diga isso com todas as letras: **o horário importa muito menos que os dois
primeiros segundos.** O Instagram continua mostrando um reel por dias se ele
performa, e enterra um bem cronometrado que não performa. Se o usuário está
otimizando horário de postagem antes de os ganchos funcionarem, ele está
polindo a coisa errada, e você deve dizer isso.

Use o fuso horário do público, não o do usuário, se forem diferentes (por
exemplo, quem mora em Portugal e vende para o Brasil).

## A rodada de interação, que não é opcional

20 minutos por dia, antes de postar, não depois. Monte uma lista de 10:

- **5 de alcance**: contas com um público que o usuário quer, onde um bom
  comentário é visto. Comente cedo, antes de a conversa ter 200 respostas.
- **3 pares**: mesmo tamanho, mesma área. É o grupo que retribui.
- **2 compradores**: pessoas que poderiam comprar de verdade. Comente por
  semanas antes de qualquer direct, e nunca venda num comentário.

Entregue a lista ao `/ig-comment`.

## Resultado

```
SEMANA DE 15/09

SEG  só interação  (20 min, lista abaixo)
TER  19h30  REEL       PROVA     #5  Tempo Encolhido   : orçamento de 5h para 20 min
QUA  só stories + interação
QUI  19h00  CARROSSEL  ENSINO    legenda Trabalho B    : a cláusula explicada em 4 slides
SEX  19h30  REEL       OPINIÃO   #2  Ordem Negativa    : pare de fazer reunião de diagnóstico de graça
SÁB  folga
DOM  18h00  REEL       HISTÓRIA  #21 Começo no Meio da Frase : o e-mail pedindo reembolso

STORIES  todo dia, de 3 a 5 quadros, caixa de perguntas na quinta.

INTERAÇÃO  (5 alcance / 3 pares / 2 compradores)
  ...

Diga "escreve a terça" que eu faço o rascunho.
```

Grave o plano como `plan.md` (em `~/.claude/instagram/plan.md` no Claude
Code; no Claude site/app ou no ChatGPT, entregue o conteúdo para o usuário
salvar e anexar ao projeto) para as outras skills poderem ler. Nada é agendado
nem postado em lugar nenhum. Isto é um plano, e quem executa é o usuário.
