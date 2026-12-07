> **REPROVADO 07/12: genérico; ver v2** (`PRODUTOS-DOWNSELL-v2.md`). Lindson: "não quero nada superfluxo, quero coisas que só eu tenha".

# Produtos de entrada para o vereador que disse "não" à gestão

Conta Zuleide, 07/12/2026. Pedido do Lindson: "eu preciso criar produtos baratos, para vender pros vereadores que não contratarem a nossa gestão." **Rascunho para o Lindson aprovar** (preços são sugestão).

## 0. O que já existe (nada foi reinventado)
- Abordagem aprovada: v4/v5/v7 em `MENSAGENS.md` (estrategista, 14 anos, mandato e 2028, sem preço, sem voto, sem partido).
- Dossiê de 26 p. (`agencia/processos/dossie-politico/`): é **ferramenta de venda** e gancho dos follow-ups, não produto pago. Continua assim.
- Escada de venda dos kits (`agencia/ofertas/low-ticket/venda/ESCADA.md`): downsell nunca é desconto; é produto menor, parcelamento ou ajuda. Reembolso de 7 dias é direito. "Valor abate no 1º mês" só está aprovado no Raio-X do Perfil.
- Raio-X do Perfil em vídeo (`produtos/raio-x-do-perfil/` no privado): mesmo motor serve para o Raio-X do Mandato.
- Modelo de estratégia de 19 p. (`agencia/processos/modelo-estrategia/`), pipeline de Reels com voz, gerador do dossiê.
- **Reprovado que este plano respeita:** vender a político posts/stories/Instagram como oferta principal (24/11, "pareço um simples social media"); metáfora, escassez falsa, texto longo na abordagem; promessa de resultado.
- Preço da gestão para vereador: **não está registrado no repositório**. Este arquivo não cria esse número.

## 1. A escada (do mais barato ao do meio)
Tudo vendido como **estratégia e comunicação**, nunca como "postagem".

| # | Produto | Promessa em 1 linha | O que entrega | Prazo | Preço sugerido |
|---|---|---|---|---|---|
| 1 | **Raio-X do Mandato** | "Veja em 7 minutos o que a sua comunicação mostra ao eleitor hoje." | Vídeo de 6 a 8 min com a tela do Instagram e das notícias + 1 página com 3 correções prioritárias | 48 h | a partir de R$ 67 |
| 2 | **Plano de Comunicação do Mandato · 90 dias** | "Saiba o que comunicar, como e quando, até o fim do trimestre." | PDF 19 p. na cor do vereador: posicionamento, 4 linhas de conteúdo, calendário de 90 dias, roteiro de prestação de contas | 5 dias úteis | a partir de R$ 297 |
| 3 | **Kit Prestação de Contas** | "Mostre o que o mandato já fez, com clareza." | 4 roteiros de vídeo curto + 1 carrossel-resumo do trimestre + legendas, com as ações reais do mandato (SAPL, Câmara) | 5 dias úteis | a partir de R$ 197 |
| 4 | **Conselho Mensal do Mandato** | "Um estrategista ao seu lado uma vez por mês." | 1 reunião de 1 h por mês, revisão do que a equipe dele publicou, plano do mês seguinte, WhatsApp em horário comercial | mensal, sem fidelidade | a partir de R$ 397/mês |
| bump | **Calendário de Datas do Município** | "Nenhuma data importante da sua cidade esquecida." | Planilha + PDF com datas do município e do ano, e o que dizer em cada uma | 24 h | a partir de R$ 27 (só como bump) |

**Raciocínio do preço (Hormozi, sugestão, sem número de mercado):** entrada abaixo de R$ 100 para o "sim" ser fácil (referência interna R$ 7 a 97 do `hormozi.md`); o Plano custa menos que um mês de gestão (o vereador sente que ganha o mapa sem o custo da execução); o Conselho é a ponte: ele já paga recorrência e vê o estrategista trabalhando. Nenhum preço de mercado foi usado; se o Lindson quiser comparar, pesquisar com fonte.

**Pilha de valor (sem inventar bônus fora do que a equipe já produz):**
- Raio-X: bônus = o calendário de datas (bump vira brinde no 1º lote, decisão do Lindson). Garantia: "se não achar útil, devolvo" além dos 7 dias do CDC.
- Plano 90 dias: bônus = Raio-X incluso + 30 min de conversa para tirar dúvidas.
- Conselho: o valor pago no Plano abate no 1º mês do Conselho se fechar em 7 dias (SUGESTÃO, só se aprovar).
- **Urgência real (sem "só hoje"):** o calendário eleitoral. O que se constrói em 2027 é o que o eleitor lembra em 2028; a pré-campanha tem regras e a campanha tem data de início fixada em lei [Conferir as datas de 2028 na resolução do TSE].

## 2. Como cada um é produzido (rápido e com o que já temos)
| Produto | Ferramenta / agente | Quem faz |
|---|---|---|
| Raio-X do Mandato | motor do Raio-X do Perfil + pesquisa pública do prompt do dossiê (blocos de Instagram e mandato) | Maquiavel (leitura) → Copy squad (texto) → gravação de tela com a voz do Lindson |
| Plano 90 dias | `modelo-estrategia/` (19 p.) adaptado para mandato; dados do SAPL/Câmara | Hormozi/Donald Miller (posicionamento) → designer-grafico (PDF na cor do vereador) → Data squad (métrica) |
| Kit Prestação de Contas | roteiros pelo `reels-script`/hook-writer; ações do SAPL | social-media + Peter (vídeo, se ele gravar) → designer-grafico (carrossel) |
| Conselho Mensal | agenda + painel simples na Central | Lindson na reunião; Maquiavel prepara a pauta |
| Calendário de datas | método das datas do Leo (estrutura neutra, sem arte do Leo) | social-media |

