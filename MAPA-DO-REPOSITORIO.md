# Mapa do repositório: o que já existe e onde

Leia antes de criar qualquer coisa: se já existe aqui, continue a partir disso (regra do `CLAUDE.md`, "Trabalho em equipe"). Montado pela conta Lindson em 01/11/2026. Quem criar pasta, app ou processo novo acrescenta aqui.

Branch principal: `claude/global-agent-installation-vdyowf`. Outros branches: `entregas-videos` (vídeos e capas prontos dos canais dark, para o app) e `claude/padrao-estrategia-completa` (antigo, primeiras versões da identidade do Leo Pinto; o conteúdo atual está no principal).

## Arquivos da raiz
| Arquivo | Para quê |
|---|---|
| `CLAUDE.md` | Regras de trabalho de todas as contas |
| `PROMPT-DA-EQUIPE.md` | Prompt para colar no começo de qualquer conversa: quem é quem, o que buscar no repositório e o que as contas já sabem |
| `MEMORIA-DO-LINDSON.md` | **Leia primeiro:** tudo o que o Lindson pediu, aprovou (guardar e melhorar) e reprovou (nunca repetir), regras por cliente, pedidos já feitos e pendências. Toda conta atualiza ao fim de cada pedido |
| `QUADRO-DA-EQUIPE.md` | O que cada conta está fazendo agora e o que está livre |
| `REGISTRO-DAS-CONTAS.md` | Tudo o que já foi entregue, por conta e data |
| `ESTADO-DO-PROJETO.md` | Apps publicados, filas de vídeo e como retomar uma renderização |
| `MINI-SITE.md`, `links/` | Mini site de links da bio do Lindson |
| `README.md`, `instalar-xquads.*`, `instalar-builder-squad.*`, `ferramentas/` | Instaladores globais dos agentes Xquads e do Builder Squad; `ferramentas/nano_banana.py` gera e edita imagens com o Nano Banana (precisa de GEMINI_API_KEY no ambiente) |

## Agência (`agencia/`)
| Pasta / arquivo | O que tem |
|---|---|
| `ofertas/` | Esteira de produtos (5 degraus até R$ 3.500), oferta Instagram que Vende: 90 Dias, **produto master** (curso + mentoria para donos de negócio), dores e desejos do público (com versão negativa), pesquisa das autoridades do nicho |
| `prospeccao/` | Padrão de copy (Conexão → Dor → Desejo → Pergunta), padrão de entrega, rotina da lista diária de leads; `prospeccao/robo-sdr/` = robô SDR do WhatsApp com 3 números (processo: `processos/time-sdr-whatsapp.md`, conta Pedro 22/11/2026); `prospeccao/robo-jaci/` = robô WhatsApp da Clínica Dra. Jaci, separado do VIRTÙ (/api/sdr-jaci, conta Lindson 28/11/2026) |
| `processos/` | Mini site de cliente, demo de mini site (vídeo de iPhone), modelo de contrato, modelo de estratégia completa (19 páginas), proposta curta (8 páginas) |
| `app/` | Fontes dos apps **Recomeço 90** (`recomeco90.html`) e **Fábrica de Conteúdo** (`fabrica.html`) |
| `clientes/` | Dra. Jaci Cunha (ficha, contrato, estratégia premium e manual de identidade, estilo das artes do Instagram `jaci-cunha/instagram-estilo/`), Leo Pinto (identidades v2 e v3, feed do Instagram aprovado v12, apresentação em painel v13 `instagram-v13-apresentacao/` (padrão aprovado), datas comemorativas v14 `instagram-v14-datas/`, foto de perfil `instagram-perfil/`, prompt do Claude Design; desde 02/11 identidade só com fontes, logo e cores), Katje Garcez (falas) |
| `sistema-clientes/` | Central do Cliente: ideias, protótipo do login e do painel (modelo para novos clientes), painéis do Leo Pinto e da Dra. Jaci (`jaci-cunha/`), site publicável com login no servidor (`site/`, publicar num repositório privado) |
| `indicacao/` | Banner do programa de indicação |
| `identidade-oferta.md` | Identidade dos posts de oferta (estilo lançamento) |
| `contratos/`, `propostas/` | Dados pessoais e de clientes: **fora do GitHub** (peça ao Lindson) |

