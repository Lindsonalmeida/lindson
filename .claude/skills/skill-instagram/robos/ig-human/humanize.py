#!/usr/bin/env python3
"""
humanize.py - tira a impressão digital de máquina de um rascunho.

Três passadas, nesta ordem:

  1. INVISÍVEIS   apaga ou normaliza os caracteres que um teclado humano nunca
                  produz: zero-width joiners, word joiners, hífens suaves, BOMs,
                  caracteres de tag Unicode, espaços inquebráveis e estreitos.
                  Eles sobrevivem ao copiar e colar e são o sinal mais mecânico
                  de qualquer texto gerado.
  2. TIPOGRAFIA   travessão -> vírgula, meia-risca -> hífen, aspas curvas ->
                  retas, reticências de um caractere só -> três pontos,
                  marcador -> hífen.
  3. LÉXICO       troca os vícios de IA listados no slop.json por palavras
                  simples, preservando maiúsculas e sem mexer em links.

Vícios de estrutura (trinca, "não é apenas X, é Y", paredão de hashtag) são
APONTADOS, nunca reescritos automaticamente. Reescrever o formato de uma frase
exige julgamento, então isso é trabalho do modelo, não de uma regex.

Uso
  python3 humanize.py rascunho.txt
  python3 humanize.py rascunho.txt --report
  pbpaste | python3 humanize.py - --report
  python3 humanize.py rascunho.txt --json
  python3 humanize.py rascunho.txt -o limpo.txt
"""

import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
EM_DASH = "\u2014"
EN_DASH = "\u2013"


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _cp(spec):
    """'U+200B' -> 0x200b;  'U+E0000-U+E007F' -> (início, fim)."""
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def lex_pattern(find):
    """Regex para um termo do léxico, palavra inteira.

    Usa lookarounds em vez de \\b porque alguns termos terminam em pontuação
    ("o que você acha?"), e \\b depois de "?" nunca casa com fim de linha.
    """
    body = re.escape(find).replace(r"\ ", r"\s+")
    return re.compile(r"(?<!\w)" + body + r"(?!\w)", re.IGNORECASE)


def protect_urls(text):
    """Troca links por marcadores para nenhuma passada reescrever dentro deles."""
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_invisible(text, lex):
    """Apaga ou troca por espaço os caracteres invisíveis. Devolve (texto, ocorrências)."""
    hits = []
    for entry in lex["invisible"]:
        cp = _cp(entry["cp"])
        if isinstance(cp, tuple):
            pattern = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            pattern = re.escape(chr(cp))
        n = len(re.findall(pattern, text))
        if n:
            hits.append({"name": entry["cp"] + " " + entry["name"], "count": n,
                         "action": entry["action"]})
            text = re.sub(pattern, "" if entry["action"] == "delete" else " ", text)
    # Qualquer caractere Cf (formatação) que sobrou é invisível por definição.
    stray = [c for c in text if unicodedata.category(c) == "Cf"]
    if stray:
        hits.append({"name": "outros caracteres invisíveis de formatação", "count": len(stray),
                     "action": "delete"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf")
    return text, hits


def pass_typographic(text, lex):
    hits = []
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        hits.append({"name": f"{ch} {entry['name']}", "count": n,
                     "to": entry["to"].strip() or "(espaço)"})
        if ch == EM_DASH:
            # " palavra (travessão) palavra " e "palavra(travessão)palavra"
            # viram vírgula + espaço.
            text = re.sub(r"\s*" + EM_DASH + r"\s*", ", ", text)
        elif ch == EN_DASH:
            text = re.sub(r"\s*" + EN_DASH + r"\s*(?=\d)", "-", text)   # 5(meia-risca)10 -> 5-10
            text = re.sub(r"\s+" + EN_DASH + r"\s+", ", ", text)          # usada como travessão
            text = text.replace(EN_DASH, "-")
        else:
            text = text.replace(ch, entry["to"])
    # Vírgula inserida antes de outra pontuação fica errada.
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*\n", "\n", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex):
    """Troca palavras e frases do léxico. Mais longas primeiro, para a frase ganhar."""
    hits = []
    entries = sorted(lex["phrases"] + lex["words"],
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        find = entry["find"]
        pattern = lex_pattern(find)
        found = pattern.findall(text)
        if not found:
            continue
        hits.append({"find": find, "replace": entry["replace"] or "(apagado)",
                     "count": len(found), "family": entry["family"]})
        text = pattern.sub(lambda m: _match_case(m.group(0), entry["replace"]), text)
    # Limpeza depois das remoções. Apagar uma oração inteira deixa pontuação
    # órfã para trás ("sistema. ." ou uma linha que agora abre com vírgula), e
    # isso fica pior que o vício original.
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"(?m)^[ \t]*(?:[,.;:]+[ \t]*)+", "", text)
    text = re.sub(r"(?m)^[ \t](?=\S)", "", text)       # um espaço deixado por uma remoção.
                                                      # Recuo maior é proposital.
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)      # um travessão virou vírgula,
                                                      # e depois a oração seguinte sumiu
    text = text.replace("...", "\x00ELL\x00")          # protege reticências de verdade
    text = re.sub(r"\.\s*\.+", ".", text)
    text = re.sub(r"([!?])\s*\.", r"\1", text)
    text = text.replace("\x00ELL\x00", "...")
    # Apagar o começo de uma frase ("Vale ressaltar que, para...") deixa uma
    # vírgula órfã logo depois do ponto da frase anterior.
    text = re.sub(r"([.!?])[ \t]*[,;:]+[ \t]*", r"\1 ", text)
    # Texto que termina em dois-pontos perdeu o que vinha depois.
    text = re.sub(r"[ \t]*[,;:]+[ \t]*\Z", "", text.rstrip())
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Um travessão que virou vírgula, seguido de um conectivo, deixa uma emenda
    # ("é importante, também, é prova"). Promove a ponto final.
    text = re.sub(r",\s*(também|então|ainda assim|mesmo assim|basicamente|no fim)\s*,\s*",
                  lambda m: ". " + m.group(1)[0].upper() + m.group(1)[1:] + ", ", text)
    return text, hits


def scan_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    # Uniformidade no tamanho das frases também é estrutura.
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Frases do mesmo tamanho (variação {cv:.2f})",
                "count": len(lens),
                "fix": "Quebre uma frase ao meio. Deixe outra correr longa. Máquina escreve tudo igual.",
            })
    return flags


