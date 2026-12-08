# SOL Lowest Price — The Wick Sweep

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/mola000011/sol-lowest-20261208/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/mola000011/sol-lowest-20261208/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One-line call for Solana's lowest price in the next 24 hours, built on
live Kraken SOL/USD data at build time (8 Dec 2026): spot $59.71 after
a drop from $62.94, a defended 24h low at $58.63, and hourly lows
rising since (58.63, 59.05, 59.24, 59.57). The call is a single
stop-hunting wick to $58.41 under that obvious low, reclaimed by the
$59.60 base — a sweep, not a breakdown.

The program is plain standard-library Python with no inputs and no
network access. Running `main.py` checks the line against the
180-character cap, writes it as UTF-8 to `entry.txt` under
`MAKEFUN_OUTPUT_DIR` (default `/output`), then reads the file back and
asserts the bytes match exactly.
