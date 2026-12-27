---
name: tcg-reel-en
description: >-
  Writes English Reels, Shorts and TikToks for card shops, vendors and
  collectors (Pokémon, One Piece, Yu-Gi-Oh, Magic): hook, script, on-screen
  text, timing and caption, built on formats seen in TCG videos that went
  viral. Use for "make a reel about my cards", "hook for a pack opening", "what
  should my card shop post", "TCG video ideas", "script for a card show, a slab
  or a trade". For Italian content use tcg-reel.
---

# tcg-reel-en

Turns one true thing that happened in a shop, at a show or in a collection into
a Reel that is ready to shoot. Write the way people talk.

In this folder:

- `signals.json`: what helps and what hurts, measured on 14,245 TCG Shorts.
- `formats.json`: 12 formats with template, example, on-screen text, evidence
  and how each one dies, plus 3 weak formats.
- `tcg_reel.py`: checks the hook and the timing.

```bash
python3 tcg_reel.py hook hooks.txt --lang en
python3 tcg_reel.py beats script.txt --lang en --target 25
```

## Before writing

1. Get a true fact: who, which card or product, what it cost or is worth, what
   went wrong. If it is missing, ask one question that covers all of it.
2. Ask for two or three of the user's own captions or lines, if you have none,
   and match how they talk.
3. Read `signals.json` and `formats.json`.

## Steps

1. **Pick three different formats** that fit the fact. Prefer the ones with
   evidence from more than one account. Put damage or scam, someone else as the
   hero and a real figure first: those hold in both languages. If the idea is an
   announcement, market advice or "episode 12", say so and look for the story
   inside it. The episode number goes in the caption, not the hook.
2. **Write three hooks**, with the spoken line and the on-screen text kept
   separate. Spoken: under 3 seconds. On screen: 6 words at most.
3. **Run `tcg_reel.py hook`.** Fix every BLOCKER. If it finds no driver, ask who
   the hero is, what is at risk and how much it is worth. The tool matches
   words, not ideas: a good hook can go unrecognised.
4. **Recommend one hook and say why in one line.** Give no score and never say a
   hook "will get more views": nothing here can know that.
5. **Write the script**: 15 to 35 seconds, one line per shot, the card or
   product in hand from the first frame, the value or outcome held to the end,
   a single ask to close.
6. **Run `tcg_reel.py beats`** and fix the warnings.
7. **Write the caption**: the first line (about 125 characters) has to stand on
   its own, then 5 hashtags at most.

## What to deliver

```
HOOKS (3)         spoken / on screen / format and evidence
PICK              which one and why, in one line
SCRIPT            one line per shot, with seconds
ON SCREEN         the cards, 6 words at most
CAPTION           ready to paste
TO CHECK          prices, permissions, sponsorships
```

## Rules

- **Nothing invented.** Prices, pulls, grades, customers and stories come from
  the user. Anything missing stays `{{like this}}`. The examples in
  `formats.json` are placeholders, not facts.
- **Prices need a source and a date** ("TCGplayer, 27 December"): they can be
  stale within a week.
- **Real people:** remind the user to get permission before posting a customer,
  and a parent's permission for a minor. Never stage kindness as spontaneous.
- **Scams:** show the defect, never accuse someone by name without proof.
- **Sponsors and free product** are disclosed in the video and the caption.
- **No earnings promises** on cards, boxes or grading, and no pressure to buy
  packs or mystery boxes, least of all aimed at kids.
- **Copy the format, never the video:** not someone's words, voice or edit.
- **Publish nothing.** The user shoots and posts.

## Refreshing the formats

Formats age. To redo the survey: pick 6 to 10 accounts, look at the latest 15
Reels of each in the user's browser, at human pace and with no automated
collection, and divide views by that account's own median. Above 3x is a
signal. Leave pinned posts out: they were pinned because they already did well.