def restore_capitals(original, text):
    """Apagar uma abertura deixa a palavra seguinte em minúscula.

    Só corrige para quem escreve com maiúscula no começo da frase: uma voz
    toda em minúsculas de propósito é estilo, não defeito, e gritar por cima
    dela seria exatamente o tipo de coisa que este script existe para evitar.
    """
    starts = re.findall(r"(?:^|[.!?]\s+|\n)\s*([A-Za-zÀ-ÖØ-öø-ÿ])", original)
    if not starts or sum(1 for c in starts if c.isupper()) * 2 < len(starts):
        return text
    return re.sub(r"(?:^|(?<=[.!?] )|(?<=[.!?]\n)|(?<=\n))\s*([a-zß-öø-ÿ])",
                  lambda m: m.group(0)[:-1] + m.group(1).upper(), text)


def humanize(text, lex):
    raw_for_case = text
    text, urls = protect_urls(text)
    text, inv = pass_invisible(text, lex)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex)
    text = restore_capitals(raw_for_case, text)
    text = restore_urls(text, urls)
    return text.strip() + "\n", {
        "invisible": inv,
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex),
    }


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for h in report["invisible"]) \
        + sum(h["count"] for h in report["typographic"]) \
        + sum(h["count"] for h in report["lexical"])

    head("RELATÓRIO DO HUMANIZADOR")
    print(f"{total} marcas de máquina removidas, "
          f"{len(report['structures'])} vícios de estrutura apontados para reescrever", file=out)

    if report["invisible"]:
        head("1. CARACTERES INVISÍVEIS")
        for h in report["invisible"]:
            action = "apagado" if h["action"] == "delete" else "virou espaço"
            print(f"  {h['count']:>3}x  {h['name']}  -> {action}", file=out)
    if report["typographic"]:
        head("2. TIPOGRAFIA")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("3. VÍCIOS DE IA")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if report["structures"]:
        head("4. VÍCIOS DE ESTRUTURA  (não corrigidos sozinhos: reescreva você)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report.values()):
        head("LIMPO")
        print("  Nada para tirar.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Tira a impressão digital de máquina de um rascunho.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo, ou - para stdin")
    ap.add_argument("-o", "--out", help="grava o texto limpo aqui em vez de imprimir")
    ap.add_argument("--report", action="store_true", help="mostra o que mudou (no stderr)")
    ap.add_argument("--json", action="store_true", help="saída {text, report} em JSON")
    ap.add_argument("--lexicon", default=LEX, help="caminho para o slop.json")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(args.lexicon)
    clean, report = humanize(raw, lex)

    if args.json:
        print(json.dumps({"text": clean, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        print(f"gravado em {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(clean)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
