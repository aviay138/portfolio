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
PAW='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="paw" viewBox="0 0 24 24"><circle cx="12" cy="16.200" r="6"/><circle cx="3.600" cy="9.600" r="2.600"/><circle cx="9" cy="4.400" r="2.600"/><circle cx="15" cy="4.400" r="2.600"/><circle cx="20.400" cy="9.600" r="2.600"/></symbol></svg>'
NAV=[('news','חדשות'),('magazine','מגזין'),('people','אנשים'),('farm','מהחווה'),('post','הפוסט'),('about','על העיתון')]
I={'home':'<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>','news':'<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2M7 9h7M7 12.500h7M7 16h4"/>','magazine':'<path d="M12 3l5 7h-3l4 6H6l4-6H7zM12 16v5"/>','people':'<circle cx="12" cy="8" r="4"/><path d="M4 21c.8-4.500 4-7 8-7s7.200 2.500 8 7"/>','more':'<circle cx="5" cy="12" r="1.300"/><circle cx="12" cy="12" r="1.300"/><circle cx="19" cy="12" r="1.300"/>','moon':'<path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/>','sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600L19 19M19 5l-1.400 1.400M6.400 17.600L5 19"/>','menu':'<path d="M4 7h16M4 12h16M4 17h16"/>','share':'<path d="M12 15V3M8 7l4-4 4 4M5 12v8h14v-8"/>','l':'<path d="M15 5l-7 7 7 7"/>','r':'<path d="M9 5l7 7-7 7"/>','x':'<path d="M6 6l12 12M18 6L6 18"/>'}
def ic(n,c=''): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
BOX=f'''<dialog class="box" aria-label="תמונה במסך מלא"><img src="data:," alt=""><div class="ctl"><button class="ico p" aria-label="התמונה הקודמת">{ic('r')}</button><span class="t"></span><button class="ico x" aria-label="סגירה">{ic('x')}</button><button class="ico n" aria-label="התמונה הבאה">{ic('l')}</button></div></dialog>'''
AYIN='https://aviay138.github.io/guided-meditation/'
def ayin(t,s): return f'''<aside class="ayin" aria-label="פרסומת"><small>פרסומת</small><div><h2>{t}</h2><p>{s}</p><a class="abtn" href="{AYIN}" target="_blank" rel="noopener">לאתר אַיִן</a></div><span class="enso" aria-hidden="true">אַיִן</span></aside>'''
QUIET='''<dialog class="quiet" aria-label="חמש דקות של שקט"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.915"/><circle class="go" cx="18" cy="18" r="15.915"/></svg><p aria-live="polite"></p><a class="btn full after" hidden href="'''+AYIN+'''" target="_blank" rel="noopener">להמשיך למדיטציה באַיִן</a><button class="btn stop">לעצור</button></dialog>'''
def tabs(B,slug):
    a=''.join(f'<a href="{B+(u+"/" if u else "") or "./"}"'+(' aria-current="page"' if u==slug else '')+f'>{ic(i)}<span>{t}</span></a>' for u,i,t in [('','home','שער'),('news','news','חדשות'),('magazine','magazine','מגזין'),('people','people','אנשים')])
    m=' class="here"' if slug in('farm','post','about') else ''
    return f'''<nav class="tabs" aria-label="ניווט מהיר">{a}<button{m} data-more aria-haspopup="dialog">{ic('more')}<span>עוד</span></button></nav>
<dialog class="sheet" aria-label="עוד בעיתון"><div class="sheet-top"><b>עוד בעיתון</b><button class="ico" data-close aria-label="סגירה">{ic('x')}</button></div><a href="{B}farm/">מהחווה<small>תמונות מפרלסטון</small></a><a href="{B}post/">הפוסט<small>שש שקופיות לשיתוף</small></a><a href="{B}about/">על העיתון<small>למי הוא מיועד ומה הגישה</small></a><a href="{AYIN}" target="_blank" rel="noopener">אַיִן<small>אתר המדיטציות של אביחי</small></a><div class="opts"><button class="btn theme2">מצב לילה</button><button class="btn" data-size="-.1" aria-label="הקטנת הטקסט בכתבות">א−</button><button class="btn" data-size=".1" aria-label="הגדלת הטקסט בכתבות">א+</button></div></dialog>'''
def toc(h):
    n=[0];L=[]
    def f(m):
        n[0]+=1;i=(re.search(r'id="([^"]+)"',m[1]) or [0,f's{n[0]}'])[1];L.append((i,m[2]));return f'<h2 id="{i}">{m[2]}</h2>'
    a,b=h.split('<div class="body">',1);b,z=b.split('</article>',1);b=re.sub(r'(?<!<div>)<h2( id="[^"]+")?>(.*?)</h2>',lambda m:m[0] if m[2]=='לנסות עכשיו' or 'ayinT' in m[2] else f(re.match(r'<h2([^>]*)>(.*?)</h2>',m[0])),b)
    t='<details class="toc"><summary>מה יש בכתבה</summary><ol>'+''.join(f'<li><a href="#{i}">{x}</a></li>' for i,x in L)+'</ol></details>'
    return a+'<div class="body">'+t+b+'</article>'+z
