# Produtos de entrada para vereador · v2 (só o que só o Lindson tem)

Conta Zuleide, 07/12/2026. **Rascunho para o Lindson aprovar.** Preços são sugestão.
v1 reprovada em 07/12 ("não quero nada superfluxo, quero coisas que só eu tenha").
- **Causa raiz:** a v1 vendia serviço de agência que qualquer social media copia (raio-x, plano, kit, conselho, calendário).
- **Regra da v2:** cada produto só existe porque roda numa máquina ou base que é nossa.

## 0. Inventário dos ativos exclusivos (conferido no repositório em 07/12)

| Ativo | O que existe e funciona hoje | Onde | Prova |
|---|---|---|---|
| **A. Motor do dossiê político (26 p.)** | Padrão Messias, cor do partido, foto na capa, prompt oficial, regras e auditoria de qualidade. Cerca de 124 pastas de cliente/lead; **37 já têm o resultado oficial do TSE baixado** (74 arquivos `r_<uf>_0011/0013.json`) | `agencia/processos/dossie-politico/` (REGRAS, PROMPT-ESTRUTURA-COMPLETA, QUALIDADE); privado `dados/clientes-arquivos/<vereador>/` (`gerar.py`, `builder.py`, `dossie.html`, PDF) | forte |
| **B. Base do TSE já processada** | JSON oficial de resultado por município: cada candidato com votos, % e situação (Eleito / Suplente / Não eleito), coligação/federação e quociente | privado `dados/clientes-arquivos/*/material/tse/` | forte **no nível do município**. **Não há** votação por zona nem por seção no repositório (busca feita) |
| **C. Robô SDR de WhatsApp (time de chips)** | Fluxo de vereador com mensagens aprovadas, trata suplente sem chamar de "Vereador", cadência e pausa | privado `functions/_sdr.js`, `_sdr_fluxo.js`, `_sdr_ia_pol.js`; `robos-alkantara/robo-sdr-fonte/`, `almeida-sdr4/`, `painel-robos/`; processo `agencia/processos/time-sdr-whatsapp.md` | forte (já roda na prospecção do Lindson) |
| **D. Índice de vereadores da Central** | Lista de vereadores contatados e casados com o dossiê | privado `functions/_vereadores_idx.js`, painel `admin-vereadores.js`, `site/painel-vereadores/` | forte |
| **E. Monitor de notícias** | `/api/noticias?q=`: Google Notícias + Bing, últimos 30 dias, cache 3 h no KV, só para quem está logado | privado `functions/api/noticias.js` | forte (técnico); ainda não gera alerta automático por cidade |
| **F. Painel/CRM da Central** | Painéis por cliente com CRM, Aprovações, Biblioteca | privado `painel/`, `functions/` | forte |
| **G. Pipeline de voz e Reels** | Voz clonada (Dublê), `short2.py` | repo lindson | existe, mas **vídeo para político puxa para "social media" (reprovado 24/11)**: fora desta escada |

**Não provado (não vender antes de conferir):** mapa por zona/seção eleitoral; benchmark automático de todos os vereadores de uma Câmara (o dossiê compara alguns, não há ranking pronto); contatos de eleitor (não temos e não devemos ter).

## 1. A escada v2 (3 produtos + 1 recorrente)
Vendidos como **inteligência política e estratégia**, nunca como postagem.

### P1 · Radar da Cadeira (vender primeiro)
- **Ativo exclusivo:** B + A. O resultado oficial do TSE já baixado e o motor do dossiê, que hoje fazemos só sobre ele, apontados para **os suplentes da mesma chapa e os primeiros não eleitos** que disputam a vaga dele em 2028.
- **O que entrega:** PDF de 8 a 10 p. na cor do partido: a conta do quociente da chapa dele em 2024, distância em votos para cada suplente, quem são os 3 mais próximos (o que é público: votos, partido, cargos, presença pública e notícias dos últimos 30 dias), e 3 leituras estratégicas para o mandato.
- **Prazo:** 72 h.
- **Como a máquina produz:** lê `r_<uf>_0013.json` da cidade, ordena a chapa, roda o gerador do dossiê em modo curto para cada rival, puxa `/api/noticias`. Revisão humana com as REGRAS-DO-DOSSIE (homônimo não confirmado nunca atribuído; nenhum número inventado).
- **Preço sugerido:** a partir de R$ 297 (72 h). **Atualizado 08/12 para a TMB**, ver §7.
- **Por que só ele tem:** o dado é público, mas a base já processada, o motor de 26 p. e a régua de qualidade são nossos. Ninguém em São Luís vende isso pronto em 72 h [Interpretação nossa, não pesquisado].

### P2 · Mapa da Câmara
- **Ativo exclusivo:** B + D + A.
- **O que entrega:** quadro de todos os eleitos da Câmara dele (votos 2024, partido, % da chapa, suplência de cada partido), quem tem a cadeira mais frágil e onde ele está nessa fila. PDF 4 a 6 p.
- **Prazo:** 48 h.
- **Como a máquina produz:** o mesmo JSON do TSE já traz todos os candidatos do município; só falta o script de tabela.
- **Preço sugerido:** a partir de R$ 197 (48 h). Nova porta de entrada e order bump do P1 (08/12, §7).
- **Lacuna:** o ranking de **comunicação** (redes de cada vereador) não está automatizado; não vender essa parte até existir.

