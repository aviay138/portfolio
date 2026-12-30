"""בונה את /ikvot מתוך הטקסטים של העיתון. הרצה: python3 tools/build-ikvot.py"""
import json,os,re,html,hashlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=R+'/ikvot'
X=json.load(open(R+'/tools/ikvot-texts.json',encoding='utf-8'))
def T(p,start,nth=0):
    m=[t for t in X[p] if t.startswith(start)]
    if len(m)<=nth: raise SystemExit(f'לא נמצא: {start}')
    return html.escape(m[nth],quote=False)
def P(t): return ''.join(f'<p>{x.strip()}</p>' for x in re.split(r'\n+',t) if x.strip())
V=hashlib.md5(open(O+'/style.css','rb').read()+open(O+'/app.js','rb').read()).hexdigest()[:8]
URL='https://avihaydigital.com/ikvot/'
from PIL import Image
def img(n,alt,lazy=True,extra=''):
    w,h=Image.open(f'{O}/img/{n}.webp').size
    return f'<img src="{{B}}img/{n}.webp" width="{w}" height="{h}" alt="{alt}"'+(' loading="lazy"' if lazy else ' fetchpriority="high"')+extra+'>'
PAW='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="paw" viewBox="0 0 24 24"><path d="M12 11.2c3.3 0 6 3.3 6 6.1 0 2-1.5 3-3.2 3-1.100 0-1.800-.5-2.800-.5s-1.700.5-2.800.5c-1.700 0-3.200-1-3.200-3 0-2.800 2.700-6.100 6-6.100z"/><ellipse cx="4.200" cy="11.400" rx="2" ry="2.700" transform="rotate(-22 4.200 11.400)"/><ellipse cx="9" cy="6" rx="2.100" ry="3" transform="rotate(-8 9 6)"/><ellipse cx="15" cy="6" rx="2.100" ry="3" transform="rotate(8 15 6)"/><ellipse cx="19.800" cy="11.400" rx="2" ry="2.700" transform="rotate(22 19.800 11.400)"/></symbol></svg>'
NAV=[('news','חדשות'),('magazine','מגזין'),('people','אנשים'),('farm','מהחווה'),('post','הפוסט'),('about','על העיתון')]
I={'moon':'<path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/>','sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600L19 19M19 5l-1.400 1.400M6.400 17.600L5 19"/>','menu':'<path d="M4 7h16M4 12h16M4 17h16"/>','share':'<path d="M12 15V3M8 7l4-4 4 4M5 12v8h14v-8"/>','l':'<path d="M15 5l-7 7 7 7"/>','r':'<path d="M9 5l7 7-7 7"/>','x':'<path d="M6 6l12 12M18 6L6 18"/>'}
def ic(n,c=''): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
BOX=f'''<dialog class="box" aria-label="תמונה במסך מלא"><img src="data:," alt=""><div class="ctl"><button class="ico p" aria-label="התמונה הקודמת">{ic('r')}</button><span class="t"></span><button class="ico x" aria-label="סגירה">{ic('x')}</button><button class="ico n" aria-label="התמונה הבאה">{ic('l')}</button></div></dialog>'''
def page(slug,title,desc,main,trail=False,pic='og.jpg',box=False):
    B='../' if slug else ''
    nav=''.join(f'<a href="{B}{s}/"'+(' aria-current="page"' if s==slug else '')+f'>{t}</a>' for s,t in NAV)
    full='עקבות, עיתון דיגיטלי על ילדים, מסכים וטבע' if not slug else f'{title} | עקבות'
    h=f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#eff3ee">
