const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];

// מצב יום ולילה
const root=document.documentElement,theme=$('.theme');
const paint=()=>{const d=root.dataset.theme==='dark';theme.setAttribute('aria-label',d?'מעבר למצב יום':'מעבר למצב לילה');$('meta[name=theme-color]').content=d?'#0e1411':'#f7f8f6'};
theme.onclick=()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('ikvot-theme',root.dataset.theme)}catch{}paint()};paint();

// בשער: הסרגל העליון מתמלא אחרי הכרזה
const cover=$('.cover');
if(cover)new IntersectionObserver(([e])=>$('.top').classList.toggle('solid',!e.isIntersecting),{rootMargin:'-70px 0px 0px'}).observe(cover);

// עקבות שמראות כמה נשאר לקרוא
const trail=$('.trail');
if(trail){
  const n=innerWidth<700?14:34,body=$('.body');
  trail.innerHTML='<svg viewBox="0 0 24 24"><use href="#paw"/></svg>'.repeat(n);
  const p=[...trail.children];let wait;
  const walk=()=>{wait=0;const r=body.getBoundingClientRect(),x=(innerHeight*.8-r.top)/r.height;p.forEach((e,i)=>e.classList.toggle('on',x>i/n&&scrollY>40))};
  addEventListener('scroll',()=>{wait||(wait=requestAnimationFrame(walk))},{passive:true});walk();
}

// הקרוסלה
const sl=$('.slides');
if(sl){
  const all=[...sl.children],dots=$('.dots'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let at=0;
  const go=k=>sl.scrollTo({left:-Math.max(0,Math.min(all.length-1,k))*sl.clientWidth,behavior:calm?'auto':'smooth'});
  all.forEach((_,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','שקופית '+(k+1));b.onclick=()=>go(k);dots.append(b)});
  const mark=()=>{at=Math.round(Math.abs(sl.scrollLeft)/sl.clientWidth);[...dots.children].forEach((d,k)=>k===at?d.setAttribute('aria-current','true'):d.removeAttribute('aria-current'))};
  $('.reel .n').onclick=()=>go(at+1);$('.reel .p').onclick=()=>go(at-1);
  sl.onkeydown=e=>{if(e.key==='ArrowLeft'){e.preventDefault();go(at+1)}if(e.key==='ArrowRight'){e.preventDefault();go(at-1)}};
  sl.addEventListener('scroll',mark,{passive:true});mark();
}

// הפתיחה: נגיעה, גלילה או מקש מדלגים עליה
if(root.classList.contains('opening')){
  const end=()=>root.classList.remove('opening');
  ['pointerdown','wheel','keydown','touchmove'].forEach(t=>addEventListener(t,end,{once:true,passive:true}));
  setTimeout(end,3800);
}
