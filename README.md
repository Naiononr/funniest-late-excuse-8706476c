# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Naiononr/funniest-late-excuse-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Naiononr/funniest-late-excuse-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

A deterministic program that writes one sentence — the funniest late excuse
we could invent — to `/output/entry.txt` for the make.fun bounty
"Funniest Late Excuse: One Sentence, Judged". A judge model compares
excuses two at a time and picks the one that lands hardest.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (override with ENTRY_OUTPUT)
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The program is offline and deterministic: it always writes the same
single-sentence excuse, and self-checks the gate (UTF-8, 1–199 characters,
one sentence) before writing.
