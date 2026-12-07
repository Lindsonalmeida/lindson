#!/usr/bin/env python3
"""
hookscore.py - dá nota à primeira frase de um reel nas cinco coisas que os
ganchos fortes têm em comum, e ranqueia um lote de ganchos entre si.

O que isto é:  cinco heurísticas locais, calculadas na sua máquina só a partir
do texto. Elas medem propriedades que os ganchos que seguram a atenção costumam
ter: um tamanho que dá para falar em menos de três segundos, um marcador
concreto, algo em jogo, a informação principal na frente (e não no fim) e uma
pessoa para quem a frase é dirigida.

O que isto NÃO é:  um previsor de views. A versão original foi testada contra
74 ganchos reais de vídeos curtos, transcritos dos três primeiros segundos dos
oito melhores e dos oito piores vídeos de cinco canais. Separar um gancho real
de um gancho escrito para ser ruim ela faz bem: AUC 0,83, e 9 de 10 ganchos
ruins de propósito ficaram abaixo da mediana dos reais. Separar os acertos de um
bom criador dos erros desse mesmo criador ela quase não faz: AUC 0,56, sendo
0,50 cara ou coroa. (Esta versão em português adapta as regras para o nosso
idioma; os números acima são do teste original, em inglês.)

Então use para o que ela mede bem. Ela pega saudação, enrolação, gancho sem
nada concreto e gancho que leva cinco segundos para ser dito. Ela não vai dizer
qual de dois ganchos decentes vai viralizar, e nada que só lê texto consegue,
porque isso depende do seu rosto, da sua edição, do áudio e de para quem o
Instagram mostra o vídeo. Confie mais no gráfico de retenção do que neste script.

Cada checagem vai de 0 a 100. Quanto maior, melhor.

Uso
  python3 hookscore.py ganchos.txt            # um gancho por linha, ranqueados
  python3 hookscore.py --hook "Perdi R$ 18 mil por causa de uma cláusula."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py ganchos.txt --json
"""

import argparse
import json
import re
import statistics
import sys
import unicodedata

# Letras com acento fazem parte da palavra. "R$" também: "R$ 18 mil" é dito
# como três palavras, e "R$18" como uma.
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"R\$\s?\d[\d.]*(?:,\d+)?(?:\s?(?:mil|mi|milh[õo]es|milh[ãa]o|bi|k)\b)?"   # dinheiro
    r"|\b\d[\d.]*(?:,\d+)?\s?"                                                # um número,
    r"(?:%|k\b|mil\b|mi\b|x\b|h\b|hrs?\b|horas?\b|min\b|minutos?\b"           # com ou sem
    r"|dias?\b|semanas?\b|m[eê]s\b|meses\b|anos?\b"                           # unidade
    r"|seguidores\b|clientes\b|views\b|visualiza[çc][õo]es\b|vendas\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")


def norm(word):
    """Minúsculas e sem acento: 'Ninguém' e 'ninguem' contam igual.

    No Instagram muita gente digita sem acento, e o gancho não fica menos
    gancho por isso.
    """
    word = word.lower().strip("'’")
    return "".join(c for c in unicodedata.normalize("NFD", word)
                   if unicodedata.category(c) != "Mn")


def nset(items):
    return {norm(i) for i in items}


# Gancho falado diz o número em voz alta. "Zero reais" e "vinte mil" são tão
# concretos quanto "R$ 0" e "R$ 20.000", e contar só dígitos deixava isso passar.
# "um", "uma" e "primeiro" ficam de fora de propósito: na maioria das vezes são
# enchimento, não quantidade.
SPOKEN_NUMBERS = nset({
    "zero", "dois", "duas", "três", "quatro", "cinco", "seis", "sete", "oito",
    "nove", "dez", "onze", "doze", "treze", "catorze", "quatorze", "quinze",
    "dezesseis", "dezessete", "dezoito", "dezenove", "vinte", "trinta",
    "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa", "cem",
    "cento", "duzentos", "trezentos", "quinhentos", "mil", "milhão", "milhões",
    "bilhão", "bilhões", "dúzia", "metade", "dobro", "triplo", "dobrei",
    "tripliquei", "dobrou", "triplicou",
})
MONEY_WORDS = nset({
    "reais", "real", "conto", "contos", "pila", "centavos", "porcento",
    "faturamento", "faturei", "faturou", "faturar", "fatura", "lucro", "lucrei",
    "lucrou", "salário", "aluguel", "prejuízo", "milionário", "milionária",
    "bilionário", "ticket", "orçamento", "honorários", "mensalidade", "pix",
})