<link rel="canonical" href="{URL}{slug+'/' if slug else ''}"><link rel="icon" href="{B}icon.svg" type="image/svg+xml">
<meta property="og:type" content="{'article' if trail else 'website'}"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="עקבות"><meta property="og:title" content="{title or 'עקבות'}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{URL}{slug+'/' if slug else ''}"><meta property="og:image" content="{URL}og.jpg"><meta name="twitter:card" content="summary_large_image">
<script>try{{var t=localStorage.getItem('ikvot-theme')}}catch(e){{}}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')</script>
<link rel="preload" href="{B}fonts/noto-he.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{B}style.css?v={V}"></head>
<body><a class="skip" href="#main">דילוג לתוכן</a>{PAW}
<header class="top"><div class="wrap bar"><a class="brand" href="{B or './'}" aria-label="עקבות, לעמוד הראשי">עקבות</a><nav class="nav" id="nav" aria-label="מדורי העיתון">{nav}</nav><button class="ico theme" aria-label="מעבר למצב לילה">{ic('moon','moon')}{ic('sun','sun')}</button><button class="ico menu" aria-label="תפריט" aria-expanded="false" aria-controls="nav">{ic('menu')}</button></div>{'<div class="wrap trail" aria-hidden="true"></div>' if trail else ''}</header>
<main id="main">{main.replace('{B}',B)}</main>
<footer class="foot"><div class="wrap"><div><span class="brand">עקבות</span>{T(0,'עיתון דיגיטלי מאת')}</div><div>{T(0,'סדנת עיתונות').replace(' · ',', ')}</div></div></footer>
{BOX if box else ''}<div class="toast" role="status"></div><script src="{B}app.js?v={V}" defer></script></body></html>'''
    os.makedirs(f'{O}/{slug}',exist_ok=True);open(f'{O}/{slug}/index.html','w',encoding='utf-8').write(h)

def tools(by): return f'''<div class="tools"><p class="by">{by}</p><div class="set"><button class="t" data-size="-.1" aria-label="הקטנת הטקסט">א</button><button class="t" data-size=".1" aria-label="הגדלת הטקסט">א</button><button class="ico" data-share aria-label="שיתוף">{ic('share')}</button></div></div>'''
def share(t): return f'<div class="share"><b>{t}</b><a class="btn" data-wa target="_blank" rel="noopener" href="#">וואטסאפ</a><a class="btn" data-fb target="_blank" rel="noopener" href="#">פייסבוק</a><button class="btn" data-link>העתקת קישור</button></div>'
def nxt(slug,sec,t,i,alt): return f'<aside class="next"><div class="wrap card"><div><p>{sec}</p><h2><a href="{{B}}{slug}/">{t}</a></h2></div>{img(i,alt)}</div></aside>'
def ad(t,s): return f'<aside class="ad"><small>פרסומת להמחשה</small><b>{T(0,t)}</b>{T(0,s)}</aside>'
def src(items): return '<details class="src"><summary>מקורות</summary><ul>'+''.join(f'<li dir="auto">{x}</li>' for x in items)+'</ul></details>'

# כותרת הידיעה קוצרה לפי הערת המרצה (8 מילים)
NEWS='סקר בארה״ב: שמונה שעות מסך ביום, ומעט הנאה'
NEWSD='רק 47% מהמשתמשים ברשתות החברתיות נהנים מהן מאוד. בבינה מלאכותית השיעור יורד ל-11%'
MAG=T(1,'שיעור מהיער');MAGD=T(1,'בחוות פרלסטון כל מפגש')
ME=T(0,'אני אביחי',-1) if False else T(0,'אני אביחי');MED=T(0,'נולדתי')
TEENS='בני נוער יושבים בשורה, כל אחד מול הטלפון שלו';FOREST='ילדים ומדריכים הולכים בשביל ביער, ליד בקתה מוארת'

FARM=[('eclipse','ביום הליקוי','ילדים מביטים לשמיים דרך משקפות ביום ליקוי'),('shelter','המחסה ביער','מחסה מגזעי עץ, ובתוכו קבוצה סביב מדורה'),('twigs','ענפים קטנים למדורה','ידיים מוסיפות ענפים קטנים למדורה'),('firepit','בור האש','קערות עץ חרוכות מסודרות סביב גחלים'),('snow-dusk','שקיעה בשלג','שמיים כתומים מעל שדה מושלג'),('snow-blue','שקיעה בשלג','שמש שוקעת מאחורי עץ אורן בשלג')]
def photos(): return ''.join(f'<button class="ph">{img(n,a)}<span>{c}</span></button>' for n,c,a in FARM)

# שער
import random
def steps():
    s='';pts=[(20+i*47,70-i*3.6+(15 if i%2 else -9)) for i in range(11)]
    for i,(x,y) in enumerate(pts[::-1]):
        s+=f'<g style="--o:{1-.055*i:.2f};animation-delay:{(10-i)*.13:.2f}s"><use href="#paw" width="26" height="26" transform="translate({x} {y}) rotate({80 if i%2 else 92} 13 13)"/></g>'
    return f'<svg class="steps" viewBox="0 0 530 110" aria-hidden="true">{s}</svg>'
def side(slug,sec,t,i,alt): return f'<article class="card"><div><p class="sec">{sec}</p><h3><a href="{{B}}{slug}">{t}</a></h3></div>{img(i,alt)}</article>'
home=f'''<div class="wrap"><div class="mast"><div><h1>עקבות</h1><p class="slogan">{T(0,'חינוך בטבע, גששות')}</p><p class="issue">{T(0,'גיליון 1').replace(' · ',', ')}</p></div>{steps()}</div>
<div class="lead"><article class="card main">{img('teens',TEENS,False)}<p class="sec">חדשות</p><h2><a href="{{B}}news/">{NEWS}</a></h2><p class="dek">{NEWSD}</p></article>
<div class="side">{side('people/','אנשים',ME,'guitar','אביחי מנגן בגיטרה מול קהל של בני נוער')}{side('news/#israel','בישראל',T(0,'הטלפון נשאר בתיק, עכשיו'),'twigs','ידיים מוסיפות ענפים קטנים למדורה')}{side('news/#world','בעולם',T(0,'אוסטרליה חסמה'),'sunset','הליכה בשדה בשקיעה')}{side('about/','על העיתון',T(0,'עקבות: עיתון'),'shelter','מחסה מגזעי עץ ביער')}</div></div></div>
<div class="flash"><div class="wrap"><strong>מבזק</strong>{''.join(f'<a href="{{B}}news/#{a}">{x.strip()}</a>' for a,x in zip(('world','world','israel'),T(0,'אוסטרליה: כ-').split('·')))}</div></div>
<div class="wrap"><article class="card feature">{img('forest',FOREST)}<div class="txt"><p class="sec">כתבה מגזינית</p><h2><a href="{{B}}magazine/">{MAG}</a></h2><p>{MAGD}</p></div></article>
<article class="card me">{img('flour','אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות')}<div><p class="sec">אנשים</p><h2><a href="{{B}}people/">{ME}</a></h2><p class="dek">{MED}</p></div></article>
<div class="head"><h2>מהחווה</h2><a class="btn" href="{{B}}farm/">לכל התמונות</a></div><div class="grid">{photos()}</div>
<div class="duo"><article class="card"><p class="sec">פוסט</p><h2><a href="{{B}}post/">{T(3,'קרוסלה:').replace('קרוסלה: ','')}</a></h2><p>שש שקופיות להורים, למחנכים ולמדריכים</p></article><article class="card"><p class="sec">{T(0,'על העיתון')}</p><h2><a href="{{B}}about/">{T(0,'עיתון דיגיטלי על ילדים')}</a></h2><p>{T(0,'ללמוד לקרוא סימנים')}</p></article></div>
{ad('אוויר נקי בקמפוס','יוזמה של סטודנטים')}</div>'''
page('','',f"{T(0,'עיתון דיגיטלי על ילדים')}. {T(0,'ללמוד לקרוא סימנים')}",home,box=True)

# ידיעה
k=T(0,'אנחנו רואים יותר מדי')
news=f'''<article class="art"><header><p class="sec">חדשות</p><h1>{NEWS}</h1><p class="dek">{NEWSD}</p>{tools('מאת <b>אביחי אהרוני</b>, פורסם לראשונה 30.10.2026. שתי דקות קריאה')}</header>
<figure class="hero" style="max-width:845px">{img('teens',TEENS,False)}<figcaption>{T(0,'יחד, וכל אחד')}</figcaption></figure>
<div class="body"><p class="open">{T(0,'בן נוער טיפוסי')}</p>
<section class="nums" aria-label="{T(0,'הסקר במספרים')}"><div><b>{T(0,'שמונה שעות')}</b>{T(0,'ביום מול מסכים')}</div><div><b>{T(0,'ארבעה מכל עשרה',0)if False else 'ארבעה מכל עשרה'}</b>{T(0,'בני נוער מול מסך')}</div><div><b>{T(0,'אחד מכל עשרה')}</b>{T(0,'מהמשתמשים בבינה')}</div></section>
<h2>מה מצא הסקר</h2>{P(T(0,'לפי הסקר, שנערך'))}<h2>{T(0,'קריאה מול גלילה')}</h2>{P(T(0,'ביום שעליו נשאלו'))}
<h2 id="israel">{T(0,'גם בישראל: הטלפון')}</h2>{P(T(0,'לפי סקר HBSC'))}
<blockquote>״{k}״<cite>{T(0,'אמר שר החינוך')}</cite></blockquote>{P(T(0,'לדבריו, בית הספר'))}
<h2 id="world">{T(0,'מאוסטרליה ועד')}</h2>{P(T(0,'גם בעולם מנסים'))}
<h2>{T(0,'טבע והרגשה טובה')}</h2>{P(T(0,'ומה קורה בחוץ'))}
<figure class="wide">{img('forest',FOREST)}<figcaption>{T(0,'יוצאים להליכה')} {T(0,'צילום: אביחי')}</figcaption></figure>
<h2>{T(0,'ביער של פרלסטון')}</h2>{P(T(0,'בחוות פרלסטון שבמרילנד'))}
<blockquote class="pull">{T(0,'כל ילד יושב לבד')}</blockquote>
{ad('יוצאים לשטח','סיור גששות')}
{src(T(0,'Common Sense Media: ').splitlines())}<p class="note">{T(0,'גילוי נאות')}</p>{share('שתפו את הידיעה')}</div></article>{nxt('magazine','כתבה מגזינית',MAG,'forest',FOREST)}'''
page('news',NEWS,NEWSD,news,True)

# כתבה מגזינית
s1=T(1,'היינו יוצאים');s=T(1,'מקורות: ').replace('מקורות: ','').splitlines();s=s[0].split('; ')+s[1:]
mag=f'''<article class="art"><header><p class="sec">כתבה מגזינית</p><h1>{MAG}</h1><p class="dek">{MAGD}</p>{tools('מאת <b>אביחי אהרוני</b>, 14.12.2026. ארבע דקות קריאה')}</header>
<figure class="hero">{img('forest',FOREST,False)}<figcaption>{T(1,'הליכה בשביל')}</figcaption></figure>
<div class="body"><p class="open">{T(1,'בחווה קיימנו')}</p><h2>{T(1,'קודם החושים')}</h2>{P(s1)}
<figure class="wide">{img('campfire','קבוצה יושבת בלילה סביב מדורה בתוך מחסה עץ')}<figcaption>{T(1,'ערב סביב')}</figcaption></figure>
<h2>{T(1,'הדקות הכי')}</h2>{P(T(1,'כל מפגש של'))}
<h2>{T(1,'למה זה דחוף')}</h2>{P(T(1,'בישראל, לפי'))}<h2>{T(1,'מה אומר')}</h2>{P(T(1,'חוקרים מאוניברסיטת'))}
<figure style="max-width:453px;margin-inline:auto">{img('sunset','שני ילדים הולכים בשביל בשדה, מתחת לשמי שקיעה ורודים')}<figcaption>{T(1,'הליכה בשקיעה')}</figcaption></figure>
<h2>{T(1,'ובלי יער?')}</h2>{P(T(1,'לא חייבים'))}
<section class="sit"><h2>לנסות עכשיו</h2><p>חמש דקות שבהן כל אחד יושב לבד. בלי טלפון, וזה כולל את ההורים.</p><button class="btn full" data-sit>להתחיל חמש דקות</button></section>
{src(s)}<p class="note">{T(1,'גילוי נאות')}</p>{share('שתפו את הכתבה')}</div></article>
<dialog class="quiet" aria-label="חמש דקות של שקט"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.915"/><circle class="go" cx="18" cy="18" r="15.915"/></svg><p aria-live="polite"></p><button class="btn">לעצור</button></dialog>{nxt('people','אנשים',ME,'guitar','אביחי מנגן בגיטרה מול קהל של בני נוער')}'''
page('magazine',MAG,MAGD,mag,True)

