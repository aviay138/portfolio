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
NAV=[('people','טור אישי'),('news','ידיעה'),('magazine','כתבה מגזינית'),('about','על העיתון'),('post','פוסט')]
I={'about':'<path d="M4 5c3-1 6-1 8 1 2-2 5-2 8-1v14c-3-1-6-1-8 1-2-2-5-2-8-1zM12 6v14"/>','home':'<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>','news':'<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2M7 9h7M7 12.500h7M7 16h4"/>','magazine':'<path d="M12 3l5 7h-3l4 6H6l4-6H7zM12 16v5"/>','people':'<circle cx="12" cy="8" r="4"/><path d="M4 21c.8-4.500 4-7 8-7s7.200 2.500 8 7"/>','post':'<path d="M5 3h14v18H5z"/><circle cx="12" cy="10" r="3"/><path d="M9 17h6"/>','more':'<circle cx="5" cy="12" r="1.300"/><circle cx="12" cy="12" r="1.300"/><circle cx="19" cy="12" r="1.300"/>','moon':'<path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/>','sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600L19 19M19 5l-1.400 1.400M6.400 17.600L5 19"/>','menu':'<path d="M4 7h16M4 12h16M4 17h16"/>','share':'<path d="M12 15V3M8 7l4-4 4 4M5 12v8h14v-8"/>','l':'<path d="M15 5l-7 7 7 7"/>','r':'<path d="M9 5l7 7-7 7"/>','x':'<path d="M6 6l12 12M18 6L6 18"/>'}
def ic(n,c=''): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
def tabs(B,slug):
    return '<nav class="tabs" aria-label="ניווט">'+''.join(f'<a href="{B+(u+"/" if u else "") or "./"}"'+(' aria-current="page"' if u==slug else '')+f'>{ic(i)}<span>{t}</span></a>' for u,i,t in [('','home','שער'),('people','people','טור אישי'),('news','news','ידיעה'),('magazine','magazine','מגזינית'),('about','about','על העיתון'),('post','post','פוסט')])+'</nav>'
# הפתיחה מופיעה פעם אחת בכל ביקור, ולא למי שביקש פחות תנועה
DESC={'':'עקבות, העיתון הדיגיטלי של אביחי אהרוני: ידיעות, כתבות וסיפורים אישיים על ילדים, זמן מסך, חינוך בטבע וגששות. להורים, למחנכים ולמדריכים.',
'news':'סקר Common Sense Media: בני נוער בארה״ב מבלים כשמונה שעות ביום מול מסכים, ורק 47% נהנים מאוד מהרשתות החברתיות. ומה קורה בישראל, באוסטרליה ובניו יורק.',
'magazine':'איך מתנתקים מהמסך ומתחברים לטבע, גם בלי יער: מה לומדים ילדים בבית ספר יער בחוות פרלסטון, מה אומר המחקר ומה אפשר לנסות בפארק השכונתי.',
'people':'אביחי אהרוני, שליח הסוכנות היהודית בחוות פרלסטון במרילנד, כותב על השביעי באוקטובר מרחוק, על הבקתה ביער ועל הטבע שהמשיך לצמוח.',
'about':'עקבות הוא עיתון דיגיטלי על חינוך בטבע, גששות ויציאה מהמסכים, מאת אביחי אהרוני. מאיפה השם, למי העיתון מיועד ומה תמצאו בו.',
'post':'לצאת מהמסך, גם בלי יער: שש שקופיות להורים, למחנכים ולמדריכים, עם שלושה צעדים פשוטים שאפשר לנסות השבוע.'}
ME_LD={'@type':'Person','@id':'https://avihaydigital.com/#avihay','name':'אביחי אהרוני','alternateName':'Avihay Aharony','url':'https://avihaydigital.com/'}
SITE_LD={'@type':'WebSite','@id':URL+'#site','name':'עקבות','alternateName':['עיתון עקבות','עקבות, עיתון דיגיטלי'],'url':URL,'inLanguage':'he','author':ME_LD}
KIND={'news':('NewsArticle','teens','2026-10-30'),'magazine':('Article','forest','2026-12-14'),'people':('Article','flour',None),'post':('Article','sunset',None)}
def ld(slug,title,desc):
    u=URL+(slug+'/' if slug else '')
    if not slug: g=[SITE_LD]
    else:
        g=[{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'עקבות','item':URL},{'@type':'ListItem','position':2,'name':html.unescape(title),'item':u}]}]
        if slug in KIND:
            k,i,d=KIND[slug];a={'@type':k,'headline':html.unescape(title),'description':desc,'image':[f'{URL}img/{i}.webp'],'author':ME_LD,'publisher':ME_LD,'mainEntityOfPage':u,'inLanguage':'he','isPartOf':SITE_LD}
            if d:a['datePublished']=d
            g.append(a)
        else: g.append({'@type':'AboutPage','name':'על העיתון עקבות','description':desc,'url':u,'isPartOf':SITE_LD})
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')+'</script>'
OPEN="<script>try{if(!sessionStorage.getItem('ikvot-open')&&!location.hash&&!matchMedia('(prefers-reduced-motion:reduce)').matches){document.documentElement.classList.add('opening');sessionStorage.setItem('ikvot-open','1')}}catch(e){}</script>"
STEPS=[(800,840),(700,730),(650,850),(545,640),(500,755),(390,545),(345,660),(235,455),(190,570),(85,365)]
CURTAIN='<div class="curtain" aria-hidden="true"><svg viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid meet">'+''.join(f'<use href="#paw" width="92" height="92" transform="translate({x} {y-90}) rotate(-52 46 46)" style="animation-delay:{.15+i*.12:.2f}s"/>' for i,(x,y) in enumerate(STEPS))+'</svg></div>'
def page(slug,title,desc,main,trail=False):
    B='../' if slug else ''
    nav=''.join(f'<a href="{B}{s}/"'+(' aria-current="page"' if s==slug else '')+f'>{t}</a>' for s,t in NAV)
    full='עקבות | עיתון דיגיטלי על ילדים, מסכים וטבע | אביחי אהרוני' if not slug else 'על העיתון עקבות | אביחי אהרוני' if slug=='about' else f'{title} | עקבות'
    desc=DESC.get(slug,desc)
    h=f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#f7f8f6">
