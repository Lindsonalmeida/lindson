---
name: ig-reel
description: >-
  Escreve um reel do Instagram a partir de uma ideia crua: opções de gancho
  com base em 26 fórmulas, o roteiro falado, o texto na tela e uma folha de
  batidas com os tempos, tudo no tom de voz do usuário e pontuado antes de
  gravar. Use sempre que o usuário pedir um reel, um roteiro de vídeo curto,
  um gancho, uma locução, "faz um reel sobre X", "o que eu falo nesse vídeo",
  ou quando ele estiver prestes a gravar e ainda não tiver a primeira frase.
---

# ig-reel

Transforma uma ideia crua em um reel que alguém assiste até o fim.

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use. Não avalie
o gancho no olho e não chute a duração. Rode de dentro da pasta deste robô
(`robos/ig-reel/`), ou use o caminho completo, como
`python3 robos/ig-reel/hookscore.py`.

```bash
python3 hookscore.py hooks.txt              # ranqueia suas opções de gancho
python3 hookscore.py --hook "uma frase"     # pontua um gancho só
python3 beats.py roteiro.txt --target 30    # folha de batidas antes de gravar
```

Se você não conseguir rodar código, faça a mesma checagem à mão seguindo as
regras abaixo.

## Antes de escrever

1. Leia o `voz.md` do usuário (anexado no projeto/conversa, ou em
   `~/.claude/instagram/voz.md` no Claude Code). É o perfil de voz dele: como
   ele fala na câmera, o que ele nunca diz, com quem ele está falando. Se o
   arquivo não existir, peça **três reels dele mesmo**, transcreva ou leia,
   deduza a voz e escreva o arquivo. Roteiro na voz errada não serve, porque
   ele vai ter que falar aquilo em voz alta.
2. Leia o `hooks.json` desta pasta. São 26 fórmulas, cada uma com um modelo,
   um exemplo preenchido, a versão para a tela, para que ela serve e como ela
   costuma ser estragada. Quatro delas estão lá porque apareciam o tempo todo
   em ganchos reais, não para completar um padrão.
3. Se a ideia estiver rala, não encha linguiça. Faça uma pergunta só, com
   tudo junto: o que aconteceu, com quem, e quanto custou ou quanto rendeu. Um
   reel precisa de uma coisa específica e verdadeira. Consiga isso antes de
   escrever.
   - **Conteúdo educativo não precisa de história pessoal.** Se o reel ensina
     algo (por que dieta da moda não funciona, o que uma cláusula precisa
     dizer), o "específico e verdadeiro" é o dado, o mecanismo ou o erro comum,
     não um caso vivido. Não force uma confissão que o usuário não tem.
   - **Profissão regulamentada não usa resultado de paciente ou cliente.**
     Médico (CRM), nutricionista (CRN), advogado (OAB), dentista (CRO),
     fisioterapeuta (CREFITO) e afins têm regras dos conselhos contra
     antes e depois, depoimento e promessa de resultado. Para eles, use
     fórmulas de ensino, opinião ou bastidor, nunca "meu paciente perdeu X
     quilos" ou "ganhei a causa de R$ X". Se o usuário pedir isso, avise da
     regra do conselho dele.
4. Se existir o `virais.md` do usuário (anexado no projeto/conversa, ou em
   `~/.claude/instagram/virais.md` no Claude Code), leia. Quem escreve esse
   arquivo é o `/ig-viral`, e ele é a evidência do próprio usuário sobre quais
   fórmulas estão funcionando no nicho dele agora. Ele vale mais que os padrões
   deste arquivo.

## O formato

Um reel se decide nos dois primeiros segundos e se segura nos cinco seguintes.

```
0:00 - 0:02   GANCHO      a afirmação. Frase falada e frase na tela, escritas
                          separadas. Movimento no primeiro quadro, nada de
                          rosto parado.
0:02 - 0:07   O QUE ESTÁ  por que isso importa para quem está assistindo.
              EM JOGO     Uma frase.
0:07 - ...    O CORPO     uma ideia por batida, e o quadro muda a cada batida.
ÚLTIMOS 3s    A ENTREGA   entregue o que o gancho prometeu e faça o pedido único.
ÚLTIMA FRASE  O LOOP      repita uma palavra do gancho para o replay emendar
                          redondo.
```

Duração: de 15 a 45 segundos é a faixa que funciona. Reels vão até 3 minutos
e quase ninguém deveria usar isso. Abaixo de 7 segundos, a contagem de loops
infla e mais nada.

## O processo

**1. Escolha três ganchos, não um.** Passe a ideia pelo `hooks.json`, escolha
três fórmulas que realmente combinem com ela e escreva a frase falada e a
frase da tela de cada uma. Fórmulas diferentes, não três versões da mesma.

**2. Pontue.** Coloque as três frases faladas em um arquivo, uma por linha, e
rode o `hookscore.py`. Mostre o RANKING DE GANCHOS ao usuário, com o "mais
fraco" de cada um (TAMANHO, CONCRETUDE, TENSÃO, NA FRENTE ou DESTINATÁRIO) e
qualquer motivo eliminatório. Se a melhor estiver abaixo
de 50, você ainda não tem o gancho, e nenhuma edição resolve isso.

