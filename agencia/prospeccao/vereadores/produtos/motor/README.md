# Motor da Linha Vereador · do pedido à entrega (conta Zuleide, 07/12/2026)

Produtos: `../../PRODUTOS-DOWNSELL-v2.md`. Identidade: `../identidade/` (fontes e cores usadas aqui). Regras: `agencia/processos/dossie-politico/REGRAS-DO-DOSSIE.md` (nenhum número inventado, homônimo nunca atribuído, sem dado de eleitor, suplente nunca chamado de "vereador", sem promessa de voto).

Rode **um processo pesado por vez** (cada PDF abre um Chromium). Requisitos já instalados: Python 3, Node 22, Playwright em `/opt/node-tools`.

## Arquivos
| Arquivo | O que faz |
|---|---|
| `tse.py` | Baixa e guarda (`cache/tse/`, fora do Git) o resultado oficial de vereador 2024 de **qualquer cidade do Brasil**: `resultados.tse.jus.br/oficial/ele2024/619/dados/<uf>/<uf><cod>-c0013-e000619-u.json` (código pela lista `config/mun-e000619-cm.json`). Sem rede, usa as cópias das pastas do privado (`dados/clientes-arquivos/*/material/tse/`). Votos da chapa = nominais + legenda (somam os válidos). |
| `base.py` + `render.js` | Visual comum (grafite, creme, 1 cor do partido; Anton, Archivo, Plex Mono) e HTML → PDF 1600×900 + PNG das páginas. |
| `radar.py` | Radar da Cadeira, 9 p. |
| `mapa.py` | Mapa da Câmara, 6 p. |
| `alerta.py` | Alerta da Cidade: texto de WhatsApp + HTML. **Não envia nada.** |

Teste rápido: `python3 tse.py MA TIMON` (lista as chapas, quocientes e eleitos).

## Exemplos reais (Timon/MA, Marcos Moura, PSB; dados do TSE)
Privado `CentralLindsonALmeida/dados/clientes-arquivos/_produtos-vereador/exemplos/`: `Radar da Cadeira - Marcos Moura.pdf` (+ `-p1/3/5/6/7/9.png`), `Mapa da Camara - Marcos Moura.pdf` (+ `-p1..5.png`), `alerta-marcos-moura-<data>.txt/.html`. São exemplos internos: não mandar ao vereador sem pedido dele.

## Passo a passo por produto

### 0. Pedido entra (todos)
1. Pagamento confirmado (Hubla, quando existir link) ou fechamento no WhatsApp.
2. Registrar em **Central → admin → Pedidos · Vereador** (`https://lindsonalmeida.pages.dev/painel/admin.html#pedidosver`): produto, prazo (72/48/24 h no Radar; 48/24 h no Mapa; Alerta = 1ª edição em 7 dias), vereador, cidade/UF, partido, WhatsApp. O prazo é calculado sozinho; urgentes ficam no topo; o 3º urgente do dia avisa (regra interna: oferecer 48 h).
3. Status: novo → pago → produção → revisão → entregue.

### 1. Radar da Cadeira (72 h)
```bash
cd agencia/prospeccao/vereadores/produtos/motor
python3 tse.py <UF> <CIDADE>                        # confere a cidade e o nome de urna
python3 radar.py --uf MA --cidade TIMON --nome "MARCOS MOURA" \
  --foto <foto pública ≥1000 px, se houver> --saida <pasta do cliente>
```
- Foto: a da Câmara ou a do TSE (`https://resultados.tse.jus.br/oficial/ele2024/619/fotos/<uf>/<sqcand>.jpeg`); sem foto, sai a silhueta.
- Cor: a do partido (`base.CORES`, tirada dos dossiês); para usar a do dossiê do cliente: `--cor '#E30613'`.
- Leituras estratégicas (p. 7): escrever `leituras.json` `{"1": "...", "2": "...", "3": "..."}` (humano ou Claude, sem promessa de voto, nada de rival além do que é público e confirmado) e rodar de novo com `--leituras leituras.json`. Sem o arquivo, sai o espaço tracejado "preencher na revisão": **não entregar assim**.
- Conferência com zoom: capa, p. 5 (fila), p. 7 e contracapa (PNGs gerados ao lado do PDF).