<link rel="canonical" href="{URL}{slug+'/' if slug else ''}"><link rel="icon" href="{B}icon.svg" type="image/svg+xml">
<meta property="og:type" content="{'article' if trail else 'website'}"><meta property="og:locale" content="he_IL"><meta property="og:site_name" content="עקבות"><meta property="og:title" content="{title or 'עקבות'}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{URL}{slug+'/' if slug else ''}"><meta property="og:image" content="{URL}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="אביחי אהרוני"><meta name="robots" content="max-image-preview:large">
{ld(slug,title,desc)}
<script>try{{var t=localStorage.getItem('ikvot-theme')}}catch(e){{}}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')</script>
{OPEN if not slug else ''}<link rel="preload" href="{B}fonts/heebo-he.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{B}style.css?v={V}"></head>
<body class="{'home' if not slug else 'in'}">{CURTAIN if not slug else ''}<a class="skip" href="#main">דילוג לתוכן</a>{PAW}
<header class="top"><div class="wrap bar"><a class="brand" href="{B or './'}" aria-label="עקבות, לעמוד הראשי">עקבות</a><nav class="nav" id="nav" aria-label="מדורי העיתון">{nav}</nav><button class="ico theme" aria-label="מעבר למצב לילה">{ic('moon','moon')}{ic('sun','sun')}</button></div>{'<div class="wrap trail" aria-hidden="true"></div>' if trail else ''}</header>
<main id="main">{main.replace('{B}',B)}</main>
<footer class="foot"><div class="wrap"><div><span class="brand">עקבות</span>{T(0,'עיתון דיגיטלי מאת')}</div><div>{T(0,'סדנת עיתונות').replace(' · ',', ')}</div></div></footer>
{tabs(B,slug)}<script src="{B}app.js?v={V}" defer></script></body></html>'''
    os.makedirs(f'{O}/{slug}',exist_ok=True);open(f'{O}/{slug}/index.html','w',encoding='utf-8').write(h)

def tools(by): return f'<p class="by">{by}</p>'
def nxt(slug,n,sec,t,i,alt): return f'<aside class="next"><div class="wrap tile"><div><p>הבא: <b>{n}. {sec}</b></p><h2><a href="{{B}}{slug}/">{t}</a></h2></div>{img(i,alt)}</div></aside>'
def src(items): return '<section class="src"><h2>מקורות</h2><ul>'+''.join(f'<li dir="auto">{x}</li>' for x in items)+'</ul></section>'

# כותרת הידיעה קוצרה לפי הערת המרצה (8 מילים)
def dots(n,k,c):
    R=-(-n//c)
    return f'<svg viewBox="0 0 {c*10} {R*10}" aria-hidden="true">'+''.join(f'<circle cx="{(c-1-i%c)*10+5}" cy="{i//c*10+5}" r="4"'+(' class="y"' if i<k else '')+'/>' for i in range(n))+'</svg>'
NEWS='סקר בארה״ב: שמונה שעות מסך ביום, ומעט הנאה'
NEWSD='רק 47% מהמשתמשים ברשתות החברתיות נהנים מהן מאוד. בבינה מלאכותית השיעור יורד ל-11%'
MAG=T(1,'שיעור מהיער');MAGD=T(1,'בחוות פרלסטון כל מפגש')
ME=T(0,'אני אביחי',-1) if False else T(0,'אני אביחי');MED=T(0,'נולדתי')
TEENS='בני נוער יושבים בשורה, כל אחד מול הטלפון שלו';FOREST='ילדים ומדריכים הולכים בשביל ביער, ליד בקתה מוארת'

# שער
def walk(w,h,pts,z,d=-42):
    return f'<svg class="walk {"wd" if w>h else "mb"}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMinYMax slice" aria-hidden="true">'+''.join(f'<use href="#paw" width="{z}" height="{z}" transform="translate({x} {y}) rotate({d} {z/2} {z/2})"/>' for i,(x,y) in enumerate(pts))+'</svg>'
W1=walk(1400,860,[(790,650),(700,555),(570,625),(480,530),(350,600),(260,505),(130,575)],84,-76)
W2=walk(390,560,[(270,365),(205,375),(178,305),(113,315),(86,245),(21,255)],44)
def story(n,slug,sec,time,t,d,i,alt): return f'''<section class="story"><div class="meta"><b>{n}</b><span>{sec}</span><span>{time}</span></div><div class="pic">{img(i,alt)}</div><div class="txt"><h2><a href="{{B}}{slug}/">{t}</a></h2><p class="dek">{d}</p></div></section>'''
FL='אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות';CF='קבוצה יושבת בלילה סביב מדורה בתוך מחסה עץ';SU='שני ילדים הולכים בשביל בשדה, מתחת לשמי שקיעה ורודים'
ABOUT=f'''<div><h3>{T(0,'השם')}</h3>{P(T(0,'עקבות הוא עיתון'))}</div><div><h3>{T(0,'למי זה מיועד')}</h3>{P(T(0,'הקהל המרכזי'))}</div><div><h3>{T(0,'הגישה')}</h3>{P(T(0,'קו הכתיבה'))}</div>'''
POST='לצאת מהמסך, גם בלי יער'
home=f'''<section class="cover">{img('forest',FOREST,False)}{W1}{W2}<div class="wrap"><h1>עקבות</h1><div class="foot2"><p>{T(0,'עיתון דיגיטלי על ילדים')}</p><p>גיליון 1, סתיו 2026</p><p>מאת אביחי אהרוני</p></div></div></section>
<div class="wrap">{story(1,'people','טור אישי','2 דקות קריאה',ME,MED,'flour',FL)}
{story(2,'news','ידיעה','2 דקות קריאה',NEWS,NEWSD,'teens',TEENS)}
{story(3,'magazine','כתבה מגזינית','4 דקות קריאה',MAG,MAGD,'campfire',CF)}
<section id="about" class="intro"><div class="meta"><b>4</b><span>{T(0,'על העיתון')}</span></div><h2><a href="{{B}}about/">{T(0,'עיתון דיגיטלי על ילדים')}</a></h2><p class="dek">{T(0,'ללמוד לקרוא סימנים')}</p>{ABOUT}</section>
{story(5,'post','פוסט אינסטגרם','6 שקופיות',POST,'הפוסט שמלווה את הכתבה המגזינית','sunset',SU)}</div>'''
page('','',f"{T(0,'עיתון דיגיטלי על ילדים')}. {T(0,'ללמוד לקרוא סימנים')}",home)

# ידיעה
k=T(0,'אנחנו רואים יותר מדי')
news=f'''<article class="art"><header><p class="sec"><b>2</b>ידיעה</p><h1>{NEWS}</h1><p class="dek">{NEWSD}</p>{tools('מאת <b>אביחי אהרוני</b><br>30.10.2026, שתי דקות קריאה')}</header>
<figure class="hero">{img('teens',TEENS,False)}<figcaption>{T(0,'יחד, וכל אחד')}</figcaption></figure>
<div class="body"><p class="open">{T(0,'בן נוער טיפוסי')}</p>
<section class="nums" aria-label="{T(0,'הסקר במספרים')}"><div>{dots(24,8,6)}<b>{T(0,'שמונה שעות')}</b>{T(0,'ביום מול מסכים')}</div><div>{dots(10,4,5)}<b>ארבעה מכל עשרה</b>{T(0,'בני נוער מול מסך')}</div><div>{dots(10,1,5)}<b>{T(0,'אחד מכל עשרה')}</b>{T(0,'מהמשתמשים בבינה')}</div></section>
<h2>מה מצא הסקר</h2>{P(T(0,'לפי הסקר, שנערך'))}<h2>{T(0,'קריאה מול גלילה')}</h2>{P(T(0,'ביום שעליו נשאלו'))}
<h2 id="israel">{T(0,'גם בישראל: הטלפון')}</h2>{P(T(0,'לפי סקר HBSC'))}
<blockquote>״{k}״<cite>{T(0,'אמר שר החינוך')}</cite></blockquote>{P(T(0,'לדבריו, בית הספר'))}
<h2 id="world">{T(0,'מאוסטרליה ועד')}</h2>{P(T(0,'גם בעולם מנסים'))}
<h2>{T(0,'טבע והרגשה טובה')}</h2>{P(T(0,'ומה קורה בחוץ'))}
<h2>{T(0,'ביער של פרלסטון')}</h2>{P(T(0,'בחוות פרלסטון שבמרילנד'))}
{src(T(0,'Common Sense Media: ').splitlines())}<p class="note">{T(0,'גילוי נאות')}</p></div></article>{nxt('magazine',3,'כתבה מגזינית',MAG,'campfire',CF)}'''
page('news',NEWS,NEWSD,news,True)

# כתבה מגזינית
s1=T(1,'היינו יוצאים');s=T(1,'מקורות: ').replace('מקורות: ','').splitlines();s=s[0].split('; ')+s[1:]
mag=f'''<article class="art"><header><p class="sec"><b>3</b>כתבה מגזינית</p><h1>{MAG}</h1><p class="dek">{MAGD}</p>{tools('מאת <b>אביחי אהרוני</b><br>14.12.2026, ארבע דקות קריאה')}</header>
<figure class="hero">{img('forest',FOREST,False)}<figcaption>{T(1,'הליכה בשביל')}</figcaption></figure>
<div class="body"><p class="open">{T(1,'בחווה קיימנו')}</p><h2>{T(1,'קודם החושים')}</h2>{P(s1)}
<figure class="wide">{img('campfire','קבוצה יושבת בלילה סביב מדורה בתוך מחסה עץ')}<figcaption>{T(1,'ערב סביב')}</figcaption></figure>
<h2>{T(1,'הדקות הכי')}</h2>{P(T(1,'כל מפגש של'))}
<h2>{T(1,'למה זה דחוף')}</h2>{P(T(1,'בישראל, לפי'))}<h2>{T(1,'מה אומר')}</h2>{P(T(1,'חוקרים מאוניברסיטת'))}
<figure class="tall">{img('sunset','שני ילדים הולכים בשביל בשדה, מתחת לשמי שקיעה ורודים')}<figcaption>{T(1,'הליכה בשקיעה')}</figcaption></figure>
<h2>{T(1,'ובלי יער?')}</h2>{P(T(1,'לא חייבים'))}
{src(s)}<p class="note">{T(1,'גילוי נאות')}</p></div></article>{nxt('about',4,'על העיתון',T(0,'עיתון דיגיטלי על ילדים'),'shelter','מחסה מגזעי עץ, ובתוכו קבוצה סביב מדורה')}'''
page('magazine',MAG,MAGD,mag,True)

# טור אישי
me=P(T(0,'חזרתי מתפילת')).replace('<p>','<p class="open">',1)
ppl=f'''<article class="art"><header><p class="sec"><b>1</b>טור אישי</p><h1>{ME}</h1><p class="dek">{MED}</p>{tools('מאת <b>אביחי אהרוני</b><br>שתי דקות קריאה')}</header>
<div class="hero duo"><figure>{img('flour','אביחי ומדריך נוסף מכינים קמח מחיטה עם שתי ילדות',False)}<figcaption>{T(0,'מכינים קמח')}</figcaption></figure><figure>{img('guitar','אביחי מנגן בגיטרה מול קהל של בני נוער עם דגלי ישראל')}<figcaption>{T(0,'אביחי בפעילות')}</figcaption></figure></div>
<div class="body">{me.replace('class="open"','')}</div></article>{nxt('news',2,'ידיעה',NEWS,'teens',TEENS)}'''
page('people',ME,MED,ppl,True)


# פוסט
def sl(i,body): return f'<div class="slide" role="group">{img(i,"")}<div><i>עקבות</i>{body}</div></div>'
slides=sl('forest','<b>לצאת<br>מהמסך</b><span class="low" style="font-weight:600">שיעור מהיער, גם בלי יער</span><small>צילום: אביחי אהרוני</small>')+sl('snow-blue','<span>בישראל</span><b>שש שעות ויותר</b><span class="low">כך נראה היום מול מסך, מחוץ לבית הספר, אצל כמעט 30% מתלמידי ז׳ עד י״ב בישראל.</span><span style="font-weight:700;margin-top:3cqw">טלפון בתיק מפנה זמן.<br>הוא לא ממלא אותו.</span><small>מקור: סקר HBSC 2025, בפרסום משרד הבריאות, 2026</small>')+sl('campfire','<b>קודם<br>החושים</b><span class="low">פותחים במשחק קצר שפותח את החושים, ואז יוצאים לטיול ומסתכלים על עקבות.</span><small>צילום: אביחי אהרוני</small>')+sl('sunset','<b>ואז, שקט</b><span class="low">כל ילד לבד בנקודה שלו. בלי טלפון ובלי משימה. אף אחד לא אומר לו מה לחשוב.</span><small>צילום: אביחי אהרוני</small>')+sl('snow-dusk','<span>המחקר</span><b>120<br>דקות</b><span class="low">בשבוע בטבע נקשרו לבריאות ולהרגשה טובה יותר. אפשר לחלק אותן לכמה יציאות.</span><span style="font-weight:700;margin-top:3cqw">זה קשר, לא הוכחה שהטבע הוא הגורם.</span><small>מקור: אוניברסיטת אקסטר, 2019, כ-20 אלף מבוגרים</small>')+sl('firepit','<b>נסו השבוע</b><ol><li>משחק קצר שפותח את החושים</li><li>לעצום עיניים ולספור קולות</li><li>חמש דקות כל אחד לבד, בלי טלפון. גם ההורים.</li></ol><span class="low" style="font-weight:700">הכתבה המלאה בקישור בפרופיל</span>')
post=f'''<div class="wrap post"><div class="reel"><div class="slides" tabindex="0" role="region" aria-label="קרוסלה, שש שקופיות">{slides}</div><div class="ctl"><button class="ico p" aria-label="לשקופית הקודמת">{ic('r')}</button><div class="dots"></div><button class="ico n" aria-label="לשקופית הבאה">{ic('l')}</button></div></div><div><p class="sec"><b>5</b>{T(3,'פוסט אינסטגרם')}</p><h1>{POST}</h1><div class="cap">{P(T(3,'בחווה בפרלסטון'))}</div></div></div><aside class="next"><div class="wrap end"><a class="btn" href="{{B}}">חזרה לשער</a></div></aside>'''
page('post',POST,'הפוסט שמלווה את הכתבה המגזינית',post)
F=[('ידיעות','מחקרים חדשים','news'),('כתבות עומק','סיפורים מהשטח','magazine'),('קולות מהשטח','דברים שאומרים','people'),('פוסטים','רעיונות קצרים','post')]
ab=f'''<article class="art"><header><p class="sec"><b>4</b>{T(0,'על העיתון')}</p><h1>{T(0,'עיתון דיגיטלי על ילדים')}</h1><p class="dek">{T(0,'ללמוד לקרוא סימנים')}</p></header>
<figure class="hero">{img('shelter','מחסה מגזעי עץ, ובתוכו קבוצה סביב מדורה',False)}<figcaption>{T(0,'מחסה ביער של')}</figcaption></figure>
<div class="body"><h2>{T(0,'השם')}</h2>{P(T(0,'עקבות הוא עיתון'))}<h2>{T(0,'למי זה מיועד')}</h2>{P(T(0,'הקהל המרכזי'))}<h2>{T(0,'הגישה')}</h2>{P(T(0,'קו הכתיבה'))}
<h2>{T(0,'מה תמצאו')}</h2><ul class="what">{''.join(f'<li><b><a href="{{B}}{u}/">{a}</a></b>{T(0,b)}</li>' for a,b,u in F)}</ul></div></article>{nxt('post',5,'פוסט אינסטגרם',POST,'sunset',SU)}'''
page('about',T(0,'עיתון דיגיטלי על ילדים'),T(0,'ללמוד לקרוא סימנים'),ab)
os.makedirs(f'{O}/farm',exist_ok=True);open(f'{O}/farm/index.html','w').write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>עקבות</title><meta http-equiv="refresh" content="0;url=../"><a href="../">עקבות</a>')
open(O+'/icon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#00713a"/><g transform="translate(4 4)" fill="#fff">'+re.search(r'<circle.*</symbol>',PAW)[0].replace('</symbol>','')+'</g></svg>')
