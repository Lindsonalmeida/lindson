# TMB: limite mínimo de valor e revisão dos preços da linha para vereador
Relatório de 08/12/2026 (Claude no Chrome, durante o cadastro na TMB). Lugar sugerido no repositório: `agencia/prospeccao/vereadores/produtos/TMB-LIMITE-DE-VALOR.md`, ao lado de `TMB-CADASTRO.md`.

## O que foi encontrado
- A TMB só oferece duas formas de pagamento na oferta: **PIX Parcelado TMB** ou **PIX Parcelado TMB + Boleto Parcelado TMB**. Não apareceu nenhuma opção de cartão nem de pagamento à vista.
- Abaixo de um certo valor, as duas formas mostram **"Valor não permitido para parcelamento!"**, a lista de parcelas some e não dá para gerar o link.
- Valores testados no formulário de oferta, sem salvar nada (digitando o valor e saindo do campo com Tab):

| Valor | Resultado |
|---|---|
| R$ 147 | bloqueado |
| R$ 150 | bloqueado |
| R$ 175 | bloqueado |
| R$ 197 | aceito |
| R$ 200 | aceito |
| R$ 300, 500, 800, 1.000, 1.200, 1.500, 2.000, 3.000 | aceitos |

- **O mínimo fica entre R$ 176 e R$ 197.** O valor exato não foi testado. Foi usada a forma Pix Parcelado sozinha. A forma Pix + Boleto também bloqueou R$ 147, mas não foi testada em todos os valores.
- A quantidade de parcelas é escolhida de 2 a 36, uma por uma. O Lindson pediu **o máximo de parcelas**, mas não foi verificado se, num valor perto do mínimo, a TMB aceita as 36.

## Impacto na tabela de `TMB-CADASTRO.md`

| # | Produto | Preço atual | Cabe na TMB? |
|---|---|---|---|
| 1 | Radar da Cadeira · 72 h | R$ 147 | **não** |
| 2 | Radar da Cadeira · 48 h | R$ 197 | sim |
| 3 | Radar da Cadeira · 24 h | R$ 247 | sim |
| 4 | Mapa da Câmara · 48 h | R$ 97 | **não** (também não pode ser o order bump do Radar) |
| 5 | Mapa da Câmara · 24 h | R$ 147 | **não** |
| 6 | Alerta da Cidade · Mensal | R$ 97/mês | **não** |
| 7 | Alerta da Cidade · Anual | R$ 970/ano | sim |
| 9 | Plano de Comunicação do Mandato · 90 dias | R$ 297 | sim |

Com isso, deixam de funcionar na TMB a porta de entrada (Radar 72 h), o order bump (Mapa 48 h) e o upsell da página de obrigado (Alerta Mensal).

## Decisão pendente do Lindson (rever os valores)
1. **Subir os preços** dos 4 bloqueados para R$ 197 ou mais. A escada atual (147 / 197 / 247) e o bump de R$ 97 teriam que ser refeitos.
2. **Plataforma dupla:** os 4 que cabem ficam na TMB, e os 4 abaixo do mínimo vão para outra plataforma, por exemplo a Hubla, onde já estão os produtos low ticket.
3. **Juntar ofertas** para passar do mínimo, por exemplo Radar + Mapa num pacote só ou o Alerta trimestral. São só ideias, nada foi decidido.

Nenhum preço foi mudado. Os preços de `TMB-CADASTRO.md` continuam os que o Lindson definiu.

## Estado do cadastro na TMB (08/12, 00:27)
- **Produtor:** cadastrado como LINDSON ALMEIDA LOPES (CNPJ da ALKANTARA CONNECTIONS LTDA). Os campos com CPF e CNPJ foram preenchidos pelo Lindson.
- **Produto "Radar da Cadeira 72h"**, código **41940**, status Ativo, **sem oferta**. O nome de exibição é "Radar da Cadeira - 72 h", porque a TMB não aceita "·". Tipo Infoproduto, modalidade online, segmento Outros, 1 h de carga horária. Link de acesso e canal de suporte: WhatsApp 98 98562-1808 (o link de acesso já abre com uma mensagem de compra pronta). Conteúdo programático tirado de `PRODUTOS-DOWNSELL-v2.md`.
- A oferta do 41940 foi preenchida com R$ 147, mas **não foi salva**.
- Ainda não foram encontrados nem configurados: a garantia de 7 dias (o primeiro formulário mostrava um campo "Prazo de cancelamento", em dias), os campos extras do checkout (Cidade/UF e Partido), o order bump, a página de obrigado, o pixel e as capas (`identidade/card-*.png`).

## Observações sobre a TMB
- No cadastro novo, clicar em **Avançar** já salva a etapa. Foi assim que o produto 41940 ficou salvo.
- O produto tem as seções Ofertas, Cupons, Order Bump, Integrações, Coprodutores, Links Customizados, Renovação de Pedidos, **Copiar Produto** (para agilizar os próximos), Reversão de cancelamento e Excluir produto.
- A lista de produtos fica em `produtor.tmb.com.br/produto`. A página de ofertas de um produto fica em `/produto/<código>/ofertas`.
- O campo de preço é uma máscara em reais inteiros: digitar "14700" vira R$ 14.700. É preciso sair do campo (Tab) para a TMB recalcular as parcelas e as mensagens.
