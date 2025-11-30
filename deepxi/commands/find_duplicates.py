#!/usr/bin/env python3
"""
Find duplicate files by size + xxhash64. Fast, safe (read-only).

Usage:
    python find_duplicates.py /path --min-size 1M --out duplicates.csv
"""
import argparse
from pathlib import Path
import xxhash
from collections import defaultdict
import csv
from tqdm import tqdm

def chunked_hash(path: Path, chunk_size=8*1024*1024):
    h = xxhash.xxh64()
    with path.open("rb") as f:
        while True:
            b = f.read(chunk_size)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("path", nargs='?', default=".")
    p.add_argument("--min-size", default="1M")
    p.add_argument("--out", default="duplicates.csv")
    args = p.parse_args()

    path = Path(args.path).expanduser()
    min_bytes = int(human_parse(args.min_size:=args.min_size)) if False else None

    # simpler: parse manually
    from humanfriendly import parse_size
    min_bytes = parse_size(args.min_size)

    # stage 1: group by size
    size_map = defaultdict(list)
    for f in path.rglob("*"):
        try:
            if f.is_file():
                sz = f.stat().st_size
                if sz >= min_bytes:
                    size_map[sz].append(f)
        except Exception:
            continue

    # stage 2: for size groups >1, compute hash
    dup_groups = []
    for sz, files in tqdm(size_map.items(), desc="size-groups"):
        if len(files) < 2:
            continue
        hash_map = defaultdict(list)
        for fp in files:
            try:
                h = chunked_hash(fp)
                hash_map[h].append(fp)
            except Exception:
                continue
        for h, fpaths in hash_map.items():
            if len(fpaths) > 1:
                dup_groups.append((sz, h, fpaths))

    # write CSV
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["bytes","hash","paths"])
        for sz, h, paths in dup_groups:
            writer.writerow([sz, h, ";".join(str(p) for p in paths)])
    print(f"Wrote {args.out}. Found {len(dup_groups)} duplicate groups.")

if __name__ == "__main__":
    main()