# טור אישי
me=P(T(0,'חזרתי מתפילת')).replace('<p>','<p class="open">',1)
ppl=f'''<article class="art"><header><p class="sec">אנשים</p><h1>{ME}</h1><p class="dek">{MED}</p>{tools('מאת <b>אביחי אהרוני</b>. שתי דקות קריאה')}</header>
<div class="hero trio"><figure>{img('flour','אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות',False)}<figcaption>{T(0,'מכינים קמח')}</figcaption></figure><figure>{img('guitar','אביחי מנגן בגיטרה מול קהל של בני נוער עם דגלי ישראל')}<figcaption>{T(0,'אביחי בפעילות')}</figcaption></figure><figure>{img('bowl','אביחי מחזיק קערת עץ ובה גחלים')}<figcaption>{T(0,'מכין קערת')}</figcaption></figure></div>
<div class="body">{me.replace('class="open"','')}<ol class="path" aria-label="המסלול"><li>{T(0,'שליחות בחוות')}</li><li>{T(0,'השביעי באוקטובר')}</li><li>{T(0,'סטודנט לתקשורת')}</li></ol>{share('שתפו את הטור')}</div></article>{nxt('farm','תמונות','מהחווה','snow-dusk','שמיים כתומים מעל שדה מושלג')}'''
page('people',ME,MED,ppl,True)