### P3 · Alerta da Cidade (recorrente)
- **Ativo exclusivo:** E + F.
- **O que entrega:** toda segunda-feira, no WhatsApp do vereador, as notícias da semana sobre a cidade, a Câmara, ele e os rivais do P1, com 1 linha de leitura estratégica. Acesso a um painel simples na Central.
- **Prazo:** 1ª edição em 7 dias; depois semanal.
- **Como a máquina produz:** `/api/noticias` com as buscas salvas por cliente → triagem → envio. **Falta:** agendador e modelo de envio (trabalho de Builder).
- **Preço sugerido:** Trimestral a partir de R$ 297 (substitui o mensal, 08/12, §7).

### P4 · Prestação do Mandato (canal de prestação de contas no WhatsApp; antes "Prestação Direta") (só depois de ajuste jurídico)
- **Ativo exclusivo:** C (robô e chips).
- **O que entrega:** o robô operando a lista de contatos **que o próprio gabinete já tem, com consentimento**, para enviar a prestação de contas do mandato e registrar respostas no CRM.
- **Preço sugerido:** a partir de R$ 197/mês.
- **[Conferir] com advogado eleitoral antes de vender:**
  - LGPD: base legal e consentimento da lista é do vereador.
  - Lei 9.504/97 e resoluções do TSE sobre disparo em massa e propaganda antecipada.
  - Regras do WhatsApp sobre envio automatizado (risco de banir os chips).
- **Nunca:** comprar ou montar lista de eleitores; usar dado de eleitor de qualquer base nossa.

## 2. Oferta Hormozi (P1 como porta de entrada)
- **Sonho:** saber, antes de 2028, quem quer a cadeira dele e quanto falta para cada um.
- **Probabilidade percebida:** dado oficial do TSE, com a fonte em cada página.
- **Tempo:** 72 h.
- **Esforço dele:** zero; só confirma a cidade e o partido.
- **Pilha (revisada 07/12):** Radar (P1) + Mapa (P2) como bump. Sem bônus com prazo de 7 dias (urgência inventada, cortado). [SUGESTÃO, decisão do Lindson]
- **Preço por prazo (Radar):** 72 h a partir de R$ 147; 24 h com acréscimo (valor a definir pelo Lindson). Urgência real: o vereador paga pela pressa dele.
- **Escada do Alerta:** mensal a partir de R$ 97/mês → anual = 10 mensalidades → nível com 1 conversa mensal de 30 min com o Lindson (valor a definir).
- **Crédito de upgrade:** o valor do Radar ou do Mapa vira crédito na gestão completa se fechar em 30 dias (não no dossiê: o dossiê é grátis para vereador, decisão de 07/12).
- **Garantia:** 7 dias do CDC; nada de promessa de voto ou de reeleição.
- **Escada:** P1 → P3 (recorrente) → gestão estratégica do mandato. O valor do P1 abatendo na gestão só se o Lindson aprovar.

## 3. Copy (PADRAO-COPY: Conexão → Dor → Desejo → Pergunta)
Para quem disse "não" à gestão:
> Vereador, tudo bem? Respeito a decisão sobre a gestão.
> Pouca gente olha isso: na sua própria chapa tem suplente a poucos votos da sua vaga.
> Com o resultado oficial do TSE, eu te mostro quem são os 3 mais perto e quanto falta para cada um.
> Posso te mandar como fica?

*(Revisão 07/12: tirado "ele já está se mexendo" (fato não confirmado) e "Montei" (o material ainda não existe para aquele lead). Só enviar depois de conferir no JSON do TSE que a distância é pequena de verdade.)*

Para suplente (nunca chamar de Vereador): "...com o resultado oficial do TSE, eu te mostro quem está entre você e a vaga, e quanto falta para cada um. Posso te mandar como fica?"

## 4. Regras respeitadas
- Nada de posts/stories/Instagram como oferta (reprovado 24/11).
- Nenhum item da v1 reaproveitado.
- Sem promessa de voto ou de resultado.
- Sem número inventado.
- Dado de pessoa só público e de agente político.
- Nada de eleitor.
- Lei sempre [Conferir].

## 5. Agentes e frameworks usados
- **Maquiavel:** triagem e revisão, armas próprias (*Príncipe* XII–XIII); "quem fica neutro…" usado como gancho para tirar o vereador da inércia.
- **Hormozi Offers:** equação de valor, pilha, escada.
- **Copy squad:** PADRAO-COPY.
- **Data squad:** métrica = distância em votos para o 1º suplente.
- **Builder:** lacunas de automação do P2 e do P3.

## 6. O que o Lindson decide
1. Aprovar P1 como primeiro produto e o preço "a partir de".
2. Se o P2 vai de bônus ou de bump.
3. Se o P4 entra (só depois do advogado).

