# Identidade · linha de entrada para vereadores (v1, conta Zuleide, 07/12/2026)

Spec: `../pesquisa/RESULTADO-EXTENSAO-2026-12-07.md` (sistema comum + 4 fichas). Demo com cor do PDT #E30613.
Gerar de novo: `python3 gerar.py && node render.js` (SVG com fontes embutidas em subset; PNG 2×).

## Arquivos
- `board.png` (+ `board.html`): prancha da linha inteira.
- `logo-{radar,mapa,alerta,prestacao}-{escuro,claro}.svg/.png`: 8 logos.
- `selo-{radar,mapa,alerta,prestacao}-{escuro,claro}.svg/.png`: selos.
- `capa-{radar,mapa,alerta,prestacao}.svg/.png`: capas/telas 1600×900 (números e manchetes marcados "de exemplo"; foto = silhueta cinza "foto do vereador").
- `card-{radar,mapa,alerta,prestacao}.svg/.png`: cards de oferta WhatsApp 1080×1350 (a partir de R$ 297 · R$ 197 · R$ 297/tri, atualizado 08/12 para a TMB; Prestação com "em validação jurídica" e lista de espera).
- `fontes/`: Anton, Archivo (+ itálico), IBM Plex Mono (OFL).

## Referências (TEMPLATE)
Escolhidas: 1. Eurasia Group, Top Risks (EUA): ranking numerado + tipografia → Mapa. 2. Pentagram, Coqual (EUA): número ampliado como imagem → número herói das capas. 3. The Economist 2018 (UK): um único vermelho sobre sistema neutro → cor do partido como 1 detalhe.
Apoio: Pentagram Moholy-Nagy (paleta mínima), Satalia (grade), Capacity (dados), Punchbowl News, RANE.
Descartadas: Koto MassiveMusic e Freetrade (gradiente/cara de app), GobernArte (infográfico colorido), FiscalNote (símbolo genérico de SaaS).

## Notas
- Revisões feitas em 07/12/2026 (Copy, Brand, StoryBrand, Hormozi, jurídico, Maquiavel, QA de design): ver [REVISOES-2026-12-07.md](REVISOES-2026-12-07.md). "Prestação Direta" virou "Prestação do Mandato".
- Botão = bloco reto creme, sem pílula; sem glow nem colagem.
- Pendente: foto real do vereador (P&B) no lugar da silhueta; Prestação depende do parecer jurídico.

## Landings (07/12/2026, conta Zuleide)
Linha: https://lindsonalmeida.pages.dev/produtos/landing/vereador/ · Radar: https://lindsonalmeida.pages.dev/produtos/landing/vereador/radar-da-cadeira/ · Mapa: https://lindsonalmeida.pages.dev/produtos/landing/vereador/mapa-da-camara/ · Alerta: https://lindsonalmeida.pages.dev/produtos/landing/vereador/alerta-da-cidade/ · Prestação (lista de espera): https://lindsonalmeida.pages.dev/produtos/landing/vereador/prestacao-do-mandato/
Fonte: `../landing/gerar_landing.py` (gera direto em CentralLindsonALmeida/produtos/landing/vereador/). Cards agora com faixas de prazo (Radar 72/48/24 h; Mapa 48/24 h) e escada do Alerta (mensal, anual, + conversa sob consulta).