page('farm','מהחווה','תמונות מחוות פרלסטון במרילנד. צילום: אביחי אהרוני',f'<div class="wrap"><div class="head" style="margin-top:2.6rem"><h1 style="font-size:clamp(2.8rem,7vw,5rem)">מהחווה</h1></div><div class="grid big">{photos()}</div><p style="margin-top:1.4rem;color:var(--soft)">{T(0,"צילומים: אביחי")}</p></div>'+nxt('post','פוסט','לצאת מהמסך, גם בלי יער','sunset','הליכה בשדה בשקיעה'),box=True)

# פוסט
def sl(i,body): return f'<div class="slide" role="group">{img(i,"")}<div><i>עקבות</i>{body}</div></div>'
slides=sl('forest','<b>לצאת<br>מהמסך</b><span class="low" style="font-weight:600">שיעור מהיער, גם בלי יער</span><small>צילום: אביחי אהרוני</small>')+sl('snow-blue','<span>בישראל</span><b>שש שעות ויותר</b><span class="low">כך נראה היום מול מסך, מחוץ לבית הספר, אצל כמעט 30% מתלמידי ז׳ עד י״ב בישראל.</span><span style="font-weight:700;margin-top:3cqw">טלפון בתיק מפנה זמן.<br>הוא לא ממלא אותו.</span><small>מקור: סקר HBSC 2025, בפרסום משרד הבריאות, 2026</small>')+sl('campfire','<b>קודם<br>החושים</b><span class="low">פותחים במשחק קצר שפותח את החושים, ואז יוצאים לטיול ומסתכלים על עקבות.</span><small>צילום: אביחי אהרוני</small>')+sl('sunset','<b>ואז, שקט</b><span class="low">כל ילד לבד בנקודה שלו. בלי טלפון ובלי משימה. אף אחד לא אומר לו מה לחשוב.</span><small>צילום: אביחי אהרוני</small>')+sl('snow-dusk','<span>המחקר</span><b>120<br>דקות</b><span class="low">בשבוע בטבע נקשרו לבריאות ולהרגשה טובה יותר. אפשר לחלק אותן לכמה יציאות.</span><span style="font-weight:700;margin-top:3cqw">זה קשר, לא הוכחה שהטבע הוא הגורם.</span><small>מקור: אוניברסיטת אקסטר, 2019, כ-20 אלף מבוגרים</small>')+sl('firepit','<b>נסו השבוע</b><ol><li>משחק קצר שפותח את החושים</li><li>לעצום עיניים ולספור קולות</li><li>חמש דקות כל אחד לבד, בלי טלפון. גם ההורים.</li></ol><span class="low" style="font-weight:700">הכתבה המלאה בקישור בפרופיל</span>')
post=f'''<div class="wrap post"><div class="reel"><div class="slides" tabindex="0" role="region" aria-label="קרוסלה, שש שקופיות">{slides}</div><div class="ctl"><button class="ico p" aria-label="לשקופית הקודמת">{ic('r')}</button><div class="dots"></div><button class="ico n" aria-label="לשקופית הבאה">{ic('l')}</button></div></div><div><p class="sec">פוסט אינסטגרם לכתבה</p><h1>לצאת מהמסך, גם בלי יער</h1><div class="cap">{P(T(3,'בחווה בפרלסטון'))}</div><div class="share"><button class="btn full" data-cap>העתקת הכיתוב</button><button class="btn" data-share>שיתוף</button></div></div></div>'''+nxt('magazine','הכתבה המלאה',MAG,'forest',FOREST)
page('post','לצאת מהמסך, גם בלי יער','שש שקופיות להורים, למחנכים ולמדריכים',post)

