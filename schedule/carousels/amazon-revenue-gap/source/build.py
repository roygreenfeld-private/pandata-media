"""Build six storytelling stills for Instagram. Run with python source/build.py."""
import asyncio
import os
import shutil
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
ROOT = OUT.parents[2]
CSS = (HERE / "css.txt").read_text(encoding="utf8").replace(
    "__RUBIK__", (ROOT / "scripts/rubik.ttf").as_uri())
# Each tuple is (sheet number, zero-based column, zero-based row).
SHOTS = [(1, 3, 0), (2, 1, 2), (1, 1, 3), (6, 2, 1), (6, 4, 3), (1, 4, 3)]
SAMPLE = [(742, "A", 100), (742, "B", 100), (815, "C", 100)]


def check_case():
    """The dashboard starts from parcel rows. Its flawed total sums order values."""
    orders = {order: 100 for order in range(1, 95001)}
    split = set(range(1001, 6000)) | {742}
    rows = [(order, value) for order, value in orders.items()
            for _ in range(2 if order in split else 1)]
    assert [(o, v) for o, v in rows if o in (742, 815)] == [(o, v) for o, _, v in SAMPLE]
    assert sum(v for _, _, v in SAMPLE) == 300
    assert sum({v for _, _, v in SAMPLE}) == 100
    assert sum({o: v for o, _, v in SAMPLE}.values()) == 200
    by_id = defaultdict(int)
    for order, value in rows:
        by_id[order] += value
    assert by_id.keys() == orders.keys() and len(orders) == 95000 and len(rows) == 100000
    assert sum(by_id.values()) == 10000000 and sum(orders.values()) == 9500000
    differences = {k: v - orders[k] for k, v in by_id.items() if v != orders[k]}
    assert len(differences) == 5000 and set(differences.values()) == {100}
    assert sum(differences.values()) == 500000
    assert dict(rows) == orders  # This fixture repeats identical order totals for each parcel.


def extract_photos(tmp):
    for i, (sheet, col, row) in enumerate(SHOTS, 1):
        src = ROOT / f"materials/higgsfield/sheets/sheet{sheet}.jpg"
        # Keep the entire picture, leaving out only the contact sheet's gutters and filename.
        tile = f"crop=296:529:{300*col+2}:{567*row+2}:exact=1"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-vf", tile,
                        "-frames:v", "1", "-update", "1", tmp / f"photo{i}.png"], check=True)


def frame(n, theme, tag, title, text, end):
    rail = ''.join('<i class="lit"></i>' if i <= n else '<i></i>' for i in range(1, 7))
    return f"""<!doctype html><html dir="rtl" lang="he"><head><meta charset="utf-8">
    <style>{CSS}</style></head><body class="s{n} {theme}">
    <header><span>{tag}</span><span class="handle" dir="ltr">haya___data</span></header>
    <h1>{title}</h1>
    <figure><img alt="פנדאטה" src="photo{n}.png"></figure>
    <main>{text}</main><section>{end}</section>
    <footer>{rail}</footer></body></html>"""