# Palavras que colocam algo em jogo. Um gancho sem nenhuma delas é uma
# afirmação; um gancho com uma delas é um motivo para continuar assistindo.
STAKES = nset({
    "pare", "parei", "parem", "nunca", "jamais", "errado", "errada", "erro",
    "erros", "errei", "erram", "perdi", "perder", "perdeu", "perdendo", "perca",
    "perdemos", "custou", "custa", "custo", "quebrei", "quebrou", "faliu",
    "falhei", "falhou", "fracasso", "fracassei", "ninguém", "não", "nem", "nada",
    "desisti", "desista", "largue", "larguei", "demitido", "demitida", "demiti",
    "apaguei", "apague", "deletei", "delete", "matou", "mata", "substituiu",
    "substitui", "cortei", "corte", "grátis", "graça", "paguei", "cobrei",
    "cobrou", "cobra", "contratei", "economizei", "proibido", "proibida",
    "ilegal", "pior", "piores", "odeio", "odiei", "desperdício", "desperdicei",
    "golpe", "mentira", "mentiram", "menti", "verdade", "segredo", "escondido",
    "escondem", "roubou", "roubei", "roube", "antes", "invés", "mas", "exceto",
    "problema", "risco", "perigo", "cuidado", "alerta", "arrependo",
    "arrependi", "arrependimento", "deveria", "devia", "ainda", "já", "só",
    "somente", "apenas", "sem", "contra", "versus", "vs", "multa", "processo",
    "processado", "calote", "dívida", "endividado", "endividada", "medo",
    "vergonha", "chorei", "bloqueado", "bloqueada", "banido", "banida",
})

# Aberturas que gastam o primeiro segundo sem dizer nada. Comparadas com as
# primeiras palavras do gancho, palavra inteira (para "bom" não pegar "bomba").
WEAK_OPENERS = [norm(o) for o in [
    "oi", "olá", "gente", "galera", "pessoal", "então", "bom", "bem", "tá",
    "ok", "okay", "beleza", "e aí", "eaí", "fala", "salve", "hoje", "hoje eu",
    "nesse vídeo", "neste vídeo", "no vídeo", "nesse reels", "neste reels",
    "vou te mostrar", "vou mostrar", "vou falar", "deixa eu", "deixe-me",
    "eu queria", "eu quero", "eu vim", "vim aqui", "vamos", "vamo", "bora",
    "basicamente", "sinceramente", "olha", "escuta", "tipo", "é o seguinte",
    "um dos", "uma das", "você sabia", "vocês sabiam", "você já", "já pensou",
    "sabe quando", "isso é", "esse é", "essa é", "este é", "esta é", "existe",
    "existem", "tem um", "tem uma", "muita gente", "quando se trata",
    "se você já", "como um", "como uma", "seja bem-vindo", "sejam bem-vindos",
    "bem-vindos", "você conhece",
]]

# Imperativos que merecem a primeira posição.
IMPERATIVES = nset({
    "pare", "para", "roube", "rouba", "copie", "copia", "apague", "apaga",
    "delete", "tente", "tenta", "assista", "veja", "vê", "leia", "salve",
    "salva", "use", "usa", "construa", "faça", "faz", "escreva", "escreve",
    "mande", "manda", "envie", "pegue", "pega", "comece", "começa", "largue",
    "larga", "nunca", "sempre", "não", "coloque", "coloca", "confira",
    "confere", "anote", "anota", "esqueça", "esquece", "guarde", "guarda",
    "troque", "troca", "aprenda", "cobre", "cobra", "teste", "testa", "evite",
    "evita", "corte", "corta", "grave", "grava", "poste", "posta", "responda",
    "responde", "vem", "bora",
})

