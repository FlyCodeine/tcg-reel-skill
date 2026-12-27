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

## Where the formats come from

Read by hand on 27 December 2026:

- **Instagram:** 131 Reels from 8 accounts (4 Italian, 4 English)
- **YouTube:** 224 Shorts from 8 channels (4 Italian, 4 English), plus 118
  Shorts from 4 channels held back for the check

What counts is the multiple: views divided by the median of the videos read from
the same account. For Reels, numbers and covers were read for all, captions only
for the most viewed. For Shorts, titles were read.

| what the title contains (YouTube) | ITA | ENG |
| --- | --- | --- |
| experiment or test | 2.7x (8) | 4.3x (4) |
| damage, scam or loss | 1.6x (13) | 2.4x (12) |
| price comparison | 2.9x (6) | no data |
| someone else is the hero | 1 video only | 1.6x (41) |
| generic opening | 0.9x (8) | 0.8x (18) |
| announcement | 1 video only | 0.2x (5) |

Median multiple, number of videos in brackets.

## How well it works, honestly

**It does not predict views.** A first version scored hooks. On the channels it
was written from, it told the best videos from the worst at 0.79 (0.50 is a coin
flip, 1.00 is perfect). On 4 channels it had never seen it fell to **0.52**: a
coin flip. The score was removed.

| check channels | result |
| --- | --- |
| pokebiscotto (ITA) | 0.58 |
| CartemaYT (ITA) | 0.55 |
| CoopsCollection (ENG) | 0.51 |
| pokedgeofficial (ENG) | 0.43 |

Two more channels were read for the check, but they reuse almost the same title
every time, so they cannot be judged this way. One of them shows the limit well:
30 episodes with the same title run from 173,000 to 4.3 million views.

So the formats are a good place to start, not a guarantee. Other limits:

- YouTube titles are not the first line spoken in the video.
- There are few accounts and nearly all are Pokémon.
- Some spikes are pinned posts or collaborations with other creators.
- `tcg_reel.py` matches words, not ideas.
- Timing assumes an average speaking rate: time yourself and use `--rate`.

## Files

```
skills/tcg-reel/       SKILL.md, formats.json, tcg_reel.py   (Italian)
skills/tcg-reel-en/    SKILL.md, formats.json, tcg_reel.py   (English)
tests/test_tcg.py      python3 tests/test_tcg.py
```

## Credits

The idea of formats, the multiple over the median and the timed beat sheet come
from [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
by Jake Schincariol (MIT). The formats, data and code here are new. Not
affiliated with the accounts mentioned, nor with Pokémon, Bandai, Konami or
Wizards.

MIT license.
