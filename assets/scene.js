/* avihaydigital.com: the 3D objects. Everything is modelled in code (three.js r170, kept in assets/vendor/three).
   main.js holds the texts, colours and links. The small pictures in assets/obj are stills of these same objects. */
import * as T from 'three';
import {RoundedBoxGeometry} from './vendor/three/RoundedBoxGeometry.js';
import {RoomEnvironment} from './vendor/three/RoomEnvironment.js';

export async function start(cv,slides,first){
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const R=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});
R.setPixelRatio(Math.min(devicePixelRatio,2));R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
R.toneMapping=T.NeutralToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(26,1,.1,60);
const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.55;
const sun=new T.DirectionalLight('#fff6e6',2.4);sun.position.set(-3,5,4);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);
Object.assign(sun.shadow.camera,{left:-2.6,right:2.6,top:2.6,bottom:-2.6,near:1,far:14});sun.shadow.normalBias=.03;sun.shadow.radius=5;S.add(sun);

// ---------- helpers ----------
const mat=(c,r=.5,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:r,...o});
const G=()=>new T.Group();
function add(g,geo,m,x=0,y=0,z=0,rx=0,ry=0,rz=0){const o=new T.Mesh(geo,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=o.receiveShadow=true;g.add(o);return o}
const box=(w,h,d,r=.03)=>new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01));
const cyl=(a,b,h,o=false)=>new T.CylinderGeometry(a,b,h,48,1,o);
const tube=(p,r,n=120,closed=false)=>new T.TubeGeometry(new T.CatmullRomCurve3(p.map(a=>new T.Vector3(...a)),closed),n,r,12,closed);
const ext=(s,d,b=.05)=>{const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:6,curveSegments:32});g.translate(0,0,-d/2);return g};
function tex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function bubble(w,h,r=.2){const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+r*1.1,y-.24);s.lineTo(x+r*2.4,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
const metal=c=>mat(c,.25,{metalness:1});

// ---------- objects ----------
const make={
desk(){const g=G(),wood=mat('#c79a68',.55),dark=mat('#8a5f3c',.6),cream=mat('#f6ecd8',.6),pink=mat('#e8476f',.35,{clearcoat:.6}),brass=metal('#d9b36a');
 add(g,cyl(1.62,1.62,.12),mat('#f0dfc4',.8),0,-1.2,0);add(g,cyl(1.3,1.3,.03),mat('#e8476f',.95),0,-1.125,0);add(g,cyl(1.08,1.08,.035),mat('#f3b7c4',.95),0,-1.122,0);
 add(g,box(2.5,.1,1.15,.04),wood,0,-.1,0);
 for(const x of[-1.1,1.1])for(const z of[-.42,.42])add(g,cyl(.05,.035,1),dark,x,-.62,z);
 add(g,box(.72,.3,.9,.03),dark,.66,-.3,0);add(g,box(.62,.2,.03,.02),wood,.66,-.3,.455);add(g,new T.SphereGeometry(.035,24,16),brass,.66,-.3,.49);
 // books
 [['#1f4fa8',.62,.1,.44,.1],['#f3c93a',.56,.08,.42,-.14],['#e8476f',.52,.11,.4,.22]].reduce((y,[c,w,h,d,r])=>{const b=G();
  add(b,box(w,.018,d,.008),mat(c,.5),0,h/2-.009,0);add(b,box(w,.018,d,.008),mat(c,.5),0,-h/2+.009,0);add(b,box(.02,h,d,.009),mat(c,.5),-w/2+.01,0,0);add(b,box(w-.05,h-.036,d-.04,.005),cream,-.005,0,0);
  b.position.set(.82,y+h/2,-.12);b.rotation.y=r;g.add(b);return y+h},-.05);
 // mug
 add(g,cyl(.095,.085,.2),mat('#ffffff',.25,{clearcoat:1}),.78,.345,-.1);add(g,cyl(.08,.08,.01),mat('#4a2a18',.3),.78,.442,-.1);add(g,new T.TorusGeometry(.06,.016,12,32),mat('#ffffff',.25),.9,.345,-.1);
 // laptop
 const lap=G(),al=metal('#cfd6dc');add(lap,box(.86,.03,.56,.014),al,0,0,0);add(lap,box(.74,.006,.26,.003),mat('#20252c',.7),0,.016,-.08);
 const lid=G();add(lid,box(.86,.56,.024,.011),al,0,.28,0);
 const scr=tex(640,416,(c,w,h)=>{c.fillStyle='#fdfaf2';c.fillRect(0,0,w,h);c.direction='rtl';c.fillStyle='#0b4a4c';c.fillRect(0,0,w,84);c.fillStyle='#fff';c.font='700 58px Karantina,Arial';c.fillText('חדר הלימוד',w-28,62);['#dc3a72','#3f78f5','#e3c21a','#ee9fb8'].forEach((k,i)=>{c.fillStyle=k;c.fillRect(28+i*148,116,136,132)});c.fillStyle='#c9d3cf';[280,316,352].forEach((y,i)=>c.fillRect(28+i*70,y,584-i*70,18))});
 add(lid,new T.PlaneGeometry(.8,.5),new T.MeshBasicMaterial({map:scr,toneMapped:false}),0,.285,.0135).castShadow=false;lid.position.set(0,.01,-.27);lid.rotation.x=-.28;lap.add(lid);lap.position.set(.02,-.035,.1);g.add(lap);
 // open notebook + pencil
 add(g,box(.36,.025,.42,.01),cream,-.68,-.035,.28,0,.25,0);add(g,cyl(.013,.013,.36),mat('#f3c93a',.4),-.66,-.008,.28,Math.PI/2,0,.7);
 // lamp
 const p=(...a)=>new T.Vector3(...a),rod=(a,b)=>{const d=b.clone().sub(a),m=add(g,cyl(.022,.022,d.length()),brass);m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(p(0,1,0),d.normalize())};
 const a=p(-.98,-.02,-.3),b=p(-1.18,.62,-.3),c=p(-.62,1.12,-.22);add(g,cyl(.17,.19,.05),pink,a.x,-.03,a.z);rod(a,b);rod(b,c);add(g,new T.SphereGeometry(.045,24,16),pink,b.x,b.y,b.z);
 const sh=G();add(sh,new T.LatheGeometry([[.05,.2],[.09,.16],[.13,.06],[.27,-.18],[.255,-.18],[.12,.04],[.05,.1]].map(q=>new T.Vector2(...q)),48),mat('#e8476f',.35,{side:T.DoubleSide,clearcoat:.6}));
 const bulb=add(sh,new T.SphereGeometry(.085,24,16),new T.MeshBasicMaterial({color:'#fff3c4'}),0,-.06,0);bulb.castShadow=false;
 const beam=tex(8,128,(k,w,h)=>{const q=k.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(255,236,170,.42)');q.addColorStop(1,'rgba(255,236,170,0)');k.fillStyle=q;k.fillRect(0,0,w,h)});
 const cone=new T.Mesh(cyl(.25,.58,.95,true),new T.MeshBasicMaterial({map:beam,transparent:true,depthWrite:false,side:T.DoubleSide,toneMapped:false}));cone.position.y=-.65;sh.add(cone);
 sh.position.copy(c);sh.rotation.z=.3;g.add(sh);const pl=new T.PointLight('#ffdf9a',2.2,2.6);pl.position.set(-.5,.75,-.1);g.add(pl);
 // plant
 add(g,cyl(.13,.1,.2),mat('#ffffff',.6),1.08,.05,.3);for(let i=0;i<9;i++){const l=add(g,new T.SphereGeometry(.12,20,14),mat(i%2?'#2f8f5b':'#58b56f',.6),1.08+Math.cos(i*2.4)*.09,.25+i*.022,.3+Math.sin(i*2.4)*.09);l.scale.set(.42,1.25,.22);l.rotation.set(Math.sin(i*2.4)*.8,-i*2.4,-Math.cos(i*2.4)*.8)}
 g.position.y=.08;g.userData.pitch=.28;g.userData.yaw=-.35;return g},

bandana(){const g=G(),rope=[];for(let i=0;i<=20;i++){const t=i/20;rope.push([-1.85+t*3.7,1.2-Math.sin(t*Math.PI)*.22,0])}
 add(g,tube(rope,.025,80),mat('#fff6df',.8));
 const cloth=(c,d,x,y,z,W,H,ph,face)=>{const N=36,geo=new T.PlaneGeometry(1,1,N,N),p=geo.attributes.position,uv=geo.attributes.uv;
  for(let i=0;i<p.count;i++){const u=uv.getX(i),v=1-uv.getY(i),k=1-v*.985,X=(u-.5)*W*k;p.setXYZ(i,X,-v*H-Math.sin(u*Math.PI)*.07*(1-v),Math.sin(X*4.6+ph+v*1.8)*.09*(.35+v)+v*v*.12);uv.setXY(i,.5+(u-.5)*k,1-v)}
  geo.computeVertexNormals();
  const t=tex(900,900,(q,w,h)=>{q.fillStyle=c;q.fillRect(0,0,w,h);q.strokeStyle='#fff';q.lineWidth=11;q.setLineDash([34,22]);q.lineCap='round';q.beginPath();q.moveTo(95,52);q.lineTo(w-95,52);q.lineTo(w/2,h-110);q.closePath();q.stroke();q.setLineDash([]);
   q.fillStyle=d;for(let r=0;r<9;r++)for(let k=0;k<13;k++){const X=k*74+(r%2)*37,Y=112+r*84;if(Math.abs(X-w/2)<(w/2-150)*(1-Y/h)+30&&!(face&&Math.abs(X-w/2)<185&&Y>150&&Y<470)){q.beginPath();q.arc(X,Y,12,0,7);q.fill()}}
   if(face){q.fillStyle='#1d1b4c';for(const X of[-88,88]){q.beginPath();q.ellipse(w/2+X,270,26,33,0,0,7);q.fill()}q.fillStyle='#fff';for(const X of[-80,96]){q.beginPath();q.arc(w/2+X,258,9,0,7);q.fill()}q.strokeStyle='#1d1b4c';q.lineWidth=15;q.lineCap='round';q.beginPath();q.arc(w/2,300,66,.25,Math.PI-.25);q.stroke();q.fillStyle='#ffb3c7';for(const X of[-150,150]){q.beginPath();q.arc(w/2+X,322,26,0,7);q.fill()}}});
  const o=add(g,geo,new T.MeshPhysicalMaterial({map:t,roughness:.8,side:T.DoubleSide,sheen:.6}),x,y,z);
  for(const s of[-1,1]){const px=x+s*W*.43;add(g,box(.07,.3,.06,.02),mat('#e3b777',.6),px,y+.02,z+.05);add(g,box(.07,.3,.06,.02),mat('#c99a58',.6),px,y+.02,z-.05)}return o};
 cloth('#6a3fd0','#b79bff',-1.08,1.02,-.1,1.15,1.35,.4,true);cloth('#1f9d5b','#8fe3b4',1.08,1.02,-.1,1.15,1.35,2.1,true);cloth('#e8305c','#ffc2d0',0,.96,.16,1.75,2.15,1.2,true);
 g.position.y=.1;const w=G();w.add(g);w.userData={yaw:.25,pitch:.02};return w},

bowl(){const g=G(),br=mat('#d9c98f',.22,{metalness:1}),dk=mat('#a8965c',.3,{metalness:1}),P=a=>new T.LatheGeometry(a.map(q=>new T.Vector2(...q)),96);
 add(g,P([[0,-.62],[.42,-.62],[.72,-.5],[.98,-.2],[1.1,.2],[1.12,.42],[1.09,.46],[1.05,.42],[1.02,.2],[.9,-.17],[.66,-.42],[.4,-.52],[0,-.52]]),new T.MeshPhysicalMaterial({color:'#d9c98f',roughness:.22,metalness:1,side:T.DoubleSide}));
 for(const[y,r]of[[.3,1.118],[.22,1.11],[-.1,1.035]])add(g,new T.TorusGeometry(r,.014,10,96),dk,0,y,0,Math.PI/2);
 for(let i=0;i<26;i++){const t=i/26*Math.PI*2;add(g,new T.SphereGeometry(.036,14,10),dk,Math.cos(t)*1.09,.07,Math.sin(t)*1.09)}
 const em=mat('#1c6b52',.85,{sheen:1,sheenColor:new T.Color('#7fd0b0')}),c=add(g,new T.SphereGeometry(1,64,40),em,0,-.86,0);c.scale.set(1.28,.36,1.28);add(g,new T.TorusGeometry(1.22,.045,14,90),mat('#e9dfc2',.8),0,-.86,0,Math.PI/2);
 for(let i=0;i<14;i++){const t=i/14*Math.PI*2;add(g,new T.SphereGeometry(.055,16,12),mat('#e9dfc2',.8),Math.cos(t)*1.28,-.87,Math.sin(t)*1.28)}
 const m=G();add(m,cyl(.055,.07,1.5),mat('#7a4f30',.5),0,.25,0);add(m,cyl(.14,.14,.48),mat('#f3ead2',.95),0,-.62,0);add(m,new T.SphereGeometry(.14,28,18),mat('#f3ead2',.95),0,-.86,0);add(m,new T.TorusGeometry(.142,.02,10,40),mat('#1c6b52',.7),0,-.42,0,Math.PI/2);
 m.position.set(1.18,.75,.42);m.rotation.set(.25,0,-.42);g.add(m);
 [.95,1.22,1.5].forEach((r,i)=>{const o=new T.Mesh(new T.TorusGeometry(r,.013,10,110),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.85-.24*i,toneMapped:false}));o.position.y=.78+i*.27;o.rotation.x=Math.PI/2;g.add(o);(g.userData.floaters??=[]).push(o)});g.userData.floaters.push(m);
 const w=G();g.position.y=.02;w.add(g);w.userData={floaters:g.userData.floaters,yaw:-.2,pitch:.32};return w},

gate(){const g=G(),arch=(w,h,c=0)=>{const s=c?new T.Path():new T.Shape(),r=w/2;s.moveTo(-r,0);s.lineTo(-r,h-r*1.15);s.bezierCurveTo(-r,h-r*.35,-r*.45,h-r*.08,0,h);s.bezierCurveTo(r*.45,h-r*.08,r,h-r*.35,r,h-r*1.15);s.lineTo(r,0);s.lineTo(-r,0);return s};
 const C=['#0b6f8f','#19a7bd','#7fe3e0','#ffffff','#8d6bf5','#d83c9a','#ff86b8','#f7e27a','#54d6a8','#2b8df0','#7a4df0','#ffffff'];
 C.forEach((c,i)=>{const k=Math.pow(.86,i),W=2.7*k,H=3.05*k,s=arch(W,H);s.holes.push(arch(W*.84,H*.915,1));add(g,ext(s,.17,.022),mat(c,.35,{clearcoat:.6,emissive:c,emissiveIntensity:.1+.025*i}),0,-1.5+(1-k)*.62,.95-i*.27)});
 const glow=tex(128,128,c=>{const q=c.createRadialGradient(64,74,2,64,74,66);q.addColorStop(0,'#fffef0');q.addColorStop(.5,'#ffe98a');q.addColorStop(1,'#ff9fc9');c.fillStyle=q;c.fillRect(0,0,128,128)}),k=Math.pow(.86,11);
 const l=new T.Mesh(new T.PlaneGeometry(2.4*k,2.9*k),new T.MeshBasicMaterial({map:glow,toneMapped:false}));l.position.set(0,-1.5+(1-k)*.62+1.45*k,-2.1);g.add(l);
 for(let i=0;i<3;i++)add(g,box(3+i*.28,.1,.5+i*.3,.03),mat(['#e9f6f7','#cfe9ec','#b4dbe1'][i],.7),0,-1.56-i*.09,1.02+i*.05);
 const pl=new T.PointLight('#fff1b8',3,5);pl.position.set(0,-.5,-1.2);g.add(pl);g.position.set(0,.16,-.1);g.scale.setScalar(.93);const w=G();w.add(g);w.userData={yaw:-.42,pitch:.06};return w},

all(){const g=G(),f=[];const put=(n,x,y,z,s,ry,rx=.1)=>{const o=make[n]();o.traverse(q=>{if(q.isPointLight)q.visible=false});const w=G();w.add(o);w.position.set(x,y,z);w.scale.setScalar(s);w.rotation.set(rx,ry,0);g.add(w);f.push(w)};
 put('desk',0,-.78,.62,.66,-.18,.2);put('bandana',-1.22,1.12,-.55,.46,.3,0);put('gate',1.32,.72,-.7,.5,-.42,.05);put('oud',-1.24,-.2,-.2,.56,.5,0);f[3].rotation.z=.16;put('bowl',1.42,-.98,.6,.34,-.2,.3);
 /* Avihay himself, standing behind the desk and always facing the visitor */
 const t=new T.TextureLoader().load(new URL('../img/avihay-cut.webp',import.meta.url).href);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 const me=new T.Mesh(new T.PlaneGeometry(1.62*578/788*1.38,1.62*1.38),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false}));me.position.set(0,.29,.08);g.add(me);
 g.userData={floaters:f,yaw:0,pitch:.04,me};return g},

