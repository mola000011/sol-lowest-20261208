#!/usr/bin/env python3
"""SOL lowest-price call: a wick sweep under yesterday's low, then reclaim."""

import os
from pathlib import Path

# Market read at build time (Kraken SOL/USD, 8 Dec 2026 ~14:26 UTC):
# spot $59.71, 24h low $58.63, 24h high $62.20. After the drop from
# $62.94, hourly lows kept rising (58.63 -> 59.05 -> 59.24 -> 59.57),
# so the base is defended; the one move left is a stop-hunting wick
# under the obvious $58.63 low before bids reclaim the $59.60 base.
LINE = (
    "$58.41: one wick sweeps the stops stacked under yesterday's $58.63 low, "
    "then the $59.60 base bids reclaim it - higher lows say the sweep, "
    "not a breakdown, is the low."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"line length {len(LINE)} is outside 1..180 characters")

    payload = LINE.encode("utf-8")
    assert len(payload) == 166, f"expected exactly 166 UTF-8 bytes, got {len(payload)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(payload)

    written = target.read_bytes()
    assert written == payload, "read-back bytes differ from the intended line"
    assert written.decode("utf-8") == LINE


if __name__ == "__main__":
    main()
