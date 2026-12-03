# Pandata media (Instagram @haya___data)

Always push to `main`, and push the same commit to `media` (Buffer links use it):
`git push origin HEAD:main HEAD:media`

## Not published yet
| Folder | Contents |
|---|---|
| `buffer/schedule/` | New content only: `stories/`, `reels/`, `carousels/`, `queue.md` |

## History (published)
| Folder | Contents |
|---|---|
| `stories/` | Published stories |
| `reels/` | Published reels and covers |
| `carousels/` | Published carousels |

`PUBLISHED.md` lists publish dates. After publishing, move the item with `scripts/archive_published.py`.

## Everything else
| Folder | Contents |
|---|---|
| `higgsfield/`, `elevenlabs/` | Clips, images, narration |
| `profile/` | Highlight covers |
| `archive/` | `unverified/` (no publish record), `not-published/`, `old-versions/` |
| `scripts/`, `team/` | Tools, collaborator guide |

- File names: English, lowercase, hyphens, describing the content.
- Documentation is in English; published content is in Hebrew.
- `RENAMES.md`: first renaming (old to new).