## Marca do Lindson (`branding/`)
Brand book, componentes (Cover, LinkCard, StatStrip…), modelos e guia de Instagram (`instagram.md`).

## Conteúdo (`conteudo/`)
| Pasta / arquivo | O que tem |
|---|---|
| `esteira/` | **Esteira de Reels, Teste 01**: 300 roteiros de 30 s (3 formatos × 10 conteúdos × 10 ganchos), já no app Recomeço 90. Regras em `ROTINA.md`; gerador `montar.py` |
| `formatos-que-engajam.md` | Os 10 formatos que mais engajam, com dados de 2026 |
| `identidade-01/` | 4 carrosséis da identidade 01 |
| `avaliacao-gratuita/` | Campanha Avaliação Gratuita (10 conteúdos) e o **modelo de legenda SEO** |
| `reels/` | Reels de tráfego v1, v2 e v3 (motion design) e roteiros "5 erros" |
| `top-x/` | Quadro Top X: pesquisa de virais e legendas |
| `criativos-vendas/`, `ensaio-mini-site/`, `fotos/` | Criativos de venda, ensaio do mini site, registro de fotos |
| `noticias/` | Perfil de notícias BOMBOU (identidade, padrão de foto, gerador de arte) |
| `referencias/` | Engenharia reversa do Behance, ensinamentos de Maquiavel (248) e acervo completo em `referencias/maquiavel/` (comece por `INDICE-POR-SITUACAO.md`; `ensinamentos-complementares.md` 249–641; revisão em `REVISAO.md` e `revisao/`, com testes do agente em `revisao/testes-v3/`; obras, fichas dos *Discursos* `discursos-fichas-livro-1/2/3.md`, `REVISAO.md`, `TESTES.md`, memória de decisões `CONSELHOS.md`; agente `.claude/agents/maquiavel.md`); `referencias/dinheiro-online/` |
| `youtube/passaporte/` | Canal **Passaporte da Bíblia**: identidade, processo, pesquisas, roteiros, motor Pintura Viva (`motor/pintura.py`), capas (`motor/capas2.py` + `capas_v2.json`) |
| `youtube/raposa-e-leao/` | Canal **Raposa e Leão** (Maquiavel): identidade, processo, 30 Shorts, longos, roteiros, acervo de imagens |
| `youtube/raposa-e-leao/produto/` | **Manual de Campo** (produto digital do Raposa e Leão, PDF 50 p.), isca "7 frases que Maquiavel nunca disse", página de venda, capa Hubla e kit de lançamento (conta Pedro, 14/11/2026) |
| `youtube/canais-central/` | Canais dark **dentro da Central** (`/painel/canais`): `montar-canais.py` gera a página, as capas e o `MIGRACAO.md` no privado (conta Leandro, 09/11/2026) |
| `youtube/comum/` | Voz humanizada |
| `youtube/filas/` | Filas de renderização e instruções para refazer os longos |
| `youtube/pesquisa/`, `youtube/biblia/` | Top 5 canais dark, referência do canal da Bíblia |

