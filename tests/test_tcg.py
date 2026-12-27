"""python3 tests/test_tcg.py"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "tcg-reel"))
import tcg_reel as T  # noqa: E402

n = 0


def ok(cond, msg):
    global n
    n += 1
    if not cond:
        sys.exit("ERRORE: " + str(msg))


ok((ROOT / "tcg-reel/tcg_reel.py").read_bytes() == (ROOT / "tcg-reel-en/tcg_reel.py").read_bytes(), "script diversi")
for skill, lang in (("tcg-reel", "it"), ("tcg-reel-en", "en")):
    data = json.loads((ROOT / skill / "formats.json").read_text(encoding="utf-8"))
    ok(len(data["formats"]) == 12 and len(data["weak_formats"]) == 3, skill)
    head = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
    ok(re.search(r"^name: %s$" % skill, head, re.M), "name")
    for f in data["formats"]:
        ok(f["evidence"], f["id"])
        ok(len(f["on_screen"].split()) <= 7, f["on_screen"])
        r = T.check_hook(f["example"], lang)
        ok(not r["blockers"], f["example"])
        ok(r["seconds"] <= 4.5, (f["example"], r["seconds"]))
        ok(T.detect_lang(f["example"]) == lang, ("lingua", f["example"]))

for t, lang in (("Ciao ragazzi, oggi apriamo il nuovo set", "it"), ("In questo video vi mostro una carta", "it"),
                ("Non scorrere!", "it"), ("Hey guys, welcome back", "en"), ("Stop scrolling right now", "en"),
                ("In this video I open packs", "en")):
    ok(T.check_hook(t, lang)["blockers"], t)
ok(not T.check_hook("Apro la nuova ETB", "it")["weak_points"], "apertura: nessun effetto nei dati")
ok("numero di episodio nell'hook" in T.check_hook("Sopravvalutata? EP. 55", "it")["weak_points"], "episodio")
ok("announcement or promo" in T.check_hook("Come see us this weekend", "en")["weak_points"], "annuncio")
ok("a real figure" in T.check_hook("I paid $40 for this", "en")["strengths"], "cifra")
ok(not T.check_hook("I tried it in a test", "en")["strengths"], "esperimento solo in italiano")
sig = [json.loads((ROOT / s / "signals.json").read_text(encoding="utf-8"))["signals"] for s in ("tcg-reel", "tcg-reel-en")]
ok(len(sig[0]) == 15 and [x["it"] for x in sig[0]] == [x["it"] for x in sig[1]], "signals")
ok("danno, truffa o perdita" in T.check_hook("Mi hanno distrutto la tin", "it")["strengths"], "danno")
ok("someone else is the hero" in T.check_hook("He came for one card", "en")["strengths"], "hero")
ok("score" not in T.check_hook("x", "it"), "niente voto")
for v, lang, s in ((1200, "it", "milleduecento"), (21, "it", "ventuno"), (28, "it", "ventotto"), (45, "en", "forty five"),
                   (2026, "en", "two thousand twenty six")):
    ok(T.say(v, lang) == s, (v, T.say(v, lang)))
ok("milleduecento euro" in " ".join(T.speakable("€1.200", "it").split()), "prezzo it")
ok("one thousand two hundred dollars" in " ".join(T.speakable("$1,200", "en").split()), "prezzo en")
b = T.beats("Una riga corta.\n" + "parola lunghissima " * 12, "it", target=30)
ok(len(b["notes"]) == 2 and b["rows"][1]["start"] > 0, b)
print(f"OK: {n} controlli")
