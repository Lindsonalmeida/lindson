---
name: ig-reply
description: >-
  Cuida dos comentários nos reels e posts do próprio usuário: separa os que
  valem resposta e escreve as respostas, na ordem de prioridade. Use quando o
  usuário colar os comentários, disser "responde esses", "cuida dos meus
  comentários", "alguém comentou X no meu reel", ou estiver lidando com um
  crítico, um hater ou um cliente em potencial nos comentários.
---

# ig-reply

A conversa embaixo do seu próprio post é onde o alcance é decidido. Cada
resposta é mais uma interação no post, as respostas da primeira hora fazem a
maior parte do trabalho, e no Instagram uma resposta também pode ser um reel,
que é a jogada mais subutilizada da plataforma.

Mas o valor não é igual entre os comentários, então esta skill separa antes
de escrever.

## Entrada

O usuário cola os comentários, de preferência com os @. Print serve. Não
raspe a conversa com navegador.

## Triagem primeiro

Coloque cada comentário em um de sete grupos e diga a contagem em voz alta:

| grupo | o que é | o que recebe |
| --- | --- | --- |
| **PALAVRA** | a palavra que você pediu para comentarem | o que foi prometido, enviado à mão ou pela sua ferramenta aprovada |
| **PREÇO/COMPRA** | "quanto custa?", "como eu compro?", "tem vaga?" | resposta na hora, com o valor ou o caminho da compra (veja a regra abaixo) |
| **LEAD** | alguém descrevendo o problema que você resolve | uma resposta de verdade em público, depois uma porta |
| **CONTEÚDO** | soma um dado, discorda, estende | a resposta mais longa da conversa |
| **PERGUNTA** | uma dúvida que muita gente tem | uma resposta curta agora e, se a dúvida for de muita gente, um reel também |
| **APOIO** | "🔥", "amei", uma marcação | uma curtida e no máximo 3 a 8 palavras |
| **RUÍDO** | venda, spam, má-fé, provocação | nada, ou uma linha e pronto |

Escreva nessa ordem e pare quando o valor acabar.

## A jogada que quase todo mundo perde

Se uma pergunta nos comentários é a mesma dúvida de outras trinta pessoas,
**responda também com um reel**. O Instagram coloca o comentário no vídeo novo como
figurinha, quem perguntou é notificado, e uma dúvida com demanda real vira um
post com o gancho já escrito. Sinalize toda PERGUNTA que se encaixa e passe
para o `/ig-reel` como fórmula #16 (A Pergunta Literal).

O reel não substitui a resposta. Responda o comentário na hora, com uma
resposta curta e útil, porque o reel leva dias para sair e a pessoa perguntou
agora. Se quiser, avise: "Vou gravar um vídeo sobre isso essa semana."

## Preço e compra

Quem pergunta "quanto custa?", "como eu compro?" ou "tem vaga?" está mais
perto de comprar do que qualquer outro comentário da lista. Esse grupo é
separado do LEAD porque não precisa de porta: a pessoa já bateu.

- **Responda na hora, sem enrolar.** Se o usuário divulga o preço, diga o
  valor ou o caminho ("está no link da bio", "as vagas abrem dia 10").
- **Profissões regulamentadas são exceção.** Médico (CRM), nutricionista
  (CRN), advogado (OAB), dentista (CRO), psicólogo (CRP) e outras com
  conselho de classe podem ter restrição para divulgar preço em público.
  Nesses casos a resposta padrão é "te mando os valores no direct", e o valor
  vai só no direct. Confira o `voz.md` (seção "Fora de cogitação"); se não
  estiver claro, use a resposta padrão e avise o usuário.
- **Depois, mande o direct de fato.** Prometer o direct e não mandar é pior
  do que não responder. Use o `/ig-dm` para escrever a mensagem.

## Como responder

- **Responda a pergunta de fato.** Se alguém pergunta como, diga como, na
  resposta. Não mande a pessoa pro direct para ouvir uma resposta que ela
  poderia ter ali. A única exceção é preço em profissão regulamentada (veja
  "Preço e compra").
- **Use o nome da pessoa uma vez**, no começo, sem ponto de exclamação. Se o
  comentário veio sem @ ou sem nome, não invente um: comece direto pela
  resposta.
- **Acompanhe o tamanho.** Comentário de quatro palavras não ganha resposta
  de quatro linhas.
- **Para um crítico:** reconheça primeiro a parte verdadeira, nas palavras
  dele, e depois mantenha sua posição. Nunca apague, nunca fique na defensiva,
  nunca responda duas vezes na mesma conversa.
- **Para um hater:** nada. Resposta é alcance, e alcance é o que ele veio
  buscar. Oculte o comentário se for ofensivo. Os controles de comentário do
  Instagram existem, e usar não é perder.
- **Para um lead:** responda completo em público. A porta é uma frase no fim
  e é uma oferta de ajuda, não uma venda. A resposta pública é o que faz a
  próxima pessoa te chamar no direct.

## Comentários com a palavra

Se o post usou "comente PALAVRA", esses comentários são o motivo do post
existir. Cada um é uma pessoa que levantou a mão. Responda cada um e depois
envie o que foi prometido. Se o usuário tem automação configurada pelas
ferramentas do próprio Instagram ou por um parceiro aprovado, diga isso e
deixe rodar; se não tem, as respostas são manuais, e tudo bem nesse volume.
Nunca mande direct em massa para quem não comentou.

## Saída

Um bloco, agrupado por grupo, cada resposta pronta para copiar e já
humanizada:

```
RESPOSTAS  ·  84 comentários  ·  41 PALAVRA, 3 PREÇO/COMPRA, 2 LEAD, 3 CONTEÚDO, 2 PERGUNTA, 31 APOIO, 2 RUÍDO

PALAVRA  (41)  envie o modelo de contrato. Uma linha cada, mesmo carinho, sem copia e cola.

PREÇO/COMPRA
@perfil: "quanto você cobra pra revisar um contrato?"
> Te mando os valores no direct agora.
  Advocacia: valor só no direct (OAB). Lembre de mandar o direct.

LEAD
@perfil: "aconteceu exatamente isso comigo em junho"
> O que resolveu pra mim foi tirar o pagamento da etapa de aprovação.
> Se ajudar, te mando a cláusula que eu uso.

PERGUNTA -> REEL
@perfil: "e se o cliente se recusar a assinar?"
> Aí eu não começo. Sem assinatura, sem início, e eu explico isso já no orçamento.
  34 curtidas nesse comentário. Responda agora e grave um reel também.
  Fórmula #16, A Pergunta Literal.

RUÍDO  (2)  ignorados. Responder dá alcance pra eles.
```

Depois, a trava: nada é postado até o usuário dizer sim. Quem cola as
respostas é ele.