oud(){const g=G(),A=[[0,-1.02],[.3,-1],[.55,-.88],[.68,-.62],[.7,-.36],[.62,-.02],[.45,.32],[.27,.62],[.13,.86],[.1,.98]],cv=new T.SplineCurve(A.map(q=>new T.Vector2(...q))).getPoints(60);
 const st=tex(512,8,(c,w,h)=>{for(let i=0;i<16;i++){c.fillStyle=i%2?'#7a3d1d':'#d9a25d';c.fillRect(i*w/16,0,w/16+1,h)}});
 add(g,new T.LatheGeometry(cv,72,Math.PI/2,Math.PI),new T.MeshPhysicalMaterial({map:st,roughness:.3,clearcoat:.8,side:T.DoubleSide}));
 const s=new T.Shape([...cv,...cv.slice().reverse().map(p=>new T.Vector2(-p.x,p.y))]);add(g,ext(s,.03,.012),mat('#f0cf96',.45,{clearcoat:.4}),0,0,.01);
 const ros=(x,y,r)=>{add(g,new T.CircleGeometry(r,48),mat('#2a140b',.8),x,y,.036).castShadow=false;add(g,new T.TorusGeometry(r,.018,10,50),mat('#7a3d1d',.4),x,y,.036);for(let i=0;i<8;i++){const t=i/8*Math.PI*2;add(g,new T.TorusGeometry(r*.36,.008,8,28),mat('#e8bd7c',.5),x+Math.cos(t)*r*.55,y+Math.sin(t)*r*.55,.042)}};
 ros(0,.02,.2);ros(-.3,-.36,.1);ros(.3,-.36,.1);
 add(g,box(.2,.72,.09,.03),mat('#7a3d1d',.35,{clearcoat:.6}),0,1.28,-.02);add(g,box(.17,.98,.03,.01),mat('#22130c',.3,{clearcoat:.6}),0,1.17,.04);add(g,box(.52,.06,.05,.02),mat('#3a1d0e',.4),0,-.72,.055);
 const h=G();add(h,box(.17,.62,.1,.03),mat('#7a3d1d',.35,{clearcoat:.6}),0,.3,0);for(let i=0;i<5;i++)for(const q of[-1,1]){add(h,cyl(.016,.012,.16),mat('#22130c',.4),q*.15,.1+i*.105,0,0,0,Math.PI/2);add(h,new T.SphereGeometry(.03,14,10),mat('#f0cf96',.4),q*.24,.1+i*.105,0)}h.position.set(0,1.62,0);h.rotation.x=-1.05;g.add(h);
 for(let i=0;i<6;i++){const x=(i-2.5);const a=new T.Vector3(x*.075,-.72,.09),b=new T.Vector3(x*.024,1.63,.062),d=b.clone().sub(a),m=add(g,cyl(.0045,.0045,d.length()),mat('#fff8e2',.3));m.castShadow=false;m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize())}
 g.position.y=-.38;const w=G();w.add(g);w.userData={yaw:-.5,pitch:.05};return w},