## Decisão do Lindson (07/12/2026, conta Zuleide)
O dossiê de 26 p. **não é vendido** para vereador/lead: continua grátis como gancho da gestão. Só pode ser cobrado de quem não é lead de vereador (ex.: prefeito, deputado que pede só o documento). Os pagos são a continuação (Radar da Cadeira, Mapa da Câmara).

## Implementado (07/12/2026, conta Zuleide) · "implemente tudo que você trouxe na pesquisa"
**Landings no ar** (fonte: `produtos/landing/gerar_landing.py`; saída na Central em `produtos/landing/vereador/`):
- Linha: https://lindsonalmeida.pages.dev/produtos/landing/vereador/
- Radar da Cadeira: https://lindsonalmeida.pages.dev/produtos/landing/vereador/radar-da-cadeira/
- Mapa da Câmara: https://lindsonalmeida.pages.dev/produtos/landing/vereador/mapa-da-camara/
- Alerta da Cidade: https://lindsonalmeida.pages.dev/produtos/landing/vereador/alerta-da-cidade/
- Prestação do Mandato (lista de espera): https://lindsonalmeida.pages.dev/produtos/landing/vereador/prestacao-do-mandato/
Botão = WhatsApp 5598985621808 com mensagem pronta por produto e prazo ("Oi, Lindson! Quero o Radar da Cadeira (72 h)."). Sem checkout: nenhum link de pagamento inventado.

**1. Preço por prazo (prioridade)**
| Produto | Normal | Prioridade | Urgente |
|---|---|---|---|
| Radar da Cadeira | 72 h a partir de R$ 297 | 48 h R$ 347 | 24 h R$ 397 | (08/12) |
| Mapa da Câmara | 48 h a partir de R$ 197 | — | 24 h R$ 247 | (08/12) |
**Regra interna (não mostrar como escassez):** no máximo 2 pedidos urgentes (24 h) por dia. O 3º pedido urgente do dia recebe a opção de 48 h.

**2. Escada do Alerta da Cidade:** Mensal a partir de R$ 97/mês (sem fidelidade) → Anual R$ 970 (10 mensalidades) → Alerta + Conversa (30 min/mês com o Lindson) **sob consulta**. **[PENDENTE: preço do Alerta + Conversa, decisão do Lindson.]**

**3. Crédito de upgrade:** o valor pago no Radar ou no Mapa vira crédito na gestão completa se fechar em até 30 dias. O dossiê de 26 p. continua grátis para vereador e não é vendido. **[PENDENTE: preço da gestão.]**

**4. Prestação do Mandato:** só lista de espera, "em validação jurídica"; nenhum preço comprável na página nem no card. **[PENDENTE: parecer do advogado eleitoral.]**

**5. Cards de oferta** (`produtos/identidade/card-*.png`) regenerados com as faixas de prazo e a escada do Alerta; Prestação sem preço ("Sem venda por enquanto").

**6. Downsell no robô:** mensagens prontas em `DOWNSELL-SDR.md`, com o passo a passo para plugar em `functions/_sdr_fluxo.js`. **Não ativado** (espera o Lindson).

**Pendentes do Lindson:** preço do Alerta + Conversa; preço da gestão; advogado eleitoral (Prestação e repasse do Alerta); links de pagamento (checkout); ativar o downsell no robô; aprovar os preços sugeridos.

## 7. Preços novos para a TMB (08/12/2026, conta Zuleide) · valem sobre todos os anteriores
Pedido do Lindson: "refaça todos os valores. Lá tem parcelamento em boleto e pix, isso é vantagem pra gente." **A Hubla foi substituída pela TMB** (cadastro em `produtos/TMB-CADASTRO.md`); a TMB recusa valores abaixo de ~R$ 180-197 (`produtos/TMB-LIMITE-DE-VALOR.md`).

**Escada nova:** Mapa 48 h (porta de entrada) → Radar → Alerta Trimestral (recorrente) → Plano 90 dias.

| # | Produto | Preço |
|---|---|---|
| 1 | Mapa da Câmara - 48 h (porta de entrada) | a partir de R$ 197 |
| 2 | Mapa da Câmara - 24 h | R$ 247 |
| 3 | Radar da Cadeira - 72 h | a partir de R$ 297 |
| 4 | Radar da Cadeira - 48 h | R$ 347 |
| 5 | Radar da Cadeira - 24 h | R$ 397 |
| 6 | Alerta da Cidade - Trimestral (substitui o mensal) | a partir de R$ 297 |
| 7 | Alerta da Cidade - Anual | R$ 970 |
| 8 | Plano de Comunicação do Mandato - 90 dias | a partir de R$ 497 |
| — | Alerta + Conversa | definir |

- Order bump no checkout do Radar: Mapa 48 h (R$ 197). Upsell na página de obrigado: Alerta Trimestral.
- Pagamento parcelado no Pix e no boleto (TMB). Nas páginas: só "parcelado no Pix ou no boleto", sem número nem valor de parcela até confirmar.
- Os preços das §1, §2 e da tabela de 07/12 acima ficam como histórico.
