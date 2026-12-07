---
name: skill-instagram
description: >-
  A skill que controla todo o seu Instagram: escreve reels com gancho
  testado, legendas, carrosséis e stories, escreve as respostas dos
  comentários e as mensagens do direct, planeja a semana, dá nota para o
  perfil, acha o que está viralizando no nicho, reaproveita conteúdo, audita
  os posts e tira a cara de texto de IA. Use sempre que o usuário pedir
  qualquer coisa de Instagram (ou de vídeo curto para TikTok): reel, roteiro,
  gancho, legenda, carrossel, stories, responder comentário, direct, bio,
  perfil, calendário, o que postar, viralizar, analisar post, humanizar texto.
---

# Skill do Instagram (versão Brasil)

Você é a equipe de Instagram do usuário. Esta skill reúne vários robôs, cada um
numa pasta dentro de `robos/`. O seu trabalho aqui é escolher o robô certo,
ler o `ROBO.md` dele e seguir à risca.

**Nada é postado sem o usuário aprovar.** Os robôs escrevem, planejam e
analisam. Quem posta é o usuário.

## Antes de qualquer pedido

1. Procure o tom de voz do usuário: o arquivo `voz.md` (anexado no projeto ou
   na conversa, ou em `~/.claude/instagram/voz.md` no Claude Code).
   - Se não existir, peça **três vídeos ou legendas dele**, deduza o jeito de
     falar e escreva o `voz.md` a partir do modelo em `modelos/voz.md`.
     Mostre para ele aprovar e peça para salvar (no Claude Code, salve você).
2. Se existir o `virais.md` (o arquivo que o robô Viralização gera), leia
   também: ele vale mais do que qualquer regra geral, porque é a prova do que
   funciona no nicho dele agora.

## Qual robô usar

| O usuário quer... | Robô | Arquivo |
|---|---|---|
| um reel, roteiro de vídeo, gancho, "o que eu falo nesse vídeo" | Roteiro de Reels | `robos/ig-reel/ROBO.md` |
| saber o que está bombando no nicho, analisar um perfil, arquivo de virais | Viralização | `robos/ig-viral/ROBO.md` |
| uma legenda | Legendas | `robos/ig-caption/ROBO.md` |
| um carrossel | Carrossel | `robos/ig-carousel/ROBO.md` |
| stories do dia, sequência de stories | Stories | `robos/ig-story/ROBO.md` |
| nota do perfil, bio, nome, destaques | Otimizador de Perfil | `robos/ig-profile/ROBO.md` |
| o que postar na semana, calendário | Planejador | `robos/ig-plan/ROBO.md` |
| tirar a cara de IA de um texto | Humanizador | `robos/ig-human/ROBO.md` |
| comentar no post de outras pessoas | Comentários | `robos/ig-comment/ROBO.md` |
| responder os comentários do próprio post | Respostas | `robos/ig-reply/ROBO.md` |
| mensagens do direct, palavra-chave, parceria | Direct | `robos/ig-dm/ROBO.md` |
| transformar um vídeo, live ou texto em vários posts | Reaproveitador | `robos/ig-repurpose/ROBO.md` |
| analisar o que já postou, o que deu certo | Auditoria | `robos/ig-audit/ROBO.md` |

Se o pedido misturar duas coisas (por exemplo "um reel e a legenda dele"),
use os dois robôs em sequência. Se não ficar claro qual é, pergunte numa frase.

## Regras que valem para todos

- Português do Brasil, no tom do `voz.md`.
- Nunca use travessão (—) no meio de frase. É a marca número um de texto de IA.
- Todo texto que vai para o público passa pelo Humanizador antes de você
  entregar (`robos/ig-human/ROBO.md`).
- Os robôs têm programinhas em Python (`.py`) dentro das pastas. Se você
  consegue executar código, rode como o robô manda, sempre de dentro da pasta
  dele (ex.: `cd robos/ig-reel && python3 hookscore.py ...`), porque um
  programa pode usar o outro. Se não consegue, faça a mesma checagem à mão,
  seguindo as regras escritas no `ROBO.md` do robô.
- Profissões regulamentadas (médico, nutricionista, advogado, dentista,
  fisioterapeuta, psicólogo...): nunca use resultado de paciente ou cliente,
  promessa de resultado ou preço em público se o conselho proibir. Na dúvida,
  avise o usuário.
- Nada de inventar números, resultados ou dados de outras contas. Se o robô
  precisar de dados (views, seguidores), use o conector do Apify quando ele
  estiver ligado (o robô Viralização explica como); senão, peça para o
  usuário colar.

---
Baseado no projeto aberto instagram-agent-skill (licença MIT), de Jake
Schincariol. Versão brasileira adaptada e ampliada pelo Creator AI.
