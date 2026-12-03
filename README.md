# Pandata (Instagram @haya___data)

A Hebrew account that explains data in simple terms, with the panda mascot Pandata.
Goals: make data concrete and easy, help with job interviews, become a data knowledge hub.

## Flow
```mermaid
flowchart LR
  I[Idea] --> S[Script] --> M[Materials<br/>Higgsfield, ElevenLabs] --> B[Build<br/>scripts/] --> Q[schedule/ + queue.md]
  Q -->|owner schedules| BF[Buffer] -->|publishes| IG[Instagram]
  IG -->|archive script| H[history/]
  IG --> R[Weekly report] --> I
  N[Nightly check 23:07] --> BF
```
Content creation and the team queue are manual. A nightly task checks Buffer and fills free slots from the owner's project queue (it does not read `schedule/queue.md`). A weekly report runs on Sunday.

## Folders
| Folder | Contents |
|---|---|
| `schedule/` | New, unpublished content: reels, carousels, posts, stories |
| `history/` | Published content, same layout, with `PUBLISHED.md` |
| `materials/` | `higgsfield/` (images, videos), `elevenlabs/`, `brand/` |
| `scripts/` | Build and archive tools |
| `skills/` | Claude skills to install (ZIP), see `skills/README.md` |
| `כניסת שותף חדש לפרויקט/` | Onboarding guide for a new partner (Hebrew) |
| `team/` | Collaborator guide, content ideas, missing files |
| `archive/` | Unverified, unpublished and old versions |

## Rules
- Push to `main` and the same commit to `media` (Buffer links use it): `git push origin HEAD:main HEAD:media`
- File names: English, lowercase, hyphens, describing the content.
- Documentation in English; published content in Hebrew.
- The repo is public: no passwords or private details.