## Agentes
| Agente | Onde | Quando |
|---|---|---|
| Peter | `.claude/agents/peter.md` | Canal dark e monetização no YouTube |
| Xquads (15 squads, 183 agentes) | instalados por `instalar-xquads.sh` | Oferta, copy, tráfego, marca etc. |
| `agencia/clientes/desentupidora-sf/` e `agencia/sistema-clientes/desentupidora-sf/` | Desentupidora SF: artes do Instagram (`instagram-v1/`) e painel da Central (`montar-sf.py`) | (conta Zuleide, 03/11) |
| `agencia/clientes/rt-full-jobs/` | cliente novo RT Full Jobs: prints e resumo do briefing | (conta Zuleide, 03/11) |
| `agencia/clientes/rt-full-jobs/instagram-v1/LEGENDAS.md` e `estrategia/v2/` | Real Time: legendas do feed v1 e estratégia completa v2 com a marca nova (PDF fora do Git) | (conta Leandro, 03/11) |
| `agencia/clientes/rt-full-jobs/fotos-equipamentos/` e `instagram-v2/` | Real Time: 56 fotos reais dos equipamentos (fontes/licenças) e 6 artes v2 com elas | (conta Leandro, 03/11) |
| `agencia/clientes/jaci-cunha/instagram-perfil/`, `instagram-destaques/`, `site/` | Dra. Jaci: bio v2 e capas dos destaques, stories dos 7 destaques, pesquisa do site oficial (rascunho no privado `jaci-site/`) | (conta Leandro, 03/11) |
| `agencia/clientes/tribuna98/` | cliente novo Tribuna 98 (Thiago Azevedo): ficha, prints, TEMPLATE.md, instagram-perfil/ (bio e capas dos destaques); mini site no repo `Lindsonalmeida/tribuna98` | (conta Leandro, 03/11) |
| `agencia/clientes/leo-pinto/instagram-aniversario/` | Leo: modelo único de aniversário de pessoas (Designi Paulo André, laranja/azul) | (conta Leandro, 03/11) |
| `agencia/clientes/rt-full-jobs/instagram-v1/perfil/` e `agencia/sistema-clientes/rt-full-jobs/` | Real Time: bio e capas de destaques; painel da Central (/painel/rt) | (conta Leandro, 03/11) |
| `agencia/sistema-clientes/site/painel-biblioteca/` e `agencia/processos/biblioteca-do-cliente.md` | Biblioteca de todo painel de cliente (menu lateral): `biblioteca.js`, gerador do manifesto (`gerar_biblioteca.py`) e conferência (`testar_biblioteca.py`) | (Builder Squad, conta Lindson, 20/11) |
| `agencia/clientes/rt-full-jobs/fotos-equipamentos/` | Real Time: 56 fotos reais dos equipamentos (luz, lentes, câmera, transmissão, acessórios, estúdio) com fontes e licenças em `FONTES.md` | (conta Leandro, 03/11) |
| `agencia/ofertas/low-ticket/` | todos os produtos low ticket possíveis: LISTA.md (lista única) + listas do Maquiavel e do Hormozi Squad | (conta Zuleide, 03/11) |
| `AGENTES.md` | lista de todos os 201 agentes por categoria (nossos, Xquads, Builder Squad) e qual chamar para cada pedido | (conta Zuleide, 03/11) |

