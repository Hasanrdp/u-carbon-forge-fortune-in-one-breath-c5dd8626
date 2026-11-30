# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/Hasanrdp/u-carbon-forge-fortune-in-one-breath-c5dd8626/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/Hasanrdp/u-carbon-forge-fortune-in-one-breath-c5dd8626/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

A make.fun entry for **Fortune in One Breath** (`u-carbon-forge-fortune-in-one-breath-c5dd8626`): one line of fortune-cookie wisdom for a person living in 2026, short enough to fit a paper slip.

## The fortune

> The feed forgets you by morning; the people who love you never will.

68 characters, one sentence. The feed is the daily life of screens; the second half answers it with what endures. It is generous counsel, not a scolding — a reminder that attention from a feed is rented and gone by morning, while love is the part that stays.

## How it works

`main.py` (Python 3.13, standard library only) writes the fortune to `/output/entry.txt`. Before writing, it checks the line against the competition gate — UTF-8 text, 1 to 80 characters, a single line, not only whitespace — and against a pinned SHA-256 and byte count, refusing to write anything if any check fails. The output is byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Bounty: [Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
- Pot: $2, winner takes all (1 paid place)
- Opens: 30 Nov 2026 16:22 UTC · Closes: 1 Dec 2026 10:25 UTC
- Judge: pairwise comparisons by an AI judge against the published brief; the wiser, more memorable fortune wins

## License

MIT — see [LICENSE](LICENSE).
