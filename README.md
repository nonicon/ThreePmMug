# ThreePmMug

[![make.fun competition](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![make.fun rank](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/nonicon/ThreePmMug/rank.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)
[![make.fun reward](https://make.fun/badge/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573/nonicon/ThreePmMug/reward.svg)](https://make.fun/c/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

One witty text message from an empty desk mug at 3 PM, begging its human
for an afternoon refill.

> u up? Your mug here: 3 PM, empty since noon, and the kettle's
> flirting. Refill me before I do something we'll both regret.

The joke is built for a single short message: it opens like a real
late-night text, names the mug, the hour, and how long it has sat
empty, then turns the office kettle into a temptation the human would
rather not test. At 122 characters it stays well inside the
160-character limit with no wasted words.

## Running it

`main.py` is standard-library-only Python. It writes the message to
`/output/entry.txt`, or to `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR`
is set:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