F=[('ידיעות','מחקרים חדשים','news'),('כתבות עומק','סיפורים מהשטח','magazine'),('קולות מהשטח','דברים שאומרים','people'),('פוסטים','רעיונות קצרים','post')]
ab=f'''<div class="wrap art"><p class="sec">{T(0,'על העיתון')}</p><h1>{T(0,'עיתון דיגיטלי על ילדים')}</h1><p class="dek" style="margin-bottom:2.6rem">{T(0,'ללמוד לקרוא סימנים')}</p><div class="about"><div class="body"><h2>השם</h2>{P(T(0,'עקבות הוא עיתון'))}<h2>{T(0,'למי זה מיועד')}</h2>{P(T(0,'הקהל המרכזי'))}<h2>{T(0,'הגישה')}</h2>{P(T(0,'קו הכתיבה'))}</div><aside><figure>{img('shelter','מחסה מגזעי עץ, ובתוכו קבוצה סביב מדורה')}<figcaption>{T(0,'מחסה ביער של')}</figcaption></figure></aside></div>
<ul class="find" aria-label="{T(0,'מה תמצאו')}">{''.join(f'<li><b><a href="{{B}}{u}/">{a}</a></b>{T(0,b)}</li>' for a,b,u in F)}</ul></div>'''
page('about','על העיתון',T(0,'ללמוד לקרוא סימנים'),ab)
open(O+'/icon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#14231a"/><g transform="translate(4 4)" fill="#a8c66c">'+re.search(r'<path.*</symbol>',PAW)[0].replace('</symbol>','')+'</g></svg>')
