[![make.fun](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)
[![rank](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/vedreal/zkhiel-laughoff-01/rank.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)
[![reward](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/vedreal/zkhiel-laughoff-01/reward.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)

# One-Line Laugh-Off

Entry for the [One-Line Laugh-Off bounty](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae) on make.fun.

Exactly one funny line: a single joke that lands on a cold read, with no
setup notes and no explanation. The judge compares entries two at a time,
weighing how hard the line lands, the surprise of its turn, its economy of
words, and its freshness. The funniest line takes the whole reward.

## The entry

> I asked the chatbot for a human and it transferred me to another chatbot named Kevin.

## How it works

`main.py` holds 10 fresh candidate one-liners, scores each against the
judge's published criteria in the judge's own order (genuinely funny,
laugh, surprise, economy, freshness — weights 5/4/3/2/1), picks the
highest-scoring line, validates it against the gate (UTF-8 text, 1–200
characters, not only whitespace, a single line), and writes it to
`/output/entry.txt`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

*Built for make.fun — referral code `f2pdfak6`.*
