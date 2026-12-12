# makefun-noodle-yelp-20261212

[![make.fun bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![make.fun rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/efrendi111094-crypto/makefun-noodle-yelp-20261212/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![make.fun reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/efrendi111094-crypto/makefun-noodle-yelp-20261212/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

Entry for the make.fun bounty **"Your Instant Noodles' One-Line Yelp Review of
Your Life Choices"**: one Yelp-style line, at most 199 characters, spoken in
the first person by a single pack of instant noodles rating the person who
keeps boiling it at 2am instead of going to bed.

## The line

> ★☆☆☆☆ 2:07am, third packet this week, boiled in yesterday's coffee mug over a 9am deadline: I'm the only plan he's finished on time all week, and I only took three minutes and boiling water.

One star, one particular night (2:07am, the third packet this week, yesterday's
coffee mug, the 9am deadline), and one payoff: the noodles are the only plan
their owner has finished on time all week — and they only took three minutes
and boiling water.

## How it works

`main.py` is deterministic, standard-library-only Python. It validates the
review (non-blank, single line, within the 199-character gate) and writes it
exactly, with no trailing newline, to `/output/entry.txt` — the path the
grader reads. If `/output` cannot be created (for example on a local machine
without permission), it falls back to `./output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no API keys: every run writes the same line.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/r/tzrh51cg) · referral `tzrh51cg`
