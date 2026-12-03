#!/usr/bin/env python3
"""Move published items from buffer/schedule/ to their permanent folder.
Usage (from the repo root): python3 scripts/archive_published.py buffer/schedule/<path> [...]"""
import os, subprocess, sys

DEST = {'stories': 'stories', 'reels': 'reels', 'carousels': 'carousels'}

for src in sys.argv[1:]:
    parts = os.path.normpath(src).split(os.sep)
    if len(parts) < 4 or parts[:2] != ['buffer', 'schedule'] or parts[2] not in DEST:
        sys.exit(f'not a schedule item: {src}')
    dst = os.path.join(DEST[parts[2]], *parts[3:])
    if os.path.exists(dst):
        sys.exit(f'already exists: {dst}')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(['git', 'mv', src, dst], check=True)
    print(f'{src} -> {dst}')
