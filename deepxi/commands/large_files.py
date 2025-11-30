#!/usr/bin/env python3
"""
List top-N largest individual files under a path.

Usage:
    python large_files.py /path/to/start --top 50 --min-size 10M --out csv
"""
import argparse
from pathlib import Path
import humanfriendly
import csv

def sizeof_fmt(n):
    return humanfriendly.format_size(n, binary=True)

def parse_size(s):
    if not s:
        return 0
    return humanfriendly.parse_size(s)

def scan(path: Path, top=50, min_size=0):
    files = []
    for p in path.rglob('*'):
        try:
            if p.is_file():
                sz = p.stat().st_size
                if sz >= min_size:
                    files.append((sz, p))
        except Exception:
            continue
    files.sort(reverse=True, key=lambda x: x[0])
    return files[:top]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", nargs='?', default=".", help="Path to scan")
    p.add_argument("--top", type=int, default=50)
    p.add_argument("--min-size", default="0", help="Minimum size filter (e.g. 10M, 1G)")
    p.add_argument("--out", choices=["print","csv"], default="print")
    args = p.parse_args()

    path = Path(args.path).expanduser()
    min_bytes = parse_size(args.min_size)
    results = scan(path, top=args.top, min_size=min_bytes)

    if args.out == "print":
        for i, (sz, pth) in enumerate(results, 1):
            print(f"{i:2}. {sizeof_fmt(sz):8}  {pth}")
    else:
        out = Path("large_files.csv")
        with out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["rank","bytes","human","path"])
            for i, (sz, pth) in enumerate(results, 1):
                writer.writerow([i, sz, sizeof_fmt(sz), str(pth)])
        print("Wrote", out)

if __name__ == "__main__":
    main()
