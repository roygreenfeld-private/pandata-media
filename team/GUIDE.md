# Collaborator guide

"הידעת" (@haya___data) explains data in Hebrew with the panda mascot Pandata.

## First time
1. Accept the repository invitation.
2. `git clone https://github.com/roygreenfeld-private/pandata-media`
3. Work on `main`. With Claude Code, `CLAUDE.md` is read automatically.
4. Read `team/CONTENT.md`.

## Upload content
1. `git pull`
2. Put the file in `schedule/`: `stories/<topic>/` (1080x1920 JPG), `reels/<name>/` (video.mp4, 9:16, plus cover.jpg and caption.md), `carousels/<name>/` or `posts/<name>/`.
3. Add a line to `schedule/queue.md`.
4. `git add`, `git commit`, `git push origin HEAD:main HEAD:media`.
5. Tell the owner. He schedules it in Buffer. **The queue is not read automatically.**

## Before pushing
- [ ] Facts and code checked against a source.
- [ ] Reel: caption, thumbnailOffset, loudness -14 to -16 LUFS.
- [ ] English file name describing the content, with hyphens, no `_c` suffix.
- [ ] No passwords or private details (the repo is public).

## Don't
- Don't rename or delete existing files; Buffer may link to them.
- Files over 25MB can't be uploaded through the GitHub website; use git (up to 100MB).

## Tools
Clips and narration need your own Higgsfield and ElevenLabs accounts. Ready assets are in `materials/`.