### 2. Mapa da Câmara (48 h)
```bash
python3 mapa.py --uf MA --cidade TIMON --nome "MARCOS MOURA" --saida <pasta do cliente>
```
Fragilidade = votos do eleito − votos do 1º suplente da chapa dele (fórmula explicada na p. 5). Conferir p. 1, 3 e 4.

### 3. Alerta da Cidade (toda segunda)
```bash
python3 alerta.py --cidade Timon --uf MA --nome "Marcos Moura" \
  --rivais "Alynne Macêdo,Edivar Ribeiro,Adryelly" --saida <pasta do cliente>/alertas
```
- Busca a semana (7 dias) no Google Notícias (mesma fonte do monitor da Central, `functions/api/noticias.js`; Bing de reserva) para cidade, Câmara, vereador e até 3 rivais; tira repetidas; prioriza vereador → rivais → Câmara → cidade; 5 itens.
- A linha "O que fazer" sai marcada **[REVISAR ANTES DE ENVIAR]**: um humano troca pela leitura do dia e confere homônimos (notícia de outra pessoa com o mesmo nome não entra).
- Envio: hoje **manual** (copiar o `.txt` no WhatsApp do cliente).
- **Para agendar depois (não ligado):** uma tarefa agendada semanal (segunda 07:41, horário de São Luís) que, para cada pedido de Alerta com status "entregue/ativo", roda o `alerta.py` e deixa o `.txt` na Biblioteca do cliente **para revisão**; o envio automático pelo robô SDR (`functions/_sdr.js`) só depois do parecer jurídico do Alerta (pendente no `PRODUTOS-DOWNSELL-v2.md`) e com o "O que fazer" revisado.

### 4. Entrega (todos)
1. Subir o PDF/TXT para o painel do cliente (abaixo) e rodar `python3 agencia/sistema-clientes/site/painel-biblioteca/gerar_biblioteca.py <cliente>`.
2. Pedido → "entregue" na aba Pedidos. Lançar em Tarefas feitas (`PROTOCOLO-CONTAS.md`, passo 7).

## Hubla → pedido (documentado, NÃO ligado)
Já existe `functions/api/hubla.js` (área de membros, segredo `HUBLA_TOKEN` na Cloudflare). Para a linha vereador:
1. Na Hubla, cadastrar os produtos (`../HUBLA-CADASTRO.md`) e anotar o id de cada oferta.
2. Em `hubla.js`, no evento de venda aprovada, se o id for de Radar/Mapa/Alerta, gravar um pedido no mesmo KV que `/api/pedidos-vereador` usa (`dados:admin:pedidos-vereador`), com `origem: 'hubla'`, produto e prazo pelo id da oferta, e cidade/UF/partido/nome dos campos extras do checkout (pedir esses campos no checkout).
3. A conferência do token fica como está (`x-hubla-token` × `HUBLA_TOKEN`). Ninguém lê nem copia o segredo; quem liga é o Lindson na Cloudflare.

## Painel do comprador (quando houver a 1ª venda)
Não criar cliente de mentira. Na 1ª venda real:
1. Montar o painel a partir do modelo `agencia/sistema-clientes/prototipo/painel.html` (exemplo de montagem: `agencia/sistema-clientes/leo-pinto/montar-leo.py`), na cor do partido e com só a marca do vereador.
2. Abas obrigatórias (CLAUDE.md): código de acesso + mensagem oficial (`site/novo-codigo.py`), Postados, Tarefas feitas, Biblioteca, Aprovações com download, Arquivos, Demandas, Agendamentos, Notícias do nicho (aqui = o Alerta), etc.; injetor `site/painel-feitas/injetar.py`.
3. Na hora: link no menu de `painel/admin.html` (grupo Clientes), item em `window.__CLIENTES`, nomes em `NOMES`/`NCLI` e em `functions/_distribuir.js` (`NOMES_CLI`); 1 linha em `CLIENTES` do `painel-biblioteca/gerar_biblioteca.py`.
4. Subir os entregáveis em `painel/<cliente>/` e rodar o gerador da Biblioteca.
