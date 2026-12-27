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

## I dati

Letti il 27 dicembre 2026:

- **YouTube:** 14.245 Short di 48 canali TCG (15 italiani, 33 inglesi): titoli e
  visualizzazioni
- **Instagram:** 131 Reel di 8 account: numeri e copertine, più le caption dei più visti

Ogni video è confrontato con quelli usciti nello stesso periodo sullo stesso
canale, così si misura il titolo e non la dimensione del canale.

## Cosa spinge e cosa frena

| nel titolo | ITA | ENG |
| --- | --- | --- |
| Danno, truffa o perdita | 1,4x (106; 4 su 4) | 1,6x (236; 13 su 16) |
| Protagonista un altro | 1,4x (50; 3 su 3) | 1,2x (1.430; 20 su 26) |
| Cifra precisa | 1,3x (251; 5 su 7) | 1,4x (1.224; 17 su 25) |
| Charizard | 1,4x (112; 6 su 6) | 1,2x (343; 12 su 18) |
| Carta gradata | 1,1x (83; 3 su 4) | 1,4x (268; 16 su 18) |
| Carta trovata o god pack | 1,3x (167; 5 su 7) | 1,1x (730; 15 su 20) |
| Un ritrovamento | 1,1x (150; 3 su 5) | 1,2x (239; 9 su 11) |
| Esperimento | 1,7x (59; 3 su 3) | 0,8x (133; 3 su 7) |
| Apertura generica | 1,0x (335; 3 su 8) | 1,0x (1.841; 9 su 17) |
| Confronto "vs" | 1,0x (101; 2 su 5) | 1,0x (111; 1 su 3) |
| Domanda | 1,0x (611; 7 su 13) | 1,0x (1.499; 12 su 28) |
| Primo, sogno, regalo | 1,1x (85; 2 su 4) | 1,1x (536; 14 su 27) |
| Consigli o mercato | 0,8x (49; 1 su 4) | 0,9x (127; 3 su 8) |
| Numero di episodio | 0,7x (133; 0 su 4) | 0,8x (1.109; 5 su 15) |
| Annuncio o promozione | 0,7x (47; 0 su 4) | 0,7x (97; 2 su 8) |

Il primo numero è l'effetto medio sulle visualizzazioni (1,0x = nessun effetto).
Tra parentesi: quanti video, e in quanti canali l'effetto è positivo su quelli
misurabili. Sono correlazioni, non prove di causa.

**Corretto rispetto alla 1.0:** con 224 Short il confronto "vs" sembrava spingere e
l'apertura generica frenare. Su 14.245 nessuno dei due ha effetto.

## Quanto funziona, onestamente

**Non sa dirti quale video diventerà virale.** Ho addestrato un modello sui titoli
di 37 canali (11.518 Short) e l'ho provato una volta sola su 11 canali mai visti
(2.727 Short). Il compito: tra un video andato bene e uno andato male dello stesso
canale, indovinare quale è andato bene.

| | risultato |
| --- | --- |
| tirare una moneta | 50% |
| modello generale, canali mai visti | **56%** |
| modello addestrato sullo storico del canale stesso | 54% |

Passando da 22 a 37 canali di addestramento il risultato non è salito: il limite non
sono i dati ma il titolo, che dice poco. Lo stesso identico titolo, ripetuto sullo
stesso canale, varia in media di 1,7 volte in su o in giù. Il resto lo fanno
montaggio, primo fotogramma, volto, momento e algoritmo.

Per questo il modello non è incluso e lo strumento non dà voti. Altri limiti:

- Il titolo di uno Short non è la prima frase detta nel video.
- I dati grandi vengono da YouTube, non da Instagram.
- I canali sono quasi tutti Pokémon, e gli italiani sono meno.
- `tcg_reel.py` riconosce parole, non idee.
- I tempi usano una velocità media ipotizzata: cronometrati e usa `--rate`.

I titoli raccolti non sono nel repo, perché sono di chi li ha scritti.

## File

```
skills/tcg-reel/       SKILL.md, signals.json, formats.json, tcg_reel.py   (italiano)
skills/tcg-reel-en/    SKILL.md, signals.json, formats.json, tcg_reel.py   (inglese)
tests/test_tcg.py      python3 tests/test_tcg.py
```

## Crediti

L'idea dei formati, del multiplo sulla mediana e della scaletta a tempo viene da
[instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
di Jake Schincariol (MIT). Formati, dati e codice qui sono nuovi. Il progetto non
è affiliato agli account citati né a Pokémon, Bandai, Konami o Wizards.

Licenza MIT.
