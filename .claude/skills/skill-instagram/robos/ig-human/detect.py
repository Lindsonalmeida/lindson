#!/usr/bin/env python3
"""
detect.py - um painel de cinco checagens que dá nota para o quanto um rascunho
parece escrito por máquina.

O que isto é:  cinco heurísticas locais inspiradas nos sinais que os detectores
públicos de IA realmente medem: variação no tamanho das frases, concretude,
vocabulário pronto, impressão digital tipográfica e voz. Toda nota é calculada
na sua máquina só a partir do texto. Nada é enviado para lugar nenhum.

O que isto NÃO é:  GPTZero, Originality, Copyleaks, Winston ou Turnitin.
Não chama a API deles e não pode prometer o veredito deles. Ele pega as coisas
em que todos eles se baseiam, e por isso corrigir essas coisas costuma mexer
nos números deles também. Mas a única promessa honesta é a desta linha.

Cada checagem devolve uma nota HUMANA de 0 a 100. Quanto maior, melhor.
Os nomes das checagens ficam em inglês (BURSTINESS, SPECIFICITY, SLOP DENSITY,
FINGERPRINT, VOICE); o resto da saída é em português.

Uso
  python3 detect.py rascunho.txt
  pbpaste | python3 detect.py -
  python3 detect.py rascunho.txt --json
  python3 detect.py antes.txt depois.txt      # compara dois rascunhos
  python3 detect.py roteiro.txt --roteiro     # roteiro falado de reel

--roteiro relaxa a BURSTINESS. Roteiro de reel é feito de frases curtas, uma por
batida de até 4 segundos (é o que o beats.py exige), então a variação natural
de tamanho é menor que a de uma legenda. No modo roteiro, frases de duas
palavras ("Difícil, né?") também entram na conta e a meta cai de 0,55 para 0,30.
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+")
# Português não tem contração como o inglês. O equivalente é a marca de fala:
# texto sem nenhuma destas soa escrito, não falado.
SPEECH_MARKS = re.compile(
    r"(?<!\w)(?:pra|pro|pras|pros|t[áa]|t[ôo]|n[ée]|a gente|c[êe]|vc|beleza|tipo|olha|tava|t[ãa]o ligado|sacou|bora|cad[êe])(?!\w)",
    re.IGNORECASE)
# "nos" fica de fora: na maioria das vezes é "em + os", não "a gente".
PRONOUNS = re.compile(
    r"(?<!\w)(?:eu|me|mim|meu|minha|meus|minhas|comigo|n[óo]s|nosso|nossa|nossos|nossas|a gente"
    r"|voc[êe]s?|vc|vcs|c[êe]|seu|sua|seus|suas|te|tu|teu|tua|contigo)(?!\w)",
    re.IGNORECASE)
# O "eu" escondido no verbo: "perdi", "faturei", "comecei".
FIRST_PERSON_VERB = re.compile(r"(?<!\w)[a-zà-ÿ]{2,}ei(?!\w)", re.IGNORECASE)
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

EM_DASH = "\u2014"
CURLY = "\u2018\u2019\u201c\u201d"
ELLIPSIS = "\u2026"
HARD_SPACES = "\u00a0\u202f\u2009"


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Mapeia value para 0-100, com `human` -> 100 e `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text, min_words=3):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) >= min_words]


def words(text):
    return WORD_RE.findall(text)


def lex_pattern(find):
    body = re.escape(find).replace(r"\ ", r"\s+")
    return re.compile(r"(?<!\w)" + body + r"(?!\w)", re.IGNORECASE)


def check_burstiness(text, roteiro=False):
    """Gente varia muito o tamanho das frases. Modelo escreve tudo igual.

    Em roteiro falado (roteiro=True) as frases são curtas por obrigação, então
    a régua é outra: frases de duas palavras contam e a meta é 0,30.
    """
    lens = [len(s.split()) for s in sentences(text, min_words=2 if roteiro else 3)]
    if len(lens) < 4:
        return 50.0, "curto demais para julgar"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    if roteiro:
        score = scale(cv, human=0.40, machine=0.08)
        return score, (f"variação {cv:.2f} em {len(lens)} frases "
                       "(modo roteiro, ideal: 0,30 ou mais)")
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"variação {cv:.2f} em {len(lens)} frases (ideal: 0,55 ou mais)"


def check_specificity(text):
    """Números, nomes e substantivos concretos. Texto de IA é abstrato."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "curto demais para julgar"
    per100 = 100 / len(w)
    # Todo número conta (como no original); cada nome próprio conta uma vez.
    markers = concrete_markers(text, unique=False)
    nums = [m for m in markers if m[0].isdigit() or m.startswith("R$")]
    hits = len(nums) + len(set(markers) - set(nums))
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} marcadores concretos, {density:.1f} a cada 100 palavras (ideal: 4 ou mais)"


