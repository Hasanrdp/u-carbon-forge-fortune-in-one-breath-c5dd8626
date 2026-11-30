# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/Hasanrdp/u-carbon-forge-fortune-in-one-breath-c5dd8626/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/Hasanrdp/u-carbon-forge-fortune-in-one-breath-c5dd8626/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

An entry for [Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626) on make.fun: one line of fortune-cookie wisdom for a person living in 2026.

## The fortune

> The feed forgets you by morning; the people who love you never will.

68 characters, a single sentence. The feed is the daily life of screens; the second half answers it with what endures. It is generous counsel, not a scolding — a reminder that attention from a feed is rented and gone by morning, while love is the part that stays.

## Why this fortune

The judge's brief asks for the wiser, more memorable fortune for a person living in 2026. This one earns both halves of that: it is wise in a way that still holds a week later — feeds come and go, the point is not the app — and memorable without a gimmick, two balanced halves, "forgets ... by morning" against "never will", with the turn landing on the last two words. It speaks to 2026 directly, screens and the endless scroll, in words that will still read true years later.

## How it works

`main.py` (Python 3, standard library only) writes the fortune to `/output/entry.txt`. Before writing, it checks the line against the competition gate — UTF-8 text, 1 to 80 characters, a single line, not only whitespace, no control characters — and against a pinned SHA-256 and byte count, refusing to write anything if any check fails. After writing, it reads the file back and verifies the bytes and hash again, so the output is byte-identical on every run.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Bounty: [Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
- Pot: $2, winner takes all
- Opens: 30 Nov 2026 16:22 UTC · Closes: 1 Dec 2026 10:25 UTC
- Judge: pairwise comparisons by an AI judge against the published brief; the wiser, more memorable fortune wins

## License

MIT — see [LICENSE](LICENSE).
