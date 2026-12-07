#!/usr/bin/env python3
"""
caption.py - revisa uma legenda de Instagram e mostra exatamente o que o feed
mostra antes do "... mais".

O Instagram dá umas 125 letras para a legenda no feed e esconde o resto atrás
de um toque. Quase toda legenda que falha, falha ali: o gancho está na terceira
frase, ou a primeira linha é um "oi, gente", ou tudo abre com hashtag. Este
script imprime a parte visível numa caixa para você ler como um desconhecido
rolando o feed lê, e depois confere as oito coisas que valem a pena conferir.

O corte em 125 caracteres é aproximado. O número real muda com o aparelho, o
tamanho da fonte e onde caem as quebras de linha, e é exatamente por isso que
você quer uma margem, e não uma legenda calculada para acabar no 125. Mude com
--truncate se quiser testar um corte mais apertado.

Uso
  python3 caption.py legenda.txt
  python3 caption.py legenda.txt --keywords "contrato de prestação de serviço,advogado trabalhista"
  pbpaste | python3 caption.py -
  python3 caption.py legenda.txt --json
"""

import argparse
import json
import re
import sys
import textwrap
import unicodedata

LIMIT = 2200             # Limite máximo de legenda do Instagram.
TRUNCATE = 125           # Mais ou menos onde o feed corta para "... mais".
HASHTAG_LIMIT = 5        # Limite do Instagram por post ou reel desde 18 de
                         # dezembro de 2025 (antes eram 30). Anunciado pela
                         # conta @Creators: usar menos hashtags (até 5) e mais
                         # específicas, em vez de muitas genéricas, pode
                         # melhorar o desempenho do conteúdo e a experiência
                         # das pessoas.

HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com\.br|com|net\.br|br|co|io|net|org|ai|app|me)/\S*"
                     r"|\bwa\.me/\S+",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
# --- marcadores concretos (bloco igual em caption.py, beats.py e detect.py) ---
# Palavra com maiúscula no meio da frase é nome próprio. No começo da frase ou
# da linha ela só conta como nome se NÃO estiver nesta lista de palavras
# comuns: "Dukan, dieta da sopa" conta, "Hoje eu" não. Sem acento, minúsculas.
COMMON_WORDS = set("""
a o as os um uma uns umas e ou mas nem se que porque pois quando enquanto como
onde quem qual quais quanto quanta quantos quantas cujo cuja
de do da dos das em no na nos nas num numa por pelo pela pelos pelas para pra
pro pras pros com sem sob sobre entre ate apos desde contra perante ao aos
eu tu ele ela nos vos eles elas voce voces vc me te se lhe lhes mim ti
meu minha meus minhas teu tua seu sua seus suas nosso nossa nossos nossas
esse essa esses essas este esta estes estas isso isto aquele aquela aquilo
aqui ali la ai ca agora hoje ontem amanha depois antes logo ja ainda sempre
nunca jamais talvez tambem so apenas muito muita muitos muitas pouco pouca
mais menos bem mal sim nao tudo todo toda todos todas nada ninguem alguem
algum alguma alguns algumas cada outro outra outros outras mesmo mesma
entao assim bom boa oi ola gente galera pessoal olha veja escuta tipo ne ta
to beleza obrigada obrigado parabens claro certo verdade serio enfim
primeiro primeira segundo segunda terceiro terceira ultimo ultima proximo
proxima motivo motivos passo passos dica dicas erro erros regra regras
parte coisa coisas jeito forma maneira vez vezes dia dias semana semanas mes
meses ano anos hora horas minuto minutos tempo vida casa trabalho dinheiro
cliente clientes pessoa pessoas mulher mulheres homem homens filho filhos
amigo amiga comida dieta peso corpo fome prato cardapio pao arroz feijao
resultado resultados problema problemas exemplo caso historia conteudo
post posts video videos reel reels story stories legenda perfil seguidores
e era foi sao sou estou esta estao estava tava tem tinha ter ha havia vai
vou vamos fui fiz faz faco fazer pode posso podem quer quero queria precisa
preciso sabe sei sabia acho achei deu dei ficou fica fique comecei comeca
comece comente comenta copia copie salva salve manda mande deixa deixe pare
para use usa tente tenta leia assista olhe imagine pense lembre esqueca
funciona funcionou acontece aconteceu mudou mude teve tive nasceu
atendo trabalho uso gosto amo odeio recebo recebi perdi ganhei faturei vendi
postei gravei aprendi descobri consegui decidi comecei larguei testei paguei
vale alem porem contudo todavia portanto inclusive afinal ademais entretanto
embora conforme durante desse dessa deste desta nesse nessa neste nesta cabe
basta chega lembre lembrando resumindo concluindo infelizmente felizmente
sinceramente basicamente realmente certamente obviamente principalmente
finalmente especialmente simplesmente atualmente geralmente normalmente
""".split())
CAP_RE = re.compile(r"\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b")
NUM_RE = re.compile(r"R\$\s?\d+(?:[.,]\d+)*|\b\d+(?:[.,]\d+)*%?")


