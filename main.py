#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough (make.fun entry).

A tiny kitchen robot, dusted white after losing a fight with a flour sack,
hoists its first lopsided sourdough loaf overhead. The finished picture
ships next to this program as asset.png: exactly 1024 by 1024 pixels and
well under the one-mebibyte gate. This program copies those bytes to
/output/entry.png unchanged, so the judged picture is the same every run.
"""

import os
import sys

MAX_BYTES = 1048576  # the gate's 1 MiB ceiling


def entry_bytes() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "asset.png"), "rb") as handle:
        return handle.read()


def main() -> int:
    data = entry_bytes()
    if len(data) > MAX_BYTES:
        print(f"asset.png is {len(data)} bytes, over the gate", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