dreidel(){const g=G(),L=['נ','ג','ה','פ'],face=t=>new T.MeshPhysicalMaterial({roughness:.3,clearcoat:.8,map:tex(300,300,(c,w,h)=>{c.fillStyle='#2447d8';c.fillRect(0,0,w,h);c.strokeStyle='#ffd35a';c.lineWidth=12;c.strokeRect(24,24,w-48,h-48);c.fillStyle='#ffd35a';c.font='700 270px Karantina,Arial';c.textAlign='center';c.fillText(t,w/2,238)})}),b=mat('#2447d8',.3,{clearcoat:.8});
 const m=new T.Mesh(new T.BoxGeometry(1.3,1.25,1.3),[face(L[0]),face(L[2]),b,b,face(L[1]),face(L[3])]);m.castShadow=m.receiveShadow=true;m.position.y=.15;g.add(m);
 add(g,new T.ConeGeometry(.92,.9,4),mat('#ffd35a',.3,{metalness:.3,clearcoat:.6}),0,-.92,0,Math.PI,Math.PI/4);add(g,cyl(.13,.13,.7),mat('#ffd35a',.3,{metalness:.3}),0,1.1,0);add(g,new T.SphereGeometry(.2,30,20),mat('#e8476f',.3,{clearcoat:1}),0,1.48,0);
 g.rotation.z=-.24;const w=G();w.add(g);w.userData={yaw:.62,pitch:.18};return w},

