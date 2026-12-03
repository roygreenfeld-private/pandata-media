#!/usr/bin/env python3
"""Move published items from schedule/ to history/.
Usage (from the repo root): python3 scripts/archive_published.py schedule/<path> [...]"""
import os, subprocess, sys

KINDS = ('reels', 'carousels', 'posts', 'stories')

for src in sys.argv[1:]:
    parts = os.path.normpath(src).split(os.sep)
    if len(parts) < 3 or parts[0] != 'schedule' or parts[1] not in KINDS:
        sys.exit(f'not a schedule item: {src}')
    dst = os.path.join('history', *parts[1:])
    if os.path.exists(dst):
        sys.exit(f'already exists: {dst}')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(['git', 'mv', src, dst], check=True)
    print(f'{src} -> {dst}')