def slides():
    yield frame(1, "jade", 'מתוך שאלות שדווחו על ידי מועמדים',
        'אתם בראיון דאטה<br><span class="company">ב־<bdi>Amazon</bdi></span>',
        """<div class="hook">לאן נעלמו<br><span>חצי מיליון</span><br>דולר?</div>
        <p>שני דוחות מראים<br>הכנסות שונות.<br>למי תאמינו?</p>""",
        'החליקו לשאלה <bdi>←</bdi>')

    yield frame(2, "navy", 'שאלה מראיון <bdi>BI</bdi> ב־<bdi>Amazon</bdi>',
        'המראיין מציג לכם<br><em>שני סכומים</em>',
        """<div class="receipt"><div>הכנסות בדשבורד</div>
        <strong dir="ltr">$10,000,000</strong>
        <hr><div>הכנסות במערכת המקור</div>
        <strong dir="ltr">$9,500,000</strong>
        <div class="delta">הפער <bdi>$500,000</bdi></div></div>""",
        'איך תגלו מה גרם לפער?<br><span>מה תבדקו קודם?</span>')

    yield frame(3, "jade", 'מכאן ממשיכים בתרגיל משלנו',
        'בשני הדוחות מופיעות<br><em>אותן 95,000 הזמנות</em>',
        """<p>שניהם מכסים את אותו חודש, מעודכנים לאותה שעה ומנכים את אותם החזרים.</p>
        <div class="ledger"><table>
        <thead><tr><th></th><th>מקור</th><th>דשבורד</th></tr></thead>
        <tbody><tr><th>הזמנות</th><td>95,000</td><td>95,000</td></tr>
        <tr><th>שורות</th><td>95,000</td><td class="mark">100,000</td></tr></tbody>
        </table></div>""",
        'בדשבורד יש עוד 5,000 שורות.<br><span>מה מייצגת כל שורה?</span>')

    parcels = ''.join(f'<tr><td>{order}</td><td>{parcel}</td><td><bdi>${value}</bdi></td></tr>'
                      for order, parcel, value in SAMPLE)
    yield frame(4, "navy", 'בדיקה של שתי הזמנות לדוגמה',
        'הזמנה אחת נשלחה<br><em>בשתי חבילות</em>',
        f"""<p>אחרי צירוף נתוני המשלוח,<br>כל שורה בדשבורד מייצגת<br>חבילה אחת.</p>
        <div class="ledger"><table class="parcels"><thead>
        <tr><th>הזמנה</th><th>חבילה</th><th>סכום<br>ההזמנה</th></tr>
        </thead><tbody>{parcels}</tbody></table></div>""",
        """כמה הכניסו שתי ההזמנות יחד?
        <div class="answers"><bdi>$100</bdi><bdi>$200</bdi><bdi>$300</bdi></div>""")

    yield frame(5, "jade", 'פתרון הדוגמה',
        'שתי ההזמנות הכניסו<br><em class="answer" dir="ltr">$200</em>',
        """<div class="wrong"><s dir="ltr">$300</s>
        <p>חיבור כל השורות סופר<br>את הזמנה 742 פעמיים.</p></div>
        <div class="wrong"><s dir="ltr">$100</s>
        <p>אם מוחקים סכומים זהים, מאבדים הזמנה שלמה.</p></div>""",
        """סופרים פעם אחת לכל מספר הזמנה
        <div class="sum">הזמנה 742 <bdi>($100)</bdi> <b>+</b> הזמנה 815 <bdi>($100)</bdi></div>""")

    yield frame(6, "navy", 'כך אפשר לענות בראיון',
        'איך מוכיחים שזה מסביר<br><em>את כל הפער?</em>',
        """<p>״השוויתי את הסכומים בשני הדוחות לפי מספר הזמנה.</p>
        <p>מצאתי <strong>5,000 הזמנות</strong> של <bdi>$100</bdi> שהדשבורד ספר פעמיים בגלל פיצול המשלוח.</p>
        <div class="math" dir="ltr">5,000 × $100<br><b>= $500,000</b></div>""",
        """אחרי שספרתי כל הזמנה פעם אחת,<br>שני הדוחות הראו <b>9.5 מיליון דולר.</b>״
        <div class="cta">שמרו <span class="pin">📌</span> ושלחו לחבר שמתכונן</div>""")


async def render(tmp):
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),
                                           args=["--disable-gpu"])
        page = await browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        tests = []
        for i, source in enumerate(slides(), 1):
            doc = tmp / f"s{i}.html"
            doc.write_text(source, encoding="utf8")
            await page.goto(doc.as_uri())
            await page.evaluate("async () => {await document.fonts.ready;await document.images[0].decode()}")
            issues = await page.evaluate("""() => {
                const errors = [];
                const items = [...document.querySelectorAll('header,h1,figure,main,section,footer')];
                const boxes = items.map(el => el.getBoundingClientRect());
                if(!document.fonts.check('900 80px Rubik')) errors.push('Rubik');
                items.forEach((el,i) => {
                    const r=boxes[i];
                    if(r.left<0 || r.top<0 || r.right>1080 || r.bottom>1350)
                        errors.push(el.tagName+' outside canvas');
                    if(el.scrollWidth>el.clientWidth+6) errors.push(el.tagName+' text overflow');
                    for(let j=0;j<i;j++){
                        const q=boxes[j];
                        if(q.left<r.right && q.right>r.left && q.top<r.bottom && q.bottom>r.top)
                           errors.push(el.tagName+' overlaps '+items[j].tagName);
                    }
                });
                return errors;
            }""")
            print(f"Slide {i}", issues or "OK")
            tests.extend(issues)
            await page.screenshot(path=tmp / f"{i}.png")
        await browser.close()
    assert i == len(SHOTS) == 6
    for i in range(1,7):
        shutil.copyfile(tmp / f"{i}.png", OUT / f"{i}.png")
    assert not tests, tests


if __name__ == "__main__":
    check_case()
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        extract_photos(tmp)
        asyncio.run(render(tmp))
