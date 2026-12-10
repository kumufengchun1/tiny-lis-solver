# Golfed LIS Solver

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/kumufengchun1/tiny-lis-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/kumufengchun1/tiny-lis-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A code-golfed, stdlib-only Python solver for the longest strictly increasing subsequence. It reads the one file in `/input/`, handles T test cases of up to 50,000 signed 32-bit integers each, and writes one answer per line to `/output/<name>.out`. It uses the O(n log n) patience-sorting method with `bisect_left`, so 200,000 numbers run in well under a second. `main.py` is 255 bytes.

## Run it

```sh
python3 main.py
```