jug(){const g=G(),P=[[0,-1.25],[.42,-1.25],[.5,-1.18],[.85,-.75],[.98,-.25],[.86,.25],[.5,.62],[.3,.82],[.28,1.02],[.42,1.18],[.44,1.24],[.36,1.24],[.22,1.05],[.22,.8]],cl=mat('#c96f4a',.7);
 add(g,new T.LatheGeometry(new T.SplineCurve(P.map(q=>new T.Vector2(...q))).getPoints(110),80),new T.MeshPhysicalMaterial({color:'#c96f4a',roughness:.7,side:T.DoubleSide}));
 for(const s of[-1,1])add(g,tube([[s*.3,.98,0],[s*.72,1.0,0],[s*1.02,.62,0],[s*.86,.2,0]],.085,60),cl);
 for(const[y,r]of[[.12,.92],[.2,.885],[-.62,.915]])add(g,new T.TorusGeometry(r,.026,10,80),mat('#ffd35a',.35,{metalness:.4}),0,y,0,Math.PI/2);
 for(let i=0;i<16;i++){const t=i/16*Math.PI*2;add(g,new T.SphereGeometry(.05,14,10),mat('#1c9a92',.4),Math.cos(t)*.97,-.25,Math.sin(t)*.97)}
 const d=add(g,new T.LatheGeometry([[0,-.24],[.13,-.2],[.19,-.08],[.15,.06],[.06,.22],[0,.36]].map(q=>new T.Vector2(...q)),40),new T.MeshPhysicalMaterial({color:'#ffc933',roughness:.08,clearcoat:1,emissive:'#c98a00',emissiveIntensity:.35}),1.18,-.72,.62);
 const w=G();w.add(g);w.userData={yaw:.2,pitch:.14,floaters:[d]};return w},