def check_slop(text, lex):
    """Densidade de vocabulário pronto, comparado com o léxico."""
    w = words(text)
    if not w:
        return 50.0, "vazio"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        n = len(lex_pattern(entry["find"]).findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} termos prontos, {density:.1f} a cada 100 palavras"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text):
    """Caracteres que teclado de celular não produz."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count(EM_DASH)
    curly = sum(text.count(c) for c in CURLY)
    ellip = text.count(ELLIPSIS)
    nbsp = sum(text.count(c) for c in HARD_SPACES)
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} invisível(is), {em} travessão(ões), {curly} aspa(s) curva(s), "
              f"{ellip} reticência(s) de um caractere, {nbsp} espaço(s) inquebrável(is)")
    return score, detail


def check_voice(text, lex):
    """Marcas de fala, pessoa do discurso e os formatos que o modelo usa por padrão."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "curto demais para julgar"
    per100 = 100 / len(w)
    speech = len(SPEECH_MARKS.findall(text)) * per100
    person = (len(PRONOUNS.findall(text)) + len(FIRST_PERSON_VERB.findall(text))) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(speech, human=2.5, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("marcadores-iguais")
    detail = (f"{speech:.1f} marcas de fala (pra, tá, né, a gente...), {person:.1f} marcas de "
              f"pessoa a cada 100 palavras, {tells} vício(s) de estrutura")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["BURSTINESS", "SPECIFICITY", "SLOP DENSITY", "FINGERPRINT", "VOICE"]


def run(text, lex, roteiro=False):
    results = {}
    results["BURSTINESS"] = check_burstiness(text, roteiro=roteiro)
    results["SPECIFICITY"] = check_specificity(text)
    results["SLOP DENSITY"] = check_slop(text, lex)
    results["FINGERPRINT"] = check_fingerprint(text)
    results["VOICE"] = check_voice(text, lex)
    scores = [results[c][0] for c in CHECKS]
    # A checagem mais fraca puxa o veredito: um detector só precisa de um sinal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "PASSOU" if overall >= 70 and min(scores) >= 55 else (
        "REVISAR" if overall >= 50 else "SINALIZADO")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "PAINEL DE DETECÇÃO DE IA" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA HUMANA':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "PASSOU":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Sinal mais fraco: {weakest}. Corrija esse primeiro.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Dá nota para o quanto um rascunho parece escrito por máquina.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo, ou - para stdin")
    ap.add_argument("compare", nargs="?", help="segundo arquivo, para mostrar antes e depois")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    ap.add_argument("--lexicon", default=LEX, help="caminho para o slop.json")
    ap.add_argument("--roteiro", action="store_true",
                    help="roteiro falado de reel (frases curtas): relaxa a BURSTINESS, "
                         "conta frases de duas palavras e baixa a meta de 0,55 para 0,30")
    args = ap.parse_args()

    lex = json.load(open(args.lexicon, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex, roteiro=args.roteiro)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex, roteiro=args.roteiro)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "PASSOU" else 1)


if __name__ == "__main__":
    main()
