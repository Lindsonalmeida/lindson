#!/usr/bin/env python3
"""
swipe.py - ranqueia os reels que você coletou por quanto cada um superou a
própria conta, dá nome à fórmula de gancho que cada um usou e escreve o
arquivo de virais.

A razão de existir deste script é uma correção só: view bruta não é prova.
Uma conta de 2 milhões de seguidores fazendo 400 mil views teve um dia fraco.
Uma conta de 4 mil seguidores fazendo 400 mil views achou alguma coisa. Aqui o
ranking é pelo múltiplo sobre a base da própria conta, que é a única versão de
"viralizou" que ensina algo que dá para copiar.

A entrada é um arquivo separado por tabulação (TSV) que você preenche enquanto
navega, um reel por linha, com uma linha de cabeçalho dando nome às colunas.
Os nomes das colunas ficam em inglês:

    account   followers   median   views    hook
    @alguem   48000       11000    412000   ninguém te conta que seus 30 primeiros vão flopar

`median` é a mediana de views recentes daquela conta e é a melhor base.
Se você só tem `followers`, deixe median de fora e o script avisa.
`hook` é a primeira frase do reel, falada ou na tela, nas palavras da pessoa.
Números podem vir como 48000, 48.000, 48 mil, 48k ou 1,2 mi.

Uso
  python3 swipe.py coletados.tsv
  python3 swipe.py coletados.tsv --out ~/.claude/instagram/virais.md
  python3 swipe.py coletados.tsv --json
"""

import argparse
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "ig-reel", "hooks.json")
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9$%'’-]+")

try:                                              # opcional: dá nota aos ganchos também
    sys.path.insert(0, os.path.join(HERE, "..", "ig-reel"))
    from hookscore import run as score_hook       # noqa: E402
except Exception:                                 # ig-viral copiado sozinho
    score_hook = None