# Português esconde o "eu" no verbo: "Perdi", "Faturei", "Vou". Verbos no
# pretérito da primeira pessoa terminam quase sempre em -ei ou estão nesta lista.
FIRST_PERSON_VERBS = nset({
    "perdi", "vendi", "fiz", "fui", "tive", "pude", "quis", "disse", "trouxe",
    "descobri", "aprendi", "desisti", "demiti", "abri", "consegui", "decidi",
    "escrevi", "recebi", "vivi", "corri", "senti", "pedi", "dormi", "bati",
    "vou", "tenho", "faço", "estou", "tô", "sou", "posso", "quero", "preciso",
    "estava", "tava", "sei", "achei", "vi", "li",
})
FIRST_PERSON_RE = re.compile(r"^\w{2,}ei$")
SECOND_PERSON = nset({
    "você", "vocês", "vc", "vcs", "cê", "ce", "seu", "sua", "seus", "suas",
    "te", "ti", "tu", "teu", "tua", "teus", "tuas", "contigo",
})
FIRST_PERSON_PRON = nset({
    "eu", "meu", "minha", "meus", "minhas", "me", "mim", "comigo", "nós",
    "nosso", "nossa", "nossos", "nossas",
})

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:pa?ra|pare|parem)\s+de\s+(?:rolar|passar|scrollar|deslizar|arrastar)"
                r"|^\s*n[ãa]o\s+(?:role|rola|passe|passa|pule|pula)\b"
                r"|^\s*espera,?\s+n[ãa]o\s+(?:passa|passe|rola|role)\b"),
     "Abre com \"para de rolar\". Pedir atenção prova que você ainda não conquistou ela."),
    (re.compile(r"(?i)\b(?:n(?:esse|este|o)\s+(?:v[íi]deo|reels?|post)(?:\s+de\s+hoje)?"
                r"|hoje\s+(?:eu\s+)?vou\s+(?:te\s+|lhes?\s+)?(?:mostrar|ensinar|falar|contar|explicar)"
                r"|vou\s+te\s+(?:mostrar|ensinar|explicar)"
                r"|deixa\s+eu\s+te\s+(?:mostrar|contar|explicar))\b"),
     "Enrolação de vídeo. Apague e abra direto no resultado."),
    (re.compile(r"(?i)^\s*(?:oi|ol[áa]|e\s+a[íi]|ea[íi]|fala,?\s+(?:galera|pessoal|gente|meu povo)"
                r"|bom\s+dia|boa\s+tarde|boa\s+noite|sejam?\s+bem[- ]vind[oa]s?|salve)\b"),
     "Saudação. Ninguém abriu o feed para ser cumprimentado."),
    (HASHTAG_RE,
     "Hashtag no gancho. Hashtag vai no fim da legenda, se for."),
    (EMOJI_RE,
     "Emoji no gancho. Texto na tela em tamanho de gancho tem espaço para palavras ou para um emoji, não para os dois."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "R$ 18.000" é falado como "dezoito mil", então o separador de milhar
    # (e a vírgula decimal) não divide o número em dois.
    return WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", text))


def check_length(text):
    """O gancho tem que chegar antes do dedo se mexer: caber em 3 segundos.

    A 155 palavras por minuto, 3 segundos são umas 8 palavras. É o mesmo
    limite que o beats.py usa para reprovar o gancho, então os dois
    programas concordam sobre o que é um gancho curto.
    """
    w = words(text)
    n = len(w)
    secs = n / 2.6                       # ~155 palavras por minuto, em português
    chars = len(text.strip())
    if 5 <= n <= 8:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 8) * 15)  # 9 palavras: 85, 10: 70, 11: 55
    if chars > 55:                       # duas linhas de texto grande na tela
        score -= 12
    return clamp(score), (f"{n} palavras, {chars} caracteres, ~{secs:.1f}s falado "
                          f"(ideal: 5 a 8 palavras, para caber em 3s)")