**Métrica de cada um (Data squad):** Raio-X = % que compra o Plano ou o Conselho em 14 dias; Plano = % que vira Conselho ou gestão; Conselho = meses de permanência e % que sobe para a gestão. Medir na fila do SDR (`/api/sdr`) com a etiqueta do produto.

**Vídeo (Peter):** o Kit Prestação de Contas só entrega roteiro; o vídeo é gravado **pelo próprio vereador** com a voz dele. Não usar voz clonada nem avatar de político (risco de "conteúdo manipulado" nas regras do TSE [Conferir]).

## 3. O primeiro a vender
**Raio-X do Mandato.** É barato, sai em 48 h, já temos o motor e ele faz o vereador **ver** o problema com os próprios olhos, que é a ponte natural para o Plano e para a gestão. É o "pequeno sim" de quem disse "não" ao grande.

## 4. Mensagem de downsell (robô SDR e WhatsApp)
Só depois do "não" ou "agora não" à gestão. Tom da v4/v7: Vereador [Nome], sem preço na 1ª, sem partido, sem voto. Conexão → Dor → Desejo → Pergunta.

**Principal**
Vereador [Nome], entendo, cada mandato tem seu momento.
Muita gente só descobre como o eleitor enxerga o trabalho quando já está perto da eleição.
Posso te mostrar isso agora, num vídeo curto sobre a sua comunicação, com 3 ajustes práticos. É simples e de baixo custo.
Quer que eu te explique como funciona?

**Variação A**
Vereador [Nome], tudo bem, respeito a decisão.
O senhor trabalha muito, mas nem tudo chega a quem precisa saber.
Faço um raio-x rápido da sua comunicação e te mostro o que corrigir primeiro. Te conto como é?

**Se pedir o valor:** O Raio-X sai a partir de R$ 67 e chega em até 48 h. Se não achar útil, devolvo. Posso fazer o seu?

**Depois da entrega do Raio-X (D+2):** Vereador [Nome], o senhor viu os 3 ajustes? Se quiser, monto o plano completo dos próximos 90 dias, com calendário e prestação de contas. Faz sentido pro senhor?

## 5. Caminho de volta para a gestão
Raio-X → Plano 90 dias → Conselho Mensal → Gestão completa. Em cada entrega, a última página/mensagem tem as duas portas: "faça com a sua equipe usando o plano, ou deixe que a gente executa". Quem fica 2 meses no Conselho recebe a proposta da gestão com o valor do mês abatido (SUGESTÃO).

## 6. Riscos eleitorais e legais (sinalizados)
- Nada promete voto, eleição ou "crescimento". Todo material é de **mandato e prestação de contas**.
- Sem pedido explícito de voto em pré-campanha (Lei 9.504/97, art. 36-A) [Conferir com advogado eleitoral].
- Nenhum impulsionamento disfarçado; tráfego pago político só dentro das regras do TSE e no CNPJ/conta do próprio político [Conferir].
- Nada de prestação de contas com dado inventado: só ações conferidas no SAPL, Câmara ou notícia.
- Sem voz clonada, deepfake ou avatar do político.
- Pagamento: nota fiscal e contrato simples (`modelo-contrato/`); não receber de verba de gabinete sem o advogado confirmar [Conferir].
- Situação × oposição: o produto não ataca prefeito nem gestão; vale a regra de não mexer com a situação de clientes ativos (Leo é situação).

## 7. Decisões do Lindson
1. Aprovar os 4 produtos e os preços "a partir de" (ou mudar).
2. "Valor abate" do Raio-X/Plano no Conselho e na gestão: sim ou não.
3. Informar o valor da gestão para vereador (não está no repositório), para garantir que todo degrau custe menos que ela.

## 8. Agentes e frameworks usados (e o que cada um mudou)
- **Maquiavel (gerente):** triagem e conferência; trocou "vender o dossiê" por manter o dossiê como gancho; urgência pelo calendário real; regra de não citar voz clonada.
- **Hormozi Offers / Pricing (`agencia/ofertas/low-ticket/hormozi.md`, `ESCADA.md`):** escada de 4 degraus + bump, pilha de valor, garantia, downsell sem desconto, abatimento como ponte.
- **Copy squad + `PADRAO-COPY.md`:** nomes ligados a mandato (não a Instagram), mensagens em Conexão → Dor → Desejo → Pergunta, sem "vi que"/jargão, preço só quando perguntam.
- **designer-grafico:** formato de cada entrega (PDF na cor do vereador, padrão grafite + acento do dossiê, 1 página no Raio-X).
- **Data squad:** uma métrica de conversão por degrau, medida na fila do SDR.
- **Peter:** vídeo só com o próprio vereador; roteiro sim, voz clonada não.
- Skills: nenhuma carregada nesta rodada (trabalho de oferta e texto; skills de funil/landing entram quando o Lindson aprovar e for feita a landing do Raio-X).
