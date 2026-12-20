import asyncio, pathlib
from playwright.async_api import async_playwright
CSS=open('css.txt').read()
N=6
def top(tag,n,col):
    d=''.join(f'<i class="{"on" if i==n else ""}"></i>' for i in range(N))
    return f'<div class="top"><div class="tag {col}">{tag}</div><div class="dots">{d}</div></div>'
foot='<div class="foot"><span></span><span class="h">haya___data</span></div>'
def photo(f,left,top,w,rot=0):
    return f'<img src="{f}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;border-radius:36px;border:6px solid #ffffffee;box-shadow:0 24px 50px #000a;transform:rotate({rot}deg)">'
def card(top,col,txt,h=150,fs=40):
    return f'<div class="card" style="top:{top}px;height:{h}px;border-color:{col};font-size:{fs}px;left:auto;width:520px;padding:0 30px;gap:20px"><span class="dot" style="background:{col};width:40px;height:40px"></span><span>{txt}</span></div>'
def h1(t,fs=100): return f'<h1 style="top:120px;font-size:{fs}px">{t}</h1>'
E=lambda s:f"<span class='en'>{s}</span>"
s1=f'''<body class="bg1">{top("שאלה מראיון • Meta",0,"g")}
{h1('הצפיות ירדו<br>ב־<span class="en g">10%</span><br>מה עושים?',108)}
{photo("t_shock.png",60,500,480,-2)}
<div style="position:absolute;right:50px;top:620px;width:400px;font-size:52px;font-weight:800;color:#05211f;background:#ffd77a;border-radius:28px;padding:22px 30px;transform:rotate(2deg);line-height:1.2">ככה חושבים בראיון</div>
<div style="position:absolute;right:70px;bottom:50px;font-size:36px;font-weight:700;color:#ffd77a">← החליקו</div>
</body>'''
s2=f'''<body class="bg2">{top("הטעות הנפוצה",1,"y")}
{h1('מתחילים<br><span class="r">לנחש</span>')}
{photo("t_serious.png",40,440,430,-2)}
{card(440,"#ff7b6e","חג?")}
{card(615,"#ff7b6e","באג בגרסה חדשה?")}
{card(790,"#ff7b6e","פחות משתמשים?")}
<div style="position:absolute;right:70px;top:990px;width:520px;text-align:center;font-size:44px;font-weight:900;color:#05211f;background:#ffd77a;border-radius:40px;padding:22px 20px;line-height:1.2">ניחוש הוא לא תשובה</div>
{foot}</body>'''
s3=f'''<body class="bg3">{top("שלב 1",2,"g")}
{h1('קודם: המספר<br><span class="g">אמיתי?</span>')}
{photo("t_lock.png",40,440,430,-2)}
{card(440,"#7bebb0",f"ה־{E('pipeline')} רץ בלי תקלות?",150,38)}
{card(615,"#ffd77a","יש נתונים חסרים בלוגים?",150,38)}
{card(790,"#9dc8ff","הגדרת המדד השתנתה?",150,38)}
<div style="position:absolute;right:70px;top:990px;width:520px;text-align:center;font-size:40px;font-weight:900;color:#05211f;background:#7bebb0;border-radius:40px;padding:22px 20px;line-height:1.2">ירידה בגלל תקלה היא לא ירידה אמיתית</div>
{foot}</body>'''
s4=f'''<body class="bg2">{top("שלב 2",3,"y")}
{h1('פרקו את<br><span class="y">הירידה</span>')}
{photo("t_point.png",40,440,430,-2)}
{card(440,"#7bebb0","פלטפורמה: iOS מול Android",140,36)}
{card(600,"#ffd77a","מדינה",140,40)}
{card(760,"#9dc8ff","גרסת אפליקציה",140,40)}
{card(920,"#ff9d6e","משתמשים חדשים מול ותיקים",140,36)}
{foot}</body>'''
s5=f'''<body class="bg3">{top("שלב 3",4,"b")}
{h1('השוו<br><span class="b">בזמן</span>')}
{photo("t_type.png",40,440,430,2)}
{card(440,"#7bebb0","אותו יום בשבוע שעבר",150,38)}
{card(615,"#ffd77a","אותו תאריך בשנה שעברה",150,38)}
{card(790,"#9dc8ff","ירידה הדרגתית או חדה?",150,38)}
<div style="position:absolute;right:70px;top:990px;width:520px;text-align:center;font-size:40px;font-weight:900;color:#05211f;background:#9dc8ff;border-radius:40px;padding:22px 20px;line-height:1.2">ורק עכשיו מעלים השערות</div>
{foot}</body>'''
s6=f'''<body class="bg1">{top("לסיכום",5,"y")}
{h1('קודם מוודאים<br><span class="y">שהמספר נכון</span>',92)}
{photo("t_smile.png",40,440,430,-2)}
{card(440,"#7bebb0","<b>1</b> &nbsp;האם הנתון אמיתי",130,38)}
{card(590,"#ffd77a","<b>2</b> &nbsp;איפה בדיוק הירידה",130,38)}
{card(740,"#9dc8ff","<b>3</b> &nbsp;איך זה משתווה לעבר",130,38)}
<div style="position:absolute;right:70px;top:1000px;width:520px;text-align:center;font-size:38px;line-height:1.25;font-weight:900;color:#05211f;background:#7bebb0;border-radius:40px;padding:22px 20px">שמרו 📌 ושלחו<br>לחבר שמתכונן</div>
{foot}</body>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--disable-gpu']); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,s in enumerate([s1,s2,s3,s4,s5,s6],1):
            pathlib.Path(f's{i}.html').write_text(f'<html><head><meta charset=utf-8><style>{CSS}</style></head>{s}</html>')
            await pg.goto(f'file:///home/claude/meta/s{i}.html'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{i}.png')
        await b.close()
asyncio.run(main())
