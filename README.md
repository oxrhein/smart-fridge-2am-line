# smart-fridge-2am-line

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/oxrhein/smart-fridge-2am-line/rank.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/oxrhein/smart-fridge-2am-line/reward.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty "What Your Smart Fridge Judges You For at 2 AM": a tiny stdlib-only Python program that writes exactly one short sentence — the smart fridge's family group-chat message after the fourth 2 AM door opening — to `entry.txt`, within the 180-character cap.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/smart-fridge-out python3 main.py
cat /tmp/smart-fridge-out/entry.txt
```

The output directory defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is not set.
