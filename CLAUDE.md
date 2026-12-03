# Pandata media repo (Instagram @haya___data)

Hebrew Instagram account that explains data with the panda mascot Pandata (פנדאטה). Repo documentation is written in English; published content is in Hebrew. Always push to `main` (owner's rule), and push the same commit to `media`: Buffer and the nightly task use `media` links.
`git push origin HEAD:main HEAD:media`
Raw URL for any file: `https://raw.githubusercontent.com/roygreenfeld-private/pandata-media/media/<path>`

## Setup in a fresh session
```bash
git clone --depth 1 -b media https://github.com/roygreenfeld-private/pandata-media /home/claude/pandata-media
cp /home/claude/pandata-media/scripts/* /home/claude/
cp /home/claude/pandata-media/higgsfield/images/* /home/claude/
mkdir -p /home/claude/ig/stories && cp /home/claude/pandata-media/higgsfield/images/pandata_curious_9x16.jpg /home/claude/ig/
cd /home/claude
```
The tools expect to run from /home/claude (font path /home/claude/rubik.ttf).

## Layout
See `README.md`; old-to-new names in `RENAMES.md`. Names: English, lowercase, hyphens, describing the content.
- `posts/` feed posts and carousels. `stories/<topic>/` story images 1080x1920; `stories/highlight-covers/`.
- `reels/` final reels and `reels/covers/`. Everything in `reels/old-do-not-upload/` (and any `*_c.mp4`) is broken: never schedule.
- `higgsfield/clips/`, `higgsfield/images/` Pandata assets. `elevenlabs/` narration. `buffer/schedule/` everything waiting to be published (stories, reels, carousels, `queue.md`); after publishing run `scripts/archive_published.py`.
- `scripts/`:
  - `stories2.py` → `make2(src, out, tag, title_lines, body_lines, code_lines, footer, dark_bg, chips)` builds a story.
  - `ig.py` → `cover(src, crop_box, title_lines, number, out)` builds a reel cover.
  - `reelkit.py spec.json` builds a reel (intro clip → graphics with captions → outro clip). Do not use `add_cover`: it converts the narration to 8-bit and adds noise.
  - `titles.py` fonts/colors; `captions.py` speech timing.

## Content rules (from the account owner)
- Hebrew, short, flowing, correct. Technical terms in English letters (SQL, pipeline, Airflow).
- Stories: technical tips with real code (SQL, Excel, Python, Pandas) and tool concepts (Airflow, Spark, Warehouse/Lake, dbt, APIs). Tool-name chips under the card. No logos. No statistics topics, no shallow trivia.
- Reels: the topic fills the screen; Pandata appears only at the start, the end, and maybe one short reaction. Full captions of the whole narration, style B (white text, dark-teal outline, Rubik). Real Hebrew tables/code/graphs.
- Narration: ElevenLabs, voice Nimrod `ZiofZHcEBTn5sRySe5h8`, model `eleven_v4`, generations_count 1. Write the mascot name as "Pandata" in English letters. Check every word before generating; credits are limited. If credits run out, stop and tell the owner.
- Seedance prompts: never "jumps/hops/pops in from below" (content filter); use "walks in from the side". Mouth closed, no text, no dialogue.
- Every reel needs a caption and a `thumbnailOffset`: a frame from inside the reel, about 30% of its length (milliseconds). No appended cover frame.
- Reel loudness: -14 to -16 LUFS, `fltp` sample format. Never concatenate audio with `anullsrc`.
- No episode numbers on screen. Story label: `הידעת? • <topic>`.

## Schedules
Collaborators add items to `buffer/schedule/queue.md`. The owner schedules them (the nightly task does not read this file yet); do not schedule from this repo. This repo is public: no passwords, keys or private details.

Cadence: story 09:30, reel 13:00, story 21:00 (Asia/Jerusalem). Buffer free plan: max 10 scheduled posts.