menorah(){const g=G(),go=mat('#f0c04a',.25,{metalness:.85}),cs=['#8fb0ff','#ff8fb4','#ffffff','#ffd86b','#ffffff','#ffd86b','#ffffff','#ff8fb4','#8fb0ff'];
 add(g,cyl(.5,.62,.14),go,0,-1.3,0);add(g,cyl(.09,.12,1.15),go,0,-.72,0);add(g,new T.SphereGeometry(.16,30,20),go,0,-.62,0);add(g,box(3,.12,.2,.05),go,0,-.12,0);
 for(let i=0;i<9;i++){const x=(i-4)*.345,s=i===4?.34:0;if(s)add(g,cyl(.07,.07,.36),go,x,.08,0);add(g,cyl(.115,.085,.12),go,x,s,0);add(g,cyl(.062,.062,.66),mat(cs[i],.5),x,.38+s,0);const f=add(g,new T.LatheGeometry([[0,-.1],[.07,-.06],[.082,.02],[.045,.14],[0,.26]].map(q=>new T.Vector2(...q)),24),new T.MeshBasicMaterial({color:'#ffd23f',toneMapped:false}),x,.84+s,0);f.castShadow=false}
 const n=G(),pk=mat('#ff5d92',.3,{clearcoat:1});for(const x of[-.2,.24]){const q=add(n,new T.SphereGeometry(.15,28,18),pk,x,-.3,0);q.scale.set(1.15,.8,.7);add(n,cyl(.03,.03,.72),pk,x+.14,.06,0)}add(n,box(.5,.13,.07,.03),pk,.16,.42,0,0,0,.08);n.position.set(1.05,-.72,.5);g.add(n);
 const w=G();w.add(g);w.userData={yaw:-.25,pitch:.08,floaters:[n]};return w},

