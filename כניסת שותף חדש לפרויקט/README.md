# מדריך כניסה לפרויקט הידעת

2026-12-03 · Roy Greenfeld

עותק של [המדריך ב-Claude](https://claude.ai/artifact/UkGXEaapovSsGWKsgYhMe2) מ-2026-12-03. שינויים במסמך לא מתעדכנים כאן אוטומטית.

## אופיר, ברוך הבא

הפרויקט של אופיר ורועי. קודם כל המטרה היא ליהנות ממנו, בלי לחץ, וההצלחה משותפת.

״הידעת״ הוא עמוד אינסטגרם שמסביר דאטה בעברית, עם הפנדה Pandata. המטרות: להנגיש דאטה, לעזור בראיונות עבודה ולהיות מרכז ידע.

| מה | איפה |
|---|---|
| החשבון באינסטגרם | [@haya___data](https://www.instagram.com/haya___data/) |
| GitHub: התוכן והחומרים | [pandata-media](https://github.com/roygreenfeld-private/pandata-media) |
| מסמך האפיון | הלשונית ״מסמך אפיון״ במסמך ב-Claude |

## על מה כדאי לעבור

| על מה עוברים | איפה זה נמצא | מה זה נותן |
|---|---|---|
| מסמך האפיון | כאן, בלשונית ״מסמך אפיון״ בצד | התמונה הגדולה: מטרה, שרשרת העבודה והאוטומציה |
| העמוד שלנו | [אינסטגרם](https://www.instagram.com/haya___data/) | הטון, העיצוב ואיך נראה תוכן גמור |
| מה כבר פורסם | GitHub, תיקיית [history](https://github.com/roygreenfeld-private/pandata-media/tree/main/history) | כדי לא לחזור על נושאים |
| מה מחכה לפרסום | GitHub, תיקיית [schedule](https://github.com/roygreenfeld-private/pandata-media/tree/main/schedule) | מה כבר מוכן. את התור ממלא רועי |
| תמונות, קליפים וקריינות | GitHub, תיקיית [materials](https://github.com/roygreenfeld-private/pandata-media/tree/main/materials) | חומרים מוכנים לשימוש, בלי לבזבז קרדיטים |
| חשבונות למעקב | בהמשך הדף, ״חשבונות למעקב״ | דוגמאות לאיך מסבירים |

## איך זה עובד

אופיר מכין תוכן ומעלה אותו ל-GitHub. רועי מוסיף לתור, מתזמן ב-Buffer ומפרסם. אופיר לא מתחבר ל-Buffer, ומחבר רק חשבונות Higgsfield ו-ElevenLabs משלו, ואת GitHub.

```mermaid
flowchart TD
  A["1. אופיר מכין תוכן: סטורי, רילס או קרוסלה"] --> B["2. אופיר מעלה ל-GitHub דרך Claude, לתיקיית schedule/"] --> C["3. רועי בודק, מוסיף לתור ומתזמן ב-Buffer"] --> D["4. Buffer מפרסם באינסטגרם: 09:30, 13:00, 21:00"] --> E["5. בלילה: הקובץ עובר ל-history/ רק אם הפרסום הצליח, ויש גם דוח שבועי"]
```

## הכלים שלנו

| כלי | מה הוא עושה | יכולות | איך מנצלים אותו |
|---|---|---|---|
| Claude | מתכנן, כותב ובודק יחד איתנו | תסריטים, כיתובים, קוד, בדיקת עובדות, הפעלת כלים אחרים דרך MCP | מצרפים רפרנס, מבקשים בקשה ברורה, ושומרים את כללי התוכן ב-Project |
| GitHub | שומר את התוכן והחומרים | תיקיות, היסטוריית שינויים, שחזור גרסה, שיתוף | בודקים ב-history וב-materials לפני שמכינים משהו חדש. הריפו ציבורי: בלי סיסמאות או פרטים אישיים |
| Higgsfield | יוצר תמונות ווידאו | הרבה מודלים, שמירה על דמות לפי רפרנס, הנפשת תמונה, סנכרון שפתיים | משתמשים בחומרים קיימים, מנסים ב-720p ו-5 שניות, ושומרים כל פרומפט שעבד |
| ElevenLabs | מקריין את הטקסט | דיבור מטקסט בעברית, תמלול, עיצוב קולות | מאשרים את הטקסט לפני שמייצרים, ומתקנים רק את המשפט הבעייתי |
| Buffer (רק רועי) | מתזמן ומפרסם באינסטגרם | תור פרסום, תזמון, נתוני ביצועים | בתוכנית החינמית עד 10 פוסטים מתוזמנים, אז מתזמנים כמה ימים קדימה |

## עבודה עם Claude

המדריך מניח שיש לאופיר חשבון Claude בתשלום.

- כדאי לצרף לשיחה רפרנס איכותי: [דף הדמות של Pandata](https://github.com/roygreenfeld-private/pandata-media/blob/main/materials/brand/pandata_character_sheet.jpg) ([קישור ישיר לתמונה](https://raw.githubusercontent.com/roygreenfeld-private/pandata-media/media/materials/brand/pandata_character_sheet.jpg)), דוגמה לפוסט שאהבנו וחומר לימוד על הנושא. ככל שהרפרנס טוב יותר, התוצאה קרובה יותר לסגנון שלנו.

**חיבור MCP (להיגספילד ול-ElevenLabs):**

1. ב-Claude נכנסים ל-Settings ואז ל-Connectors.
2. לוחצים Add custom connector.
3. נותנים שם ומדביקים את כתובת ה-MCP שאופיר מעתיק מהחשבון שלו באותו כלי (לא ל-GitHub, שמתחבר דרך claude.ai/code).
4. לוחצים Connect ומתחברים עם החשבון של אופיר.
5. בשיחה חדשה בודקים שהחיבור פעיל.

**איזה מודל ואיזו עוצמה (Effort) בכל שלב** (ההמלצה שלנו להתחלה):

המטרה: שיהיו לאופיר מספיק טוקנים לכל העבודה, לכן לא משתמשים במודל או בעוצמה חזקים יותר ממה שהמשימה צריכה.

| שלב בפרויקט | חיבור | מודל | עוצמה |
|---|---|---|---|
| רעיונות ובדיקה מה כבר פורסם | GitHub | Haiku | Low |
| כתיבת תסריט וכיתוב | בלי | Sonnet | Medium |
| בדיקת עובדות וקוד | בלי | Sonnet | Medium |
| כתיבת פרומפט לתמונה או וידאו | בלי | Sonnet | Low |
| יצירת תמונה או וידאו | Higgsfield MCP | Sonnet | Medium |
| יצירת קריינות | ElevenLabs MCP | Sonnet | Medium |
| הרכבת רילס: חיתוך, כתוביות ואודיו | GitHub (scripts) | Sonnet | Medium |
| עיצוב סטורי, פוסט או קרוסלה | GitHub (scripts) | Sonnet | Medium |
| דחיפה לתיקייה המתאימה | GitHub | Haiku | Low |
| פתרון תקלה | לפי התקלה | Sonnet | Medium |
| משימה מתוזמנת (טיוטות תסריט) | GitHub | Sonnet | Medium |

במשימות של יצירה ועריכה המינימום הוא Sonnet בעוצמה Medium. כתיבת פרומפט בלבד נשארת ב-Low.

את המודל והעוצמה [בוחרים בתפריט ליד כפתור השליחה](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings). מתחילים נמוך. אם התוצאה לא מספיק טובה, מעלים קודם את העוצמה ואז מודל, ו-Opus שומרים לתקלה שלא נפתרה.

**סקילים שכדאי להתקין** (לעיצוב ולתוכן):

חמשת הראשונים נמצאים ב-GitHub, בתיקיית [skills](https://github.com/roygreenfeld-private/pandata-media/tree/main/skills): מורידים את קובץ ה-ZIP ומעלים אותו ב-Claude.

| סקיל | מה הוא עושה | מאיפה |
|---|---|---|
| pandata-data-concepts-explainer | כותב טקסט לסטורי שמסביר מושג דאטה למתחילים: הגדרה ודוגמה בכל שלב | skills ב-GitHub |
| ui-ux-pro-max | מציע סגנון, פלטת צבעים, פונטים ופריסה, ובודק נגישות | skills ב-GitHub |
| ui-styling | בונה עיצוב ממשקים (shadcn/ui, Tailwind) ופוסטרים | skills ב-GitHub |
| design | מכין לוגו, באנרים, אייקונים, תמונות לרשתות ושקפים | skills ב-GitHub |
| design-system | מגדיר צבעים, פונטים ורווחים קבועים כדי שכל התוצרים ייראו אחיד | skills ב-GitHub |
| frontend-design | נותן כיוון עיצובי שלא נראה תבניתי | Browse skills, או מרועי |
| design-review | מבקר עיצוב לפני שמעלים | Browse skills, או מרועי |

**איך מתקינים** ([מדריך רשמי](https://support.claude.com/en/articles/12512180-use-skills-in-claude)): ב-Customize ואז Skills לוחצים על +, ובוחרים Browse skills או Upload a skill (קובץ ZIP). צריך שהרצת קוד תהיה מופעלת בהגדרות. מתקינים רק ממקור שסומכים עליו, כי סקיל הוא הוראות ש-Claude מבצע. בעיצוב שומרים על הסגנון שלנו: דף הדמות והסקריפטים שבריפו.

## GitHub

```mermaid
flowchart TD
  A["אופיר: מצרף קובץ מוכן"] --> B["Claude Code: שם בתיקייה ודוחף"] --> C["GitHub: main וגם media"] --> D["רועי: מוסיף לתור"]
```

1. אופיר מאשר את ההזמנה לריפו.
2. נכנסים ל-[claude.ai/code](https://claude.ai/code), מחברים את GitHub ובוחרים את pandata-media.
3. מצרפים את הקובץ המוכן ואומרים ל-Claude: ״תדחוף את זה ל-GitHub לתיקייה המתאימה, ל-main ול-media״.
4. מעדכנים את רועי, והוא מוסיף לתור.

| סוג | לאן | מה בתוכה |
|---|---|---|
| סטורי | `schedule/stories/<topic>/` | JPG בגודל ‎1080×1920 |
| רילס | `schedule/reels/<name>/` | `video.mp4` ביחס 9:16, `cover.jpg`, `caption.md` |
| קרוסלה | `schedule/carousels/<name>/` | קובצי הקרוסלה וכיתוב |
| פוסט | `schedule/posts/<name>/` | קובץ הפוסט וכיתוב |

לא מוחקים ולא משנים שם לקבצים קיימים. 

## Higgsfield (תמונות ווידאו)

```mermaid
flowchart TD
  A["אופיר: בקשה ותמונת רפרנס"] --> B["Claude: פרומפט, דרך MCP"] --> C["Higgsfield: תמונה או וידאו"] --> D["אופיר: בודק ומאשר"]
```

**3 ימי Unlimited:** משתמשים חדשים שזכאים לזה מקבלים מ-Higgsfield [ניסיון של 3 ימים עם Unlimited](https://higgsfield.ai/blog/seedance-unlimited) דרך חיבור ה-MCP ב-Claude. צריך [כרטיס אשראי, והמנוי מתחדש אוטומטית בתשלום](https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP), לכן מבטלים את החידוש לפני שהניסיון נגמר. בודקים את התנאים והמחיר במסך ההרשמה.

**רשימת משימות (מומלץ):** לפני שמפעילים את הניסיון מכינים עם Claude רשימה, כדי לנצל את כל 3 הימים.

- לכל משימה: תסריט מאושר, תמונת רפרנס, פרומפט וסטטוס.
- Claude מעדכן את הסטטוס אחרי כל יצירה ומגיש את המשימה הבאה, כך ש-Higgsfield לא נשאר בלי עבודה.

**תור בשרת:** יצירות Unlimited נכנסות [לתור בשרת](https://higgsfield.ai/blog/new-unlimited-more-models), ורצים בכל פעם רק תמונה אחת, וידאו אחד ואודיו אחד. סרטון יכול לקחת זמן, לכן לא שולחים אותו שוב; מחכים ובינתיים מכינים את המשימה הבאה.

**אחרי הניסיון, או אם אין זכאות:** מתחילים מהחומרים שבתיקיית materials. יצירה דרך MCP מורידה קרדיטים, ולכן יצירות חינם או Unlimited, אם יש בתוכנית, מנצלים באתר higgsfield.ai. משדרגים רק כשיש תסריט מאושר.

| משימה | מודל | עלות משוערת |
|---|---|---|
| תמונה של Pandata | Nano Banana Pro או GPT Image | בערך 2 קרדיטים |
| וידאו בסיסי | Kling 3.0, ‏720p, ‏5 שניות | בערך 10 |
| וידאו ששומר טוב על הדמות | Seedance 2.0, ‏720p, ‏5 שניות | בערך 22 |

- מצרפים תמיד את תמונת Pandata כרפרנס ([קישור לתמונה](https://raw.githubusercontent.com/roygreenfeld-private/pandata-media/media/materials/brand/pandata_character_sheet.jpg)), ופותחים את הפרומפט ב-"Same panda character from the image".
- שוט אחד לכל קליפ, פה סגור, בלי טקסט ובלי דיבור.

**למה Pandata לא מדבר ולא מזיז את הפה:** הקריינות נוצרת בנפרד ב-ElevenLabs ומולבשת על הווידאו. פה שמודל הווידאו מזיז לא יתאים למילים בעברית וייראה כמו דיבוב גרוע. סנכרון שפתיים אמיתי הוא שלב נפרד שעולה עוד קרדיטים.

## ElevenLabs (קריינות)

```mermaid
flowchart TD
  A["אופיר: מאשר את הטקסט"] --> B["Claude: שולח דרך MCP"] --> C["ElevenLabs: קריינות בקול Nimrod"] --> D["אופיר: מאזין ומתקן"]
```

- הקול שלנו: **Nimrod**, מזהה `ZiofZHcEBTn5sRySe5h8`, מודל `eleven_v4`.
- בתוכנית החינמית יש כ-10,000 קרדיטים בחודש, בלי רישיון מסחרי, ועם חובת קרדיט ל-ElevenLabs בפרסום.
- בודקים כל מילה לפני שמייצרים, ומייצרים טייק אחד.
- את שם הדמות כותבים באנגלית: Pandata בפרומט מכיוון שלא הוגה אותה כמו שצריך
- מילה שיוצאת לא נכון: מוסיפים ניקוד חלקי.

## בעיות שיכולות להיות

| בעיה | פתרון |
|---|---|
| טקסט לא תקין בתמונה או בווידאו | לא מבקשים טקסט מהמודל; מוסיפים אותו בעריכה |
| מילה שנשמעת לא נכון בקריינות | ניקוד חלקי או ניסוח אחר,מתקנים רק אותה ואז מבקשים מהקלוד להחליף את הקטע הזה בהקלטה שהכנת כבר. |
| רחשים או קול חלש | לא מדביקים קטע שקט או שער בסוף; מנרמלים ל-‎-14 עד ‎-16 LUFS |
| נגמרו קרדיטים או טוקנים | עוצרים, מעדכנים את רועי, ולא מחליפים קול,פותחים חשבון חדש עם מייל חדש  |
| ה-connector לא מגיב | מנתקים, מחברים מחדש ופותחים שיחה חדשה |
| הדחיפה ל-GitHub נכשלת | לבקש מרועי לבדוק הרשאה ו-Claude GitHub App בריפו |

דוגמה: קריינות עם מילה משובשת מתקנים בניקוד של אותה מילה, לפני שמרכיבים את הרילס.

## דגשים בסיום עבודה

| תוצר | לבדוק לפני שמעלים |
|---|---|
| רילס | 9:16-קריטי כדי שיהיה בגודל מתאים לאינסטגרם, כתוביות מלאות ונכונות, קול נקי, כיתוב, תמונת תצוגה מתוך הרילס, בלי שער בסוף ובלי מספר פרק |
| סטורי | ‎1080×1920, תווית ״הידעת? • נושא״, קוד שנבדק, טקסט קריא בטלפון |
| פוסט | רעיון אחד, כותרת שמבינים ב-3 שניות, כיתוב |
| קרוסלה | 1080×1350, שער ברור, סדר שקפים הגיוני, שקף סיום, כיתוב |

בכל תוצר: העובדות נבדקו, הנושא לא עלה כבר, והעברית נקראה פעם אחרונה.

## חשבונות למעקב

עוקבים כדי ללמוד איך מסבירים: פתיחה, קצב ודוגמה. לא מעתיקים תוכן.

| חשבון | איך הוא מתאר את עצמו |
|---|---|
| [datasciencebrain](https://www.instagram.com/datasciencebrain/) | Data Science & Gen AI |
| [jessramosdata](https://www.instagram.com/jessramosdata/) | Tech, AI & Data |
| [askdatadawn](https://www.instagram.com/askdatadawn/) | Data Science & AI |
| [eczachly](https://www.instagram.com/eczachly/) | Zach Wilson, DataExpert.io |
| [loresowhat](https://www.instagram.com/loresowhat/) | Data Analytics |
| [elevatedecodes](https://www.instagram.com/elevatedecodes/) | Data, AI & Cloud |
| [data.analysis2026](https://www.instagram.com/data.analysis2026/) | Data Analysis |
| [data_stuff.py](https://www.instagram.com/data_stuff.py/) | Data Stuff in a Minute |
| [dataengineerwiki](https://www.instagram.com/dataengineerwiki/) | Databricks Data Engineer |
| [quietlywrong.data](https://www.instagram.com/quietlywrong.data/) | Data Engineering |

## מעבר לאוטומציה משלך

המטרה: להעביר את העבודה שclaude ייבנה את העבודה שחוזרת על עצמה, שלב אחרי שלב. 

| שלב | מה עושים | מה מבקשים מ-Claude | מוכן להמשך כש- |
|---|---|---|---|
| 1. ידני | מכינים תוצר יחד | ״תרשום מה עשינו ומה תיקנתי״ | 5 תוצרים אושרו |
| 2. שומרים | קובץ אחד עם פרומפטים, דוגמאות וצ'קליסט | ״תסכם את מה שעבד לקובץ הנחיות״ | אין צורך להסביר מחדש |
| 3. Project | הקובץ והרפרנסים ב-Project אחד | ״תכין סטורי לפי ההנחיות״ | הטיוטה הראשונה טובה |
| 4. Skill | התהליך של כל תוצר נשמר כ-skill | ״תהפוך את מה שעשינו ל-skill״ | תוצר יוצא מבקשה אחת |
| 5. משימה מתוזמנת | טיוטות תסריט פעם בשבוע, בלי קרדיטים | ״כל יום ראשון תכין 3 תסריטים ותחכה לאישור״ | כמעט אין תיקונים |
| 6. הפקה ודחיפה | אחרי אישור התסריט Claude מפיק ודוחף ל-GitHub | ״מאושר, תפיק ותדחוף ל-schedule״ | רועי מתזמן בלי להחזיר לתיקון |

**איך יוצרים משימה מתוזמנת ב-Claude** ([מדריך רשמי](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)):

1. בסרגל הצד לוחצים Scheduled, או נכנסים ל-[claude.ai/scheduled-task](https://claude.ai/scheduled-task).
2. לוחצים New task.
3. בוחרים Create with Claude, עונים על השאלות ולוחצים Schedule. אפשר גם Set up manually: שם, פרומפט, מצב אישור, תדירות ומודל, ואז Save.
4. כותבים פרומפט שעומד בפני עצמו, למשל: ״עבור על history בריפו pandata-media, הצע 3 תסריטים לנושאים שלא עלו, וחכה לאישור שלי״.

משימה מתוזמנת משמשת לרעיונות, תסריטים ומעקב. יצירות ב-Higgsfield וב-ElevenLabs מפעילים ידנית, אחרי אישור.


