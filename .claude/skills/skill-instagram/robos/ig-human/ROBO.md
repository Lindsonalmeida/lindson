---
name: ig-human
description: >-
  Tira a impressão digital de máquina de qualquer rascunho (travessões,
  palavras batidas de IA, caracteres invisíveis) e dá uma nota num painel de
  cinco checagens antes de o texto sair. Use sempre que um texto precisar soar
  humano, quando o usuário pedir para humanizar, perguntar "isso parece IA?",
  "tira os travessões", "deixa isso menos robótico", "isso tá com cara de
  ChatGPT", ou antes de mostrar ao usuário qualquer legenda, roteiro,
  comentário, resposta ou direct.
---

# ig-human

Duas ferramentas moram nesta pasta (`robos/ig-human/`) e as duas rodam de
verdade. Use as duas. Não faça isso no olho. Rode os comandos de dentro
dessa pasta, porque os scripts procuram o `slop.json` ao lado deles:

```bash
cd robos/ig-human/
python3 humanize.py rascunho.txt --report        # limpa e mostra o que mudou
python3 detect.py rascunho.txt                    # dá a nota, cinco checagens
python3 detect.py --roteiro roteiro.txt           # nota para roteiro de reel (texto falado)
python3 detect.py antes.txt depois.txt            # prova a diferença
```

Se você não conseguir rodar código, faça a mesma checagem à mão seguindo as
regras abaixo.

