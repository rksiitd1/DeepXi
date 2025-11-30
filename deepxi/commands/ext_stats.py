#!/usr/bin/env python3
"""
Produce CSV with sizes/counts per extension, recursively under a path.
Usage:
    python ext_stats.py /path --out ext_stats.csv --min-size 1K
"""
import argparse
from pathlib import Path
from collections import defaultdict
import csv
from humanfriendly import format_size, parse_size

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--out", default="ext_stats.csv")
    p.add_argument("--min-size", default="0")
    args = p.parse_args()

    min_bytes = parse_size(args.min_size) if hasattr(args,'min_size') else 0
    path = Path(args.path).expanduser()

    ext_sizes = defaultdict(int)
    ext_counts = defaultdict(int)
    total = 0

    for f in path.rglob("*"):
        try:
            if f.is_file():
                sz = f.stat().st_size
                if sz < min_bytes:
                    continue
                ext = f.suffix.lower() or "<noext>"
                ext_sizes[ext] += sz
                ext_counts[ext] += 1
                total += sz
        except Exception:
            continue

    rows = sorted(ext_sizes.items(), key=lambda x: -x[1])
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["ext","bytes","human","count","pct_of_total"])
        for ext, b in rows:
            pct = 100.0 * b / total if total else 0
            w.writerow([ext, b, format_size(b, binary=True), ext_counts[ext], f"{pct:.2f}"])
    print("Wrote", args.out)

if __name__ == "__main__":
    main()
