#!/usr/bin/env python3
"""
beats.py - transforma o roteiro de um reel numa folha de batidas cronometrada,
antes de você gravar.

Estima quanto tempo cada linha leva para ser dita, empilha tudo em minutagem e
aponta as quatro coisas que matam um reel na edição: um gancho que passa dos
três segundos, uma batida longa o bastante para a pessoa ir embora, uma
sequência de linhas sem nada concreto e uma duração total que não bate com o
que você disse que ia fazer.

Os tempos são uma estimativa pela contagem de palavras numa velocidade de fala
(palavras por minuto). Servem para planejar a edição e não substituem gravar.
Ajuste a sua velocidade com --wpm depois de cronometrar você mesmo lendo um
roteiro em voz alta: em português a maioria das pessoas fica entre 140 e 180, e
o padrão aqui é 155.

Uso
  python3 beats.py roteiro.txt
  python3 beats.py roteiro.txt --target 30
  python3 beats.py roteiro.txt --wpm 170 --target 45
  pbpaste | python3 beats.py -
  python3 beats.py roteiro.txt --json
"""

import argparse
import json
import re
import sys
import unicodedata

WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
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
# Número falado por extenso também é concreto ("três meses", "vinte mil").
SPOKEN_NUM_RE = re.compile(
    r"(?i:\b(?:dois|duas|tr[êe]s|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|quinze"
    r"|vinte|trinta|quarenta|cinquenta|cem|mil|milh[ãa]o|milh[õo]es|metade|dobro|triplo)\b)")
STOPWORDS = {
    "o", "a", "os", "as", "um", "uma", "uns", "umas", "e", "ou", "mas", "se",
    "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "por",
    "pelo", "pela", "para", "pra", "pro", "com", "que", "isso", "isto", "esse",
    "essa", "este", "esta", "ele", "ela", "eles", "elas", "é", "foi", "era",
    "ser", "são", "está", "tá", "você", "vocês", "seu", "sua", "eu", "meu",
    "minha", "me", "nós", "nosso", "gente", "te", "lhe", "só", "não", "nem",
    "já", "mais", "muito", "tem", "ter", "tinha", "vai", "vou", "faz", "fiz",
    "ao", "à", "como", "quando", "também", "aí", "lá", "aqui", "então", "tudo",
}

HOOK_WINDOW = 3.0        # segundos. Depois disso o dedo já decidiu.
# Folga para bater com o hookscore (até 8 palavras = ~3,1s a 155 palavras/min).
HOOK_FOLGA = 0.2
MAX_BEAT = 4.0           # segundos numa ideia só, sem mudar nada na tela.
ABSTRACT_RUN = 3         # batidas seguidas sem nada que dê para conferir.


def words(text):
    # "R$ 18.000" é dito como uma coisa só, então o separador de milhar não
    # divide o número em dois.
    return WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", text))


def pretty(token):
    """Devolve o separador de milhar (ponto, como no Brasil) para exibir."""
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1.", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """Uma linha é uma batida, a não ser que a linha seja longa demais para isso."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        # Parágrafo longo: quebra no fim das frases para os tempos fazerem
        # sentido.
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=155, target=None):
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": len(concrete_markers(text)) + len(SPOKEN_NUM_RE.findall(text)),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    # Marca as posições estruturais em torno das quais um reel é montado.
    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "GANCHO"
    rows[-1]["label"] = "CTA" if rows[-1]["label"] != "GANCHO" else "GANCHO/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MEIO"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW + HOOK_FOLGA:
        rows[0]["flags"].append(f"o gancho leva {rows[0]['dur']:.1f}s, passou da marca de "
                                f"{HOOK_WINDOW:.0f}s")
        notes.append(f"A batida 1 leva {rows[0]['dur']:.1f}s para ser dita. Corte para "
                     f"{int((HOOK_WINDOW + HOOK_FOLGA) * wps)} palavras ou menos, ou o gancho chega depois "
                     "que a decisão já foi tomada.")
    if rows[0]["concrete"] == 0:
        notes.append("A batida 1 não tem número nem nome. Gancho sem nada que dê para "
                     "conferir é o que a pessoa passa reto.")

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f}s numa batida só")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        notes.append(f"Batida(s) {', '.join(map(str, long_beats))} passam de {MAX_BEAT:.0f}s. "
                     "Divida a linha ou mude o que aparece na tela no meio dela. "
                     "Quadro parado é onde a pessoa vai embora.")

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"As batidas {start} a {r['n']} não têm nada concreto. "
                             "Coloque um número, um nome ou um preço em uma delas.")
        else:
            run, start = 0, None

    # A última linha devolve você para a primeira?
    first = {w.lower() for w in words(rows[0]["text"]) if w.lower() not in STOPWORDS}
    last = {w.lower() for w in words(rows[-1]["text"]) if w.lower() not in STOPWORDS}
    loop = sorted(pretty(w) for w in first & last)
    if loop:
        notes.append(f"Tem loop: a última batida repete \"{', '.join(loop[:3])}\" do gancho. "
                     "Segunda visualização é alcance de graça.")
    else:
        notes.append("Sem loop. A última batida não repete nenhuma palavra do gancho, então "
                     "o vídeo termina seco. Ecoar uma palavra da batida 1 é o replay mais "
                     "barato que existe.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Duração dentro do alvo ({total:.1f}s para {target:g}s).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s acima do alvo. Corte umas {int(delta * wps)} palavras.")
        else:
            notes.append(f"{-delta:.1f}s abaixo do alvo. Acrescente {int(-delta * wps)} palavras "
                         "ou grave curto mesmo. Curto quase sempre é o certo.")

    return {
        "wpm": wpm, "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (f"FOLHA DE BATIDAS  ·  {a['total_words']} palavras  ·  ~{a['total_seconds']:.1f}s "
            f"a {a['wpm']:g} palavras/min" + (f"  ·  alvo {a['target']:g}s" if a["target"] else ""))
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<11}" if r["label"] else " " * 11
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<11}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Cronometra o roteiro de um reel numa folha de batidas.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo do roteiro, ou - para stdin")
    ap.add_argument("--wpm", type=float, default=155,
                    help="velocidade de fala em palavras por minuto (padrão 155)")
    ap.add_argument("--target", type=float, help="duração alvo em segundos")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target)
    if not a:
        print("roteiro vazio", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
