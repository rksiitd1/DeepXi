#!/usr/bin/env python3
"""
deepxi.commands.disk_report

Treemap + extension breakdown (visual) — adapted for package use.
Usage:
    python -m deepxi.commands.disk_report /path --top 30 --out reports
    deepxi disk-report /path --top 30 --out reports
"""
import os
import argparse
from pathlib import Path
from collections import defaultdict
import csv
import sys

import pandas as pd
import matplotlib.pyplot as plt
import squarify  # type: ignore

def sizeof_fmt(num: float, suffix: str = "B") -> str:
    for unit in ["", "K", "M", "G", "T", "P"]:
        if abs(num) < 1024.0:
            return f"{num:3.1f}{unit}{suffix}"
        num /= 1024.0
    return f"{num:.1f}E{suffix}"

def scan_path(path: Path, follow_symlinks: bool = False):
    path = path.resolve()
    if not path.exists():
        raise FileNotFoundError(path)

    immediate_sizes = defaultdict(int)
    ext_sizes = defaultdict(int)
    total = 0

    if path.is_file():
        sz = path.stat().st_size
        ext = path.suffix.lower() or "<noext>"
        immediate_sizes[path.name] = sz
        ext_sizes[ext] += sz
        return sz, immediate_sizes, ext_sizes

    for root, dirs, files in os.walk(path, topdown=True, followlinks=follow_symlinks):
        rootp = Path(root)
        try:
            rel = rootp.relative_to(path)
            if len(rel.parts) == 0:
                key = path.name
            else:
                key = rel.parts[0]
        except Exception:
            key = path.name

        for f in files:
            fp = rootp / f
            try:
                sz = fp.stat().st_size
            except Exception:
                continue
            total += sz
            immediate_sizes[key] += sz
            ext = fp.suffix.lower() or "<noext>"
            ext_sizes[ext] += sz

    return total, immediate_sizes, ext_sizes

def write_csv(outdir: Path, total_bytes: int, immediate_sizes: dict) -> Path:
    outdir.mkdir(parents=True, exist_ok=True)
    csv_path = outdir / "disk_folders.csv"
    rows = []
    for name, size in sorted(immediate_sizes.items(), key=lambda x: -x[1]):
        pct = 100.0 * size / total_bytes if total_bytes else 0.0
        rows.append((name, size, sizeof_fmt(size), pct))
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "bytes", "human", "pct_of_total"])
        for name, size, human, pct in rows:
            writer.writerow([name, size, human, f"{pct:.2f}"])
    return csv_path

def plot_treemap(outdir: Path, immediate_sizes: dict, top_n: int, title: str) -> Path:
    outdir.mkdir(parents=True, exist_ok=True)
    items = sorted(immediate_sizes.items(), key=lambda x: -x[1])

    labels, sizes = [], []
    other = 0
    for i, (name, size) in enumerate(items):
        if i < top_n:
            labels.append(f"{name}\n{sizeof_fmt(size)}")
            sizes.append(max(size, 1))
        else:
            other += size

    if other > 0:
        labels.append(f"Other\n{sizeof_fmt(other)}")
        sizes.append(max(other, 1))

    plt.figure(figsize=(12, 8))
    squarify.plot(sizes=sizes, label=labels, alpha=0.8, text_kwargs={"fontsize": 9})
    plt.axis("off")
    plt.title(title)
    out_path = outdir / "treemap.png"
    plt.savefig(out_path, bbox_inches="tight", dpi=150)
    plt.close()
    return out_path

def plot_extensions(outdir: Path, ext_sizes: dict, top_n: int, title: str):
    outdir.mkdir(parents=True, exist_ok=True)
    items = sorted(ext_sizes.items(), key=lambda x: -x[1])[:top_n]
    if not items:
        return None

    exts = [ext for ext, _ in items]
    sizes = [sz for _, sz in items]

    df = pd.DataFrame({"ext": exts, "bytes": sizes})
    df["human"] = df["bytes"].apply(sizeof_fmt)

    plt.figure(figsize=(10, 6))
    plt.barh(range(len(df)), df["bytes"][::-1])
    plt.yticks(range(len(df)), df["ext"][::-1])
    plt.xlabel("Bytes")
    plt.title(title)
    plt.tight_layout()
    out_path = outdir / "extensions.png"
    plt.savefig(out_path, bbox_inches="tight", dpi=150)
    plt.close()
    return out_path

def parse_args():
    p = argparse.ArgumentParser(description="DeepXi disk usage report (treemap + extension breakdown)")
    p.add_argument("path", nargs="?", default=".", help="Path to analyze (default: current directory)")
    p.add_argument("--top", type=int, default=20, help="Top N entries for visualizations")
    p.add_argument("--out", default="deepxi_report", help="Output directory for CSV and images")
    p.add_argument("--follow-symlinks", action="store_true", help="Follow symlinks while scanning")
    return p.parse_args()

def main():
    args = parse_args()
    base = Path(args.path).expanduser()
    outdir = Path(args.out).expanduser()

    print(f"[DeepXi] Scanning: {base}")
    try:
        total, immediate, ext_sizes = scan_path(base, follow_symlinks=args.follow_symlinks)
    except Exception as e:
        print("[DeepXi] Error scanning path:", e)
        sys.exit(1)

    print(f"[DeepXi] Total size: {sizeof_fmt(total)} ({total} bytes)")

    csv_path = write_csv(outdir, total, immediate)
    print(f"[DeepXi] CSV report: {csv_path}")

    treemap_path = plot_treemap(outdir, immediate, top_n=args.top, title=f"Top {args.top} items under {base}")
    print(f"[DeepXi] Treemap: {treemap_path}")

    ext_path = plot_extensions(outdir, ext_sizes, top_n=args.top, title=f"Top {args.top} file extensions under {base}")
    if ext_path:
        print(f"[DeepXi] Extensions chart: {ext_path}")

    print("\n[DeepXi] Top folders:")
    for i, (name, size) in enumerate(sorted(immediate.items(), key=lambda x: -x[1])[:10], start=1):
        print(f"  {i}. {name} — {sizeof_fmt(size)}")
    print("\n[DeepXi] Done. Open the images in the output folder for visual analysis.")

if __name__ == "__main__":
    main()
