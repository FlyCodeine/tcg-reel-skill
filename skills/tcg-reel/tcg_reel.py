#!/usr/bin/env python3
"""tcg_reel.py - controlla l'hook e i tempi di un Reel TCG (italiano e inglese).
                 check the hook and the timing of a TCG Reel (Italian and English).

  python3 tcg_reel.py hook hooks.txt              una frase per riga / one per line
  python3 tcg_reel.py hook --text "..." --lang it
  python3 tcg_reel.py beats script.txt --target 30
  python3 tcg_reel.py beats script.txt --rate 6.5   sillabe al secondo / syllables per second
  (--json per l'output strutturato / for structured output, - per stdin)

Nessun voto, apposta: provato su canali nuovi non prevedeva le visualizzazioni (README).
No score, on purpose: tested on unseen channels it did not predict views (README).
Solo libreria standard, niente rete. / Standard library only, no network.
"""
import argparse
import json
import re
import sys

I = re.IGNORECASE

# (segno, nome it, nome en, regex it, regex en). Segno: + spinta vista nei dati, - freno.
SIGNALS = [
    (+1, "protagonista non sei tu", "someone else is the hero",
     r"\b(lui|lei|un bambino|una bambina|un ragazz\w+|una ragazz\w+|una signora|un signore|un cliente|una cliente|"
     r"suo (?:padre|figlio|nonno|fratello)|sua (?:madre|figlia|nonna|sorella)|mio (?:padre|nonno|figlio)|mia (?:madre|nonna|figlia)|trovano|voleva)\b",
     r"\b(he|she|they|him|her|his|their|(?:this|a) (?:kid|boy|girl|dad|mom|couple|customer|stranger)|dad|mom|grandma|grandpa)\b"),
    (+1, "danno, truffa o perdita", "damage, scam or loss",
     r"\b(distrutt\w+|autodistrugg\w+|strapp\w+|furto|rubat\w+|ladri|truff\w+|fals[aeio]|fake|pers[oaie]|salva(?:re|to|ta)|imbarcat\w+|"
     r"rovinat\w+|non (?:dovev\w+|può|puó|possono)|buttat\w+)\b",
     r"\b(beware|worst|bad|scam\w*|sketchy|risky|hated?|mad|waste\w*|fake|repack\w*|stolen|stole|lost|ruined|destroyed|damaged|upset)\b"),
    (+1, "primo, sogno, regalo", "first time, dream, gift",
     r"\b(prima (?:volta|fiera|bustina)|sogn\w+|regal\w+|don(?:ato|ata)|complet(?:are|ato|ata)|aiutat\w+|commoss\w+)\b",
     r"\b(first|dream|chase|gift\w*|gave|donated|helped|help|complete|surpris\w+|kind(?:est)?|cr(?:y|ied))\b"),
    (+1, "esperimento o prova", "experiment or test",
     r"\b(ho provato|provo a|ho creato|si (?:può|possono)|puoi creare|test|esperimento)\b",
     r"\b(i tried|we tried|can (?:my|i|you|we)|will \w+|what happens if|experiment)\b"),
    (+1, "confronto o salto di prezzo", "price gap or versus",
     r"(\bvs\b|(?:€\s?\d|\d\s?(?:€|euro)).*(?:€\s?\d|\d\s?(?:€|euro)))",
     r"(\bvs\b|\$\s?\d.*\$\s?\d)"),
    (+1, "limite di tempo o di scelte", "time or choice limit",
     r"\b(\d+ secondi|solo \d+|una sola|un solo tentativo)\b",
     r"\b(\d+ seconds?|only \d+|one chance|\d+ chances?)\b"),
    (+1, "cifra precisa", "a real figure",
     r"(€\s?\d|\d[\d.]*\s?(?:€|euro\b)|\$\s?\d)", r"([$£€]\s?\d|\d[\d,]*\s?(?:dollars|bucks))"),
    (-1, "annuncio o promozione", "announcement or promo",
     r"\b(vieni a trovarci|vi aspett\w+|ci vediamo|disponibil[ei] (?:in|da)|passa in negozio|evento|sponsorizzat\w+|offerta|sconto)\b",
     r"\b(this (?:saturday|sunday|weekend)|come (?:meet|see|visit)|i'?m going to|see you|#?sponsored|available now|sale|discount)\b"),
    (-1, "consigli o mercato in generale", "general advice or market talk",
     r"\b(mercato|progett\w+|consigli|idee|investiment\w+|cose da sapere|top \d+)\b",
     r"\b(market update|tips|advice|investing|things to know|top \d+)\b"),
    (-1, "apertura generica", "generic opening",
     r"^\W*(?:apro|apriamo|unboxing|spacchett\w+|sbust\w+)\b",
     r"(^\W*(?:opening|unboxing|let'?s open)\b|\bbest (?:pull|hit|card|set|double)\b|\b(?:too good|too fun|underrated)\b)"),
]
BLOCKERS = [
    ("saluto o preambolo: parti dalla frase dopo", "greeting or preamble: start at the next line",
     r"^\W*(?:ciao|buongiorno|salve|ragazzi|bentornat\w+|benvenut\w+|oggi (?:vi|volevo|parl)|in questo (?:video|reel))",
     r"^\W*(?:hey|hi|hello|what'?s up|welcome|guys|today (?:i|we)|in this (?:video|reel))\b"),
    ("chiedere di non scorrere non è un hook", "asking people not to scroll is not a hook",
     r"\bnon scorrere\b", r"\b(?:stop scrolling|don'?t scroll)\b"),
]
IT_WORDS = set("il lo la gli le un una uno di del della dei delle che non per con sono ho hai ha è e o ma mi ti si ci vi questo questa "
               "queste questi carte carta bustina bustine più come quanto quando nel nella da al alla su mia mio".split())
