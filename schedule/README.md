# Schedule: new content that has not been published

`reels/<name>/` (video.mp4, cover.jpg, caption.md, script.md) · `carousels/<name>/` (slides, caption.md) · `posts/<name>/` · `stories/<topic>/<name>.jpg`

1. Upload the item here and add a line to `queue.md`.
2. The owner schedules it in Buffer.
3. After it is published: `python3 scripts/archive_published.py schedule/<path>` and add a line to `history/PUBLISHED.md`.

Never move a file while Buffer still has a pending post that links to it.