shul(){const g=G(),st=mat('#f4ead6',.8),bl=mat('#1489b8',.45,{clearcoat:.3}),arc=(w,h)=>{const s=new T.Shape(),r=w/2;s.moveTo(-r,0);s.lineTo(-r,h-r);s.absarc(0,h-r,r,Math.PI,0,true);s.lineTo(r,0);s.closePath();return s};
 add(g,box(2.5,1.75,1.7,.04),st,0,-.3,0);add(g,box(2.7,.14,1.9,.04),mat('#e2d3b4',.8),0,.62,0);add(g,cyl(.74,.78,.3),st,0,.82,0);add(g,new T.SphereGeometry(.74,48,30,0,Math.PI*2,0,Math.PI/2),bl,0,.96,0);add(g,cyl(.02,.02,.3),mat('#f0c04a',.3,{metalness:.8}),0,1.8,0);
 for(const r of[0,Math.PI])add(g,new T.TorusGeometry(.15,.022,8,3),mat('#f0c04a',.3,{metalness:.8}),0,2.02,0,0,0,r+Math.PI/2);
 const fr=(w,h,x,y,m)=>{add(g,ext(arc(w+.14,h+.08),.05,.015),mat('#d8c39a',.7),x,y-.02,.86);add(g,ext(arc(w,h),.05,.01),m,x,y,.9)};
 fr(.62,1.1,0,-1.14,bl);add(g,box(.02,1.0,.03,.005),mat('#0d5f82',.5),0,-.63,.94);
 [['#e8305c',-.84],['#ffd23f',.84]].forEach(([c,x])=>{fr(.4,.8,x,-.62,mat(c,.2,{clearcoat:1,emissive:c,emissiveIntensity:.25}));add(g,box(.02,.76,.03,.005),st,x,-.24,.94);add(g,box(.38,.02,.03,.005),st,x,-.3,.94)});
 for(let i=0;i<3;i++)add(g,box(1+i*.3,.09,.3+i*.2,.02),mat('#e2d3b4',.8),0,-1.2-i*.02+.0-i*.07,.98+i*.1);
 add(g,cyl(1.9,1.9,.1),mat('#6fbf73',.9),0,-1.4,.1);for(const[x,z]of[[-1.45,.7],[1.5,.55]]){add(g,cyl(.05,.06,.4),mat('#7a4f30',.7),x,-1.15,z);const t=add(g,new T.SphereGeometry(.28,26,18),mat('#2f8f5b',.8),x,-.72,z);t.scale.y=1.45}
 g.position.y=-.2;g.scale.setScalar(.9);const w=G();w.add(g);w.userData={yaw:-.45,pitch:.2};return w},