EN_WORDS = set("the a an of to and is are was were i you he she they we my your his her this that these card cards pack packs for with "
               "on in at it do not only how what when from".split())


def detect_lang(text):
    w = re.findall(r"[a-zàèéìòù']+", text.lower())
    it, en = sum(x in IT_WORDS for x in w), sum(x in EN_WORDS for x in w)
    if re.search(r"[àèéìòù]", text.lower().replace("pokémon", "")):
        it += 1
    return "it" if it >= en else "en"


def norm(text):
    return text.replace("’", "'").replace("‘", "'")


def check_hook(text, lang=None):
    text = norm(text).strip()
    lang = lang or detect_lang(text)
    k = 0 if lang == "it" else 1
    found = []
    for s in SIGNALS:
        if re.search(s[3 + k], text, I):
            found.append((s[0], s[1 + k]))
    secs = syllables(text, lang) / RATE[lang]
    if secs > 4.5:
        found.append((-1, ("lungo da dire" if k == 0 else "long to say") + f" (~{secs:.1f}s)"))
    blockers = [b[k] for b in BLOCKERS if re.search(b[2 + k], text, I)]
    return {"hook": text, "lang": lang, "seconds": round(secs, 1),
            "strengths": [n for w, n in found if w > 0], "weak_points": [n for w, n in found if w < 0],
            "blockers": blockers}


# ---------------------------------------------------------------- tempi / timing
RATE = {"it": 6.0, "en": 4.4}   # sillabe al secondo, valori di partenza: calibrali con --rate
IT_U = ("zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici "
        "diciassette diciotto diciannove").split()
IT_T = "x x venti trenta quaranta cinquanta sessanta settanta ottanta novanta".split()
EN_U = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
        "eighteen nineteen").split()
