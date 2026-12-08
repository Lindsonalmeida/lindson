# Cadastro na TMB: linha para vereador (conta Zuleide, 08/12/2026 · preços refeitos)
Decisão do Lindson (08/12): "iremos cadastrar na tmb" (a TMB substitui a Hubla). Depois: "refaça todos os valores. Lá tem parcelamento em boleto e pix, isso é vantagem pra gente." A TMB recusa valores abaixo de ~R$ 180-197 (`TMB-LIMITE-DE-VALOR.md`). Quem cadastra é o Lindson (conta e banco dele); a equipe troca os botões das páginas pelos links que ele mandar.

Para cada linha: produto digital, nome (a TMB não aceita "·": usar " - "), preço, capa = card em `produtos/identidade/` (`card-*.png`, já com os preços novos), garantia de 7 dias e checkout com nome, WhatsApp (obrigatório), e-mail e CPF. Acrescentar 2 campos: **Cidade/UF** e **Partido**.

**Pagamento:** ativar **Pix Parcelado TMB** e **Boleto Parcelado TMB**, com o **máximo de parcelas que a TMB permitir** (mais cartão e Pix à vista). Nas páginas fica só "parcelado no Pix ou no boleto", sem número nem valor de parcela até o Lindson confirmar.

| # | Nome na TMB | Tipo | Preço | Descrição curta |
|---|---|---|---|---|
| 1 | Mapa da Camara - 48 h | pagamento único | R$ 197 | Nova porta de entrada. Todos os eleitos e suplentes da sua Câmara, quem tem a cadeira mais frágil e o seu lugar na fila. PDF em 48 h. |
| 2 | Mapa da Camara - 24 h | pagamento único | R$ 247 | O mesmo Mapa, entregue em 24 h. |
| 3 | Radar da Cadeira - 72 h | pagamento único | R$ 297 | A conta da sua chapa em 2024 e quantos votos separam você de cada suplente. PDF em 72 h, com dado oficial do TSE. **Já existe: produto 41940 recebe esta oferta.** |
| 4 | Radar da Cadeira - 48 h | pagamento único | R$ 347 | O mesmo Radar, entregue em 48 h. |
| 5 | Radar da Cadeira - 24 h | pagamento único | R$ 397 | O mesmo Radar, entregue em 24 h. |
| 6 | Alerta da Cidade - Trimestral | assinatura trimestral (substitui o mensal) | R$ 297/trimestre | Toda segunda, no WhatsApp: o que saiu sobre você, os rivais, a Câmara e a cidade, com 1 linha do que fazer. |
| 7 | Alerta da Cidade - Anual | assinatura anual | R$ 970/ano | O Alerta por 12 meses. |
| 8 | Plano de Comunicacao do Mandato - 90 dias | pagamento único | R$ 497 | Posicionamento, 4 linhas de conteúdo, calendário de 90 dias e roteiro de prestação de contas. PDF na cor do vereador em 5 dias úteis. |
| — | Alerta + Conversa | assinatura | **definir** | O Alerta + 30 min por mês com o Lindson. Não cadastrar até ter preço. |
| — | Prestação do Mandato | não cadastrar | — | Só lista de espera até o parecer jurídico. |

(Se a TMB aceitar acento no nome, usar "Câmara" e "Comunicação"; o que ela recusa é o "·".)

## Extras na TMB
- **Order bump** no checkout do Radar: Mapa da Câmara - 48 h (R$ 197).
- **Upsell na página de obrigado** do Radar e do Mapa: Alerta da Cidade - Trimestral (R$ 297).
- **Pixel da Meta:** o mesmo dos outros produtos.

## Depois de cadastrar
1. Mande para a equipe os links de checkout dos itens 1 a 8 (o 3 é o produto 41940).
2. A equipe troca os botões de `landing/gerar_landing.py`, republica as páginas e testa cada link.
3. Faça uma compra de teste de 1 produto e peça o reembolso, para testar a garantia.

Histórico: a tabela de 07/12 (Radar R$ 147, Mapa R$ 97, Alerta mensal R$ 97, Plano R$ 297) foi trocada em 08/12 por causa do valor mínimo da TMB.