bone(){const g=G(),bn=mat('#f7eeda',.5,{clearcoat:.3}),long=(q,l,a,b)=>{const pr=[[0,-l/2],[a*.9,-l/2+.02],[a,-l/2+.14],[a*.62,-l/2+.36],[a*.42,-l*.18],[a*.38,.05],[a*.45,l*.22],[b*.68,l/2-.34],[b,l/2-.12],[b*.85,l/2-.01],[0,l/2]];return add(q,new T.LatheGeometry(new T.SplineCurve(pr.map(v=>new T.Vector2(Math.max(0,v[0]),v[1]))).getPoints(80),48),bn)};
 const f=G();long(f,1.75,.36,.27);for(const s of[-1,1]){const k=add(f,new T.SphereGeometry(.25,34,24),bn,s*.2,-.86,.05);k.scale.set(.92,1,1.25)}const hd=add(f,new T.SphereGeometry(.27,34,24),bn,.42,.86,0);add(f,cyl(.12,.17,.5),bn,.2,.74,0,0,0,-1.05);
 f.position.set(-.35,.72,0);f.rotation.z=-.3;g.add(f);
 const t=G();long(t,1.75,.22,.36);add(t,new T.CylinderGeometry(.42,.32,.14,48),mat('#8fd0ea',.35,{clearcoat:.8}),0,.92,.02);const fb=add(t,cyl(.05,.05,1.5),bn,.34,-.02,-.08,0,0,.04);add(t,new T.SphereGeometry(.09,20,14),bn,.31,.74,-.08);add(t,new T.SphereGeometry(.08,20,14),bn,.37,-.78,-.08);
 t.position.set(-.1,-1.02,0);t.rotation.z=.24;g.add(t);
 const pt=add(g,new T.SphereGeometry(.2,30,20),bn,-.62,-.1,.42);pt.scale.set(1,1.15,.5);
 const mu=mat('#e23a4e',.45,{clearcoat:.4});const m1=add(g,new T.SphereGeometry(.3,40,28),mu,-.62,.72,.24);m1.scale.set(.85,2.35,.75);m1.rotation.z=-.3;add(g,tube([[-.7,.1,.38],[-.64,-.1,.5],[-.5,-.4,.42]],.055,40),mat('#fff4e6',.5));
 g.scale.setScalar(.86);g.position.set(.12,.05,0);const w=G();w.add(g);w.userData={yaw:.25,pitch:.05};return w},

medbag(){const g=G(),rd=mat('#e0263c',.55,{sheen:.5}),dk=mat('#9f1526',.6);
 add(g,box(2.5,1.6,1,.2),rd,0,-.35,0);add(g,box(2.54,.09,1.04,.04),mat('#fff4ee',.6),0,.12,0);add(g,tube([[-.55,.4,0],[-.5,.78,0],[0,.92,0],[.5,.78,0],[.55,.4,0]],.075,60),dk);
 for(const x of[-.85,.85]){add(g,box(.24,1.63,1.03,.05),dk,x,-.35,0);add(g,box(.32,.16,.08,.03),metal('#dfe3ea'),x,.02,.53)}
 const pn=tex(512,512,(c,w,h)=>{c.fillStyle='#fff';c.beginPath();c.arc(256,256,250,0,7);c.fill();c.strokeStyle='#e0263c';c.lineWidth=30;c.lineJoin=c.lineCap='round';c.beginPath();c.moveTo(50,270);c.lineTo(150,270);c.lineTo(200,150);c.lineTo(265,385);c.lineTo(320,215);c.lineTo(350,270);c.lineTo(462,270);c.stroke()});
 add(g,cyl(.47,.47,.05),mat('#fff',.5),0,-.45,.5,Math.PI/2);const p=add(g,new T.CircleGeometry(.45,60),new T.MeshPhysicalMaterial({map:pn,roughness:.5}),0,-.45,.53);p.castShadow=false;
 const r=G();for(let i=0;i<5;i++)add(r,new T.TorusGeometry(.27-.05*i,.034,10,48),mat(i%2?'#fff':'#f1e6da',.95),0,0,0,Math.PI/2);add(r,cyl(.3,.3,.32),mat('#fffaf2',.95),0,-.17,0);r.position.set(1.15,-.98,.85);g.add(r);
 add(g,tube([[-1.1,.5,.35],[-1.42,.2,.62],[-1.35,-.5,.78],[-.95,-.95,.85],[-.5,-1.05,.95]],.045,90),mat('#1d1b4c',.4));add(g,cyl(.19,.19,.08),metal('#dfe3ea'),-.38,-1.08,.95,Math.PI/2-.4);
 g.position.y=.15;g.scale.setScalar(.95);const w=G();w.add(g);w.userData={yaw:-.35,pitch:.18};return w}
};

