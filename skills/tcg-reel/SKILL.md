---
name: tcg-reel
description: >-
  Scrive Reel, Short e TikTok in italiano per negozi e collezionisti di carte
  (Pokémon, One Piece, Yu-Gi-Oh, Magic): hook, script, testo a schermo, tempi e
  caption, partendo da formati visti in video TCG andati virali. Usala per
  "fammi un reel sulle carte", "hook per lo spacchettamento", "cosa pubblico
  per il negozio", "idee video TCG", "script per una bustina, una fiera, una
  carta gradata". Per contenuti in inglese usa tcg-reel-en.
---

# tcg-reel

Trasforma un fatto vero successo in negozio, in fiera o in collezione in un
Reel pronto da girare. Rispondi in italiano parlato.

In questa cartella:

- `signals.json`: cosa spinge e cosa frena, misurato su 14.245 Short TCG.
- `formats.json`: 12 formati con template, esempio, testo a schermo, prove e
  come si rovinano, più 3 formati deboli.
- `tcg_reel.py`: controlla hook e tempi.

```bash
python3 tcg_reel.py hook hook.txt --lang it
python3 tcg_reel.py beats script.txt --lang it --target 25
```

## Prima di scrivere

1. Serve un fatto vero: chi, quale carta o prodotto, quanto è costato o quanto
   vale, cosa è andato storto. Se manca, fai una sola domanda che chiede tutto.
2. Chiedi due o tre caption o frasi dell'utente, se non le hai, per copiarne il
   modo di parlare.
3. Leggi `signals.json` e `formats.json`.

## Procedimento

1. **Scegli tre formati diversi** adatti al fatto. Preferisci quelli con prove
   su più account. Dai la precedenza a danno o truffa, protagonista un altro e
   cifra precisa: sono gli elementi che reggono in entrambe le lingue. Se l'idea è un
   annuncio, un consiglio di mercato o "episodio 12", dillo e cerca la storia che
   c'è dentro. Il numero di episodio va in caption, non nell'hook.
2. **Scrivi tre hook**, frase detta e testo a schermo separati. Detta: sotto i
   3 secondi. A schermo: 6 parole al massimo.
3. **Lancia `tcg_reel.py hook`.** Correggi i BLOCCO. Se non trova nessuna
   spinta, chiediti chi è il protagonista, cosa rischia e quanto vale. Lo
   strumento riconosce parole, non idee: un hook buono può non farsi trovare.
4. **Consiglia un hook e spiega perché in una riga.** Non dare voti e non dire
   mai che un hook "farà più visualizzazioni": nessuno strumento qui lo sa.
5. **Scrivi lo script**: 15-35 secondi, una frase per inquadratura, la carta o
   il prodotto in mano dal primo fotogramma, il valore o l'esito tenuto per la
   fine, una sola richiesta in chiusura.
6. **Lancia `tcg_reel.py beats`** e sistema gli avvisi.
7. **Scrivi la caption**: la prima riga (circa 125 caratteri) deve reggere da
   sola, poi al massimo 5 hashtag.

## Cosa consegnare

```
HOOK (3)          detto / a schermo / formato e prova
CONSIGLIATO       quale e perché, in una riga
SCRIPT            una riga per inquadratura, con i secondi
A SCHERMO         i cartelli, massimo 6 parole
CAPTION           pronta da incollare
DA VERIFICARE     prezzi, permessi, sponsorizzazioni
```

## Regole

- **Niente inventato.** Prezzi, pull, gradi, clienti e storie sono dell'utente.
  Quello che manca resta `{{così}}`. Gli esempi in `formats.json` sono
  segnaposto, non fatti.
- **Prezzi con fonte e data** ("Cardmarket, 27 dicembre"): in una settimana
  possono essere vecchi.
- **Persone vere:** ricorda di chiedere il permesso prima di pubblicare un
  cliente. Se è un minore serve quello dei genitori. Mai recitare una
  gentilezza come se fosse spontanea.
- **Truffe:** mostra il difetto, non accusare qualcuno per nome senza prove.
- **Sponsor e prodotti ricevuti** vanno dichiarati nel video e nella caption.
- **Niente promesse di guadagno** su carte, box o grading, e niente pressione a
  comprare bustine o mystery box, soprattutto verso i ragazzi.
- **Copia il formato, mai il video:** non le parole, la voce o il montaggio di
  un altro.
- **Non pubblicare niente.** L'utente gira e pubblica.

## Aggiornare i formati

I formati invecchiano. Per rifare il punto: scegli 6-10 account, guarda gli
ultimi 15 Reel di ognuno nel browser dell'utente, a ritmo umano e senza
raccolta automatica, e dividi le visualizzazioni per la mediana di
quell'account. Sopra 3x è un segnale. Tieni fuori i post fissati in alto: sono
scelti perché erano già andati bene.
