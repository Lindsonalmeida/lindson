# Cadastro na TMB: linha para vereador (conta Zuleide, 08/12/2026)
Decisão do Lindson (08/12): "iremos cadastrar na tmb" (substitui a TMB). Quem cadastra é o Lindson (conta e banco dele); a equipe troca os botões das páginas pelos links que ele mandar.

Para cada linha da tabela: produto digital, nome, preço, capa = card em `produtos/identidade/` (`card-*.png`), garantia de 7 dias e checkout com nome, WhatsApp (obrigatório), e-mail e CPF. Acrescentar 2 campos: **Cidade/UF** e **Partido**.

| # | Nome na TMB | Tipo | Preço | Descrição curta |
|---|---|---|---|---|
| 1 | Radar da Cadeira · 72 h | pagamento único | R$ 147 | A conta da sua chapa em 2024 e quantos votos separam você de cada suplente. PDF em 72 h, com dado oficial do TSE. |
| 2 | Radar da Cadeira · 48 h | pagamento único | R$ 197 | O mesmo Radar, entregue em 48 h. |
| 3 | Radar da Cadeira · 24 h | pagamento único | R$ 247 | O mesmo Radar, entregue em 24 h. |
| 4 | Mapa da Câmara · 48 h | pagamento único | R$ 97 | Todos os eleitos e suplentes da sua Câmara, quem tem a cadeira mais frágil e o seu lugar na fila. PDF em 48 h. |
| 5 | Mapa da Câmara · 24 h | pagamento único | R$ 147 | O mesmo Mapa, entregue em 24 h. |
| 6 | Alerta da Cidade · Mensal | assinatura mensal | R$ 97/mês | Toda segunda, no WhatsApp: o que saiu sobre você, os rivais, a Câmara e a cidade, com 1 linha do que fazer. |
| 7 | Alerta da Cidade · Anual | assinatura anual | R$ 970/ano | O Alerta por 12 meses pelo preço de 10. |
| 8 | Alerta + Conversa | assinatura mensal | **definir** | O Alerta + 30 min por mês com o Lindson. |
| 9 | Plano de Comunicação do Mandato · 90 dias | pagamento único | R$ 297 | Posicionamento, 4 linhas de conteúdo, calendário de 90 dias e roteiro de prestação de contas. PDF na cor do vereador em 5 dias úteis. (confirmar se fica) |
| — | Prestação do Mandato | não cadastrar | — | Só lista de espera até o parecer jurídico. |

## Extras na TMB
- **Order bump** no checkout do Radar: Mapa da Câmara · 48 h (R$ 97).
- **Upsell na página de obrigado** do Radar e do Mapa: Alerta da Cidade · Mensal.
- **Pixel da Meta:** o mesmo dos outros produtos.

## Depois de cadastrar
1. Mande para a equipe os links de checkout dos itens 1 a 7 e 9 (e o 8, quando tiver preço).
2. A equipe troca os botões de `gerar_landing.py`, republica as 6 páginas e testa cada link.
3. Faça uma compra de teste de 1 produto e peça o reembolso, para testar a garantia.