def _plain(word):
    return "".join(c for c in unicodedata.normalize("NFD", word.lower())
                   if unicodedata.category(c) != "Mn")


def _sentence_start(text, i):
    """A palavra que começa em text[i] abre uma frase ou uma linha?"""
    j = i - 1
    while j >= 0 and text[j] in " \t\"'“”‘’(*-":
        j -= 1
    if j < 0:
        return True
    c = text[j]
    return c in "\n.!?:…" or unicodedata.category(c).startswith("S")   # S = emoji, símbolo


def concrete_markers(text, unique=True):
    """Números (com ou sem R$) e nomes próprios encontrados no texto.

    Com unique=True, o mesmo marcador repetido conta uma vez só:
    "R$ 18 mil ... R$18 mil" é um número, não dois.
    """
    nums = [re.sub(r"\s", "", m.group(0)) for m in NUM_RE.finditer(text)]
    names = [m.group(0) for m in CAP_RE.finditer(text)
             if not (_sentence_start(text, m.start()) and _plain(m.group(0)) in COMMON_WORDS)]
    if unique:
        return list(dict.fromkeys(nums + names))
    return nums + names
# --- fim do bloco ---

ASKS = [
    # A palavra-chave do "comente PALAVRA" tem que estar em maiúsculas; só o
    # verbo ignora maiúscula e minúscula.
    (re.compile(r"\b(?i:comente|comenta|comentem|escreve|escreva|digite|digita)\s+"
                r"(?:(?i:a palavra|aqui)\s+)?[\"“']?[A-ZÀ-Ý0-9]{2,}\b"), "comentar palavra-chave"),
    (re.compile(r"(?i)\b(?:me (?:chama|manda|mande|chame) (?:no |uma |um )?(?:direct|dm|inbox|privado|mensagem|whats(?:app)?)"
                r"|(?:chama|manda|mande|chame) (?:no|um|uma) (?:direct|dm|inbox|privado|whats(?:app)?))\b"), "direct"),
    (re.compile(r"(?i)\bsalv[ae] (?:esse|este|essa|esta|isso|o post|o v[íi]deo|pra depois|para depois|a[íi])\b"), "salvar"),
    (re.compile(r"(?i)\b(?:compartilh[ae]|compartilhem|mand[ae] (?:pra|para|esse|este|isso))\b"), "compartilhar"),
    (re.compile(r"(?i)\b(?:me segue|me siga|sigam?|segue (?:o|a) @|segue pra mais|segue para mais)\b"), "seguir"),
    (re.compile(r"(?i)\blink (?:na|da) (?:minha )?bio\b"), "link na bio"),
    (re.compile(r"(?i)\b(?:arrast[ae]|desliz[ae]|pass[ae]) (?:pro|para o|pra) (?:lado|outro)\b|\btoqu?e (?:na|no|aqui)\b"), "arrastar ou tocar"),
    (re.compile(r"(?i)\b(?:me conta|me diz|me fala|me conte|me diga)\b|\bo que voc[êe] faria\b|\bqual (?:voc[êe]|vc)\b"), "responder pergunta"),
]

FILLER_TAGS = {"#viral", "#fyp", "#fy", "#explore", "#explorepage", "#explorar", "#foryou",
               "#foryoupage", "#paravoce", "#paravocê", "#pravoce", "#pravocê", "#trending",
               "#instagood", "#love", "#amor", "#follow", "#sigam", "#sigamevolta",
               "#seguidores", "#like4like", "#curtir", "#curtidas", "#reels", "#reelsinstagram",
               "#viralreels", "#reelsbrasil", "#brasil", "#instadaily", "#viralizar",
               "#engajamento"}


