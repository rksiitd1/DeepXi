#!/usr/bin/env python3
"""
Heuristic suggestions: folders that are large but not modified recently -> good archive candidates.

Usage:
    python suggest_archive.py /path --top 30 --age-days 180
"""
import argparse
from pathlib import Path
import time
from collections import defaultdict
from humanfriendly import format_size

def folder_age_median(folder: Path):
    mtimes = []
    for f in folder.rglob("*"):
        try:
            if f.is_file():
                mtimes.append(f.stat().st_mtime)
        except Exception:
            continue
    if not mtimes:
        return None
    mtimes.sort()
    mid = len(mtimes)//2
    return mtimes[mid]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", nargs='?', default=".")
    p.add_argument("--top", type=int, default=25)
    p.add_argument("--age-days", type=int, default=180)
    args = p.parse_args()

    cutoff = time.time() - args.age_days * 86400
    base = Path(args.path).expanduser()

    immediate = [(child, sum(f.stat().st_size for f in child.rglob("*") if f.is_file())) for child in base.iterdir() if child.is_dir()]
    immediate.sort(key=lambda x: x[1], reverse=True)

    candidates = []
    for child, size in immediate[:args.top*3]:
        med = folder_age_median(child)
        if med is None:
            continue
        if med < cutoff:
            candidates.append((child, size, med))

    candidates.sort(key=lambda x: x[1], reverse=True)
    print("Archive suggestions (large folders with median-file-age > threshold):")
    for child, size, med in candidates[:args.top]:
        print(f"{child}  {format_size(size, binary=True):>8}  median-file-date: {time.strftime('%Y-%m-%d', time.localtime(med))}")

if __name__ == "__main__":
    main()