As duas leem o `slop.json`: 144 palavras e 82 expressões batidas com
substitutos simples, 18 classes de caracteres invisíveis, 11 substituições
tipográficas e 17 vícios de estrutura. O vocabulário específico do
Instagram (o que só aparece em legenda e narração, como "pare de rolar" e "no
vídeo de hoje") está misturado nas famílias de cada lista, não num bloco
separado. O arquivo foi feito para ser editado. Se o usuário tem uma palavra que sempre
usa e a lista remove, tire ela do arquivo.

## Por que isso pesa mais no Instagram do que parece

Legenda é curta e roteiro é falado em voz alta. Uma frase com cara de texto
escrito numa legenda de 600 caracteres ocupa uma fatia muito maior do que a
mesma frase num artigo, e uma narração que ninguém falaria naturalmente fica
óbvia já no primeiro take. O problema aqui não é um detector marcar o post.
O problema é a pessoa rolar o feed e passar direto por algo que soa como
marca, ou o criador tropeçar no próprio roteiro.

## O que é corrigido automaticamente

No RELATÓRIO DO HUMANIZADOR, cada item abaixo aparece como um bloco: 1.
CARACTERES INVISÍVEIS, 2. TIPOGRAFIA, 3. VÍCIOS DE IA. Texto sem nada para
corrigir sai como LIMPO.

**1. Caracteres invisíveis.** Espaços e junções de largura zero, word joiners,
hifens suaves, byte-order marks, caracteres de tag Unicode, separadores
invisíveis, espaços não separáveis e estreitos. Teclado nenhum produz isso.
Eles sobrevivem ao copiar e colar, são invisíveis em qualquer editor e são a
marca mais mecânica de texto gerado. O `humanize.py` apaga todos, inclusive
qualquer caractere de formatação Unicode que ele não conheça pelo nome.

**2. Tipografia.** Travessão vira vírgula, meia-risca vira hífen, aspas curvas
viram retas, reticências de um caractere viram três pontos, marcador de lista
vira hífen. A troca do travessão é a que importa: ela transforma o travessão
em vírgula e depois limpa a pontuação dupla e os pontos órfãos que sobram.

**3. A lista de palavras batidas.** "vale ressaltar", "potencializar",
"alavancar", "robusto", "crucial", "mergulhar no tema", "no mundo
acelerado de hoje", mais o bloco do Instagram: "pare de rolar", "no vídeo de
hoje", "me segue pra mais", "marca alguém que precisa ver isso", "o algoritmo
ama". Cada uma vira uma palavra simples ou some, com as
maiúsculas preservadas e os links intactos.

## O que NÃO é corrigido automaticamente

Vícios de estrutura são **sinalizados, não reescritos**, porque mudar o
formato de uma frase exige julgamento:

- "Não é apenas X, é Y" e "não só X, mas também Y"
- Tríades no automático (sempre três itens)
- Perguntas retóricas de uma palavra numa linha só: "O resultado?"
- O preâmbulo de vídeo: "neste vídeo eu vou te mostrar"
- Listas com emoji no lugar do marcador
- Emoji de foguete, fogo, lâmpada, brilho ou alvo, e fila de três ou mais emojis
- Três ou mais palavras em CAIXA ALTA seguidas
- Paredão de hashtags
- Isca no reflexo: "me segue pra mais", "marca alguém que", "dá dois toques
  se"

Essa lista é trabalho seu. Reescreva cada linha sinalizada à mão, mantendo o
sentido, e rode o `detect.py` de novo. É essa parte que leva a nota de REVISAR
para PASSOU, e é a parte que script nenhum faz.

## As cinco checagens

O `detect.py` dá nota de 0 a 100 para cinco sinais. Quanto maior, mais humano:

| checagem | o que mede | cara de máquina |
| --- | --- | --- |
| BURSTINESS | variação no tamanho das frases | toda frase do mesmo tamanho |
| SPECIFICITY | números, nomes e marcas concretas a cada 100 palavras | substantivo abstrato, nenhum número |
| SLOP DENSITY | ocorrências da lista a cada 100 palavras | vocabulário pronto |
| FINGERPRINT | caracteres invisíveis, travessões e aspas curvas a cada 1 mil caracteres | tipografia perfeita demais |
| VOICE | linguagem falada ("pra", "tá", "a gente"), pessoa do discurso, vícios de estrutura | nenhuma marca de fala, revelações encenadas |

O veredito pesa a média em 60% e a **pior checagem isolada** em 40%, porque um
sinal só já basta. O resultado sai como NOTA HUMANA no fim do PAINEL DE
DETECÇÃO DE IA, com um de três vereditos:

- **PASSOU**: nota geral de 70 ou mais, sem nenhuma checagem abaixo de 55.
- **REVISAR**: nota geral de 50 ou mais, mas sem chegar no PASSOU.
- **SINALIZADO**: abaixo de 50.

Embaixo da nota, a linha "Sinal mais fraco" diz qual checagem corrigir
primeiro.

## Diga isso com honestidade

São cinco heurísticas locais, inspiradas nos sinais que os detectores
públicos usam. Elas rodam inteiras no computador do usuário e nada é enviado.
Elas **não** são o GPTZero, o Originality, o Copyleaks, o Winston nem o
Turnitin, não chamam essas APIs e não podem prometer o veredito deles.
Corrigir o que elas medem costuma mexer nesses números, porque medem as
mesmas coisas por baixo. Essa é a afirmação. Não faça uma maior em nome do
usuário, e não diga a ninguém que o texto é indetectável.

## Quando usar cada ferramenta

- **Texto curto (menos de umas 60 palavras) ou com campos `{{...}}`**:
  resposta de comentário, comentário, direct, rascunho com
  `{{seu número}}` esperando o dado real. Só o `humanize.py` é obrigatório.
  O `detect.py` é opcional aqui: com tão poucas frases, BURSTINESS e
  SPECIFICITY dão nota baixa por falta de material, não por cara de IA, e os
  campos `{{...}}` derrubam a SPECIFICITY de propósito.
- **Roteiro de reel**: use `detect.py --roteiro`, que avalia o texto como
  fala, não como legenda.
- **Legenda, carrossel e qualquer texto mais longo**: `humanize.py` e depois
  `detect.py`, na ordem abaixo.

## Ordem das operações

1. `humanize.py rascunho.txt -o limpo.txt --report`
2. Leia o bloco VÍCIOS DE ESTRUTURA do RELATÓRIO DO HUMANIZADOR. Reescreva essas linhas você mesmo.
3. `detect.py rascunho.txt limpo.txt` para mostrar o antes e o depois (com
   `--roteiro` se for roteiro de reel; pule este passo em texto curto ou com
   campos `{{...}}`).
4. Se o veredito não for PASSOU, corrija o "Sinal mais fraco" apontado na
   saída e rode de novo. Duas rodadas é normal. Cinco quer dizer que o
   rascunho foi escrito por fórmula, e a solução é outro rascunho, não mais
   rodadas.
5. Mostre ao usuário o texto limpo e a nota. Nunca só a nota. Se pulou o
   `detect.py` por ser texto curto, mostre o texto limpo e diga que ele
   passou pelo `humanize.py`.