def check_specificity(text):
    """Uma coisa concreta vale mais que três abstratas."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [norm(w) for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    # "18 mil" já entrou como número; não contar o "mil" de novo.
    if nums:
        spoken = [w for w in spoken if w not in {"mil", "milhao", "milhoes"}]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} marcador(es) concreto(s)" + (f": {found}" if found else
                   ": nenhum número, nenhum nome, nada que dê para conferir"))


def check_stakes(text):
    """Tensão, custo, negação. Algo que quem assiste pode perder."""
    w = [norm(x) for x in words(text)]
    hits = [x for x in w if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"R\$\s?\d", text):
        markers.append("um valor em reais")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marcador(es) de tensão" + (f": {', '.join(markers[:4])}" if markers else
                                              ": nada está em jogo nesta frase")
    return clamp(score), detail


def check_frontload(text):
    """A palavra interessante não pode estar na posição nove."""
    w = words(text)
    if not w:
        return 0.0, "vazio"
    low = [norm(x) for x in w]
    opener = " ".join(low[:3]) + " "
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak + " "):
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (token in STAKES or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "nenhuma palavra de impacto na frase inteira"
    elif payload <= 3:
        base = 100.0
        where = f"impacto na palavra {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"impacto na palavra {payload + 1}, dá para trazer para frente"
    else:
        base = 40.0
        where = f"impacto na palavra {payload + 1}, tarde demais"
    detail = where + (f"; abertura fraca \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Dirigido a uma pessoa, ou solto no ar."""
    w = [norm(x) for x in words(text)]
    if any(x in SECOND_PERSON for x in w):
        return 100.0, "fala com quem assiste"
    if w and (w[0] in IMPERATIVES or " ".join(w[:2]) == "para de"):
        return 90.0, f"abre no imperativo (\"{w[0]}\")"
    if any(x in FIRST_PERSON_PRON or x in FIRST_PERSON_VERBS or FIRST_PERSON_RE.match(x)
           for x in w):
        return 70.0, "primeira pessoa, sem falar com quem assiste"
    return 35.0, "terceira pessoa, ninguém na sala"


CHECKS = ["LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"]
# As chaves acima ficam em inglês porque aparecem no --json. Na tela, português.
LABELS = {
    "LENGTH": "TAMANHO",
    "SPECIFICITY": "CONCRETUDE",
    "STAKES": "TENSÃO",
    "FRONTLOAD": "NA FRENTE",
    "ADDRESS": "DESTINATÁRIO",
}


def run(text):
    results = {
        "LENGTH": check_length(text),
        "SPECIFICITY": check_specificity(text),
        "STAKES": check_stakes(text),
        "FRONTLOAD": check_frontload(text),
        "ADDRESS": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # A propriedade mais fraca limita o gancho, mesma lógica do detect.py: uma
    # propriedade ruim já basta para o dedo continuar rolando.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FORTE" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "FRACO")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nNOTA DO GANCHO", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {LABELS[name]:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA FINAL':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  ELIMINATÓRIO  {f}", file=out)
    if verdict != "FORTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Ponto mais fraco: {LABELS[weakest]}. Corrija esse e rode de novo.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nRANKING DE GANCHOS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        mais fraco: {LABELS[r['weakest']]} "
              f"({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        eliminatório: {f}", file=out)
    print("\nGrave o primeiro. Se o primeiro tem menos de 50, nenhum destes é o gancho.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Dá nota a um gancho de reel em cinco propriedades.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo com um gancho por linha, ou -")
    ap.add_argument("--hook", help="avalia um único gancho passado na linha de comando")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nada para avaliar", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
