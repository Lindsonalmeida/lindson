# 9 · Jurídico · Orégano Turbo

Situação: **APROVADA (Lindson, 07/12/2026)** (07/12/2026, conta Leandro; Maquiavel na triagem e na conferência). Nota hoje: **3/10 → 5/10 com o contrato v2**.

## Onde estamos (fatos)
- **Contrato-modelo v1 (privado) estava ERRADO:** usava o CNPJ antigo (47.826.006, corrigido em 27/11) e uma regra de atraso diferente da aprovada. **Não usar.**
- **Contrato-modelo v2 feito hoje** (`dados/clientes-arquivos/oregano/contrato/contrato-oregano-turbo-modelo-v2.pdf` no privado, também em `painel/oregano/arquivos/`), com as decisões aprovadas:
  - contratada ALKANTARA CONNECTIONS LTDA, CNPJ 65.497.977/0001-01, nome fantasia Orégano Turbo;
  - atraso: pausa no dia seguinte ao vencimento e encerramento depois de 15 dias, com multa (decisão 10);
  - multa de saída de 20% dos meses que faltam (decisão 11); obrigação de meio, sem garantia de resultado;
  - garantia de entrega com condições (decisão 16); exclusividade de bairro só na Cidadela (decisão 4);
  - números e depoimento só com autorização por escrito (LGPD; fundadoras, decisão 6);
  - arrependimento de 7 dias (decisão 12); gravação por profissional da região fora de São Luís (decisão 26);
  - nota fiscal a cada pagamento.
- **3 pontos marcados [CONFERIR] para o advogado:** arrependimento de 7 dias para contratante pessoa jurídica (CDC art. 49), quem paga a diária do profissional da região e o foro de São Luís para pizzaria de outro estado.
- **Marca:** "Orégano Turbo" **não registrada** no INPI. A decisão de 05/11 manda registrar na classe 35 antes de investir em anúncio, e o anúncio de R$ 30/dia está aprovado.
- **Robô SDR com IA (outra conta):** fala com pizzarias que não pediram contato. Precisa de opção de saída em toda conversa ("se não quiser receber, é só responder SAIR") e de respeitar quem pedir para sair.

## Processo
1. **Contrato:** advogado revisa a v2 uma vez → vira v3 "revisada" → toda venda usa o gerador (`agencia/processos/modelo-contrato/gerar.py` com `agencia/contratos/<pizzaria>/dados.json`, fora do GitHub). Assinatura digital (ex.: gov.br ou plataforma de assinatura) antes do 1º pagamento.
2. **Marca no INPI:**
   - busca prévia de "Orégano Turbo" na classe 35;
   - pedido em nome da Alkantara, classe 35 (publicidade e marketing);
   - acompanhar a revista do INPI até a concessão.
   - Taxa e prazo: conferir no site do INPI no dia, porque não vamos chutar valor.
3. **LGPD:**
   - autorização de case por escrito (cláusula 13 da v2);
   - dados dos leads do SDR só para prospecção, com saída fácil;
   - aviso de privacidade no site e na página do Raio-X.
4. **Publicidade (CONAR/CDC):** nenhum anúncio, post ou proposta promete resultado. Número mostrado é real e autorizado, ou vem marcado "exemplo ilustrativo".

## Responsável
- **Lindson:** assina, escolhe o advogado e paga o INPI.
- **Advogado:** revisão do contrato e do aviso de privacidade.
- **Conta Leandro:** mantém o modelo, gera cada contrato e confere as peças contra promessa de resultado.
- **Maquiavel:** confere tudo antes de sair.

## Rotina
| Quando | O quê |
|---|---|
| Uma vez (dez) | Advogado revisa a v2; busca e pedido no INPI |
| A cada venda | Contrato gerado pelo modelo, assinado antes do pagamento, arquivado no privado |
| A cada peça pública | Conferência "sem promessa de resultado" |
| Mensal | Ver a revista do INPI (exigência ou oposição) |
| A cada renovação | Contrato vigente é a versão revisada mais recente |

## Indicador
- **Principal:** contratos assinados antes do 1º pagamento ÷ clientes. **Meta: 100%.**
- **Marcos:** contrato revisado por advogado (sim/não, meta até 31/12) e pedido no INPI protocolado (sim/não, meta até 31/12).

## Decisões do Lindson (07/12/2026)
1. **Advogado: o do Lindson** revisa o contrato v2. Os 3 pontos [CONFERIR] vão para ele como estão. A versão revisada vira v3 e passa a ser a única usada.
2. **INPI aprovado:** em nome da Alkantara, classe 35, apresentação nominativa. Passo a passo, custo e fontes em `PEDIDO-INPI.md`. Quem protocola é o advogado ou o Lindson (login gov.br e GRU).

## Próximas ações
- Enviar ao advogado o `contrato-oregano-turbo-modelo-v2.pdf` (painel → Arquivos) e o `PEDIDO-INPI.md`.
- **Até 31/12:** contrato revisado (v3) e pedido protocolado.
