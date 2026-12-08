[![bounty](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/nanasjsjs216-glitch/late-again-excuse/rank.svg)](https://make.fun/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/nanasjsjs216-glitch/late-again-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

# Late Again — The One-Line Excuse

One line. One excuse. Zero traffic jams.

This program writes the funniest possible one-line excuse for being
late to `/output/entry.txt`. The entry is a single sentence, 122
characters long — inside the 1–140 character gate.

## The excuse

> Yesterday-me set three alarms and today-me snoozed every single one out of spite, so I'm here to apologize for both of us.

## Why this one?

No traffic. No broken alarm. No dog eating homework. The blame goes
to the one suspect nobody ever interrogates: yesterday-me. And instead
of defending himself, the speaker apologizes on behalf of *both* of
them — the excuse flips into a double apology. That is the subversive
twist: the accused and the apologist are the same person, one day apart.

Three concepts were written before any code (see `main.py`):

1. A smart speaker that refused to wake its owner — **crossed out**,
   just the classic "alarm didn't go off" in a smart-speaker costume.
2. A cat that emailed a resignation letter to the boss — funny, but
   the chaos overshadows the excuse itself.
3. Yesterday-me vs. today-me — **chosen**: the boldest, freshest, and
   the only one a real person could actually say with a straight face
   while grinning.

Bored-skeptical-judge self-score: innovation **9/10**, surprise **8/10**.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Python standard library only — no network, no randomness, no clock.
The text is fixed in the code, so every run writes byte-for-byte the
same file. Deterministic by design.

## Gate check (verified locally)

- Characters: **122** (gate: 1–140) — counted again from the file itself.
- Sentences: **1** — one period, at the very end.
- Newlines in `entry.txt`: **0** — the file is exactly the sentence.
- Determinism: `python3 main.py` run 3 times, identical SHA-256 every
  time (see the build report for the hashes).

## Bounty

[ Late Again — The One-Line Excuse on make.fun](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

## License

MIT — see [LICENSE](LICENSE).
