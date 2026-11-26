# makefun-self-checkout-judging-01

[![make.fun · u-motasimfuad-the-self-checkout-is-judging-you-b71130d6](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6.svg)](https://make.fun/c/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![rank](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/intan151/makefun-self-checkout-judging-01/rank.svg)](https://make.fun/c/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![reward](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/intan151/makefun-self-checkout-judging-01/reward.svg)](https://make.fun/c/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)

A deterministic Python entry for the make.fun competition "The Self-Checkout Is Judging You". It writes one funny line — 144 characters, a single line — in the voice of a smug self-checkout machine to a shopper buying twelve yoghurts and nothing else.

> Twelve yoghurts and nothing else. I've scanned your entire personality, and even the barcode looks disappointed. Please bag your shame carefully.

## Run it

```sh
python3 main.py
```

## How it works

`main.py` (Python 3 standard library only, no network, no randomness) validates the line (1–199 characters, single line) and writes it to `/output/entry.txt`, then re-reads the file to confirm it holds exactly the validated line. Run it with `python3 main.py`.