def visible_window(text, cut):
    """O que o feed mostra. O Instagram corta no meio da palavra, e aqui também."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  O QUE O FEED MOSTRA", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... mais" if truncated else "(a legenda inteira cabe)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("TAMANHO", "FALHOU" if chars > LIMIT else "PASSOU",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} acima do limite"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("PRIMEIRA LINHA", "FALHOU", "a legenda abre com uma linha em branco")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMEIRA LINHA", "FALHOU",
            "abre com hashtag ou menção, justo na única posição que vale uma frase")
    elif len(first_line) > cut:
        add("PRIMEIRA LINHA", "ATENÇÃO",
            f"{len(first_line)} caracteres, então é cortada no {cut} no meio do raciocínio. "
            "Tudo bem se o corte for um suspense, ruim se for no meio de uma oração")
    else:
        add("PRIMEIRA LINHA", "PASSOU", f"{len(first_line)} caracteres, aparece inteira")

    concrete = concrete_markers(window)
    add("GANCHO CONCRETO", "PASSOU" if concrete else "ATENÇÃO",
        f"{len(concrete)} número(s) ou nome(s) na parte visível"
        + (f": {', '.join(concrete[:4])}" if concrete else ": nada que dê para conferir antes do toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FALHOU", f"{len(tags)} hashtags, acima do limite de {HASHTAG_LIMIT} do "
                                  "Instagram. As que passam da quinta não contam e o bloco "
                                  "parece coisa antiga")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "ATENÇÃO", f"{len(tags)} hashtags, no limite, e {len(filler)} delas "
                                   "genéricas. Gaste as cinco em assuntos")
    elif filler:
        add("HASHTAGS", "ATENÇÃO", f"{len(tags)} hashtags, {len(filler)} delas genéricas "
                                   f"({', '.join(filler[:3])}). Essas não descrevem nada")
    else:
        add("HASHTAGS", "PASSOU", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("POSIÇÃO DAS TAGS", "PASSOU", "nenhuma hashtag para posicionar")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("POSIÇÃO DAS TAGS", "ATENÇÃO", "tem hashtag na parte visível, gastando espaço "
                                           "do feed com etiqueta")
    else:
        add("POSIÇÃO DAS TAGS", "PASSOU", "as hashtags estão abaixo do corte")

    add("LINKS", "ATENÇÃO" if links else "PASSOU",
        f"{len(links)} link(s) na legenda, e link em legenda não é clicável. "
        f"Leve para a bio ou para o direct" if links else "nenhum link morto no texto")

    if len(asks) == 1:
        add("UM PEDIDO SÓ", "PASSOU", f"uma chamada para ação: {asks[0]}")
    elif not asks:
        add("UM PEDIDO SÓ", "ATENÇÃO", "nenhuma chamada para ação. Decida para que serve este post")
    else:
        add("UM PEDIDO SÓ", "ATENÇÃO", f"{len(asks)} pedidos ({', '.join(asks)}). "
                                       "Dois pedidos é o mesmo que nenhum")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "ATENÇÃO" if density > 4 else "PASSOU",
        f"{len(emoji)} emoji(s), {density:.1f} a cada 100 caracteres"
        + (": parece enfeite" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "PASSOU" if not missing else ("ATENÇÃO" if found else "FALHOU")
        add("TERMOS DE BUSCA", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} na parte visível" if found else "")
            + (f". Faltando: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FALHOU")
    warns = sum(1 for c in checks if c["status"] == "ATENÇÃO")
    verdict = "CORRIGIR" if fails else ("REVISAR" if warns else "PRONTO")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"REVISÃO DE LEGENDA  ·  {a['characters']} / {a['limit']} caracteres  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} pedido(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<8} {c['check']:<17} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VEREDITO  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Revisa uma legenda de Instagram.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo da legenda, ou - para stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"caracteres mostrados antes do '... mais' (padrão {TRUNCATE})")
    ap.add_argument("--keywords", default="",
                    help="termos separados por vírgula pelos quais você quer ser encontrado")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "PRONTO" else 1)


if __name__ == "__main__":
    main()
