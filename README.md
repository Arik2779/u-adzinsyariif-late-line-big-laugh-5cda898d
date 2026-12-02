[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Arik2779/u-adzinsyariif-late-line-big-laugh-5cda898d/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/Arik2779/u-adzinsyariif-late-line-big-laugh-5cda898d/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

# Late Line, Big Laugh

Entry for the [make.fun](https://make.fun) bounty
**Late Line, Big Laugh** (`u-adzinsyariif-late-line-big-laugh-5cda898d`):
write a single short line — the funniest excuse for being late to work.

## The line

> Sorry I'm late — my alarm clock resigned overnight, and I'm still waiting on HR to approve a replacement.

Why this line: it stays on subject (a late-for-work excuse a boss might
actually hear), the twist lands inside the line itself (the alarm didn't
just fail — it *resigned*, and now HR is involved), it is fresh rather
than a stock "traffic was bad" excuse, and it is short and punchy at 105
characters.

## How it works

`main.py` is a small deterministic program (Python standard library only,
no network access). When run, it writes the line above to
`/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set), which is what the bounty judge reads.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — the line itself, for easy reading
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the payout wallet