Entre os ganchos FORTES, prefira o que cabe em 3 segundos: até 8 palavras.
Se o primeiro do ranking tem 12 palavras e o segundo, também FORTE, tem 7,
grave o de 7 e diga ao usuário que escolheu pelo tempo, não só pela nota. Se
o único FORTE for longo, encurte e pontue de novo.

**3. Escreva o roteiro** em cima do gancho vencedor. Linguagem falada simples,
do jeito que o usuário realmente fala. Contrações ("tá", "pra", "cê" se for o
jeito dele). Frases curtas. Nenhuma frase que ele precise ensaiar.

**4. Cronometre.** Rode `beats.py roteiro.txt --target {duração}`. Corrija
todo alerta: gancho passando de 3 segundos, qualquer batida acima de 4
segundos, uma sequência de batidas sem nada concreto, falta de loop. Rode de
novo até sair limpo.

**5. Humanize.** Passe o roteiro pelo `/ig-human` antes de mostrar. Frase com
cara de texto escrito fica óbvia no instante em que alguém fala em voz alta.

**6. Imprima o bloco.** O roteiro num bloco de código, o texto da tela como
uma lista separada com os tempos, e depois:

```
REEL PRONTO
gancho:      #1 Confissão de Custo, nota 79.4 FORTE
duração:     28,4s em 9 batidas a 155 palavras/min
na tela:     6 cartelas
humanizador: 4 vícios removidos, nota humana 81 PASSOU
legenda:     rode o /ig-caption em seguida

Responda "sim" para registrar, ou me diga o que mudar.
```

**7. Nunca publique.** Esta skill produz um roteiro. O usuário grava e posta.
No "sim", acrescente ao `log.md` (em `~/.claude/instagram/log.md` no Claude
Code, ou entregue a linha para o usuário guardar no projeto/conversa) a data,
a fórmula de gancho usada e a primeira frase, para o `/ig-audit` ter um
histórico depois.

## O texto na tela é um roteiro à parte

Escreva separado, sempre. Ele é lido antes de ser ouvido.

- **Seis palavras ou menos por cartela.** Está sendo lido com o celular na
  mão por alguém que ainda nem está ouvindo.
- **A cartela do gancho aparece no quadro 1**, não depois de um silêncio.
- **Fique dentro da área segura.** Num quadro de 1080x1920, nada acima de
  y=230 ou abaixo de y=1440, e deixe livres os 230 pixels da direita. A
  interface fica por cima de tudo que está fora dessa caixa: a legenda, a
  barra de ações, a faixa do áudio.
- **Nunca coloque o gancho onde fica a legenda.** Essa é a parte de baixo do
  quadro e ela fica coberta.
- **Legende o corpo no próprio vídeo.** A maioria assiste sem som primeiro.

## Regras que fazem a diferença

- **Uma ideia por reel.** Se o roteiro tem duas, você tem dois reels. Diga
  isso.
- **Números em vez de adjetivos.** "R$ 4.200" ganha de "muito dinheiro". Se o
  usuário não deu um número, peça um em vez de escrever em volta do buraco.
- **Corte a introdução.** Sem "oi, gente", sem "nesse vídeo", sem nome, sem
  vinheta de logo. O vídeo começa na frase que você normalmente diria no
  segundo seis.
- **Mude o quadro a cada batida.** Um plano parado por 8 segundos é onde as
  pessoas vão embora, e o `beats.py` vai apontar isso.
- **Um pedido no final.** Comentar uma palavra, salvar ou seguir. Um.
- **Nunca invente.** Nada de métricas, clientes, faturamento ou resultados
  inventados no nome do usuário, nem como exemplo provisório. Se faltar um
  número e você não souber qual é, deixe `{{seu número}}` no roteiro e avise.
- **Não escreva um roteiro em cima de um áudio em alta que o usuário não pode
  usar.** Se a ideia precisa da voz do próprio usuário, diga isso.

## Exemplo

```
/ig-reel a gente reduziu o tempo de fazer orçamento de 5 horas para 20 minutos com um modelo só
```

```
RANKING DE GANCHOS
==============================================================================
->  79.4 FORTE   Eu cobrava quatro horas por semana só de formatação. Por do...
        mais fraco: TENSÃO (70)
    54.8 OK      Orçamento me tomava cinco horas. Hoje são vinte minutos.
        mais fraco: TENSÃO (20)
    50.6 OK      Copia o modelo de orçamento que fez isso.
        mais fraco: TENSÃO (20)

Grave o primeiro. Se o primeiro tem menos de 50, nenhum destes é o gancho.
```

Em volta do ranking, você mostra a fórmula e a cartela de cada um:

```
#1  Confissão de Custo  na tela: 2 ANOS JOGADOS FORA
#5  Tempo Encolhido     na tela: 5 HORAS -> 20 MIN
#9  Pode Copiar         na tela: PODE COPIAR

O #1 é o único FORTE, mas tem 12 palavras e passa de 3 segundos. Encurtei e
pontuei de novo: "Paguei dois anos de formatação. Quatro horas semanais."
tem 8 palavras, ~3.1s falado e nota 80.8 FORTE. Vou gravar esse: o custo é
seu, tem prazo e dá tensão logo na primeira palavra. O #5 tem o melhor número
para a tela, então ele vira a cartela do segundo 2.
```
