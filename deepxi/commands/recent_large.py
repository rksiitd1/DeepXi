#!/usr/bin/env python3
"""
List files modified within last N days and above size threshold.
Usage:
    python recent_large.py /path --days 30 --min-size 50M
"""
import argparse
from pathlib import Path
import time
from humanfriendly import parse_size, format_size

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", nargs='?', default=".")
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--min-size", default="50M")
    args = p.parse_args()

    path = Path(args.path).expanduser()
    min_bytes = parse_size(args.min_size)
    cutoff = time.time() - args.days * 86400

    results = []
    for f in path.rglob("*"):
        try:
            if f.is_file():
                st = f.stat()
                if st.st_mtime >= cutoff and st.st_size >= min_bytes:
                    results.append((st.st_mtime, st.st_size, f))
        except Exception:
            continue

    results.sort(reverse=True)
    for mtime, sz, pth in results:
        print(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(mtime))}  {format_size(sz, binary=True):>8}  {pth}")

if __name__ == "__main__":
    main()
