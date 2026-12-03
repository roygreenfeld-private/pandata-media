# Schedule: everything waiting to be published

1. Content creators upload here: `stories/<topic>/`, `reels/` or `carousels/<name>/`.
2. Add one line to `queue.md`.
3. The owner schedules it in Buffer.
4. After it is published, move it to its permanent folder:
   `python3 scripts/archive_published.py buffer/schedule/<path>`

| From | To |
|---|---|
| `schedule/stories/<topic>/` | `stories/<topic>/` |
| `schedule/reels/` | `reels/` |
| `schedule/carousels/<name>/` | `posts/<name>/` |

Moving is manual. Never move a file while Buffer still has a pending post that links to it.
