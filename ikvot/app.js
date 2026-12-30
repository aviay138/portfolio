const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const keep={get(k){try{return localStorage.getItem('ikvot-'+k)}catch{return null}},set(k,v){try{localStorage.setItem('ikvot-'+k,v)}catch{}}};
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const toast=t=>{const e=$('.toast');e.textContent=t;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),2200)};
const copy=async(t,m)=>{try{await navigator.clipboard.writeText(t);toast(m)}catch{toast('ההעתקה נחסמה. אפשר לסמן ולהעתיק ידנית')}};

// תפריט ומצב לילה
const theme=$('.theme'),root=document.documentElement;
const paint=()=>{const d=root.dataset.theme==='dark';$('.theme2').textContent=d?'מצב יום':'מצב לילה';theme.setAttribute('aria-label',d?'מעבר למצב יום':'מעבר למצב לילה');$('meta[name=theme-color]').content=d?'#0e1411':'#f7f8f6'};
const flip=()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';keep.set('theme',root.dataset.theme);paint()};theme.onclick=flip;$('.theme2').onclick=flip;paint();

// גיליון "עוד"
const sheet=$('.sheet');
$('[data-more]').onclick=()=>sheet.showModal();$('[data-close]').onclick=()=>sheet.close();
sheet.onclick=e=>{if(e.target===sheet)sheet.close()};

// השער: הסרגל העליון מתמלא אחרי הכרזה
const cover=$('.cover');
if(cover){
  new IntersectionObserver(([e])=>$('.top').classList.toggle('solid',!e.isIntersecting),{rootMargin:'-70px 0px 0px'}).observe(cover);
}

// שביל העקבות: מתקדם יחד עם הקריאה
const trail=$('.trail');
if(trail){
  const n=innerWidth<700?14:34;
  trail.innerHTML='<svg viewBox="0 0 24 24"><use href="#paw"/></svg>'.repeat(n);
  const p=[...trail.children],body=$('.body');let wait;
  const walk=()=>{wait=0;const r=body.getBoundingClientRect(),x=(innerHeight*.8-r.top)/r.height;p.forEach((e,i)=>e.classList.toggle('on',x>i/n&&scrollY>40))};
  addEventListener('scroll',()=>{wait||(wait=requestAnimationFrame(walk))},{passive:true});walk();
}

// גודל טקסט ושיתוף
let size=+(keep.get('size')||1.19);const fit=()=>root.style.setProperty('--read',size+'rem');fit();
$$('[data-size]').forEach(b=>b.onclick=()=>{size=Math.min(1.7,Math.max(1.05,+(size+ +b.dataset.size).toFixed(2)));fit();keep.set('size',size)});
const url=location.origin+location.pathname;
$$('[data-wa]').forEach(a=>a.href='https://wa.me/?text='+encodeURIComponent(document.title+'\n'+url));
$$('[data-fb]').forEach(a=>a.href='https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url));
$$('[data-link]').forEach(b=>b.onclick=()=>copy(url,'הקישור הועתק'));
$$('[data-share]').forEach(b=>b.onclick=()=>navigator.share?navigator.share({title:document.title,url}).catch(()=>{}):copy(url,'הקישור הועתק'));

// תמונות במסך מלא
const box=$('.box'),phs=$$('.ph');
if(box&&phs.length){
  let i=0;const show=k=>{i=(k+phs.length)%phs.length;const m=$('img',phs[i]);$('img',box).src=m.src;$('img',box).alt=m.alt;$('.t',box).textContent=phs[i].innerText.trim()||m.alt};
  phs.forEach((b,k)=>b.onclick=()=>{show(k);box.showModal()});
  $('.n',box).onclick=()=>show(i+1);$('.p',box).onclick=()=>show(i-1);$('.x',box).onclick=()=>box.close();
  box.onclick=e=>{if(e.target===box)box.close()};
  box.onkeydown=e=>{if(e.key==='ArrowLeft')show(i+1);if(e.key==='ArrowRight')show(i-1)};
  let x0;box.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});
  box.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)show(i+(d>0?1:-1))});
}

// הקרוסלה
const sl=$('.slides');
if(sl){
  const all=[...sl.children],dots=$('.dots');let at=0;
  all.forEach((_,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','שקופית '+(k+1));b.onclick=()=>go(k);dots.append(b)});
  const mark=()=>{at=Math.round(Math.abs(sl.scrollLeft)/sl.clientWidth);[...dots.children].forEach((d,k)=>k===at?d.setAttribute('aria-current','true'):d.removeAttribute('aria-current'))};
  const go=k=>sl.scrollTo({left:-Math.max(0,Math.min(all.length-1,k))*sl.clientWidth,behavior:calm?'auto':'smooth'});
  $('.reel .n').onclick=()=>go(at+1);$('.reel .p').onclick=()=>go(at-1);
  sl.onkeydown=e=>{if(e.key==='ArrowLeft'){e.preventDefault();go(at+1)}if(e.key==='ArrowRight'){e.preventDefault();go(at-1)}};
  sl.addEventListener('scroll',mark,{passive:true});mark();
  $('[data-cap]').onclick=()=>copy($('.cap').innerText,'הכיתוב הועתק');
}

// חמש דקות של שקט
const q=$('.quiet');
if(q){
  let raf,lock,ac,end;const LEN=300000;
  const ding=()=>{[0,.9,1.8].forEach(t=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=528;g.gain.setValueAtTime(0,ac.currentTime+t);g.gain.linearRampToValueAtTime(.22,ac.currentTime+t+.02);g.gain.exponentialRampToValueAtTime(.0001,ac.currentTime+t+2.4);o.connect(g).connect(ac.destination);o.start(ac.currentTime+t);o.stop(ac.currentTime+t+2.5)})};
  const tick=()=>{const left=end-Date.now();$('.go',q).style.strokeDashoffset=100*(1-Math.max(0,left)/LEN);if(left<=0){$('p',q).textContent='עברו חמש דקות. מה שמעתם?';$('.stop',q).textContent='סיום';$('.after',q).hidden=false;ding();return}raf=setTimeout(tick,500)};
  $('[data-sit]').onclick=async()=>{ac=new(window.AudioContext||window.webkitAudioContext)();ac.resume();$('p',q).textContent='אפשר להניח את הטלפון. צליל יגיד מתי נגמר.';$('.stop',q).textContent='לעצור';$('.after',q).hidden=true;end=Date.now()+LEN;q.showModal();tick();try{lock=await navigator.wakeLock.request('screen')}catch{}};
  $('.stop',q).onclick=()=>q.close();
  q.addEventListener('close',()=>{clearTimeout(raf);lock?.release?.();lock=null;ac?.close()});
}
