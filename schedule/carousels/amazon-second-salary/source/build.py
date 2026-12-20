"""Build the Instagram carousel from the repository's Pandata assets."""
import asyncio
import html
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
from pathlib import Path

from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
ROOT = OUT.parents[2]
MEDIA = ROOT / "materials/higgsfield"
CSS = (HERE / "css.txt").read_text(encoding="utf-8").replace(
    "__RUBIK__", (ROOT / "scripts/rubik.ttf").as_uri())
SQL = (HERE / "query.sql").read_text(encoding="utf-8").strip()
SALARIES = [("נועה", 20000), ("דן", 20000), ("יעל", 17000), ("אורי", 14000)]
N = 6


def test_sql():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE pay (dept TEXT, salary INTEGER)")
    for amounts, expected in [
        ([pay for name, pay in SALARIES], [(17000,)]),
        ([20000, 20000], []), ([], []), ([18000, 17000, 17000], [(17000,)]),
    ]:
        db.execute("DELETE FROM pay")
        db.executemany("INSERT INTO pay VALUES ('IT', ?)", [(v,) for v in amounts])
        db.execute("INSERT INTO pay VALUES ('IT', NULL), ('Sales', 19500)")
        assert db.execute(SQL).fetchall() == expected
    db.close()


def extract_photos(tmp):
    # Each sheet cell is a full 9:16 image with a small gutter and a filename below it.
    videos = {1: ("reaction_surprised", 3.55), 4: ("outro_typing_bamboo", 1.1),
              6: ("reaction_wave_wink", 2.0)}
    # Sheet number and zero-based column/row, matching the Meta carousel's tiles.
    tiles = {2: (2, 0, 0), 3: (4, 2, 1), 5: (2, 4, 3)}
    for i in range(1, N + 1):
        if i in videos:
            clip, second = videos[i]
            args = ["-ss", str(second), "-i", MEDIA / f"videos/{clip}.mp4"]
        else:
            sheet, col, row = tiles[i]
            args = ["-i", MEDIA / f"sheets/sheet{sheet}.jpg", "-vf",
                    f"crop=296:529:{col*300+2}:{row*567+2}:exact=1"]
        subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-frames:v", "1",
                        "-update", "1", tmp / f"photo{i}.png"], check=True)


def top(tag, n, col):
    dots = "".join(f'<i class="{"on" if i == n else ""}"></i>' for i in range(1, N+1))
    return f'<div class="top"><div class="{col}">{tag}</div><div class="dots">{dots}</div></div>'


def photo(i, left, center, width, rot):
    return (f'<img class="photo" src="photo{i}.png" alt="פנדאטה" '
            f'style="left:{left}px;top:{center}px;width:{width}px;--angle:{rot}deg">')


def card(col, txt):
    return f'<div class="card" style="--accent:var(--{col})">{txt}</div>'


def banner(txt):
    return f'<div class="banner">{txt}</div>'


def en(txt):
    return f'<bdi class="en">{txt}</bdi>'


def cash(value):
    return f'<bdi class="cash">{value:,} ₪</bdi>'


def slide(i, style, tag, color, title, pic, body, size=None):
    foot = '<span></span><span class="h">haya___data</span>'
    if i == 1:
        foot = '<span></span><span class="next">החליקו לפתרון &nbsp;←</span>'
    size = f' style="font-size:{size}px"' if size else ""
    return f"""<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body class="{style}">{top(tag, i, color)}
    <h1{size}>{title}</h1>{photo(i, *pic)}
    <div class="stack">{body}</div><div class="foot">{foot}</div></body></html>"""


def sql_code():
    # Syntax highlighting only. The displayed query is the one tested above.
    def highlight(m):
        token = m.group()
        color = "y" if token in ("'IT'", "1") else ("g" if token == "DISTINCT" else "b")
        return f'<b class="{color}">{token}</b>'
    marked = re.sub(r"[A-Z]+|'IT'|1", highlight, html.escape(SQL, quote=False))
    return f'<pre class="code" dir="ltr">{marked}</pre>'


