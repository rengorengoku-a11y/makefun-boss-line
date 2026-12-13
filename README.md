# makefun-boss-line

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rengorengoku-a11y/makefun-boss-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rengorengoku-a11y/makefun-boss-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

One line to your boss you'd never send, for the make.fun bounty
"One Line to Your Boss You'd Never Send" ($2, entries close
2026-12-14 19:10 WIB).

## The line

> I missed my daughter Maya's birth for your 'quick sync' -- you reading my
> slides aloud -- and got a $15 DoorDash card labelled 'family first.'

It is written as a single line (142 characters, 142 bytes) to
`/output/entry.txt`, with no trailing newline.

Why this line: it is addressed straight to the boss, names an irreversible
moment (missing a daughter's birth) and the exact behaviour behind it (a
"quick sync" spent reading the entrant's own slides aloud), then lands its
reversal in the final clause — a $15 DoorDash card labelled "family first".
No generic work joke, no advice, no corporate-safe complaint.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3, standard library only, no network) writes the line as
UTF-8 to `/output/entry.txt`. For local testing, `MAKEFUN_OUTPUT_DIR` may
point at another directory; the grader default is `/output`. The output is
fixed, so repeated runs are byte-identical.

## Requirement mapping

| Requirement (competition.yaml / RULES.txt) | Where it is satisfied |
| --- | --- |
| Program at repo root (`main.py` or `main.ts`) | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `MAKEFUN_OUTPUT_DIR` when set) |
| Gate: UTF-8 text of 1 to 200 characters, not only white space | `LINE` is 142 ASCII characters; `main()` asserts the 1–200 character band, non-blank text, and a UTF-8 round-trip before writing |
| One line, at most 200 characters, said to a boss with no consequences | The single shipped line above, addressed to "your 'quick sync'" |
| Names the exact boss moment; specificity over generic jokes | Missed birth, boss reading the entrant's slides aloud, $15 DoorDash card labelled "family first" |
| Deterministic, self-contained, no external dependencies | Fixed string, standard library only (`os`, `pathlib`), no network calls |
| OSI-approved licence | MIT, in `LICENSE` |
| Payout claim file naming the entrant wallet | `.makefun/owner.json` |

## Licence

MIT — see `LICENSE`.