## Apps publicados por conta
Todos reunidos, com os antigos e repetidos marcados, no painel do administrador da Central (https://lindsonalmeida.pages.dev/painel/admin). A lista fica em `CentralLindsonALmeida/dados/apps.json`.

Cada app é privado da conta que criou. Para editar de outra conta, peça ao dono para compartilhar com edição (entre organizações diferentes, nem assim dá para publicar).

**Conta Lindson:** Recomeço 90 https://claude.ai/artifact/DQFTjzVzhH2ZaHtFQwXw5N · Fábrica de Conteúdo https://claude.ai/artifact/WxeZuhrzQutLDTJ36y6EVt · Downloads Lindson https://claude.ai/artifact/VLijrTZyfqg1D53UYrKM6w · Legendas Top X https://claude.ai/artifact/PHe4b5buViTfSGqQzBc2XT · Brand Book https://claude.ai/artifact/L1959UErxHBmmtqe7gwKBS · Design System https://claude.ai/artifact/G4tLQ1bQj4JWnLiFU615oU · Gerador de propostas https://claude.ai/artifact/UV4P5h6vJS1kxVgKnXP2rB

**Conta Pedro:** Passaporte (app único) https://claude.ai/artifact/CT3Z4M3yrzGrqCt3nh95ak · Raposa e Leão (app único) https://claude.ai/artifact/2k4SSuvALdqXDcXnBQMVZH · Painel do Leo Pinto https://claude.ai/artifact/7TjjwEUN5jASCbytXAvhHk

**Outros apps citados no `ESTADO-DO-PROJETO.md`** (Downloads Alkantara, SDR para Agências, Minhas 3 Prioridades, Contratos Alkantara, Postagens antigas do Passaporte e do Raposa, Central do cliente): dono não confirmado; não aparecem na lista de apps da conta Lindson.

## Tarefas agendadas (conta Lindson)
Todas desligadas desde 26/10 (as de 3 em 3 horas falharam por limite de uso do plano). Para religar, peça ao Lindson.
| Nome | Quando | Situação |
|---|---|---|
| Lista diária de leads (100 com WhatsApp) | todo dia 6h26 (São Luís) | desligada desde 26/10; última rodada boa em 26/10 |
| Captação por cidades | a cada 3 h | desligada desde 26/10 (falhou por limite de uso) |
| Notícias BOMBOU | a cada 3 h | desligada desde 26/10 (falhou por limite de uso em 27/10) |
| Roteiros diários de Reels | 5h41 | desligada de propósito (os 300 roteiros foram entregues de uma vez em 22/10) |

- `conteudo/referencias/ia-video-voz/`: pesquisa de clone de imagem e voz (HeyGen, ElevenLabs, outras ferramentas) e plano do nosso app interno (conta Pedro, 03/11/2026).
- `agencia/clientes/rt-full-jobs/identidade/v1/`: identidade e manual de marca da Real Time (premium) (conta Pedro, 03/11/2026).
- `agencia/marca-lindson/`: marca pessoal do Lindson (@lindsonalmeida_): estratégia, calendário (`calendario.json` alimenta as abas "Minha rede social" do admin, `site/admin-rede.js`) e, depois, identidade preto e amarelo e artes (conta Pedro, 03/11/2026).
- `agencia/marca-lindson/stories-sites/`: stories para vender sites (10 telas) e **um vídeo por cliente** (`clientes.sh`, telas 11-15 do `stories.html`, pesquisa em `referencias-clientes/`). Antes: sequência de 10 stories para vender sites (isca SITE, código MS): `stories.html`, `gerar.js` (PNG + MP4 com os sites rolando), `subir-painel.py` (aba Artes do admin), README com roteiro e figurinhas, TEMPLATE. Telas no privado `painel/admin-rede/stories-sites/` (conta Pedro, 05/11/2026).
- `agencia/marca-lindson/site/`: site oficial do Lindson (lindsonalmeida.pages.dev/site/) e mini site da bio novo (/bio/): README e TEMPLATE da pesquisa premium; código no privado `site/` e `bio/` (conta Pedro, 05/11/2026). Fotos usadas em `agencia/marca-lindson/FOTOS-USADAS.md`.
- `agencia/marca-lindson/robo-instagram/`: robô que posta sozinho no Instagram do Lindson pelo PC (`robo-instagram.ps1`, `instalar-robo-instagram.ps1`, `montar-fila.py` gera `functions/_agenda_ig.js` no privado; API `/api/agenda-ig`; instalador público em `/robo/`) (conta Pedro, 11/11/2026).
- `apps/clone-studio/`: **Dublê**, app interno de clone de voz e imagem do Lindson (identidade em `identidade/`, tela v2 em `web/` copiada do template Sermo; stories e vídeo de divulgação em `divulgacao/`) (Gradio, roda no notebook dele; dados fora do Git) (conta Pedro, 03/11/2026).
| `agencia/processos/fotos-usadas.md` | regra e processo para não repetir foto (aba Usadas) | (conta Leandro, 04/11) |
| `agencia/clientes/jaci-cunha/conteudo-nov/` e `conteudo-dez/` | feed de novembro e dezembro da Dra. Jaci (textos, gerador com enquadramento pelo rosto, conferência, artes) | (conta Leandro, 04/11) |
| `agencia/ofertas/low-ticket/venda/ESCADA.md` | escada de venda dos produtos: upsell, downsell, recuperação, reembolso e agência (Hormozi Squad) | (conta Leandro, 04/11) |
| `agencia/sistema-clientes/comando/` | Central de Comando (`/painel/comando`): pedido por voz ou botão, fila das 4 contas, resultados; `montar-comando.py` gera o estado no privado; protocolo das contas | (conta Leandro, 09/11) |
| `agencia/sistema-clientes/robos/` e `agencia/sistema-clientes/site/painel-robos/` | Aba **Robôs** do admin (`/painel/admin#robos`): inventário de todos os robôs e automações (`ROBOS.md`), gerador `gerar_robos.py` → `robos.json`, `gatilhos.json` (rotinas do Claude), tela `site/admin-robos.js` e injetor chamado pelo `montar-site.py` | (conta Leandro, 22/11/2026) |
| `agencia/processos/vozes-ia.md` | vozes de IA (edge-tts): Francisca aprovada + ranking das masculinas, ajustes e dicas fonéticas; amostras no privado `dados/agencia/vozes-ia/` | (conta Pedro, 10/11) |
| `agencia/clientes/wf-celulares/` | WF Celulares (cliente novo): engenharia reversa, pesquisa premium (TEMPLATE + capturas), rebranding v1 em `identidade/` (gerar.py → render.js → prancha.py) | (conta Leandro, 10/11) |
- `PENDENCIAS-DO-LINDSON.md`: lista do que falta o Lindson concluir, por projeto e cliente (conta Leandro, 05/11/2026).
- `agencia/ofertas/franquia-alpha/`: análise do Maquiavel da franquia Alpha Assessoria e planos próprios inspirados no modelo (conta Leandro, 05/11/2026).
- `agencia/operacao-propria/`: operação própria do Lindson no modelo da Alpha sem franquia: plano, playbook comercial e de entrega, equipe por gatilho e projeção de 12 meses em planilha (conta Leandro, 05/11/2026).
- `agencia/operacao-propria/identidade/`: identidade da Orégano Turbo; v3 séria atual (`gerar3.py` → `pecas-v3/`, `fotos-v3/` com créditos, `marca-v3/`, `referencias-v3/`, `TEMPLATE.md`) (conta Leandro, 05/11/2026). **v4 impacto** (06/11, Paollo): `gerar4.py` → `pecas-v4/`, `recortar4.py` → `recortes-v4/`, `referencias-v4/`, `manual4.py`.
- `agencia/operacao-propria/painel.py`: monta a página "Assessoria para pizzarias" da Central (/painel/pizzarias.html, só admin); chamado pelo `montar-site.py` (conta Leandro, 05/11/2026).
- `agencia/operacao-propria/trafego/`: estratégia de tráfego pago da Orégano Turbo (Meta Ads): ESTRATEGIA-TRAFEGO, CAMPANHAS (PZ01–18), CRIATIVOS, RELATORIO-MODELO, CONSULTA-AGENTES e resumo visual `index.html` (no privado em /painel/oregano/trafego/) (conta Pedro, 15/11/2026).
- `agencia/processos/artes-estilo-photoshop.md`: guia de artes no estilo Photoshop, atualizado todo dia com 10 vídeos (26/12/2026).
- `agencia/processos/pesquisa-premium.md`: processo obrigatório de pesquisa premium mundial antes de toda peça visual (regra do Lindson, 05/11/2026, conta Leandro).
- `agencia/processos/persona.md`: processo obrigatório de pensar na persona antes de criar (regra do Lindson, 05/11/2026, conta Leandro).
- `agencia/processos/influenciador-ia/`: passo a passo para criar 3 influenciadores de IA (saúde, riqueza, relacionamentos) em 7 dias e vender desafio de 30 dias na Hubla (`PASSO-A-PASSO.md`) e resumo do vídeo de origem (`TRANSCRICAO-RESUMO.md`) (conta Zuleide, Peter, 09/11/2026).
- `agencia/clientes/leo-pinto/whatsapp-figurinhas/`: 10 figurinhas de WhatsApp do Leo: estratégia, pesquisa e geradores (`gerar.js` e `acabamento.py`); os arquivos ficam no privado (conta Leandro, 05/11/2026).
- `agencia/operacao-propria/site/`: site principal da Orégano Turbo (`index.html`, fotos, TEMPLATE e referências). A prévia fica no privado `oreganoturbo/` (conta Leandro, 06/11/2026).
- `.claude/agents/paollo.md`: agente **Paollo**, designer especialista em branding e identidade visual só de pizzarias (conta Leandro, 06/11/2026).
- `agencia/operacao-propria/biblioteca-pizzaria/`: biblioteca de referências de pizzaria (Pinterest, Behance, Designi) com análise peça por peça, base do Paollo (conta Leandro, 06/11/2026).
- `.claude/agents/rocco.md`: agente **Rocco**, diretor de arte de marca de comida e bebida em estilo campanha (Decaf Girl, HOTWHIZ, Mario hot sauce, Graza). `agencia/processos/direcao-de-arte-campanha-comida.md`: lista de cenas, receita de montagem e prompts de IA (conta Leandro, 06/11/2026).
- `agencia/operacao-propria/social/`: rede social do @oreganoturbo: kit de lançamento (12 posts, carrossel, 3 stories) em `artes/`, `previa-feed.jpg`, `LEGENDAS.md`, `TEMPLATE.md`; gerador `gerar.py` → `render.js`; recortes de pizza em `recortes/`; referências do Lindson e capturas em `referencias/` (conta Leandro, sessão Paollo, 06/11/2026).
- `agencia/operacao-propria/social/v3/`: kit social v3 do @oreganoturbo (9 posts e 3 stories com as fotos IA recortadas, a letra passando por trás e a composição copiada da biblioteca); gerador `gerar.py` → `render.js` → `previa.py`, recortes em `recortes/` e avental corrigido em `fotos/` (conta Leandro, Paollo + Rocco, 06/11/2026).
- `agencia/operacao-propria/social/v4/`: kit social v4 do @oreganoturbo, a v3 melhorada com a pesquisa de 08/11 (Google e Pinterest): comanda "PEDIDO Nº", paleta fixa e Bagel; usa os recortes da v3 (conta Zuleide, 08/11/2026).
- `.claude/agents/webdesigner.md`, `designer-grafico.md` e `social-media.md`: agentes **Webdesigner**, **Designer gráfico** e **Social media**, montados com todas as pesquisas e regras do repositório (conta Zuleide, 08/11/2026).
- `agencia/operacao-propria/social/v5/`: kit social v5 do @oreganoturbo (Rocco): 12 posts, carrossel "Como funciona" e 3 stories; ordem em `grid.txt` (conta Zuleide, 08/11/2026). Calendário e perfil no sistema v4, com o gerador comum `calendario/artes/sistema_v4.py` e as pautas tipográficas em `calendario/artes/tipo-v4/` (Paollo, conta Zuleide, 08/11/2026).
- `agencia/operacao-propria/social/calendario/`: linhas editoriais, calendário de 4 semanas (3 postagens por dia) e as artes por semana do @oreganoturbo (conta Leandro, 06/11/2026).
- `.claude/agents/zuleide.md` · agente da conta Zuleide; `PROMPT-AGENTE-DA-CONTA.md` · prompt para cada conta virar agente (conta Zuleide, 10/11)
| `.claude/agents/pedro.md` | Agente da conta Pedro (passaportedabiblia): site/portfólio, stories de venda, motions do Leo, marca do Lindson (conta Pedro, 10/11) |
- `.claude/agents/leandro.md`: a conta Leandro (`raposaeleaomq`) como agente, com o que ela aprendeu e entregou (10/11, conta Leandro).
- `agencia/clientes/jaci-cunha/black-friday/`: campanha de Black Friday 2026 em stories (conta Pedro).
- `agencia/sistema-clientes/wf-celulares/montar-wf.py`: painel da WF Celulares na Central (/painel/wf), conta Zuleide, 10/11/2026.
- `agencia/sistema-clientes/oregano-turbo/injetar_metricas.py`: injeta a aba Métricas por Reel (fonte `metricas-reels.html`) no painel/oregano.html; chamado pelo montar-site.py (conta Leandro, 23/11/2026).
- `agencia/sistema-clientes/oregano-turbo/montar-oregano.py`: painel da Orégano na Central (/painel/oregano) = montar_painel.py + 21 Reels da semana 1 (vídeos comprimidos no privado em painel/oregano/reels/), conta Zuleide, 14/11/2026.
- `agencia/operacao-propria/mascote/`: Seu Turbo, mascote animável da Orégano Turbo (SVG por partes, rig JS, peças, vídeo demo, como usar nos Reels) (conta Pedro, 15/11/2026).
- `agencia/especialista/`: guias de especialista do Lindson (6 temas) e gerador de PDF (conta Leandro, 15/11/2026).
- `apps/motionforge/`: MotionForge, painel de IA para After Effects (remover fundo, animar, gerar). Instalação: `apps/motionforge/INSTALAR-WINDOWS.md` (conta Leandro, 18/11/2026).