def slides():
    rows = "".join(
        f'<tr><td>{name}</td><td class="{"y" if pay == 20000 else ""}">{cash(pay)}</td></tr>'
        for name, pay in SALARIES)
    wages = (f'<table><thead><tr><th>שם</th><th>שכר חודשי</th></tr></thead>'
             f'<tbody>{rows}</tbody></table>')
    yield slide(1, "bg1 cover", f'התמחות ב־{en("Data Engineering")}', "g",
                f'שאלת {en("SQL")}<br>מראיון <span class="g">ב־{en("Amazon")}</span>',
                (64, 812, 431, -2),
                f'<div class="byline">דווחה על ידי מועמדים</div>'
                + banner(f'מה השכר<br>השני בגובהו<br>במחלקת {en("IT")}?')
                + '<div class="hook">ומה אם יש תיקו?</div>')

    yield slide(2, "bg2 example", f'נתונים לדוגמה ממחלקת {en("IT")}', "b",
                'שני עובדים חולקים<br><span class="y">את המקום הראשון</span>',
                (71, 804, 358, -2), card("blue", wages)
                + banner(f'מה תחזירו?<br>{cash(20000)} או {cash(17000)}'), 90)

    yield slide(3, "bg3 choice", "שאלה למראיין", "g",
                '״שכר זהה נספר<br><span class="g">פעם אחת או פעמיים?״</span>',
                (71, 804, 358, -2),
                card("yellow", f'השכר בשורה השנייה<span class="value">{cash(20000)}</span>')
                + card("green", f'הסכום השני בגובהו<br>ללא כפילויות<span class="value">{cash(17000)}</span>')
                + banner("נניח שכל סכום נספר<br>פעם אחת בלבד"), 86)

    yield slide(4, "bg2 query", "הפתרון שלנו", "b",
                f'איך מוצאים את השכר<br>השני בגובהו <span class="b">ב־{en("SQL")}?</span>',
                (66, 803, 326, 1.8),
                f'<div class="schema">בטבלה {en("pay")} שבדוגמה שלנו<br>יש שורה אחת לכל עובד.</div>'
                + sql_code(), 86)

    yield slide(5, "bg3 explain", "פירוק השאילתה", "g",
                f'למה קיבלנו<br><span class="g">{cash(17000)}?</span>',
                (71, 804, 358, -2),
                card("green", f'<span class="op">DISTINCT</span>משאיר את הסכום<br>{cash(20000)} פעם אחת.')
                + card("blue", '<span class="op">ORDER BY salary DESC</span>מסדר את הסכומים<br>מהגבוה לנמוך.')
                + card("yellow", f'<span class="op">LIMIT 1 OFFSET 1</span>מדלגים על {cash(20000)}<br>ומקבלים את {cash(17000)}.'))

    yield slide(6, "bg1 closing", "לסיכום", "y",
                'איך מסבירים את זה<br><span class="y">בראיון?</span>',
                (66, 805, 365, -2),
                card("green", f'״אסנן לפי מחלקת {en("IT")} ואמיין את סכומי השכר השונים מהגבוה לנמוך. <strong class="g">אחזיר את הסכום השני.</strong>״')
                + '<div class="aside"><strong class="r">ואם לכולם אותו שכר?</strong><br>אין שכר שני, ולכן השאילתה תחזיר תוצאה ריקה.</div>'
                + banner('שמרו <span class="pin">📌</span> ושלחו<br>לחבר שמתכונן'), 92)


async def render(tmp):
    async with async_playwright() as pw:
        chromium = os.getenv("CHROMIUM_PATH")
        browser = await pw.chromium.launch(executable_path=chromium, args=["--disable-gpu"])
        page = await browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for i, source in enumerate(slides(), 1):
            doc = tmp / f"s{i}.html"
            doc.write_text(source, encoding="utf-8")
            await page.goto(doc.as_uri())
            await page.evaluate("async () => { await document.fonts.ready; await document.images[0].decode() }")
            metrics = await page.evaluate("""() => {
              const rect = s => document.querySelector(s).getBoundingClientRect();
              const title = rect('h1'), photo = rect('.photo'), stack = rect('.stack');
              const blocks = [...document.querySelectorAll('.stack > *')].map(e=>e.getBoundingClientRect());
              const gaps = [title.top-rect('.top').bottom, Math.min(photo.top,blocks[0].top)-title.bottom,
                            Math.min(...blocks.map(b=>b.left))-photo.right,
                            rect('.foot').top-Math.max(photo.bottom,blocks.at(-1).bottom)];
              const overflow = [...document.querySelectorAll('h1, .card, .code, .banner, .byline, .hook, .schema, td')]
                .filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className);
              return {gaps:gaps.map(Math.floor), overflow, font:document.fonts.check('900 80px Rubik')};
            }""")
            print(i, metrics)
            await page.screenshot(path=tmp / f"{i}.png")
            assert metrics["font"] and not metrics["overflow"] and min(metrics["gaps"]) > 0
        await browser.close()
    assert i == N
    for n in range(1, N+1):
        shutil.copyfile(tmp / f"{n}.png", OUT / f"{n}.png")


if __name__ == "__main__":
    test_sql()
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        extract_photos(tmp)
        asyncio.run(render(tmp))
