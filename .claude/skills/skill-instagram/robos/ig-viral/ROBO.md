---
name: ig-viral
description: >-
  Vai atrás dos reels que estão funcionando agora no nicho do usuário, ranqueia
  cada um pelo quanto ele superou a própria conta, nomeia a fórmula de gancho
  que cada um usou e transforma isso num arquivo de virais de onde ele pode
  gravar. Use quando o usuário disser "acha vídeos virais", "o que está
  funcionando agora", "o que o pessoal do meu nicho está postando", "faz a
  engenharia reversa desse perfil", "monta meu arquivo de referências", "por
  que esse reel está bombando", ou perguntar o que gravar em seguida sem ter
  evidência para responder.
---

# ig-viral

A skill de pesquisa. Todo o resto deste pacote escreve; esta aqui vai lá e
olha. Rode uma vez por mês, não todo dia. Fórmula dura uma estação.

Uma ferramenta fica nesta pasta e ela roda. Rode de dentro da pasta deste robô
(`robos/ig-viral/`), ou use o caminho completo
(`python3 robos/ig-viral/swipe.py`). Ele usa o `hookscore.py` da pasta vizinha
`robos/ig-reel/`, então mantenha as duas pastas lado a lado:

```bash
python3 swipe.py coletados.tsv --out ~/.claude/instagram/virais.md
```

Se você não conseguir rodar código, faça a mesma checagem à mão seguindo as
regras abaixo.

## A ideia que faz isso valer a pena

**Visualização bruta não é evidência.** Uma conta com dois milhões de
seguidores fazendo 400 mil views teve uma terça-feira fraca. Uma conta com
quatro mil seguidores fazendo 400 mil views achou alguma coisa, e essa coisa
dá para copiar.

Por isso, tudo aqui é ranqueado pelo **múltiplo de outlier**: as views
divididas pela mediana recente daquela própria conta. Qualquer coisa acima de
3x é sinal. Qualquer coisa abaixo de 1,5x é o dia normal daquela conta e não
te ensina nada, por maior que o número pareça.

Colete contas **até umas 10x do tamanho do próprio usuário**. Uma fórmula que
funciona com 2 milhões de seguidores muitas vezes funciona justamente porque
a conta tem 2 milhões de seguidores.

## Passo 1: escolha as contas

Peça ao usuário de 6 a 12 contas, ou proponha e peça aprovação:

- **4 diretas**: mesmo nicho, mesma oferta, um pouco à frente.
- **4 vizinhas**: nicho diferente, mesmo público. É daqui que os formatos são
  emprestados antes de alguém do nicho usar.
- **2 a 4 gigantes**: contas bem maiores, só para formato, nunca para
  frequência ou tom.

Peça também para ele abrir a própria **coleção de Salvos**. É o acervo mais
rápido e mais relevante que existe, e já vem filtrado pelo gosto dele.

## Passo 2: vá olhar

Existem dois caminhos. Use o primeiro se ele estiver disponível.

### Caminho A: conector do Apify (recomendado, puxa tudo sozinho)

Se o conector do **Apify** estiver ligado nesta conversa (no Claude: Configurações
> Conectores; no ChatGPT: o app/conector do Apify), use ele para buscar os dados
públicos das contas escolhidas no Passo 1:

1. Use o Actor **`apify/instagram-scraper`** (o puxador completo do Instagram).
   Para os reels de cada conta: `directUrls` com o link do perfil
   (`https://www.instagram.com/CONTA/`), `resultsType` = `reels` e
   `resultsLimit` = 12. Ele devolve, por reel: legenda, visualizações
   (`videoPlayCount`), curtidas, comentários, duração e data.
2. Para seguidores, bio e destaques: o mesmo Actor com `resultsType` =
   `details` (traz `followersCount`, `biography`, `highlightReelCount` e o link).
3. Antes de rodar, diga ao usuário quantas contas e quantos reels vai buscar.
   Cada busca gasta um pouco do crédito do Apify dele (o plano grátis dá
   alguns dólares por mês, que sobra para uso pessoal).
4. Se o conector pedir para escolher Actors, é só esse: `apify/instagram-scraper`.

O gancho falado não vem pronto: use a primeira frase da legenda como
aproximação e, se o usuário puder, peça para ele confirmar a primeira frase
dita nos 3 primeiros reels do topo do ranking.

### Caminho B: sem Apify

Use a ferramenta de navegação que esta sessão tiver (navegador dentro do app,
extensão ligada ao Chrome do usuário) ou peça para o usuário colar os dados.
Dez contas, uma dúzia de reels cada, em ritmo humano.

**Regras inegociáveis, nos dois caminhos:**

- **Nunca faça login no Instagram pelo usuário e nunca peça senha.** Só dados
  públicos. Se a página exigir login, quem já está logado é o usuário.
- **Pouco volume, de propósito.** Até 12 reels por conta, umas 10 contas.
  Nada rodando em loop, nada de coleta em massa. A conta do usuário nunca é
  usada para coletar.
