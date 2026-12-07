# Downsell no robô SDR · mensagens prontas para plugar (conta Zuleide, 07/12/2026)

**Status: NÃO ATIVADO.** O fluxo no ar (`functions/_sdr_fluxo.js`, Central) não foi alterado. Ativar só quando o Lindson mandar.
Mensagens revisadas (Copy squad, PADRAO-COPY: Conexão → Dor → Desejo → Pergunta; Maquiavel; jurídico) em `produtos/identidade/REVISOES-2026-12-07.md`.

## Quando usar
Só para político que disse "não" à **gestão** (não para quem pediu "pare"/"remova": esse sai da lista e nunca recebe downsell).
Antes de enviar a 1ª mensagem, conferir no JSON do TSE (`r_<uf>_0013.json` da cidade) que a distância ao 1º suplente é pequena de verdade. Se não for, não mandar a mensagem do Radar; usar a do Mapa.

## Mensagens
**D1 · Vereador eleito (Radar):**
> Vereador, tudo bem? Respeito a decisão sobre a gestão.
> Pouca gente olha isso: na sua própria chapa tem suplente a poucos votos da sua vaga.
> Com o resultado oficial do TSE, eu te mostro quem são os 3 mais perto e quanto falta para cada um.
> Posso te mandar como fica?

**D1 · Suplente (nunca chamar de Vereador):**
> {Nome}, tudo bem? Respeito a decisão sobre a gestão.
> Com o resultado oficial do TSE, eu te mostro quem está entre você e a vaga, e quanto falta para cada um.
> Posso te mandar como fica?

**D2 · Se disse sim (link e prazos, sem pressão):**
> Fica assim: em 72 h você recebe o Radar da Cadeira, a partir de R$ 147. Se precisar antes, tem 48 h e 24 h.
> Os detalhes estão aqui: https://lindsonalmeida.pages.dev/produtos/landing/vereador/radar-da-cadeira/
> Qual prazo fica melhor para você?

**D3 · Bump do Mapa (só depois do sim ao Radar):**
> Quer levar junto o Mapa da Câmara? É a Câmara inteira numa página: quem está mais frágil e o seu lugar na fila. 48 h, a partir de R$ 97.

**D4 · Sem resposta em 7 dias (1 vez só, depois para):**
> {Vereador|Nome}, toda segunda eu mando para alguns vereadores o que saiu sobre eles e sobre a Câmara. Quer receber a próxima de amostra?

Proibido: prometer voto/reeleição, inventar "ele já está se mexendo", urgência falsa (as 2 vagas por dia do urgente são regra interna, não se fala), mandar preço da gestão.

## Como plugar em `functions/_sdr_fluxo.js` (quando o Lindson ativar)
1. Exportar as mensagens: `export const DOWNSELL_POL = { radar: n => ..., radarSup: n => ..., prazos: () => ..., mapa: () => ..., alerta: n => ... }`, usando `ehSup(n)` e `vNome(n)` que já existem.
2. Criar o passo `downsell` em `proximo()`: quando `pol(nicho)` e a resposta à proposta da gestão for recusa **fraca** (`intencao === 'parar'` e `!forte`), em vez de encerrar, responder `DOWNSELL_POL.radar` (ou `radarSup` se `ehSup(n)`) e marcar `conv.passo = 'downsell'`. Recusa forte (pare, remova, spam, denunciar) continua encerrando.
3. No passo `downsell`: `ACEITA` → `prazos` e depois `mapa`; recusa → encerra sem mais mensagem.
4. Follow-up: 1 único `alerta` em 7 dias; respeitar `MAX_ROBO` (6) e a pausa do time de chips (`agencia/processos/time-sdr-whatsapp.md`).
5. Teste: rodar os testes do robô (`robo-sdr-fonte`) com 4 conversas: eleito sim, suplente sim, recusa fraca, "pare".
6. Registrar a ativação no `dados/equipes/log.md` e no MENTE-COLETIVA.
