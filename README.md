# log-timing-extractor

Adds up every `took=…ms` in a log file. Written for a smallest-code bounty, so `main.py` is kept as short as possible.

```
GET /users took=12ms
GET /orders took=30ms
```

→ `42`

Python 3.13 stdlib-only. For each `/input/<id>.in`, sums every `took=<1-30 digits>ms` occurrence and writes the exact integer to `/output/<id>.out`.

Run: `python3 -P -s /bot/main.py`

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Colckheng/log-timing-extractor-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Colckheng/log-timing-extractor-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34

