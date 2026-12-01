# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/aseppedang1/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/aseppedang1/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact 8x8 English draughts (checkers) engine in a single 4 KB Python file: negamax alpha-beta with iterative deepening under a fixed 25,000-node budget, a transposition table, capture quiescence and a material plus piece-square evaluation. It talks to the make.fun env over HTTP and plays deterministically — no clock, no randomness, no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8765 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=grcbn8w2&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
