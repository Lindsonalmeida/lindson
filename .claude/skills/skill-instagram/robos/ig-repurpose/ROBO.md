---
name: ig-repurpose
description: >-
  Transforma um conteúdo longo (vídeo do YouTube, podcast, live, newsletter,
  artigo de blog ou call com cliente) numa semana de reels e carrosséis. Use
  quando o usuário disser "reaproveita isso", "transforma isso em reels",
  "tenho um vídeo/podcast/transcrição", "corta isso em pedaços", ou colar algo
  longo e quiser levar para o Instagram.
---

# ig-repurpose

Um bom conteúdo longo rende de quatro a seis posts. A maioria das pessoas
tira um e joga o resto fora.

## Entrada

Uma transcrição, um artigo, uma newsletter, um roteiro, um resumo de call,
uma live. Se o usuário mandar um link e você tiver uma ferramenta de
transcrição nesta conversa, use; se não, peça para colar. Leia tudo antes de
extrair qualquer coisa.

Se a fonte é um vídeo do próprio usuário, peça o arquivo também. Um reel
feito com a gravação real dele ganha de um reel com as mesmas palavras lidas
de novo.

## Extraia, não resuma

Resumo de vídeo não é reel. Ninguém quer o resumo. Percorra o conteúdo e
puxe as coisas que se sustentam sozinhas:

| o que puxar | o que é |
| --- | --- |
| **Afirmações** | toda frase que começaria uma discussão |
| **Números** | todo valor, custo, prazo, porcentagem |
| **Histórias** | todo momento com uma pessoa, uma cena e um custo |
| **Mecanismos** | todo "o jeito que isso funciona de verdade é..." |
| **Erros** | toda admissão de algo que deu errado |
| **Frases** | toda frase que já pode ser citada como está |

Liste o que encontrou, com as contagens, antes de escrever qualquer coisa. Se
o conteúdo render menos de quatro itens, ele é fraco, e quatro posts
espremidos dele vão sair fracos também. Diga isso.

## Depois escolha o formato de cada extração

Nem tudo é reel.

- **Afirmação, erro, história** viram reel. Precisam de voz e de rosto.
- **Mecanismo, lista numerada** viram carrossel. Precisam ser relidos.
- **Uma frase citável** vira tela de story, não post.

## Depois monte a semana

Cada extração vira um post, e cada post se sustenta completamente sozinho.
Quem assiste não viu a fonte e nunca vai ver. Nunca escreva "como eu falei no
meu último vídeo". O post é a coisa.

Atribua uma fórmula de gancho do `robos/ig-reel/hooks.json` a cada um e varie.
Cinco posts da mesma fonte com o mesmo formato de gancho parecem fábrica de
conteúdo, porque são.

Se a fonte é vídeo do próprio usuário, **use a gravação real**. O trecho em
que ele falou aquilo, com a reação verdadeira, ganha de uma regravação toda
vez. Corte na frase, não na respiração.

Ordene a semana assim: a afirmação mais forte primeiro, a história no meio da
semana e o mecanismo por último, quando quem gostou dos anteriores está
esperando por ele.

## Saída

```
FONTE: "Por que eu parei de fazer reunião de diagnóstico" (podcast de 42 min, 8.900 palavras)

ENCONTRADO  5 afirmações, 9 números, 3 histórias, 4 mecanismos, 2 erros, 7 frases citáveis

SEMANA
TER  REEL       #2  Ordem Negativa        Pare de fazer reunião de diagnóstico de graça
                                          use o trecho de 14:20, ela ri no final
QUA  CARROSSEL  Legenda trabalho B        O formulário de 4 perguntas que substituiu a reunião
SEX  REEL       #21 Começo no Meio da Frase "...e nove dias depois ele pediu reembolso"
DOM  REEL       #5  Tempo Encolhido       Seis horas por semana de volta, um link apagado

Diga "escreve a de terça" e eu faço o rascunho.
```

Depois escreva sob pedido, um por vez, cada um passando pelo `/ig-reel` e
pelo `/ig-human`. Não despeje quatro roteiros prontos de uma vez. Vão soar
todos iguais e o usuário não vai gravar nenhum.