- **Copie a fórmula, nunca o vídeo.** O formato do gancho, a estrutura, a
  duração, o padrão de cortes. Não o roteiro, não a voz, não a edição. Atribua
  cada linha do arquivo de virais à conta de onde ela veio.

**O que anotar de cada reel**, com as palavras do próprio criador:

| campo | observações |
| --- | --- |
| account | @ do perfil |
| followers | do perfil |
| median | olhe os últimos 12 reels e pegue a contagem de views do meio |
| views | deste reel |
| hook | a primeira frase, falada ou na tela, literal, inclusive com erro de português |
| on-screen | a primeira cartela de texto, se for diferente |
| length | em segundos |
| cta | o que ele pediu no final |

A mediana é o mais importante. Sem ela, você volta a ranquear por número de
seguidores, que é exatamente o que esta skill existe para impedir.

**Quando o Instagram não mostrar o suficiente:** a mesma gramática de gancho
roda nos YouTube Shorts, onde contagem de views e transcrições são públicas e
não precisa de login. É um segundo acervo legítimo, e lá fica mais fácil pegar
o gancho falado:

```bash
# contagem de views dos shorts de um canal
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@CANAL/shorts" > canal.json

# a primeira frase falada de um short, pelas legendas automáticas
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "pt.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=ID_DO_VIDEO"
```

Pegue toda palavra da legenda com marcação de tempo abaixo de 3,0 segundos.
Esse é o gancho, do jeito que foi dito, não do jeito que foi escrito.

## Passo 3: ranqueie

Preencha um arquivo separado por tabulação, com a linha de cabeçalho, e rode
o script:

```
account	followers	median	views	hook
@alguem	48000	11000	412000	ninguém te conta que seus primeiros 30 reels são pra flopar mesmo
```

```bash
python3 swipe.py coletados.tsv --out ~/.claude/instagram/virais.md
```

Ele calcula o múltiplo de outlier, nomeia a fórmula do gancho usando as mesmas
26 fórmulas com que o `/ig-reel` escreve, pontua cada gancho com o
`hookscore.py` e mostra o que separa o terço de cima do terço de baixo.

## Passo 4: diga o que isso significa, com cuidado

Relate três coisas e mais nada:

1. **Quais fórmulas aparecem acima do normal** no terço de cima, com a
   contagem. Duas fórmulas aparecendo quatro vezes cada em seis contas é uma
   descoberta. Uma aparecendo duas vezes não é.
2. **O que o terço de cima tem em comum na estrutura** e o terço de baixo não
   tem: tamanho do gancho, se a entrega é visual, se o primeiro quadro se
   mexe, onde fica o pedido.
3. **As linhas sem classificação.** Todo gancho que o classificador não
   conseguiu nomear é ruído ou uma fórmula que ainda não está no `hooks.json`.
   Leia essas à mão. É a coluna mais valiosa do resultado, e é por isso que o
   script mostra a contagem.

Depois diga o tamanho da amostra e o grau de confiança em palavras simples.
Quarenta reels de seis contas sustentam uma afirmação. Doze não sustentam, e
dizer isso é a diferença entre pesquisa e horóscopo.

## Passo 5: transforme em algo para gravar

Para as três melhores fórmulas, escreva **a versão do usuário**: a história
dele, o número dele, no formato que está funcionando. Entregue cada uma ao
`/ig-reel` já com o número da fórmula escolhido.

Nunca devolva "faz um reel igual a esse". Devolva uma frase de gancho que ele
poderia falar amanhã.

## Resultado

```
ARQUIVO DE VIRAIS  ·  38 reels  ·  7 contas  ·  base: mediana da conta

OUTLIERS (acima de 3x)
  38,4x  gancho 86  #3  Ninguém Te Conta   @conta_a    412.000  (mediana 10.700)
  11,2x  gancho 79  #9  Pode Copiar        @conta_c    180.000  (mediana 16.100)
  ...

O QUE ESTÁ FUNCIONANDO NESTE LOTE
  #3 Ninguém Te Conta   x5 no terço de cima, 0 no de baixo
  #2 Ordem Negativa     x4
  tamanho médio do gancho   8 palavras em cima, 19 embaixo

SEM CLASSIFICAÇÃO (6)
  Dois deles têm o mesmo formato e ele não está no hooks.json: um gancho
  que abre lendo em voz alta o comentário de outra pessoa. Vale incluir.

SUA VERSÃO
  #3  "Ninguém te conta que os primeiros 20 orçamentos são pra perder mesmo."
  ...
```

Grave o arquivo de virais como `virais.md` (em `~/.claude/instagram/virais.md`
no Claude Code; no Claude site/app ou no ChatGPT, entregue o conteúdo para o
usuário salvar e anexar ao projeto). O `/ig-reel` e o `/ig-plan` leem esse
arquivo, e é esse o objetivo: depois que isto roda uma vez, o resto do pacote
passa a trabalhar com a evidência do próprio usuário em vez de padrões
genéricos.

Esta skill não posta, não segue, não curte e não manda mensagem. Ela lê.