def load_formulas(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return None
    by_id = {h["id"]: h for h in d["hooks"]}
    order = d.get("classify_order") or sorted(by_id)
    return [(by_id[i]["id"], by_id[i]["name"],
             re.compile(by_id[i]["match"], re.IGNORECASE)) for i in order if i in by_id]


def classify(hook, formulas):
    if not formulas:
        return None, "sem classificação"
    for fid, name, pattern in formulas:
        if pattern.search(hook):
            return fid, name
    return None, "sem classificação"


def parse_count(cell):
    """'48000', '48.000', '48 mil', '48k', '1,2 mi', '1.2M' viram inteiro."""
    s = (cell or "").strip().lower().replace(" ", "")
    if not s:
        return None
    m = re.match(r"^(\d+(?:[.,]\d+)*)(mil|k|mi|mm|m|milh[õo]es|milh[ãa]o|bi)?", s)
    if not m:
        digits = re.sub(r"[^\d]", "", s)
        return int(digits) if digits else None
    num, unit = m.group(1), m.group(2)
    if unit:
        # Com unidade, vírgula ou ponto é decimal: "1,2 mi" = 1.200.000.
        value = float(num.replace(",", ".")) if num.count(",") + num.count(".") <= 1 \
            else float(re.sub(r"[.,]", "", num))
        mult = {"mil": 1e3, "k": 1e3, "bi": 1e9}.get(unit, 1e6)
        return int(round(value * mult))
    return int(re.sub(r"[.,]", "", num))


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "views" in head and "hook" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["account", "followers", "views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        r["views"] = parse_count(r.get("views", "")) or 0
        for k in ("followers", "median"):
            r[k] = parse_count(r.get(k, ""))
        if r["views"] and r.get("hook"):
            rows.append(r)
    return rows


def analyse(rows, formulas):
    used_median = any(r.get("median") for r in rows)
    for r in rows:
        base = r.get("median") or r.get("followers") or 0
        r["baseline"] = base
        r["outlier"] = round(r["views"] / base, 2) if base else None
        r["formula_id"], r["formula"] = classify(r["hook"], formulas)
        r["words"] = len(WORD_RE.findall(r["hook"]))
        if score_hook:
            _, overall, verdict, _ = score_hook(r["hook"])
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None
    ranked = sorted(rows, key=lambda r: -(r["outlier"] or 0))
    third = max(1, len(ranked) // 3)
    top, bottom = ranked[:third], ranked[-third:]

    def med(items, key):
        vals = [i[key] for i in items if i.get(key) is not None]
        return round(statistics.median(vals), 1) if vals else None

    counts = {}
    for r in top:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    return {
        "baseline": "mediana da conta" if used_median else "número de seguidores",
        "n": len(ranked),
        "accounts": len({r.get("account", "") for r in ranked}),
        "reels": ranked,
        "top_formulas": sorted(counts.items(), key=lambda kv: -kv[1]),
        "top_hook_score": med(top, "hook_score"),
        "bottom_hook_score": med(bottom, "hook_score"),
        "top_words": med(top, "words"),
        "bottom_words": med(bottom, "words"),
        "unclassified": sum(1 for r in ranked if r["formula"] == "sem classificação"),
    }


def br(n):
    """400000 -> 400.000"""
    return f"{n:,}".replace(",", ".")


def render(a, out=sys.stdout):
    head = (f"ARQUIVO DE VIRAIS  ·  {a['n']} reels  ·  {a['accounts']} contas  ·  "
            f"base: {a['baseline']}")
    print("\n" + head, file=out)
    print("=" * max(len(head), 78), file=out)
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x".replace(".", ",") if r["outlier"] else "   ?"
        score = f"{r['hook_score']:.0f}" if r["hook_score"] is not None else " -"
        fid = f"#{r['formula_id']:<2}" if r["formula_id"] else "-  "
        print(f"  {mult:>7}  gancho {score:>3}  {fid} {r['formula'][:24]:<24} "
              f"{r.get('account', '')[:16]:<16} {br(r['views']):>11}", file=out)
        print(f"           \"{r['hook'][:96]}\"", file=out)
    print("-" * max(len(head), 78), file=out)
    print("O QUE ESTÁ FUNCIONANDO NESTE LOTE", file=out)
    if a["top_formulas"]:
        print("  terço de cima pelo múltiplo:  "
              + ", ".join(f"{n} x{c}" for n, c in a["top_formulas"][:4]), file=out)
    if a["top_hook_score"] is not None:
        print(f"  nota mediana do gancho:       em cima {a['top_hook_score']:.0f}  "
              f"x embaixo {a['bottom_hook_score']:.0f}", file=out)
    print(f"  tamanho mediano do gancho:    em cima {a['top_words']} palavras  "
          f"x embaixo {a['bottom_words']} palavras", file=out)
    print(f"  sem classificação:            {a['unclassified']} de {a['n']}. Leia esses "
          "com calma, é neles que está a fórmula que você ainda não tem.", file=out)
    print("\n  Um lote coletado à mão é indício, não prova. Doze reels não mostram nada;\n"
          "  quarenta de seis contas mostram alguma coisa. Colete mais antes de acreditar.\n",
          file=out)


def to_markdown(a):
    lines = ["# Arquivo de virais", "",
             f"{a['n']} reels de {a['accounts']} contas. "
             f"Ranqueados pelo múltiplo sobre a {a['baseline']}.", ""]
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x".replace(".", ",") if r["outlier"] else "?"
        lines += [f"## {mult}  {r['formula']}  ({r.get('account', '')})",
                  f"- views: {br(r['views'])}  base: {br(r['baseline'])}",
                  f"- nota do gancho: {r['hook_score']}  palavras: {r['words']}",
                  f"- gancho: \"{r['hook']}\"", ""]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Ranqueia reels coletados pelo múltiplo sobre a própria conta.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo TSV, ou - para stdin")
    ap.add_argument("--hooks", default=HOOKS, help="caminho para ig-reel/hooks.json")
    ap.add_argument("--out", help="também grava o arquivo de virais em markdown aqui "
                                  "(ex.: ~/.claude/instagram/virais.md)")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()

    rows = read_rows(args.input)
    if not rows:
        print("nenhuma linha utilizável. Precisa de um arquivo separado por tabulação com "
              "pelo menos as colunas views e hook.", file=sys.stderr)
        sys.exit(2)
    formulas = load_formulas(args.hooks)
    a = analyse(rows, formulas)
    if not formulas:
        print("aviso: hooks.json não encontrado, fórmulas sem nome. Use --hooks.", file=sys.stderr)
    if score_hook is None:
        print("aviso: não deu para importar o hookscore.py, notas dos ganchos puladas.",
              file=sys.stderr)

    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    if args.out:
        path = os.path.expanduser(args.out)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        open(path, "w", encoding="utf-8").write(to_markdown(a))
        print(f"gravado em {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
