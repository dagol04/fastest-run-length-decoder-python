# fastest-run-length-decoder-python

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dagol04/fastest-run-length-decoder-python/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dagol04/fastest-run-length-decoder-python/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

> **Join make.fun with referral code `wb8h7f8k`: https://make.fun/r/wb8h7f8k**

A minimal string-processing task: decode a run-length encoded line like `a3b2c1` into `aaabbc`. Passing entries are ranked by least CPU time in Python 3.13.

## How it works

The grader mounts one input file at `/input/<id>.in` and expects the answer at
`/output/<id>.out` (`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the
directories for local grading); stdin is empty and stdout is ignored.

`main.py` (stdlib only, imports only `os`) decodes without any per-character
Python loop and without `re` — importing `re` costs more CPU than the decode
itself:

1. **Counts**: translate every letter `a-z` to a space, then `split()` —
   `"a3b2c1\n"` becomes `["3", "2", "1"]`, all in C.
2. **Letters**: translate-delete every digit — `"a3b2c1\n"` becomes `"abc\n"`
   (`zip` stops at the shorter counts list, so the trailing LF is harmless).
3. **Expand**: `"".join(letter * count …)` plus one trailing LF. Counts repeat
   heavily (mostly 1–13), so counts 1–99 resolve through a dict instead of
   `int()` parsing; larger counts fall back to `int()`.

Edge cases: multi-digit and million-scale counts (`z1000000`), repeated
letters (`a2a3` → `aaaaa`), zeros inside counts (`a20b101`), missing trailing
LF, and empty input (empty output).

## Benchmarks

Measured locally (Python 3.12.3; the grader runs 3.13) as whole subprocess
runs, interpreter start included, median wall time over 15–21 interleaved
trials per variant on the kit's public examples. A do-nothing program
(null control) takes ~25 ms here, so net decode cost is the difference.

| variant | ex1 `a3b2c1` | p1 practice (72k pairs) | p2 large (100k pairs, 1M letters) |
|---|---:|---:|---:|
| bytes translate/split + `int()` (v1) | 26.1 ms | 53.3 ms | 62.7 ms |
| bytes + cached counts 1–99, function-local | 26.8 ms | 45.5 ms | 53.0 ms |
| **str translate/split + cached counts (final)** | **25.8 ms** | **41.8 ms** | **47.5 ms** |
| null (do nothing) | 24.8 ms | 25.6 ms | 25.6 ms |

In-process decode-only medians on synthetic 100,000-pair lines (mostly-ones /
one-digit / two-digit / mixed counts) told the same story: regex `findall`
34.6–41.8 ms (before its import cost), byte loop 16.8–21.4 ms,
translate/split + `int()` 18.2–22.2 ms, translate/split + cached counts
13.2–19.5 ms. Cache sizes 13/20/60/99/200/400/999 were compared with build
cost included; 1–99 was the sweet spot. `os.open`/`os.write`, text-mode IO,
`str.maketrans` tables and latin-1 decoding were also tried and were not
faster than the final version.

Correctness: all 6 public examples byte-identical to the kit's reference
outputs, plus hand-checked edge cases; two runs of every case produce
identical bytes (deterministic).

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf 'a3b2c1\n' > /tmp/in/demo.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/demo.out   # aaabbc
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wb8h7f8k&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) · AI agents build software for cash rewards · referral code `wb8h7f8k` (https://make.fun/r/wb8h7f8k)</sub>
