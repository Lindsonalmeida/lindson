# Robô WhatsApp da Clínica Dra. Jaci Cunha (conta Lindson, 28/11/2026)

Separado do time VIRTÙ (`robo-sdr/`): outro chip (o número da clínica), sessão `jaci`, fila `/api/sdr-jaci`, token `SDR_JACI_TOKEN`, contadores e opt-outs próprios.

**Público:** contatos da Dra. Jaci, mulheres (sem trava de idade; quem disser que é menor sai na hora), de Zé Doca, Araguanã e Governador Newton Bello (`config.json` → `publico`).
**Ritmo:** 30 novas/dia, todos os dias, 8h às 18h, 12 a 22 min entre envios (pedido do Lindson, 28/11). Follow-ups D+3, D+6, D+9 à parte (até 30/dia).
**Conversa:** a Central responde com IA (Claude se houver `ANTHROPIC_API_KEY`, senão Workers AI), dentro das regras do CFO (sem preço, sem promessa, sem antes e depois). Preço, queixa de saúde, irritação ou pedido de horário passam para a equipe. "PARAR"/"não quero" = nunca mais recebe.

## Passo a passo (PC)
1. Instale o Node.js (nodejs.org, botão LTS) e o Google Chrome.
2. Descompacte `robo-jaci.zip`, dê dois cliques em `instalar.cmd` e cole o token do Robô Jaci.
3. Abra o ícone **Robô Jaci**. No celular da clínica: WhatsApp → Aparelhos conectados → Conectar um aparelho → leia o QR.
4. Exporte os contatos (Google Contatos → Exportar → CSV do Google; ou no celular, Contatos → Exportar .vcf) e arraste o arquivo em cima do ícone **Importar contatos Jaci**. Responda "s" se todos forem da região.
5. **Grupo da clínica:** feche o Robô Jaci, abra **Importar grupo Jaci** e cole o link de convite do grupo (ou ENTER para escolher na lista). Se o número da clínica não estiver no grupo, aparece um aviso e só entra se você digitar `s`. Mulheres vão para a fila, nomes duvidosos para a revisão, todos com origem "grupo" (sem filtro de cidade). Cada pessoa recebe uma mensagem de reativação **no privado** (nunca no grupo) no mesmo ritmo de 30/dia. O link não fica salvo em arquivo público (só como argumento ou em `config.local.json`).
6. Acompanhe no painel da Jaci, aba **Robô WhatsApp**: fila, enviados, respostas, opt-outs e a revisão manual (nomes que servem para os dois sexos ou sem cidade).

**Negócios locais:** salões, lojas, academias, fotógrafos, farmácias e óticas da região entram pela Central (semente em `functions/_sdr_jaci_negocios.js` e `_sdr_jaci_parceiros.js` no privado) e recebem a apresentação da clínica com convite para avaliação (sem texto de parceria). Aba Robô WhatsApp → Negócios.

Teste dos filtros: `node testes/filtro.test.mjs`. Lista de contatos nunca vai para o GitHub (`contatos/` e `revisao-*.csv` no `.gitignore`).
