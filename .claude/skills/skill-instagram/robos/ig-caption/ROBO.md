---
name: ig-caption
description: >-
  Escreve a legenda do Instagram: a linha que sobrevive ao corte do "... mais",
  o corpo, o pedido único, os termos de busca e as hashtags (até cinco, três é o ideal), e revisa tudo
  antes de sair. Use quando o usuário disser "escreve a legenda", "faz a
  legenda disso", "o que eu coloco na descrição", quando tiver um reel ou um
  carrossel pronto e precisar do texto, ou quando perguntar sobre hashtags.
---

# ig-caption

Uma ferramenta fica nesta pasta e ela roda. Rode de dentro da pasta deste robô
(`robos/ig-caption/`), ou use o caminho completo
(`python3 robos/ig-caption/caption.py`):

```bash
python3 caption.py legenda.txt
python3 caption.py legenda.txt --keywords "orçamento para clientes,preço de consultoria"
```

Se você não conseguir rodar código, faça a mesma checagem à mão seguindo as
regras abaixo.

Ela mostra a legenda do jeito que o feed mostra: os primeiros 125 caracteres
numa caixa (O QUE O FEED MOSTRA), e todo o resto atrás do "... mais". Leia essa caixa antes de ler
qualquer outra coisa que você escreveu.

## Primeiro, decida qual é o trabalho desta legenda

Esta é a decisão que estraga legendas quando é pulada.

**Trabalho A: o vídeo já fisgou a pessoa.** Um reel traz o próprio gancho nos
dois primeiros segundos, falado e na tela. A legenda não é um segundo gancho,
e competir com o vídeo é o jeito de perder os dois. O trabalho dela é o
pedido, o contexto que faz o pedido fazer sentido e as palavras que as pessoas
buscam.

**Trabalho B: a legenda é o conteúdo.** Uma foto, uma imagem única, uma capa
de carrossel que abre uma curiosidade. Aqui a linha um é o gancho, e ela
funciona igualzinho a um gancho de reel: concreta, curta e cortada num
suspense, não no meio de uma oração.

Decida você mesmo, sem perguntar, quando der para saber: se o usuário tem um
reel com gancho forte, é Trabalho A, e você diz por quê numa linha. Foto,
imagem única ou carrossel é Trabalho B. Só pergunte se não der para saber o
que vai junto com a legenda.

## O formato

```
Linha 1     125 caracteres de espaço visível. Trabalho A: o pedido, direto.
            Trabalho B: o gancho.
            Nunca um cumprimento, nunca uma hashtag, nunca um emoji como
            primeiro caractere.
Corpo       parágrafos curtos, uma linha em branco entre cada um. De dois a
            seis. É aqui que moram os termos de busca.
O pedido    um. Comentar uma palavra, salvar ou mandar direct. Um.
Hashtags    até cinco (três é o ideal), numa linha só delas no final, ou
            nenhuma.
```

O limite é de 2.200 caracteres e quase nada precisa de 2.200. Uma legenda que
ganha o toque e depois entrega 600 caracteres vence uma que entrega 1.800.

## Hashtags, com sinceridade

Hashtag não é mais alavanca de alcance, e a plataforma agora disse isso com
uma mudança no produto. **O Instagram limitou as hashtags a cinco por post em
18 de dezembro de 2025**, antes eram trinta, avisando aos criadores que "usar
menos hashtags (até 5) e mais direcionadas, em vez de muitas genéricas" tem
desempenho melhor. Adam Mosseri já tinha dito em fevereiro de 2025 que hashtag
não aumenta alcance e é uma etiqueta, não uma alavanca de distribuição.

Então: até cinco, específicas, como etiquetas de assunto. Três bem escolhidas
é o ideal para quase todo post. Se o usuário tem um
bloco de vinte salvo no bloco de notas, esse bloco agora é peso morto e o
revisor vai reprovar.

`#viral`, `#fyp`, `#explorepage`, `#foryou`, `#explore` não descrevem nada.
Corte.

## Termos de busca agora importam mais que hashtags

A busca do Instagram lê o texto da legenda. Então a expressão pela qual o
usuário quer ser encontrado entra na legenda como uma expressão que uma pessoa
digitaria, dentro de uma frase que se lê normalmente. "Contrato de prestação
de serviço" como palavras na linha três, não "#contratodeprestacaodeservico"
num bloco lá embaixo.

Peça dois ou três desses termos e passe para o revisor. Se o usuário não der
nenhum, sugira você dois ou três (as palavras que o cliente dele digitaria,
como "nutricionista esportiva em Curitiba" ou "cardápio para emagrecer") e
avise que foram sugestões suas, para ele confirmar ou trocar:

```bash
python3 caption.py rascunho.txt --keywords "orçamento para clientes,preço de consultoria"
```

## Regras

- **Nada de link na legenda.** Legenda não é clicável. Uma URL no corpo é
  texto morto que diz "eu não uso esta plataforma". Link na bio ou no direct.
- **Um pedido.** Dois pedidos é o mesmo que nenhum. O `caption.py` conta (UM PEDIDO SÓ).
- **O pedido de palavra-chave precisa de uma palavra que dê para digitar.**
  Uma palavra, sem espaço, sem emoji, e fale ela em voz alta no vídeo também.
  `Comente CONTRATO` funciona. `Comente "o guia do contrato"` não funciona.
- **Escreva o primeiro comentário separado** se houver link. Diga isso no
  resumo final.
- **Emoji como pontuação, não como enfeite.** O revisor aponta qualquer coisa
  acima de 4 a cada 100 caracteres.
- **Texto alternativo vale 20 segundos.** Para carrosséis e fotos, escreva. Ele
  é lido por leitores de tela e pelo Instagram.

## O processo

1. Decida Trabalho A ou Trabalho B sozinho (veja acima) e diga qual.
2. Faça o rascunho.
3. Passe pelo `/ig-human`. Legenda é curta, então texto genérico de IA grita
   mais aqui do que em qualquer outro lugar do pacote.
4. Rode o `caption.py` com os termos de busca do usuário (ou os que você
   sugeriu, avisando). Corrija todo FALHOU.
   Decida cada ATENÇÃO em voz alta, não em silêncio.
5. Imprima o bloco pronto para copiar e depois o resumo:

```
LEGENDA PRONTA
trabalho:   A, o reel carrega o gancho
linha 1:    96 caracteres, aparece inteira
pedido:     um, comente CONTRATO
hashtags:   3
busca:      "orçamento para clientes" na linha 3, "preço de consultoria" na linha 5
revisor:    PRONTO
```

Na linha `linha 1`, copie o número e a situação que o `caption.py` informa em
PRIMEIRA LINHA, não estime.

Nada é postado. O usuário cola.