EN_T = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def say(n, lang):
    """Un numero come si dice a voce. / A number the way it is spoken."""
    it = lang == "it"
    U, T = (IT_U, IT_T) if it else (EN_U, EN_T)
    if n < 20:
        return U[n]
    if n < 100:
        tens, u = T[n // 10], n % 10
        if it and u in (1, 8):
            tens = tens[:-1]          # ventuno, ventotto
        return tens + ("" if u == 0 else ("" if it else " ") + U[u])
    for size, one_it, many_it, en in ((10**6, "un milione ", " milioni ", " million "),
                                      (1000, "mille", "mila", " thousand "), (100, "cento", "cento", " hundred ")):
        if n >= size:
            q, r = divmod(n, size)
            rest = say(r, lang) if r else ""
            if it:
                return (one_it if q == 1 else say(q, lang) + many_it) + rest
            return say(q, lang) + en + rest


def speakable(text, lang):
    """Toglie i separatori delle migliaia e scrive i numeri in lettere."""
    sep = "." if lang == "it" else ","
    text = re.sub(r"(?<=\d)%s(?=\d{3}\b)" % re.escape(sep), "", text)
    text = re.sub(r"(\d+)\s?[kK]\b", lambda m: m.group(1) + "000", text)
    cur = {"€": "euro", "$": "dollari", "£": "sterline"} if lang == "it" else {"€": "euros", "$": "dollars", "£": "pounds"}
    text = re.sub(r"([€$£])\s?(\d+(?:[.,]\d+)?)", lambda m: f"{m.group(2)} {cur[m.group(1)]}", text)
    for a, b in cur.items():
        text = text.replace(a, f" {b} ")
    return re.sub(r"\d+", lambda m: f" {say(int(m.group()), lang)} " if int(m.group()) < 10**9 else m.group(), text)


def syllables(text, lang):
    total = 0
    for w in re.findall(r"[a-zàèéìòùáíóú']+", speakable(norm(text), lang).lower()):
        g = len(re.findall(r"[aeiouyàèéìòùáíóú]+", w))
        if lang == "en" and g > 1 and re.search(r"[^aeiouy]e$", w) and not w.endswith("le"):
            g -= 1
        total += max(g, 1)
    return total


def beats(text, lang=None, target=None, rate=None):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    lang = lang or detect_lang(text)
    k = 0 if lang == "it" else 1
    rate = rate or RATE[lang]
    t, rows, notes = 0.0, [], []
    for l in lines:
        d = syllables(l, lang) / rate
        rows.append({"start": round(t, 1), "seconds": round(d, 1), "text": l})
        t += d
    if rows and rows[0]["seconds"] > 3:
        notes.append(("L'hook dura {:.1f}s: portalo sotto i 3.", "The hook runs {:.1f}s: get it under 3.")[k].format(rows[0]["seconds"]))
    for i, r in enumerate(rows[1:], 2):
        if r["seconds"] > 4:
            notes.append(("Riga {}: {:.1f}s sulla stessa inquadratura. Spezzala o cambia immagine.",
                          "Line {}: {:.1f}s on one shot. Split it or change the picture.")[k].format(i, r["seconds"]))
    if target and abs(t - target) > target * 0.15:
        notes.append(("Durata {:.1f}s contro {:.0f}s richiesti.", "Runs {:.1f}s against a {:.0f}s target.")[k].format(t, target))
    return {"lang": lang, "total": round(t, 1), "rate": rate, "rows": rows, "notes": notes}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["hook", "beats"])
    ap.add_argument("file", nargs="?", default="-")
    ap.add_argument("--text")
    ap.add_argument("--lang", choices=["it", "en"])
    ap.add_argument("--target", type=float)
    ap.add_argument("--rate", type=float)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.rate is not None and a.rate <= 0:
        ap.error("--rate > 0")
    if a.text is not None:
        raw = a.text
    elif a.file == "-":
        raw = sys.stdin.read()
    else:
        with open(a.file, encoding="utf-8") as fh:
            raw = fh.read()
    if not raw.strip():
        ap.error("testo vuoto / empty text")
    if a.mode == "beats":
        out = beats(raw, a.lang, a.target, a.rate)
        if a.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return
        print(f"{out['total']:.1f}s  ({out['lang']}, {out['rate']} sill/s)")
        for r in out["rows"]:
            print(f"  {r['start']:5.1f}  {r['seconds']:4.1f}s  {r['text']}")
        for n in out["notes"]:
            print("  ! " + n)
        return
    res = [check_hook(l, a.lang) for l in raw.splitlines() if l.strip()]
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return
    for r in res:
        it = r["lang"] == "it"
        print(f"{r['hook']}  (~{r['seconds']}s)")
        for x in r["strengths"]:
            print("   + " + x)
        for x in r["weak_points"]:
            print("   - " + x)
        for x in r["blockers"]:
            print(("   BLOCCO: " if it else "   BLOCKER: ") + x)
        if not (r["strengths"] or r["blockers"]):
            print("   ? " + ("nessuna spinta riconosciuta: chi, cosa rischia, quanto vale?" if it
                             else "no known driver: who, what is at risk, how much is it worth?"))


if __name__ == "__main__":
    main()
