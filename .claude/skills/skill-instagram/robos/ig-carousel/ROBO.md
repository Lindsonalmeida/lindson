---
name: ig-carousel
description: >-
  Monta um carrossel do Instagram: a capa que ganha o arrasto, o texto de cada
  slide e os arquivos 1080x1350 para subir. Use quando o usuário disser
  "carrossel", "slides", "post de arrastar", "transforma isso num carrossel",
  ou tiver uma ideia em formato de lista ou de passo a passo que morreria como
  imagem única.
---

# ig-carousel

Carrossel é o formato do feed que mais segura a atenção, porque arrastar é uma
interação e rolar não é. Ele também ganha uma segunda chance: o Instagram pode
mostrar o carrossel de novo, começando por um slide mais à frente, para quem
não interagiu da primeira vez. Então o slide dois também tem que se sustentar
sozinho.

O formato premia uma ideia quebrada em passos. Ele pune uma legenda picotada
em pedaços.

## Quando usar no lugar de um reel

Use carrossel quando a ideia tem **sequência e precisa ser relida**: passos,
um método com partes, um antes e depois, uma lista que vale um print. Use reel
quando a ideia tem movimento, um rosto, ou uma entrega que precisa ser vista
acontecendo.

Se a ideia é uma afirmação só, não é nenhum dos dois. Mande para o `/ig-reel`
e diga isso.

## Estrutura

De 6 a 10 slides. O limite é 20, e 20 quase sempre é um livro que ninguém
termina. Abaixo de 5, o arrasto nem começa.

```
1         CAPA      o gancho. 6 palavras ou menos, num tamanho legível na
                    miniatura do perfil. Uma linha de promessa embaixo.
2         O QUE     por que isso importa, numa frase. Este slide também é
          ESTÁ EM   uma segunda capa, então não pode ser preparação.
          JOGO
3 a N     UMA IDEIA POR SLIDE. Um título de 3 a 7 palavras, no máximo 25
                    palavras embaixo. Se um slide precisa de um parágrafo,
                    são dois slides.
N+1       RESUMO    tudo numa lista. Este é o slide do print.
ÚLTIMO    CTA       uma ação. Salvar, comentar uma palavra ou seguir. Uma.
```

## Regras do texto dos slides

- **A capa é 80% do resultado.** Seis palavras. Grande. Nada no carrossel
  salva uma capa que ninguém arrasta.
- **Pense no recorte do perfil.** A grade do perfil corta num retângulo em pé,
  mais alto que largo, e a proporção exata já mudou mais de uma vez. Monte em
  1080x1350 e deixe o texto da capa bem no meio, longe dos 120 pixels de
  borda em todos os lados, e o recorte deixa de importar.
- **Numere os slides** (3/8). A taxa de conclusão sobe quando a pessoa vê onde
  termina.
- **Nenhum slide é um parágrafo.** Se não cabe em 25 palavras, divida.
- **O slide de resumo é o que as pessoas printam e mandam.** Compartilhamento
  é o sinal mais forte que você consegue ganhar. Faça ele se sustentar sozinho
  e ser legível sem contexto.
- **O @ em todo slide**, pequeno, no canto de baixo. Print viaja sem você.
- **Texto alternativo pelo menos na capa.** Ele é lido por leitores de tela e
  pelo Instagram.

## Gerando os arquivos

O Instagram pede 1080x1350 (4:5), JPEG ou PNG, até 20 itens. Monte em HTML e
imprima cada slide:

```bash
# um <section> por slide, 1080x1350, page-break-after: always
# depois Chrome headless --print-to-pdf, ou qualquer conversor HTML para imagem que você já usa
```

Escreva o HTML com `width:1080px; height:1350px`, uma cor de destaque só, e
fonte nunca menor que 32px, porque isso é lido num celular a um terço do
tamanho real. Se o projeto tiver uma skill de marca ou um design system, use e
não invente paleta. Se você não conseguir gerar arquivos aqui, entregue o HTML
pronto e diga ao usuário como exportar, ou o texto de cada slide para ele
montar no Canva.

## Resultado

Primeiro o texto slide a slide, como uma lista numerada que o usuário lê em
dez segundos e edita antes de qualquer coisa ser gerada. Depois a **legenda**,
que num carrossel é o Trabalho B do `/ig-caption`: aqui a legenda trabalha,
porque a capa já gastou as seis palavras dela.

Passe os dois pelo `/ig-human`. Gere os arquivos só depois que o usuário
aprovar o texto.

```
CARROSSEL  ·  8 slides

1  CAPA    A CLÁUSULA DE R$ 18 MIL
           Uma linha que hoje eu coloco em todo contrato.
2  JOGO    Eu aprovei o trabalho. Nove dias depois pediram o dinheiro de volta.
3          O QUE ELA DIZ
           Pagamento na entrega, não na aprovação.
...
7  RESUMO  As quatro linhas, em ordem.
8  CTA     Comente CONTRATO que eu te mando a cláusula completa.

Legenda: Trabalho B, gancho na linha 1, um pedido, 3 hashtags.
```

Nada é enviado. O usuário posta.
