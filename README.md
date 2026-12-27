# TCG Reel Skill

**Italiano** | [English](README.en.md)

Due skill per Claude che scrivono Reel, Short e TikTok per negozi e
collezionisti di carte. Partono da formati visti in video TCG andati molto
meglio della media del loro account.

| skill | lingua | esempio |
| --- | --- | --- |
| `/tcg-reel` | italiano | `/tcg-reel un cliente ha portato un raccoglitore del 1999` |
| `/tcg-reel-en` | inglese | `/tcg-reel-en a customer brought in a binder from 1999` |

Da un fatto vero ottieni tre hook, uno script a tempo, il testo a schermo e la
caption. Non pubblica niente.

## Installazione

**Claude (web o desktop):** scarica il repo come ZIP e caricalo da
[claude.ai/plugins](https://claude.ai/plugins), "Add" e poi "Upload plugin".

**Claude Code:** dalla cartella del repo

```bash
cp -r skills/tcg-reel skills/tcg-reel-en ~/.claude/skills/
```

Serve solo Python 3. Nessuna libreria, nessuna chiave, niente rete.

## Da dove vengono i formati

Letti a mano il 27 dicembre 2026:

- **Instagram:** 131 Reel di 8 account (4 italiani, 4 inglesi)
- **YouTube:** 224 Short di 8 canali (4 italiani, 4 inglesi), più 118 Short di 4
  canali tenuti da parte per la verifica

Conta il multiplo: visualizzazioni divise per la mediana dei video letti dello
stesso account. Dei Reel ho letto numeri e copertine di tutti, e la caption solo
dei più visti. Degli Short ho letto i titoli.

| cosa c'è nel titolo (YouTube) | ITA | ENG |
| --- | --- | --- |
| esperimento o prova | 2,7x (8) | 4,3x (4) |
| danno, truffa o perdita | 1,6x (13) | 2,4x (12) |
| confronto di prezzo | 2,9x (6) | nessun dato |
| protagonista un altro | 1 solo video | 1,6x (41) |
| apertura generica | 0,9x (8) | 0,8x (18) |
| annuncio | 1 solo video | 0,2x (5) |

Mediana del multiplo, tra parentesi il numero di video.

## Quanto funziona, onestamente

**Non prevede le visualizzazioni.** Una prima versione dava un voto agli hook.
Sui canali usati per scriverla distingueva i video migliori dai peggiori con
0,79 (0,50 è tirare una moneta, 1,00 è perfetto). Sui 4 canali mai visti è
scesa a **0,52**: una moneta. Il voto è stato tolto.

| canali di verifica | risultato |
| --- | --- |
| pokebiscotto (ITA) | 0,58 |
| CartemaYT (ITA) | 0,55 |
| CoopsCollection (ENG) | 0,51 |
| pokedgeofficial (ENG) | 0,43 |

Altri due canali erano stati letti per la verifica, ma usano quasi sempre lo
stesso titolo e non si possono valutare così. Uno dei due mostra bene il limite:
30 episodi con lo stesso titolo vanno da 173.000 a 4,3 milioni di visualizzazioni.

Quindi i formati sono un buon punto di partenza, non una garanzia. Altri limiti:

- I titoli di YouTube non sono la prima frase detta nel video.
- Gli account sono pochi e quasi tutti Pokémon.
- Alcuni picchi vengono da post fissati in alto o fatti con altri creator.
- `tcg_reel.py` riconosce parole, non idee.
- I tempi usano una velocità media ipotizzata: cronometrati e usa `--rate`.

## File

```
skills/tcg-reel/       SKILL.md, formats.json, tcg_reel.py   (italiano)
skills/tcg-reel-en/    SKILL.md, formats.json, tcg_reel.py   (inglese)
tests/test_tcg.py      python3 tests/test_tcg.py
```

## Crediti

L'idea dei formati, del multiplo sulla mediana e della scaletta a tempo viene da
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
di Jake Schincariol (MIT). Formati, dati e codice qui sono nuovi. Il progetto non
è affiliato agli account citati né a Pokémon, Bandai, Konami o Wizards.

Licenza MIT.
