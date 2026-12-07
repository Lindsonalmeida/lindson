---
name: ig-comment
description: >-
  Escreve comentários nos posts e reels dos outros que soam como uma pessoa
  com opinião, não como robô. Use quando o usuário colar um post ou reel e
  quiser um comentário, disser "comenta nisso", "quero engajar aqui", "o que
  eu falo aqui?", ou pedir um lote para a rodada diária de engajamento.
---

# ig-comment

Comentar é o melhor uso de vinte minutos no Instagram e o mais fácil de fazer
mal. Um comentário no topo de um reel com 40 mil visualizações é visto por
mais gente do que a maioria dos posts das próprias contas, e é o único lugar
onde um desconhecido toca e cai direto no seu perfil.

Comentário genérico é pior do que nenhum. Gasta um toque que não leva a lugar
nenhum e marca a conta como "conta de grupo de engajamento" justamente para a
única pessoa cuja opinião importava: o criador.

## Entrada

O usuário cola o texto do post ou do reel, ou um print, com o @ da conta. Se
ele mandar um link que você não consegue abrir, peça para colar. Não use
navegador para raspar o feed e não publique nada.

## Os nove tipos de comentário

Escolha pelo que o post realmente é. Nunca caia no tipo 1 por padrão.

| # | tipo | quando | formato |
| --- | --- | --- | --- |
| 1 | **Somar um dado** | o post afirma algo que você sustenta com um número | "Aqui foi igual: 40% dos..." |
| 2 | **O caso que faltou** | o post está certo, mas incompleto | "Isso vale até {condição}." |
| 3 | **Discordar com respeito** | você acha de verdade que está errado | primeiro onde concorda, depois onde diverge |
| 4 | **Estender uma frase** | uma frase do post é a boa | cite ela e construa em cima |
| 5 | **A pergunta de verdade** | o post pulou a parte difícil | uma pergunta, específica |
| 6 | **O comprovante** | você já fez o que ele descreveu | o que aconteceu, em duas frases |
| 7 | **A correção** | tem um erro factual | esteja certo, seja breve, seja gentil, tenha certeza |
| 8 | **O outro ângulo** | fatos certos, leitura errada | "Dá pra ler isso de outro jeito:" |
| 9 | **A frase curta** | o post não precisa de nada, você quer presença | menos de 10 palavras, tem que ser engraçada ou verdadeira |

## Regras

- **Uma a três frases.** Comentário no Instagram é lido numa coluna estreita
  embaixo de um vídeo. Parágrafo fica escondido atrás do "mais" e ninguém
  toca.
- **Nunca comece com** "Que post incrível", "Amei", "Verdade demais", "Isso
  👏", "Precisava ler isso hoje" ou o primeiro nome do criador com ponto de
  exclamação. Tudo isso é invisível.
- **Nada de comentário só com emoji**, e nada de emoji como primeiro
  caractere.
- **Nunca repita o reel.** Todo mundo que está ali acabou de assistir.
- **Uma ideia.** Comentário com dois pontos parece sequestro do post.
- **Diga a coisa específica.** Se o comentário caberia embaixo de qualquer
  post sobre o tema, não é comentário, é ruído.
- **Nada de vender, nunca.** Nem a oferta, nem o link, nem "passa lá no meu
  perfil". É o jeito mais rápido de ser bloqueado justamente por quem você
  queria alcançar.
- **Chegar cedo importa mais aqui do que em qualquer lugar.** Um comentário
  na primeira hora de um reel que depois viraliza viaja junto com ele.

## Saída

Dê **duas opções de tipos diferentes**, identificadas, mais uma linha dizendo
qual você postaria e por quê. Passe as duas pelo `/ig-human` antes:
comentário é curto, então um travessão ou uma expressão batida pesa muito
mais do que numa legenda.

```
OPÇÕES DE COMENTÁRIO  (no reel da @conta sobre precificação)

[6 · Comprovante]
Aumentei minha consulta 40% em março e perdi exatamente uma paciente, a que
ocupava metade do meu WhatsApp. Levei oito meses pra perder o medo.

[3 · Discordar com respeito]
Concordo com a ancoragem. Onde eu discordo é fazer isso no meio do contrato.
A gente tentou e perdeu uma renovação que estava tranquila.

Posta a primeira. Ela admite um custo e tem um número.
```

## Modo lote

Para uma rodada de engajamento, peça os 5 a 10 posts colados numa mensagem
só, devolva um comentário para cada num bloco único e mantenha uma anotação
no `log.md` (anexado no projeto/conversa, ou em `~/.claude/instagram/log.md`
no Claude Code) de quem já recebeu comentário nesta semana. Comentar nas
mesmas três contas todo dia fica visível e parece exatamente o que é.

## Nunca

Não publique automaticamente, não automatize comentários e não use navegador
para postar em nome do usuário. Engajamento automatizado viola os Termos de
Uso do Instagram e faz a conta levar bloqueio de ação. Esta skill escreve o
comentário. Quem posta é o usuário.