def page(slug,title,desc,main,trail=False,pic='og.jpg',box=False):
    B='../' if slug else ''
    nav=''.join(f'<a href="{B}{s}/"'+(' aria-current="page"' if s==slug else '')+f'>{t}</a>' for s,t in NAV)
    full='עקבות, עיתון דיגיטלי על ילדים, מסכים וטבע' if not slug else f'{title} | עקבות'
    h=f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#f7f8f6">
<link rel="canonical" href="{URL}{slug+'/' if slug else ''}"><link rel="icon" href="{B}icon.svg" type="image/svg+xml">
<meta property="og:type" content="{'article' if trail else 'website'}"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="עקבות"><meta property="og:title" content="{title or 'עקבות'}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{URL}{slug+'/' if slug else ''}"><meta property="og:image" content="{URL}og.jpg"><meta name="twitter:card" content="summary_large_image">
<script>try{{var t=localStorage.getItem('ikvot-theme')}}catch(e){{}}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')</script>
<link rel="preload" href="{B}fonts/heebo-he.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{B}style.css?v={V}"></head>
<body class="{'home' if not slug else 'in'}"><a class="skip" href="#main">דילוג לתוכן</a>{PAW}
<header class="top"><div class="wrap bar"><a class="brand" href="{B or './'}" aria-label="עקבות, לעמוד הראשי">עקבות</a><nav class="nav" id="nav" aria-label="מדורי העיתון">{nav}</nav><button class="ico theme" aria-label="מעבר למצב לילה">{ic('moon','moon')}{ic('sun','sun')}</button></div>{'<div class="wrap trail" aria-hidden="true"></div>' if trail else ''}</header>
<main id="main">{main.replace('{B}',B)}</main>
<footer class="foot"><div class="wrap"><div><span class="brand">עקבות</span>{T(0,'עיתון דיגיטלי מאת')}</div><div><a href="{AYIN}" target="_blank" rel="noopener">אַיִן, אתר המדיטציות של אביחי</a><br>{T(0,'סדנת עיתונות').replace(' · ',', ')}</div></div></footer>
{tabs(B,slug)}{BOX if box else ''}{QUIET if 'data-sit' in main else ''}<div class="toast" role="status"></div><script src="{B}app.js?v={V}" defer></script></body></html>'''
    os.makedirs(f'{O}/{slug}',exist_ok=True);open(f'{O}/{slug}/index.html','w',encoding='utf-8').write(h)

def tools(by): return f'''<div class="tools"><p class="by">{by}</p><div class="set"><button class="t" data-size="-.1" aria-label="הקטנת הטקסט">א−</button><button class="t" data-size=".1" aria-label="הגדלת הטקסט">א+</button><button class="ico" data-share aria-label="שיתוף">{ic('share')}</button></div></div>'''
def share(t): return f'<div class="share"><b>{t}</b><a class="btn" data-wa target="_blank" rel="noopener" href="#">וואטסאפ</a><a class="btn" data-fb target="_blank" rel="noopener" href="#">פייסבוק</a><button class="btn" data-link>העתקת קישור</button></div>'
def nxt(slug,sec,t,i,alt): return f'<aside class="next"><div class="wrap tile"><div><p>{sec}</p><h2><a href="{{B}}{slug}/">{t}</a></h2></div>{img(i,alt)}</div></aside>'
def ad(t,s): return f'<aside class="ad"><small>פרסומת להמחשה</small><b>{T(0,t)}</b>{T(0,s)}</aside>'
def src(items): return '<details class="src"><summary>מקורות</summary><ul>'+''.join(f'<li dir="auto">{x}</li>' for x in items)+'</ul></details>'

# כותרת הידיעה קוצרה לפי הערת המרצה (8 מילים)
def dots(n,k,c):
    R=-(-n//c)
    return f'<svg viewBox="0 0 {c*10} {R*10}" aria-hidden="true">'+''.join(f'<circle cx="{(c-1-i%c)*10+5}" cy="{i//c*10+5}" r="4"'+(' class="y"' if i<k else '')+'/>' for i in range(n))+'</svg>'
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
def walk(w,h,pts,z,d=-42):
    return f'<svg class="walk {"wd" if w>h else "mb"}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMinYMax slice" aria-hidden="true">'+''.join(f'<use href="#paw" width="{z}" height="{z}" transform="translate({x} {y}) rotate({d} {z/2} {z/2})" style="animation-delay:{.25+i*.22:.2f}s"/>' for i,(x,y) in enumerate(pts))+'</svg>'
W1=walk(1400,860,[(790,650),(700,555),(570,625),(480,530),(350,600),(260,505),(130,575)],84,-76)
W2=walk(390,560,[(270,395),(205,405),(178,335),(113,345),(86,275),(21,285)],44)
IDX=[('screen','המסך',NEWS,'2 דקות'),('forest','היער',MAG,'4 דקות'),('person','האדם',ME,'2 דקות'),('quiet','השקט','חמש דקות בלי כלום','5 דקות')]
def meta(n,a,b): return f'<div class="meta"><b>{n}</b><span>{a}</span><span>{b}</span></div>'
home=f'''<section class="cover">{img('forest',FOREST,False)}{W1}{W2}<div class="wrap"><h1>עקבות</h1><div class="foot2"><p>{T(0,'עיתון דיגיטלי על ילדים')}</p><p>גיליון 1</p><p>סתיו 2026</p></div></div></section>
<nav class="wrap" aria-label="תוכן הגיליון"><ol class="index">{''.join(f'<li><a href="#{i}"><b class="n">{n}</b><b class="w">{w}</b><span class="t">{t}</span><span class="m">{m}</span></a></li>' for n,(i,w,t,m) in enumerate(IDX,1))}</ol></nav>
<div class="wrap"><section id="screen" class="story">{meta(1,'חדשות','2 דקות קריאה')}<div class="pic">{img('teens',TEENS)}</div><div class="txt"><h2><a href="{{B}}news/">{NEWS}</a></h2><p class="dek">{NEWSD}</p><ul class="also"><li><a href="{{B}}news/#israel">{T(0,'הטלפון נשאר בתיק, עכשיו')}</a></li><li><a href="{{B}}news/#world">{T(0,'אוסטרליה חסמה')}</a></li></ul></div></section>
<section id="forest" class="story">{meta(2,'כתבה מגזינית','4 דקות קריאה')}<div class="pic">{img('campfire','קבוצה יושבת בלילה סביב מדורה בתוך מחסה עץ')}</div><div class="txt"><h2><a href="{{B}}magazine/">{MAG}</a></h2><p class="dek">{MAGD}</p></div></section>
<section id="person" class="story">{meta(3,'אנשים','2 דקות קריאה')}<div class="pic">{img('flour','אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות')}</div><div class="txt"><h2><a href="{{B}}people/">{ME}</a></h2><p class="dek">{MED}</p></div></section>
<section class="strip"><div class="txt"><h2>מהחווה</h2><a class="btn" href="{{B}}farm/">לכל התמונות</a></div><div class="grid">{photos()}</div></section></div>
<section id="quiet" class="hush"><div class="wrap">{meta(4,'שקט','5 דקות')}<div class="say"><h2>חמש דקות של שקט</h2><p>חמש דקות שבהן כל אחד יושב לבד. בלי טלפון, וזה כולל את ההורים.</p><button class="btn" data-sit>להתחיל חמש דקות</button></div>{ayin('מקום שקט להאט בו','מדיטציות מודרכות בעברית, משלוש דקות ועד חצי שעה.')}</div></section>
<div class="wrap"><div class="tiles"><article class="tile"><p class="sec">פוסט</p><h2><a href="{{B}}post/">{T(3,'קרוסלה:').replace('קרוסלה: ','')}</a></h2><p>שש שקופיות להורים, למחנכים ולמדריכים</p></article><article class="tile"><p class="sec">{T(0,'על העיתון')}</p><h2><a href="{{B}}about/">למי העיתון, ומה הגישה</a></h2><p>{T(0,'ללמוד לקרוא סימנים')}</p></article></div>
{ad('אוויר נקי בקמפוס','יוזמה של סטודנטים')}</div>'''
page('','',f"{T(0,'עיתון דיגיטלי על ילדים')}. {T(0,'ללמוד לקרוא סימנים')}",home,box=True)

# ידיעה
k=T(0,'אנחנו רואים יותר מדי')
news=f'''<article class="art"><header><p class="sec">חדשות</p><h1>{NEWS}</h1><p class="dek">{NEWSD}</p>{tools('מאת <b>אביחי אהרוני</b><br>30.10.2026, שתי דקות קריאה')}</header>
<figure class="hero">{img('teens',TEENS,False)}<figcaption>{T(0,'יחד, וכל אחד')}</figcaption></figure>
<div class="body"><p class="open">{T(0,'בן נוער טיפוסי')}</p>
<section class="nums" aria-label="{T(0,'הסקר במספרים')}"><div>{dots(24,8,6)}<b>{T(0,'שמונה שעות')}</b>{T(0,'ביום מול מסכים')}</div><div>{dots(10,4,5)}<b>ארבעה מכל עשרה</b>{T(0,'בני נוער מול מסך')}</div><div>{dots(10,1,5)}<b>{T(0,'אחד מכל עשרה')}</b>{T(0,'מהמשתמשים בבינה')}</div></section>
<h2>מה מצא הסקר</h2>{P(T(0,'לפי הסקר, שנערך'))}<h2>{T(0,'קריאה מול גלילה')}</h2>{P(T(0,'ביום שעליו נשאלו'))}
{ayin('שחרור צוואר וכתפיים','לכל מי שיושב מול מסך. שש דקות של מדיטציה מודרכת בעברית.')}
<h2 id="israel">{T(0,'גם בישראל: הטלפון')}</h2>{P(T(0,'לפי סקר HBSC'))}
<blockquote>״{k}״<cite>{T(0,'אמר שר החינוך')}</cite></blockquote>{P(T(0,'לדבריו, בית הספר'))}
<h2 id="world">{T(0,'מאוסטרליה ועד')}</h2>{P(T(0,'גם בעולם מנסים'))}
<h2>{T(0,'טבע והרגשה טובה')}</h2>{P(T(0,'ומה קורה בחוץ'))}
<figure class="wide">{img('forest',FOREST)}<figcaption>{T(0,'יוצאים להליכה')} {T(0,'צילום: אביחי')}</figcaption></figure>
<h2>{T(0,'ביער של פרלסטון')}</h2>{P(T(0,'בחוות פרלסטון שבמרילנד'))}
<blockquote class="pull">{T(0,'כל ילד יושב לבד')}</blockquote>
{ad('יוצאים לשטח','סיור גששות')}
{src(T(0,'Common Sense Media: ').splitlines())}<p class="note">{T(0,'גילוי נאות')}</p>{share('שתפו את הידיעה')}</div></article>{nxt('magazine','כתבה מגזינית',MAG,'forest',FOREST)}'''
page('news',NEWS,NEWSD,toc(news),True)

# כתבה מגזינית
s1=T(1,'היינו יוצאים');s=T(1,'מקורות: ').replace('מקורות: ','').splitlines();s=s[0].split('; ')+s[1:]
mag=f'''<article class="art"><header><p class="sec">כתבה מגזינית</p><h1>{MAG}</h1><p class="dek">{MAGD}</p>{tools('מאת <b>אביחי אהרוני</b><br>14.12.2026, ארבע דקות קריאה')}</header>
<figure class="hero">{img('forest',FOREST,False)}<figcaption>{T(1,'הליכה בשביל')}</figcaption></figure>
<div class="body"><p class="open">{T(1,'בחווה קיימנו')}</p><h2>{T(1,'קודם החושים')}</h2>{P(s1)}
<figure class="wide">{img('campfire','קבוצה יושבת בלילה סביב מדורה בתוך מחסה עץ')}<figcaption>{T(1,'ערב סביב')}</figcaption></figure>
<h2>{T(1,'הדקות הכי')}</h2>{P(T(1,'כל מפגש של'))}
<h2>{T(1,'למה זה דחוף')}</h2>{P(T(1,'בישראל, לפי'))}<h2>{T(1,'מה אומר')}</h2>{P(T(1,'חוקרים מאוניברסיטת'))}
<figure class="tall">{img('sunset','שני ילדים הולכים בשביל בשדה, מתחת לשמי שקיעה ורודים')}<figcaption>{T(1,'הליכה בשקיעה')}</figcaption></figure>
<h2>{T(1,'ובלי יער?')}</h2>{P(T(1,'לא חייבים'))}
<section class="sit"><h2>לנסות עכשיו</h2><p>חמש דקות שבהן כל אחד יושב לבד. בלי טלפון, וזה כולל את ההורים.</p><button class="btn full" data-sit>להתחיל חמש דקות</button></section>
{ayin('יער','ללכת בין עצים, ולהאט. מדיטציה מודרכת של 12 דקות, גם מהסלון.')}
{src(s)}<p class="note">{T(1,'גילוי נאות')}</p>{share('שתפו את הכתבה')}</div></article>{nxt('people','אנשים',ME,'guitar','אביחי מנגן בגיטרה מול קהל של בני נוער')}'''
page('magazine',MAG,MAGD,toc(mag),True)

# טור אישי
me=P(T(0,'חזרתי מתפילת')).replace('<p>','<p class="open">',1)
ppl=f'''<article class="art"><header><p class="sec">אנשים</p><h1>{ME}</h1><p class="dek">{MED}</p>{tools('מאת <b>אביחי אהרוני</b><br>שתי דקות קריאה')}</header>
<div class="hero trio"><figure>{img('flour','אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות',False)}<figcaption>{T(0,'מכינים קמח')}</figcaption></figure><figure>{img('guitar','אביחי מנגן בגיטרה מול קהל של בני נוער עם דגלי ישראל')}<figcaption>{T(0,'אביחי בפעילות')}</figcaption></figure><figure>{img('bowl','אביחי מחזיק קערת עץ ובה גחלים')}<figcaption>{T(0,'מכין קערת')}</figcaption></figure></div>
<div class="body">{me.replace('class="open"','')}<ol class="path" aria-label="המסלול"><li>{T(0,'שליחות בחוות')}</li><li>{T(0,'השביעי באוקטובר')}</li><li>{T(0,'סטודנט לתקשורת')}</li></ol>{share('שתפו את הטור')}</div></article>{nxt('farm','תמונות','מהחווה','snow-dusk','שמיים כתומים מעל שדה מושלג')}'''
page('people',ME,MED,ppl,True)

page('farm','מהחווה','תמונות מחוות פרלסטון במרילנד. צילום: אביחי אהרוני',f'<div class="wrap"><div class="pagehead"><h1>מהחווה</h1></div><div class="grid big">{photos()}</div><p style="margin-top:1.4rem;color:var(--soft)">{T(0,"צילומים: אביחי")}</p></div>'+nxt('post','פוסט','לצאת מהמסך, גם בלי יער','sunset','הליכה בשדה בשקיעה'),box=True)

# פוסט
def sl(i,body): return f'<div class="slide" role="group">{img(i,"")}<div><i>עקבות</i>{body}</div></div>'
slides=sl('forest','<b>לצאת<br>מהמסך</b><span class="low" style="font-weight:600">שיעור מהיער, גם בלי יער</span><small>צילום: אביחי אהרוני</small>')+sl('snow-blue','<span>בישראל</span><b>שש שעות ויותר</b><span class="low">כך נראה היום מול מסך, מחוץ לבית הספר, אצל כמעט 30% מתלמידי ז׳ עד י״ב בישראל.</span><span style="font-weight:700;margin-top:3cqw">טלפון בתיק מפנה זמן.<br>הוא לא ממלא אותו.</span><small>מקור: סקר HBSC 2025, בפרסום משרד הבריאות, 2026</small>')+sl('campfire','<b>קודם<br>החושים</b><span class="low">פותחים במשחק קצר שפותח את החושים, ואז יוצאים לטיול ומסתכלים על עקבות.</span><small>צילום: אביחי אהרוני</small>')+sl('sunset','<b>ואז, שקט</b><span class="low">כל ילד לבד בנקודה שלו. בלי טלפון ובלי משימה. אף אחד לא אומר לו מה לחשוב.</span><small>צילום: אביחי אהרוני</small>')+sl('snow-dusk','<span>המחקר</span><b>120<br>דקות</b><span class="low">בשבוע בטבע נקשרו לבריאות ולהרגשה טובה יותר. אפשר לחלק אותן לכמה יציאות.</span><span style="font-weight:700;margin-top:3cqw">זה קשר, לא הוכחה שהטבע הוא הגורם.</span><small>מקור: אוניברסיטת אקסטר, 2019, כ-20 אלף מבוגרים</small>')+sl('firepit','<b>נסו השבוע</b><ol><li>משחק קצר שפותח את החושים</li><li>לעצום עיניים ולספור קולות</li><li>חמש דקות כל אחד לבד, בלי טלפון. גם ההורים.</li></ol><span class="low" style="font-weight:700">הכתבה המלאה בקישור בפרופיל</span>')
post=f'''<div class="wrap post"><div class="reel"><div class="slides" tabindex="0" role="region" aria-label="קרוסלה, שש שקופיות">{slides}</div><div class="ctl"><button class="ico p" aria-label="לשקופית הקודמת">{ic('r')}</button><div class="dots"></div><button class="ico n" aria-label="לשקופית הבאה">{ic('l')}</button></div></div><div><p class="sec">פוסט אינסטגרם לכתבה</p><h1>לצאת מהמסך, גם בלי יער</h1><div class="cap">{P(T(3,'בחווה בפרלסטון'))}</div><div class="share"><button class="btn full" data-cap>העתקת הכיתוב</button><button class="btn" data-share>שיתוף</button></div></div></div>'''+nxt('magazine','הכתבה המלאה',MAG,'forest',FOREST)
page('post','לצאת מהמסך, גם בלי יער','שש שקופיות להורים, למחנכים ולמדריכים',post)

F=[('ידיעות','מחקרים חדשים','news'),('כתבות עומק','סיפורים מהשטח','magazine'),('קולות מהשטח','דברים שאומרים','people'),('פוסטים','רעיונות קצרים','post')]
ab=f'''<div class="wrap"><div class="about"><p class="sec">{T(0,'על העיתון')}</p><h1>{T(0,'עיתון דיגיטלי על ילדים')}</h1><p class="dek">{T(0,'ללמוד לקרוא סימנים')}</p><div class="cols"><section><h2>השם</h2>{P(T(0,'עקבות הוא עיתון'))}</section><section><h2>{T(0,'למי זה מיועד')}</h2>{P(T(0,'הקהל המרכזי'))}</section><section><h2>{T(0,'הגישה')}</h2>{P(T(0,'קו הכתיבה'))}</section></div><aside><figure>{img('shelter','מחסה מגזעי עץ, ובתוכו קבוצה סביב מדורה')}<figcaption>{T(0,'מחסה ביער של')}</figcaption></figure></aside></div>
<ul class="find" aria-label="{T(0,'מה תמצאו')}">{''.join(f'<li><a href="{{B}}{u}/">{a}</a>{T(0,b)}</li>' for a,b,u in F)}</ul></div>'''
page('about','על העיתון',T(0,'ללמוד לקרוא סימנים'),ab)
open(O+'/icon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#00713a"/><g transform="translate(4 4)" fill="#fff">'+re.search(r'<circle.*</symbol>',PAW)[0].replace('</symbol>','')+'</g></svg>')