// ---------- stage ----------
const shT=tex(256,256,(c)=>{const q=c.createRadialGradient(128,128,0,128,128,128);q.addColorStop(0,'rgba(0,0,0,.5)');q.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=q;c.fillRect(0,0,256,256)});
const blob=new T.Mesh(new T.PlaneGeometry(3,.9),new T.MeshBasicMaterial({map:shT,transparent:true,depthWrite:false,toneMapped:false}));blob.position.set(0,-1.78,-.6);S.add(blob);
await Promise.race([Promise.all([document.fonts.load('700 80px Karantina','אבגדה'),document.fonts.load('700 80px Karantina','2024')]).catch(()=>{}),new Promise(r=>setTimeout(r,2500))]);
const made={};
function get(i){if(!made[i]){const o=make[slides[i].make]();o.visible=false;for(const f of o.userData.floaters||[])f.userData.y=f.position.y;const w=G();w.add(o);w.userData=o.userData;o.userData={};o.visible=true;w.visible=false;S.add(w);made[i]=w}return made[i]}
let yaw=0,pitch=0,vy=0,drag=null,out=null,inn=1,dirn=1,time=0;
function pick(i,d){if(out)out.visible=false;out=active;active=get(i);active.visible=true;yaw=pitch=vy=0;inn=still?1:0;dirn=d;if(still&&out){out.visible=false;out=null}}
let active=get(first);active.visible=true;

function size(){const w=cv.clientWidth,h=cv.clientHeight;R.setSize(w,h,false);cam.aspect=w/h;const f=Math.tan(cam.fov*Math.PI/360),need=Math.max(1.98/f,1.98/(f*cam.aspect));cam.position.set(0,.05,need+.8);cam.lookAt(0,0,0);cam.updateProjectionMatrix()}
new ResizeObserver(size).observe(cv);size();
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId)};
cv.onpointermove=e=>{if(!drag)return;vy=(e.clientX-drag[0])*.011;yaw+=vy;pitch=Math.max(-.6,Math.min(.8,pitch+(e.clientY-drag[1])*.006));drag=[e.clientX,e.clientY]};
cv.onpointerup=cv.onpointercancel=()=>drag=null;
const ease=t=>1-Math.pow(1-t,4);
function frame(dt){time+=dt;const u=active.userData;
 if(!drag){yaw+=vy;vy*=Math.pow(.04,dt)}
 inn=Math.min(1,inn+dt*1.25);const e=ease(inn),bob=still?0:Math.sin(time*1.4)*.05;
 active.rotation.set((u.pitch||0)+pitch,(u.yaw||0)+yaw+(still?0:Math.sin(time*.6)*.3)+(1-e)*-3.2*dirn,0);
 if(u.me)u.me.rotation.set(-active.rotation.x,-active.rotation.y,0);
 active.position.set((1-e)*-3.4*dirn,bob,0);active.scale.setScalar(.35+.65*e);
 if(out){const k=Math.min(1,inn*2);out.position.x=k*k*4.4*dirn;out.rotation.y+=dt*5*dirn;out.scale.setScalar(1-.6*k);if(k>=1){out.visible=false;out=null}}
 if(!still){(u.floaters||[]).forEach((f,i)=>f.position.y=f.userData.y+Math.sin(time*1.7+i*1.9)*.045);if(u.spin)u.spin.rotation.set(time*.25,time*.4,0)}
 blob.scale.setScalar((1-bob*1.6)*(.5+.5*e));R.render(S,cam)}

/* still(name,size): one object on a transparent ground, used to make assets/obj */
function still_(n,px){for(const k in made)made[k].visible=false;blob.visible=false;const o=make[n](),u=o.userData,w=new T.Group();w.add(o);w.rotation.set(u.pitch||0,u.yaw||0,0);S.add(w);R.setPixelRatio(1);R.setSize(px,px,false);cam.aspect=1;cam.position.set(0,.05,9.6);cam.lookAt(0,0,0);cam.updateProjectionMatrix();R.render(S,cam);const d=cv.toDataURL('image/png');S.remove(w);return d}

/* draw only while the stage is on screen */
let last=performance.now(),seen=true;
const loop=n=>{const dt=Math.max(0,Math.min(.05,(n-last)/1000));last=n;frame(dt)};
const run=()=>{last=performance.now();R.setAnimationLoop(seen&&!document.hidden?loop:null)};
new IntersectionObserver(e=>{seen=e[e.length-1].isIntersecting;run()}).observe(cv);
document.addEventListener('visibilitychange',run);run();
slides.forEach((_,i)=>setTimeout(()=>get(i),900+i*400));
return {pick,frame,R,still:still_};
}
