# TCG Reel Skill

[Italiano](README.md) | **English**

Two Claude skills that write Reels, Shorts and TikToks for card shops, vendors
and collectors. They start from formats seen in TCG videos that did far better
than their own account's average.

| skill | language | example |
| --- | --- | --- |
| `/tcg-reel` | Italian | `/tcg-reel un cliente ha portato un raccoglitore del 1999` |
| `/tcg-reel-en` | English | `/tcg-reel-en a customer brought in a binder from 1999` |

One true fact becomes three hooks, a timed script, the on-screen text and the
caption. Nothing gets posted.

## Install

**Claude (web or desktop):** download the repo as a ZIP and upload it at
[claude.ai/plugins](https://claude.ai/plugins), "Add" then "Upload plugin".

**Claude Code:** from the repo folder

```bash
cp -r skills/tcg-reel skills/tcg-reel-en ~/.claude/skills/
```

Python 3 is all it needs. No libraries, no keys, no network.

## The data

Read on 27 December 2026:

- **YouTube:** 14,245 Shorts from 48 TCG channels (15 Italian, 33 English): titles
  and views
- **Instagram:** 131 Reels from 8 accounts: numbers and covers, plus the captions of
  the most viewed

Each video is compared with those posted around the same time on the same channel,
so this measures the title and not the size of the channel.

## What helps and what hurts

| in the title | ITA | ENG |
| --- | --- | --- |
| Damage, scam or loss | 1.4x (106; 4 of 4) | 1.6x (236; 13 of 16) |
| Someone else is the hero | 1.4x (50; 3 of 3) | 1.2x (1,430; 20 of 26) |
| A real figure | 1.3x (251; 5 of 7) | 1.4x (1,224; 17 of 25) |
| Charizard | 1.4x (112; 6 of 6) | 1.2x (343; 12 of 18) |
| Graded card | 1.1x (83; 3 of 4) | 1.4x (268; 16 of 18) |
| The pull or a god pack | 1.3x (167; 5 of 7) | 1.1x (730; 15 of 20) |
| A find | 1.1x (150; 3 of 5) | 1.2x (239; 9 of 11) |
| Experiment | 1.7x (59; 3 of 3) | 0.8x (133; 3 of 7) |
| Generic opening | 1.0x (335; 3 of 8) | 1.0x (1,841; 9 of 17) |
| "Vs" comparison | 1.0x (101; 2 of 5) | 1.0x (111; 1 of 3) |
| Question | 1.0x (611; 7 of 13) | 1.0x (1,499; 12 of 28) |
| First, dream, gift | 1.1x (85; 2 of 4) | 1.1x (536; 14 of 27) |
| Advice or market talk | 0.8x (49; 1 of 4) | 0.9x (127; 3 of 8) |
| Episode number | 0.7x (133; 0 of 4) | 0.8x (1,109; 5 of 15) |
| Announcement or promo | 0.7x (47; 0 of 4) | 0.7x (97; 2 of 8) |

The first number is the average effect on views (1.0x = no effect). In brackets: how
many videos, and in how many of the measurable channels the effect is positive.
These are correlations, not proof of cause.

**Corrected since 1.0:** with 224 Shorts, "vs" comparisons seemed to help and generic
openings seemed to hurt. Across 14,245 neither has any effect.

## How well it works, honestly

**It cannot tell you which video will go viral.** I trained a model on the titles of
37 channels (11,518 Shorts) and tested it once on 11 channels it had never seen
(2,727 Shorts). The task: given one video that did well and one that did badly on the
same channel, pick the one that did well.

| | result |
| --- | --- |
| flipping a coin | 50% |
| general model, unseen channels | **56%** |
| model trained on the channel's own history | 54% |

Going from 22 to 37 training channels did not raise the result: the limit is not the
data but the title, which says little. The very same title, repeated on the same
channel, swings by about 1.7 times up or down. Editing, first frame, face, timing and
the algorithm do the rest.

That is why the model is not included and the tool gives no score. Other limits:

- A Short's title is not the first line spoken in the video.
- The large dataset is YouTube, not Instagram.
- The channels are nearly all Pokémon, with fewer Italian ones.
- `tcg_reel.py` matches words, not ideas.
- Timing assumes an average speaking rate: time yourself and use `--rate`.

The titles collected are not in the repo, because they belong to their authors.

## Files

```
skills/tcg-reel/       SKILL.md, signals.json, formats.json, tcg_reel.py   (Italian)
skills/tcg-reel-en/    SKILL.md, signals.json, formats.json, tcg_reel.py   (English)
tests/test_tcg.py      python3 tests/test_tcg.py
```

## Credits

The idea of formats, the multiple over the median and the timed beat sheet come
from [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
by Jake Schincariol (MIT). The formats, data and code here are new. Not
affiliated with the accounts mentioned, nor with Pokémon, Bandai, Konami or
Wizards.

MIT license.
