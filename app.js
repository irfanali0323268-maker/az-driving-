const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* muted-autoplay helper: starts a video and retries until the browser allows it (low-power mode, data saver, tab in background, first tap) */
function kick(v){if(!v)return;v.muted=true;v.defaultMuted=true;v.playsInline=true;const p=v.play();if(p&&p.catch)p.catch(()=>{})}
function keepPlaying(v){if(!v||RM)return;
 const tryPlay=()=>{if(v.paused&&!document.hidden&&!document.documentElement.classList.contains('intro'))kick(v)};
 ['canplay','loadeddata','suspend','stalled','pause'].forEach(e=>v.addEventListener(e,()=>setTimeout(tryPlay,60)));
 v.addEventListener('ended',()=>{v.currentTime=0;kick(v)});
 document.addEventListener('visibilitychange',tryPlay);addEventListener('pageshow',tryPlay);
 ['pointerdown','touchstart','keydown','scroll','click'].forEach(e=>addEventListener(e,tryPlay,{passive:true,once:true}));
 if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting)tryPlay()}),{threshold:.1}).observe(v);
 let n=0;const iv=setInterval(()=>{if(++n>60||(!v.paused&&v.currentTime>0))return clearInterval(iv);tryPlay()},700)}
/* intro: animated logo splash, once per visit; the site reveals itself when it ends */
(()=>{const el=$('#intro'),root=document.documentElement;if(!el)return;
if(!root.classList.contains('intro')){el.remove();return}
const v=$('#iv',el),hv=$('#lv'),SHOW=3400,HARD=7000;let done=0,started=0,t1,t2;
try{sessionStorage.setItem('azi','1')}catch(e){}
if(hv)hv.pause();
const end=()=>{if(done)return;done=1;clearTimeout(t1);clearTimeout(t2);removeEventListener('keydown',key);
 el.classList.add('out');root.classList.remove('intro');
 if(hv){try{hv.currentTime=0}catch(e){}kick(hv)}
 $$('.rv:not(.in)').forEach(n=>{io.unobserve(n);io.observe(n)});
 setTimeout(()=>el.remove(),900)},
key=e=>{if(e.key==='Escape')end()},
go=()=>{if(started||done)return;started=1;clearTimeout(t2);el.style.setProperty('--it',SHOW+'ms');el.classList.add('go');t1=setTimeout(end,SHOW)};
if(!v.paused&&v.readyState>=3)go();else{v.addEventListener('playing',go,{once:true});v.addEventListener('canplay',()=>{if(v.paused)kick(v)},{once:true})}
v.addEventListener('error',()=>{started=0;go()},{once:true});
t2=setTimeout(go,1500);setTimeout(end,HARD);
$('.is',el).addEventListener('click',end);el.addEventListener('click',end);addEventListener('keydown',key)})();
/* ambient particles */
(()=>{const c=$('#sp');if(!c)return;if(matchMedia('(max-width:900px),(hover:none)').matches){c.remove();return}const x=c.getContext('2d');let W,H,P=[],raf,last=0;
function init(){const d=Math.min(devicePixelRatio||1,1.5);W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);
const n=Math.min(Math.floor(W*H/1e4*.5),90);P=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,s:.8+Math.random()*1.5,a:.12+Math.random()*.35,vx:(Math.random()-.5)*.1,vy:.08+Math.random()*.16,g:Math.random()<.18}))}
function draw(){x.clearRect(0,0,W,H);let g=-1;for(const p of P){if(p.g!==g){g=p.g;x.fillStyle=g?'rgb(200,150,12)':'rgb(11,31,77)'}x.globalAlpha=g?p.a:p.a*.7;x.beginPath();x.arc(p.x,p.y,p.s,0,6.2832);x.fill()}x.globalAlpha=1}
function tick(t){raf=requestAnimationFrame(tick);if(t-last<33)return;const dt=Math.min((t-last)/16.67,3);last=t;for(const p of P){p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.y>H+4)p.y=-4;if(p.x<-4)p.x=W+4;if(p.x>W+4)p.x=-4}draw()}
let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{init();draw()},150)});
document.addEventListener('visibilitychange',()=>{if(document.hidden)cancelAnimationFrame(raf);else if(!RM){last=performance.now();raf=requestAnimationFrame(tick)}});
init();draw();if(!RM)raf=requestAnimationFrame(tick)})();
/* nav, progress bar */
const nav=$('#nav'),pb=$('#pb');
let SH=0,scq=0;const meas=()=>{SH=document.documentElement.scrollHeight-innerHeight};
function paintSc(){scq=0;nav.classList.toggle('s',scrollY>40);pb.style.transform=`scaleX(${SH>0?Math.min(1,scrollY/SH):0})`}
function sc(){if(!scq)scq=requestAnimationFrame(paintSc)}
meas();paintSc();addEventListener('scroll',sc,{passive:true});addEventListener('resize',()=>{meas();sc()});addEventListener('load',()=>{meas();sc()});
if('ResizeObserver'in window)new ResizeObserver(()=>{meas();sc()}).observe(document.body);
$('#bg').onclick=()=>{const o=$('#ln').classList.toggle('o');$('#bg').setAttribute('aria-expanded',o)};
$$('#ln a').forEach(a=>a.addEventListener('click',()=>{$('#ln').classList.remove('o');$('#bg').setAttribute('aria-expanded','false')}));
addEventListener('keydown',e=>{if(e.key==='Escape'){$('#ln').classList.remove('o');$('#bg').setAttribute('aria-expanded','false')}});
/* nav hover indicator */
const ln=$('#ln');if(ln&&matchMedia('(min-width:1081px)').matches){const ind=document.createElement('span');ind.className='ind';ln.prepend(ind);const L=$$('#ln>a');
const mv=a=>{ind.style.width=a.offsetWidth+'px';ind.style.transform=`translateX(${a.offsetLeft}px)`;ind.style.opacity=1};
L.forEach(a=>{a.addEventListener('mouseenter',()=>mv(a));a.addEventListener('focus',()=>mv(a))});ln.addEventListener('mouseleave',()=>ind.style.opacity=0);ln.addEventListener('focusout',()=>ind.style.opacity=0)}
/* glass sheen follows pointer */
{let pe=null,pr=0;document.addEventListener('pointermove',e=>{pe=e;if(pr)return;pr=requestAnimationFrame(()=>{pr=0;const g=pe.target.closest&&pe.target.closest('.gl');if(!g)return;const r=g.getBoundingClientRect();g.style.setProperty('--mx',pe.clientX-r.left+'px');g.style.setProperty('--my',pe.clientY-r.top+'px')})},{passive:true})}
/* counters + reveal */
function cnt(el){const n=+el.dataset.n;if(RM)return el.textContent=n.toLocaleString('en-GB');let t0;const f=t=>{t0=t0||t;const p=Math.min((t-t0)/1600,1);el.textContent=Math.round(n*(1-(1-p)**3)).toLocaleString('en-GB');p<1&&requestAnimationFrame(f)};requestAnimationFrame(f)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!document.documentElement.classList.contains('intro')){const i=[...e.target.parentNode.children].indexOf(e.target);e.target.style.transitionDelay=Math.min(i,6)*70+'ms';setTimeout(()=>e.target.style.transitionDelay='',1200);e.target.classList.add('in');$$('[data-n]',e.target).forEach(cnt);io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
$$('.rv').forEach(e=>io.observe(e));
/* pricing tabs (also opens #gl / #st) */
const tabs=$$('.seg button[data-t]');
if(tabs.length){let A='man';const show=()=>{tabs.forEach(b=>{const on=b.dataset.t===A;b.classList.toggle('on',on);b.setAttribute('aria-selected',on);b.setAttribute('aria-controls',b.dataset.t)});$$('.pg').forEach(g=>g.hidden=g.id!==A)};
const wave=()=>$$('.pg:not([hidden]) .pe').forEach((c,i)=>setTimeout(()=>c.dispatchEvent(new Event('az:peel')),80+i*100));
tabs.forEach(b=>b.onclick=()=>{A=b.dataset.t;show();wave()});const h=location.hash.slice(1),hm={gl:'man',st:'auto'};A=['man','auto'].includes(h)?h:(hm[h]||A);show()}

/* folded corner peel: runs as a card scrolls into view on phones, on every tap, and as a wave when the price switch changes */
const RMo=matchMedia('(prefers-reduced-motion:reduce)').matches,peel=(c,first)=>{if(RMo)return;c.classList.remove('peel','peel-in');void c.offsetWidth;c.classList.add(first?'peel-in':'peel')};
$$('.pe').forEach(c=>{c.addEventListener('animationend',e=>{if(e.target===c&&/^(fi|pl0?)$/.test(e.animationName)){c.classList.add('pdn');c.classList.remove('peel','peel-in')}});c.addEventListener('az:peel',()=>peel(c))});
if(matchMedia('(hover:none),(max-width:900px)').matches){
  if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);const i=[...e.target.parentNode.children].indexOf(e.target);setTimeout(()=>peel(e.target,true),450+(i%4)*130)}}),{threshold:.5});$$('.pe').forEach(c=>io.observe(c))}
  $$('.pe').forEach(c=>c.addEventListener('click',e=>{if(!e.target.closest('a,button'))peel(c)}));
}
/* quiz */
const QZ=[['What should you do when a pedestrian is waiting at a crossing?',['Slow down and be ready to stop','Sound your horn','Speed up'],0,'Be ready to stop and give them time to cross safely.'],
['A red circular sign usually means…',['Information','A prohibition or order','Parking'],1,'Circular signs with a red border generally prohibit something.'],
['When may you hold a mobile phone while driving?',['In slow traffic','At red lights','Only to call 999 in a genuine emergency when unsafe to stop'],2,'Holding a phone while driving is illegal apart from a genuine emergency when it is unsafe to stop.'],
['What is the typical overall stopping distance at 30 mph?',['12 metres (40 feet)','23 metres (75 feet)','36 metres (118 feet)'],1,'At 30 mph, thinking plus braking distance is about 23 metres, or 75 feet.'],
['What does a triangular sign with a red border usually do?',['Warns of a hazard ahead','Gives an order','Shows parking'],0,'Triangular signs warn you about hazards ahead.'],
['What is the legal minimum tread depth for car tyres across the central three-quarters?',['0.6 mm','1.0 mm','1.6 mm'],2,'The legal minimum is 1.6 mm across the central three-quarters of the tread.']];
const qz=$('#qz');if(qz){let done={};const qs=$('#qs');
qz.innerHTML=QZ.map((q,i)=>`<div class="gl q rv"><h3>${q[0]}</h3>${q[1].map((o,j)=>`<button class="btn" data-i="${i}" data-j="${j}">${o}</button>`).join('')}<p class="ex" role="status"></p></div>`).join('');
$$('.q.rv',qz).forEach(e=>io.observe(e));
$$('.q .btn',qz).forEach(b=>b.onclick=()=>{const i=+b.dataset.i,ok=+b.dataset.j===QZ[i][2],bx=b.parentNode;$$('.btn',bx).forEach(x=>x.classList.remove('ok','bad'));b.classList.add(ok?'ok':'bad');
$('.ex',bx).textContent=ok?'Correct! '+QZ[i][3]:'Not quite. Try again.';if(ok)done[i]=1;const n=Object.keys(done).length;qs.textContent=n+' of '+QZ.length+' answered correctly'+(n===QZ.length?'. Well done!':'.')})}
/* contact form */
const f=$('#f');if(f){const qp=new URLSearchParams(location.search),car=qp.get('car'),gm=$('#g');if(car&&gm&&!gm.value)gm.value='I am interested in '+(car==='automatic'?'automatic':'manual')+' lessons.';const c=qp.get('course');if(c){const o=$$('#c option').find(x=>x.textContent.toLowerCase()===c.toLowerCase());if(o)o.selected=true}
f.onsubmit=async e=>{e.preventDefault();let bad=0;const S=(id,m)=>{const el=$('#'+id);el.nextElementSibling.textContent=m||'';el.setAttribute('aria-invalid',!!m);if(m)bad++},v=id=>$('#'+id).value.trim();
S('n',v('n').length<2?'Please enter your name.':'');S('p',!/^[+\d][\d\s()-]{7,}$/.test(v('p'))?'Enter a valid phone number.':'');S('e',!/^\S+@\S+\.\S+$/.test(v('e'))?'Enter a valid email.':'');S('e2',v('e2')!==v('e')?'Emails do not match.':'');
const st=$('#st'),btn=$('button[type=submit]',f);st.className='fine';if(bad)return st.textContent='Please fix the highlighted fields.';
const label=btn.textContent;btn.disabled=true;btn.textContent='Sending…';st.textContent='Sending your enquiry…';
try{const body=JSON.stringify({name:v('n'),phone:v('p'),email:v('e'),course:$('#c').value,location:$('#l').value,method:$('#m').value,message:v('g'),website:v('web')});
const post=u=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body});
let r=await post('/api/contact/');if(r.status===404||r.status===405)r=await post('/api/contact');
const j=await r.json().catch(()=>({}));if(r.status===400&&j.fields){const m={name:['n','Please enter your name.'],phone:['p','Enter a valid phone number.'],email:['e','Enter a valid email.']};Object.keys(j.fields).forEach(k=>m[k]&&S(m[k][0],m[k][1]));btn.disabled=false;btn.textContent=label;return st.textContent='Please fix the highlighted fields.'}
if(!r.ok||!j.ok)throw new Error(j.error||'send_failed');
const nm=v('n').split(' ')[0],how=$('#m').value;
f.innerHTML='<div class="ok" role="status"><span class="okc" aria-hidden="true">✓</span><h2>Thank you, <span class="nm"></span>!</h2><p>Your enquiry has been sent to AZ Driving School. We will get back to you by <b class="hw"></b> as soon as we can.</p><button class="btn" type="button">Send another enquiry</button></div>';
$('.nm',f).textContent=nm;$('.hw',f).textContent=how.toLowerCase();$('.ok .btn',f).onclick=()=>location.reload();f.scrollIntoView({behavior:RM?'auto':'smooth',block:'center'})}
catch(err){btn.disabled=false;btn.textContent=label;st.className='fine bad';
const tx='Hi AZ Driving School, my name is '+v('n')+'. Phone: '+v('p')+'. Email: '+v('e')+'. Course: '+$('#c').value+'. Location: '+$('#l').value+'.'+(v('g')?' Message: '+v('g'):''),wa='https://wa.me/'+AZ.wa+'?text='+encodeURIComponent(tx),ml='mailto:'+AZ.email+'?subject='+encodeURIComponent('Enquiry from '+v('n'))+'&body='+encodeURIComponent(tx);
st.innerHTML='Sorry, we could not send your enquiry just now. Your details are saved above, so just tap <a href="'+wa+'" target="_blank" rel="noopener">send via WhatsApp</a> or <a href="'+ml+'">send by email</a> (already filled in), or call <a href="tel:'+AZ.phoneD+'">'+AZ.phone+'</a>.'}}}
/* 3D gallery */
const cf=$('#cf');if(cf){const cs=$$('.cc',cf),S=cs.length;let a=0,lk=0;cf.classList.add('on');
let lcw=0;function lay(force){const cw=Math.min(330,cf.clientWidth*.7);if(!force&&cw===lcw)return;lcw=cw;cf.style.height=cw*1.33+120+'px';cs.forEach((c,i)=>{let r=i-a;if(r>S/2)r-=S;if(r<-S/2)r+=S;const x=Math.abs(r);c.style.width=cw+'px';c.style.height=cw*1.33+'px';c.style.zIndex=9-x;c.style.opacity=x>2?0:1;c.style.pointerEvents=x>2?'none':'auto';c.classList.toggle('ac',!r);c.setAttribute('aria-hidden',x>0?'true':'false');c.style.transform=`translate(-50%,-50%) translateX(${r*cw*.6}px) translateZ(${-x*220}px) rotateY(${-r*14}deg) scale(${1-x*.1})`})}
function go(i){const n=Date.now();if(n-lk<450)return;lk=n;a=((i%S)+S)%S;lay(true)}
cs.forEach((c,i)=>c.onclick=()=>go(i));$('#cp').onclick=()=>go(a-1);$('#cn').onclick=()=>go(a+1);
cf.tabIndex=0;cf.onkeydown=e=>{if(e.key==='ArrowRight')go(a+1);if(e.key==='ArrowLeft')go(a-1)};
let sx=0;cf.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});cf.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)go(a+(d<0?1:-1))});
addEventListener('resize',()=>lay());lay(true);
if('ResizeObserver'in window)new ResizeObserver(()=>lay()).observe(cf);   /* re-centre if fonts/layout change after load */
cf.addEventListener('scroll',()=>{if(cf.scrollLeft)cf.scrollLeft=0});     /* never let focus scroll the 3D stage sideways */
addEventListener('load',()=>lay(true));
/* perf: only autoplay while the carousel is on screen, and have its photos fetched + decoded before they swap in */
let vis=true;const imgs=$$('img',cf);
if('IntersectionObserver'in window){
 new IntersectionObserver(es=>es.forEach(e=>vis=e.isIntersecting)).observe(cf);
 const pre=new IntersectionObserver(es=>{if(!es.some(e=>e.isIntersecting))return;pre.disconnect();imgs.forEach(im=>{im.loading='eager';if(im.decode)im.decode().catch(()=>{})})},{rootMargin:'900px 0px'});pre.observe(cf)}
if(!RM){setInterval(()=>{if(vis&&!document.hidden&&!cf.matches(':hover,:focus-within'))go(a+1)},5000)}}
const lv=$('#lv');if(lv){if(RM){lv.pause();lv.removeAttribute('autoplay')}else keepPlaying(lv)}
/* ===== Lightning cursor (port of Originkit Lightning Cursor) ===== */
(()=>{
if(RM||!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
const OPT={color:'#F2B705',thickness:1.2,glow:5,trail:4,intensity:22},
CRACKLE=20,FADE=15,MAXSPREAD=40,SEG=5,MAXSUB=64,MINSTEP=8,SMOOTH=.7,GT=2,BCH=.02,BMIN=15,
CAR_CURSOR=true,
GLYPH=[[0,0],[0,18],[5,14],[9,23],[12,21],[8,12],[15,12],[0,0]];
const cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');
cv.style.cssText='position:fixed;inset:0;width:100%;height:100%;z-index:9999;pointer-events:none;opacity:0;display:block';
document.body.appendChild(cv);const ctx=cv.getContext('2d');if(!ctx)return;
const root=document.documentElement;let hidden=false;
const hide=h=>{if(h===hidden)return;hidden=h;root.classList.toggle('lc',h)};
let w=1,h=1,dr=null,run=0;
function resize(){const d=Math.min(devicePixelRatio||1,2);w=Math.max(1,innerWidth);h=Math.max(1,innerHeight);cv.width=Math.floor(w*d);cv.height=Math.floor(h*d);ctx.setTransform(d,0,0,d,0,0);dr=null}
resize();addEventListener('resize',resize);
const mk=()=>{const o=[],b=[];for(let i=0;i<MAXSUB;i++){o.push(Math.random()-.5);if(Math.random()<BCH)b.push({t:i/MAXSUB,a:(Math.random()-.5)*(Math.PI/1.5),l:5+Math.random()*15})}return{o,b}};
let mx=-9999,my=-9999,seen=false,inside=false,lastMove=0,trail=[],bolts=[],gb=[],jit=0,fade=0;
const push=(x,y)=>{const hd=trail[0];if(!hd||Math.hypot(x-hd.x,y-hd.y)>=MINSTEP)trail.unshift({x,y})};
addEventListener('pointermove',e=>{
const t=e.target,field=t&&t.closest&&t.closest('input,textarea,select');
if(field){hide(false);inside=false;return}
hide(true);
if(!inside)trail=[{x:e.clientX,y:e.clientY}];
const batch=e.getCoalescedEvents?e.getCoalescedEvents():null;
if(batch&&batch.length){for(const ev of batch){mx=ev.clientX;my=ev.clientY;push(mx,my)}}else{mx=e.clientX;my=e.clientY;push(mx,my)}
seen=inside=true;lastMove=performance.now();cv.style.opacity='1';wake()},{passive:true});
root.addEventListener('pointerleave',()=>{inside=false;hide(false);wake()});
document.addEventListener('visibilitychange',()=>{if(document.hidden){inside=false;trail=[]}});
const scr=()=>{bolts=Array.from({length:Math.max(2,OPT.trail)},mk);gb=Array.from({length:GLYPH.length-1},mk)};scr();
function stroke(a,b,bolt,width,spread,smooth,prev,next){
const dx=b.x-a.x,dy=b.y-a.y,dist=Math.hypot(dx,dy);if(dist<1||width<.1)return;
const sub=Math.max(3,Math.min(MAXSUB,Math.ceil(dist/SEG))),amp=Math.min(dist*.3,spread),p0=prev||a,p3=next||b,cx=[],cy=[];
for(let i=0;i<=sub;i++){const t=i/sub,t2=t*t,t3=t2*t;
const rx=.5*(2*a.x+(-p0.x+b.x)*t+(2*p0.x-5*a.x+4*b.x-p3.x)*t2+(-p0.x+3*a.x-3*b.x+p3.x)*t3);
const ry=.5*(2*a.y+(-p0.y+b.y)*t+(2*p0.y-5*a.y+4*b.y-p3.y)*t2+(-p0.y+3*a.y-3*b.y+p3.y)*t3);
cx.push(a.x+dx*t+(rx-(a.x+dx*t))*smooth);cy.push(a.y+dy*t+(ry-(a.y+dy*t))*smooth)}
const nrm=i=>{const lo=Math.max(0,i-1),hi=Math.min(sub,i+1),tx=cx[hi]-cx[lo],ty=cy[hi]-cy[lo],l=Math.hypot(tx,ty);return l<1e-4?[-dy/dist,dx/dist]:[-ty/l,tx/l]};
ctx.beginPath();ctx.moveTo(cx[0],cy[0]);
for(let i=1;i<sub;i++){const[nx,ny]=nrm(i),o=bolt.o[i]*amp;ctx.lineTo(cx[i]+nx*o,cy[i]+ny*o)}
ctx.lineTo(cx[sub],cy[sub]);ctx.lineWidth=width;ctx.stroke();
if(dist<BMIN)return;
const bw=Math.max(1,width*.5),al=ctx.globalAlpha;ctx.globalAlpha=al*.8;
for(const br of bolt.b){const i=Math.min(sub,Math.floor(br.t*sub)),[nx,ny]=nrm(i),o=bolt.o[i]*amp,sx=cx[i]+nx*o,sy=cy[i]+ny*o,ex=sx+Math.cos(br.a)*br.l,ey=sy+Math.sin(br.a)*br.l;
ctx.beginPath();ctx.moveTo(sx,sy);ctx.lineTo((sx+ex)/2,(sy+ey)/2);ctx.lineTo(ex,ey);ctx.lineWidth=bw;ctx.stroke()}
ctx.globalAlpha=al}
function drawBolt(a,b,bolt,width,sp,glow,smooth,prev,next){
ctx.shadowBlur=glow*.6;ctx.strokeStyle=OPT.color;stroke(a,b,bolt,width*2.5,sp,smooth,prev,next);
ctx.strokeStyle='#FFFFFF';stroke(a,b,bolt,width,sp,smooth,prev,next);
ctx.shadowBlur=glow*.3;stroke(a,b,bolt,width,sp,smooth,prev,next)}
let last=performance.now();
function wake(){if(run)return;run=1;last=performance.now();requestAnimationFrame(frame)}
function frame(now){if(step(now))requestAnimationFrame(frame);else run=0}
function step(now){
if(document.hidden){last=now;return false}
const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now;const maxLen=Math.max(2,OPT.trail);
jit+=dt;if(jit>=1/(CRACKLE*2)){jit=0;scr()}
if(dr){ctx.clearRect(dr.x,dr.y,dr.w,dr.h);dr=null}if(!seen)return false;
if(!trail.length){if(!inside)return false;trail=[{x:mx,y:my}]}
else if(!inside||now-lastMove>50){fade+=dt*FADE*6;while(fade>=1&&trail.length>1){fade-=1;trail.pop()}}else fade=0;
if(trail.length>maxLen)trail.length=maxLen;
{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const t of trail){if(t.x<x0)x0=t.x;if(t.x>x1)x1=t.x;if(t.y<y0)y0=t.y;if(t.y>y1)y1=t.y}const P=90;x0=Math.max(0,x0-P);y0=Math.max(0,y0-P);x1=Math.min(w,x1+P+24);y1=Math.min(h,y1+P+26);dr={x:x0,y:y0,w:Math.max(0,x1-x0),h:Math.max(0,y1-y0)}}
const spread=Math.max(0,Math.min(100,OPT.intensity))/100*MAXSPREAD;
ctx.lineCap='round';ctx.lineJoin='round';ctx.shadowColor=OPT.color;
const hd=trail[0];
for(let i=0;i<trail.length-1;i++){const f=1-i/Math.max(1,trail.length-1);if(f<=.02)continue;ctx.globalAlpha=f;
drawBolt(trail[i],trail[i+1],bolts[i]||bolts[0],OPT.thickness*f,spread,OPT.glow*f,SMOOTH,trail[i-1],trail[i+2])}
if(!inside){ctx.globalAlpha=1;ctx.shadowBlur=0;if(trail.length<=1){trail=[];cv.style.opacity='0';return false}return true}
ctx.globalAlpha=1;
/* solid dark body so the arrow stays visible on gold, white and glass buttons */
if(!CAR_CURSOR){ctx.shadowBlur=0;ctx.beginPath();GLYPH.forEach((g,i)=>i?ctx.lineTo(hd.x+g[0],hd.y+g[1]):ctx.moveTo(hd.x+g[0],hd.y+g[1]));ctx.closePath();ctx.lineWidth=5;ctx.strokeStyle='rgba(255,255,255,.95)';ctx.stroke();ctx.fillStyle='#0b1f4d';ctx.fill();
for(let i=0;i<GLYPH.length-1;i++){drawBolt({x:hd.x+GLYPH[i][0],y:hd.y+GLYPH[i][1]},{x:hd.x+GLYPH[i+1][0],y:hd.y+GLYPH[i+1][1]},gb[i]||gb[0],1.4,spread*.05,OPT.glow,0)}}
ctx.globalAlpha=1;ctx.shadowBlur=0;return true}
})();

/* WhatsApp side button */
(()=>{const wa=$('#wa');if(!wa)return;const b=$('#wf'),p=$('#wp'),x=$('#wx');
const set=o=>{p.hidden=!o;wa.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
b.onclick=()=>set(p.hidden);x.onclick=()=>{set(false);b.focus()};
document.addEventListener('click',e=>{if(!p.hidden&&!wa.contains(e.target))set(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!p.hidden){set(false);b.focus()}})})();

/* ===== PREMIUM MOTION LAYER (v22) ===== */
(()=>{if(RM)return;const fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
/* price count-up when a card scrolls into view */
const pio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;pio.unobserve(e.target);const el=e.target,m=el.textContent.match(/^(\D*)([\d,.]+)(.*)$/);if(!m)return;
const end=parseFloat(m[2].replace(/,/g,'')),t0=performance.now(),d=1100;el.setAttribute('aria-label',el.textContent);
const f=t=>{const p=Math.min((t-t0)/d,1),v=end*(1-Math.pow(1-p,4));el.textContent=m[1]+Math.round(v).toLocaleString('en-GB')+m[3];if(p<1)requestAnimationFrame(f);else el.textContent=m[1]+m[2]+m[3]};requestAnimationFrame(f)}),{threshold:.6});
$$('.pr').forEach(e=>pio.observe(e));
if(!fine)return;
/* 3D tilt on glass cards */
$$('.pe').forEach(c=>{let ev=null,rq=0;c.addEventListener('pointermove',e=>{ev=e;if(rq)return;rq=requestAnimationFrame(()=>{rq=0;if(!ev)return;const r=c.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;c.style.setProperty('--ry',(x*9).toFixed(2)+'deg');c.style.setProperty('--rx',(-y*9).toFixed(2)+'deg')})},{passive:true});
c.addEventListener('pointerleave',()=>{ev=null;c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')})});
/* magnetic buttons */
$$('.btn.p').forEach(b=>{let ev=null,rq=0;b.addEventListener('pointermove',e=>{ev=e;if(rq)return;rq=requestAnimationFrame(()=>{rq=0;if(!ev)return;const r=b.getBoundingClientRect();b.style.setProperty('--bx',((ev.clientX-r.left-r.width/2)*.18).toFixed(1)+'px');b.style.setProperty('--by',((ev.clientY-r.top-r.height/2)*.28).toFixed(1)+'px')})},{passive:true});
b.addEventListener('pointerleave',()=>{ev=null;b.style.setProperty('--bx','0px');b.style.setProperty('--by','0px')})})})();

/* ===== Blob Text Reveal (vanilla port of Originkit Blob Text Reveal) ===== */
(()=>{const els=$$('.brv');if(!els.length||RM||!('IntersectionObserver'in window))return;
const seg=window.Intl&&Intl.Segmenter?new Intl.Segmenter('en',{granularity:'grapheme'}):null,
split=t=>seg?[...seg.segment(t)].map(s=>s.segment):[...t],
sleep=ms=>new Promise(r=>setTimeout(r,ms)),frame=()=>new Promise(r=>requestAnimationFrame(()=>r())),
clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),
tw=(dur,fn)=>new Promise(res=>{const t0=performance.now(),f=t=>{const p=Math.min((t-t0)/(dur*1000),1);fn(p);p<1?requestAnimationFrame(f):res()};requestAnimationFrame(f)}),
GOLD='#e9b93a',NAVY='#0b1f4d',ST=18,BLUR=matchMedia('(max-width:900px)').matches?5:12;
els.forEach(el=>{
const full=[el.textContent.trim(),...(el.dataset.words||'').split('|').filter(Boolean)];if(full.length<2)return;
/* a trailing full stop is drawn by the blob itself, so strip it from the animated letters */
const words=full.map(w=>w.replace(/\.$/,'')),size=+el.dataset.blob||12,gap=Math.max(6,Math.round(size*.45)),half0=size/2;
const sr=document.createElement('span');sr.className='brv-s';sr.textContent=full[0];
const tx=document.createElement('span');tx.className='brv-t';tx.setAttribute('aria-hidden','true');
const bl=document.createElement('span');bl.className='brv-b';bl.setAttribute('aria-hidden','true');
el.textContent='';el.append(sr,tx,bl);el.classList.add('on');el.style.paddingRight=(gap+size)+'px';
bl.style.height=size+'px';bl.style.marginBottom=(Math.round(size*.55)-2)+'px';bl.style.backgroundColor=GOLD;bl.style.opacity='0';
let seen=false;new IntersectionObserver(e=>seen=e[0].isIntersecting,{threshold:.35}).observe(el);
const ready=async()=>{while(!seen||document.hidden)await sleep(200)};
const setWord=w=>tx.replaceChildren(...split(w).map(ch=>{const s=document.createElement('span');s.className='brv-c';s.textContent=ch===' '?'\u00A0':ch;return s}));
const measure=()=>{const ns=[...tx.children],m=ns.map(n=>({l:n.offsetLeft,r:n.offsetLeft+n.offsetWidth})),inset=half0+gap;
return{ns,m,home:m[m.length-1].r+inset,left:Math.max(half0,m[0].l-inset)}};
const show=ns=>ns.forEach(n=>{n.getAnimations().forEach(a=>a.cancel());n.style.opacity='1';n.style.filter='blur(0px)';n.style.transform='translateY(0)'});
const hide=n=>{n.style.opacity='0';n.style.filter=`blur(${BLUR}px)`;n.style.transform=`translateY(${ST}px)`};
const reveal=n=>n.animate([{opacity:0,transform:`translateY(${ST}px)`,filter:`blur(${BLUR}px)`},{opacity:1,transform:'translateY(0)',filter:'blur(0px)'}],{duration:500,easing:'cubic-bezier(.215,.61,.355,1)',fill:'forwards'});
(async()=>{let i=0,bw=size,x=0,L;
const R=()=>{bl.style.width=bw+'px';bl.style.transform=`translateX(${x-bw/2}px)`};
const deform=to=>{const a=bw;return tw(.15,p=>{bw=a+(to-a)*p;R()})};
const sweepIn=async()=>{const done=new Set(),d=Math.abs(L.home-L.left);bl.style.backgroundColor=GOLD;
await tw(clamp(d/740,.35,.75),p=>{x=L.left+(L.home-L.left)*p;R();const lead=x+bw/2;L.ns.forEach((n,k)=>{if(!done.has(k)&&lead>=L.m[k].l){done.add(k);reveal(n)}})});
L.ns.forEach((n,k)=>{if(!done.has(k)){done.add(k);reveal(n)}});await sleep(700);show(L.ns);x=L.home;R()};
/* start hidden; the first reveal plays when the heading scrolls into view */
setWord(words[0]);await frame();await frame();L=measure();L.ns.forEach(hide);x=L.left;R();
await ready();L=measure();L.ns.forEach(hide);x=L.left;R();bl.style.opacity='1';await sweepIn();
for(;;){await sleep(2600);await ready();
L=measure();show(L.ns);bl.style.backgroundColor=NAVY;deform(size*1.75);
const dist=Math.abs(L.home-L.left);let shr=false;
await tw(clamp(dist/720,.35,.55),p=>{x=L.home+(L.left-L.home)*p;R();const lead=x-bw/2;L.ns.forEach((n,k)=>{if(lead<=L.m[k].r)hide(n)});if(!shr&&p>=.82){shr=true;deform(size);bl.style.backgroundColor=GOLD}});
if(!shr){deform(size);bl.style.backgroundColor=GOLD}
i=(i+1)%words.length;setWord(words[i]);await frame();L=measure();L.ns.forEach(hide);x=L.left;bw=size;R();await frame();
await sweepIn()}})()})})();

/* footer: staggered entrance when it scrolls into view */
(()=>{const ft=$('footer');if(!ft)return;let n=0;$$('.fqk a,.fg>div>a:not(.fc),.fc',ft).forEach(a=>a.style.setProperty('--i',n++));
if(RM||!('IntersectionObserver'in window))return ft.classList.add('in');
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){ft.classList.add('in');setTimeout(()=>ft.classList.add('done'),1800);o.disconnect()}},{threshold:.15}).observe(ft)})();
/* big play button on the promo video */
(()=>{document.querySelectorAll('.vp').forEach(box=>{const v=box.querySelector('video');if(!v)return;
const b=document.createElement('button');b.type='button';b.className='pbtn';b.setAttribute('aria-label','Play video');
b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>';
box.style.position='relative';box.appendChild(b);
const sync=()=>b.classList.toggle('off',!v.paused&&!v.ended);
const fail=()=>{if(box.querySelector('.vfail'))return;b.classList.add('off');const m=document.createElement('p');m.className='vfail';const s=v.querySelector('source');const u=s?s.getAttribute('src'):'';m.innerHTML='This video could not play in your browser. <a href="'+u+'" target="_blank" rel="noopener">Open the video in a new tab</a>.';box.appendChild(m)};
b.addEventListener('click',()=>{v.muted=false;const r=v.play();if(r&&r.catch)r.catch(e=>{if(e&&e.name!=='AbortError')fail()})});
v.addEventListener('error',fail);v.querySelectorAll('source').forEach((s,i,a)=>{if(i===a.length-1)s.addEventListener('error',fail)});
v.muted=true;v.setAttribute('muted','');
const sn=document.createElement('button');sn.type='button';sn.className='snd off';sn.textContent='Tap for sound';box.appendChild(sn);
const ss=()=>sn.classList.toggle('off',v.paused||!v.muted);
sn.addEventListener('click',()=>{v.muted=false;v.play().catch(()=>{})});
v.addEventListener('volumechange',ss);v.addEventListener('play',ss);v.addEventListener('pause',ss);
const go=()=>{const r=v.play();if(r&&r.catch)r.catch(()=>{})};
if('IntersectionObserver'in window){new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)go();else if(!v.paused)v.pause()}),{threshold:.35}).observe(v)}else go();
v.addEventListener('play',sync);v.addEventListener('pause',sync);v.addEventListener('ended',sync);sync()})})();

/* ===== planner (course finder + cost estimate) and readiness check ===== */
(function(){
const q=(s,r=document)=>r.querySelector(s),qa=(s,r=document)=>[...r.querySelectorAll(s)],esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pl=q('.pl');
if(pl){
 let P={},C=[];try{P=JSON.parse(pl.dataset.prices);C=JSON.parse(pl.dataset.courses)}catch(e){}
 const cn=n=>C.find(c=>c[0]===n)||[n,''],link=n=>'/contact/?course='+encodeURIComponent(n).replace(/%20/g,'+');
 const tabs=qa('.pl-tabs button',pl),panes=qa('.pl-pane',pl);
 const pick=b=>{tabs.forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});panes.forEach(p=>p.hidden=p.dataset.p!==b.dataset.m)};
 tabs.forEach((b,i)=>{b.onclick=()=>pick(b);b.onkeydown=e=>{const k=e.key==='ArrowRight'||e.key==='ArrowDown'?1:e.key==='ArrowLeft'||e.key==='ArrowUp'?-1:0;if(!k)return;e.preventDefault();const n=tabs[(i+k+tabs.length)%tabs.length];pick(n);n.focus()}});
 const val=n=>(q('input[name='+n+']:checked',pl)||{}).value;
 function course(){
  const exp=val('exp'),goal=val('goal'),gear=val('gear');
  const gc=gear==='man'?'Manual Driving Lessons':gear==='auto'?'Automatic Driving Lessons':null;
  let main,why,alt=[];
  if(goal==='fast'){main='Intensive Driving Lessons';why='You want to move quickly, so concentrated lessons suit you. Ask us about availability and durations.'}
  else if(goal==='skills'&&exp!=='new'){main='Motorway Driving Lessons';why='You want extra skills. Motorway confidence is a great place to start.'}
  else if(exp==='back'){main='Refresher Driving Lessons';why='Lessons that start exactly where you are today, to rebuild your confidence.'}
  else if(exp==='new'){main='Beginner Driving Lessons';why='Start from lesson one at your own pace, with clear explanations and plenty of practice.'}
  else{main=gc||'Beginner Driving Lessons';why='Build on what you have already learned, with honest feedback on what to practise next.'}
  if(gc&&gc!==main)alt.push(gc);
  if(goal==='skills'&&main!=='Motorway Driving Lessons')alt.push('Motorway Driving Lessons');
  if(goal==='skills'||exp==='back')alt.push('Pass Plus');
  if(goal==='calm'&&gear!=='auto'&&alt.indexOf('Automatic Driving Lessons')<0&&main!=='Automatic Driving Lessons')alt.push('Automatic Driving Lessons');
  alt=alt.filter((x,i)=>x!==main&&alt.indexOf(x)===i).slice(0,3);
  const m=cn(main);
  q('#pl-rc').innerHTML='<span class="k">We would suggest</span><div class="main">'+esc(main)+'</div><p>'+esc(why)+'</p><div class="row"><a class="btn p gold" href="'+link(main)+'">Book this course</a><a class="btn" href="/driving-courses/#'+main.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'">See course details</a></div>'
   +(alt.length?'<p style="margin:18px 0 0"><span class="k">Also worth a look</span></p><div class="pl-alt">'+alt.map(a=>'<a href="'+link(a)+'"><b>'+esc(a)+'</b><span>'+esc(cn(a)[1])+'</span></a>').join('')+'</div>':'');
 }
 qa('input[type=radio]',pl).forEach(i=>i.addEventListener('change',course));course();
 const hr=q('#pl-h2'),ar=q('#pl-area'),ipl=q('#pl-ip'),it=q('#pl-in'),hv=q('#pl-hv'),re=q('#pl-re');
 function est(){
  const d=P[ar.value];if(!d)return;const car=ar.value==='auto'?'an automatic':'a manual',h=+hr.value;if(ipl)ipl.textContent='£'+d.intro;hv.textContent=h;hr.style.setProperty('--p',((h-10)/70*100)+'%');hr.setAttribute('aria-valuetext',h+' hours');
  let left=h,tot=0,parts=[];
  const ip=d.intro||0;if(it.checked&&left>=2&&ip){tot+=ip;left-=2;parts.push('First 2 lessons (2h) · £'+ip)}
  const best=[0],pick=[];
  for(let i=1;i<=left;i++){best[i]=Infinity;[[1,d.std],[5,d.b5],[10,d.b10]].forEach(([n,p])=>{if(i>=n&&best[i-n]+p<=best[i]){best[i]=best[i-n]+p;pick[i]=n}})}
  const cnt={1:0,5:0,10:0};for(let i=left;i>0;i-=pick[i])cnt[pick[i]]++;
  tot+=best[left]||0;tot=Math.round(tot*100)/100;
  if(cnt[10])parts.push(cnt[10]+' × Block of 10 · £'+(cnt[10]*d.b10).toLocaleString('en-GB'));
  if(cnt[5])parts.push(cnt[5]+' × Block of 5 · £'+(cnt[5]*d.b5).toLocaleString('en-GB'));
  if(cnt[1])parts.push(cnt[1]+' × Standard lesson · £'+(cnt[1]*d.std).toLocaleString('en-GB'));
  const save=Math.max(0,d.std*h-tot),avg=(tot/h).toFixed(2).replace(/\.00$/,'');
  const msg='Hi AZ Driving School, I used your lesson planner: about '+h+' hours in '+car+' car, estimated £'+tot+'. Could you confirm availability and pricing?';
  re.innerHTML='<div class="est"><div class="tot">£'+tot.toLocaleString('en-GB')+'</div><div><p style="margin:0 0 10px"><b>About £'+avg+' per hour</b> across '+h+' hours in '+car+' car'+(save?'. That is roughly <b>£'+save+' less</b> than paying the standard rate for every hour.':'.')+'</p><ul>'+parts.map(p=>'<li>'+esc(p)+'</li>').join('')+'</ul></div></div>'
   +'<div class="row"><a class="btn p gold" href="https://wa.me/'+AZ.wa+'?text='+encodeURIComponent(msg)+'" target="_blank" rel="noopener">Ask about this plan on WhatsApp</a><a class="btn" href="/contact/">Send an enquiry</a></div>';
 }
 [hr,ar,it].forEach(e=>e&&e.addEventListener('input',est));
 qa('.pl-pre button',pl).forEach(b=>b.onclick=()=>{hr.value=b.dataset.h;qa('.pl-pre button',pl).forEach(x=>x.classList.toggle('on',x===b));est()});
 hr.addEventListener('input',()=>qa('.pl-pre button',pl).forEach(x=>x.classList.toggle('on',x.dataset.h===hr.value)));
 est();
}
const rd=qa('.rd');
if(rd.length){
 const ring=q('#rd-c'),num=q('#rd-n'),msg=q('#rd-m'),C=326.7,K='azRdy';let saved=[];
 try{saved=JSON.parse(localStorage.getItem(K)||'[]')}catch(e){}
 rd.forEach((c,i)=>{c.checked=!!saved[i];c.addEventListener('change',upd)});
 function upd(){const n=rd.filter(c=>c.checked).length,t=rd.length;ring.style.strokeDashoffset=C*(1-n/t);num.textContent=n+'/'+t;
  msg.textContent=n===t?'Brilliant. You look well prepared. Chat with your instructor about booking your test.':n>=t-2?'Nearly there. Your instructor can help with the last steps.':n?'Good progress. Keep going, a little at a time.':'Tick the boxes as you go.';
  try{localStorage.setItem(K,JSON.stringify(rd.map(c=>c.checked)))}catch(e){}}
 upd();
}
})();

/* performance: ambient animations that are scrolled out of view are paused (they resume exactly where they stopped) */
(()=>{if(!('IntersectionObserver'in window))return;
const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('az-off',!e.isIntersecting)),{rootMargin:'160px 0px'});
$$('.gr,.big,.step .num,.pr,.est .tot,.bdg,.hv,.ico3d,.trust,.feat.pe,footer').forEach(el=>io.observe(el))})();
/* ===== Blue-box line ripple + gold click effect (ported from Originkit: vanilla JS, canvas, one shared loop) ===== */
(()=>{
const RMx=matchMedia('(prefers-reduced-motion:reduce)').matches;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;

/* ---------- click effect ("sniper" mode), gold to match the lightning cursor ---------- */
if(!RMx){
const GOLD='#F2B705',RIM='rgba(11,31,77,.6)',SW=2,SIZE=90,DUR=300,LEN=SIZE*.2,OFF=5,REACH=OFF+LEN,SPREAD=SIZE*.4,HALO=Math.ceil(2*REACH+SW+6);
const DOTS=[Math.PI/3,2*Math.PI/3,4*Math.PI/3,5*Math.PI/3,Math.PI/6,5*Math.PI/6,7*Math.PI/6,11*Math.PI/6];
let cv=null,g=null,W=0,H=0,fx=[],raf=0;
const fit=()=>{if(!cv)return;const d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=Math.floor(W*d);cv.height=Math.floor(H*d);g.setTransform(d,0,0,d,0,0)};
const make=()=>{cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');cv.style.cssText='position:fixed;inset:0;width:100%;height:100%;z-index:9998;pointer-events:none;display:none';document.body.appendChild(cv);g=cv.getContext('2d');fit();addEventListener('resize',fit)};
const pe2=p=>1-(1-p)*(1-p);                      /* gsap power2.out */
const wid=p=>p<.6?SW:SW*Math.max(0,1-(p-.6)/.4);  /* shrinks linearly over the last 40% */
function paint(t){
 raf=0;const live=[];
 for(const f of fx){g.clearRect(f.x-HALO,f.y-HALO,HALO*2,HALO*2);if(t-f.t<DUR)live.push(f)}
 fx=live;
 if(!fx.length){cv.style.display='none';return}
 g.lineCap='square';
 for(const f of fx){
  const p=Math.max(0,(t-f.t)/DUR),e=pe2(p),w=wid(p);if(w<.1)continue;
  g.beginPath();
  for(let k=0;k<4;k++){const a=k*Math.PI/2,dx=Math.cos(a),dy=-Math.sin(a),i=OFF+LEN*e+REACH*e,o=REACH+REACH*e;g.moveTo(f.x+dx*i,f.y+dy*i);g.lineTo(f.x+dx*o,f.y+dy*o)}
  g.strokeStyle=RIM;g.lineWidth=w+1.6;g.stroke();g.strokeStyle=GOLD;g.lineWidth=w;g.stroke();
  for(const a of DOTS){const x=f.x+Math.cos(a)*SPREAD*e-SW/2,y=f.y+Math.sin(a)*SPREAD*e-SW/2;g.fillStyle=RIM;g.fillRect(x-.8,y-.8,w+1.6,w+1.6);g.fillStyle=GOLD;g.fillRect(x,y,w,w)}
 }
 raf=requestAnimationFrame(paint)}
document.addEventListener('click',e=>{
 if(e.detail===0&&!e.clientX&&!e.clientY)return;            /* keyboard-triggered click: no position */
 if(!cv)make();cv.style.display='block';
 fx.push({x:e.clientX,y:e.clientY,t:performance.now()});
 if(!raf)raf=requestAnimationFrame(paint)},{passive:true});
}

/* ---------- line ripple background for every blue box ---------- */
const HOSTS=[...document.querySelectorAll('.gl.nv,.gl.cta,.pl-res,footer')];
if(!HOSTS.length)return;
const COUNT=80,MOVE=7,RES=1,FORCE=7,CURL=3,SEED=.5,MAXP=900;
const HALF=(6+RES/10*20)/2*1.5,GAP=90-((COUNT-1)/99)*82,LINE='rgba(222,235,255,.55)';
const PI=Math.PI,TAU=PI*2;

function createNoise2D(seed){
 const F2=.5*(Math.sqrt(3)-1),G2=(3-Math.sqrt(3))/6,G22=(3-Math.sqrt(3))/3,p=new Uint8Array(256);
 for(let i=0;i<256;i++)p[i]=i;
 const sr=i=>{const x=Math.sin(i*12.9898+seed*78.233)*43758.5453;return x-Math.floor(x)};
 for(let i=255;i>0;i--){const n=Math.floor((i+1)*sr(i)),q=p[i];p[i]=p[n];p[n]=q}
 const perm=new Uint8Array(512),pm=new Uint8Array(512);
 for(let i=0;i<512;i++){perm[i]=p[i&255];pm[i]=perm[i]%12}
 const gr=new Float64Array([1,1,-1,1,1,-1,-1,-1,1,0,-1,0,1,0,-1,0,0,1,0,-1,0,1,0,-1]);
 return (x,y)=>{
  const s=(x+y)*F2,i=Math.floor(x+s)|0,j=Math.floor(y+s)|0,t=(i+j)*G2,x0=x-(i-t),y0=y-(j-t);
  let i1,j1;if(x0>y0){i1=1;j1=0}else{i1=0;j1=1}
  const x1=x0-i1+G2,y1=y0-j1+G2,x2=x0-1+G22,y2=y0-1+G22,ii=i&255,jj=j&255;
  const g0=pm[ii+perm[jj]],g1=pm[ii+i1+perm[jj+j1]],g2=pm[ii+1+perm[jj+1]];
  let n0=0,n1=0,n2=0,t0=.5-x0*x0-y0*y0;
  if(t0>=0){t0*=t0;n0=t0*t0*(gr[g0*2]*x0+gr[g0*2+1]*y0)}
  let t1=.5-x1*x1-y1*y1;if(t1>=0){t1*=t1;n1=t1*t1*(gr[g1*2]*x1+gr[g1*2+1]*y1)}
  let t2=.5-x2*x2-y2*y2;if(t2>=0){t2*=t2;n2=t2*t2*(gr[g2*2]*x2+gr[g2*2+1]*y2)}
  return 70*(n0+n1+n2)}
}
const noise=createNoise2D(SEED);
const dpr=()=>Math.min(devicePixelRatio||1,1.5);
const P={x:0,y:0,on:false};                     /* last pointer position (viewport) */
if(FINE&&!RMx){
 addEventListener('pointermove',e=>{P.x=e.clientX;P.y=e.clientY;P.on=true;kick()},{passive:true});
 document.documentElement.addEventListener('pointerleave',()=>{P.on=false});
}
const inst=[];

function build(o){
 const w=o.host.clientWidth||1,h=o.host.clientHeight||1,d=dpr();
 o.w=w;o.h=h;o.cv.width=Math.floor(w*d);o.cv.height=Math.floor(h*d);
 const c=o.ctx;c.setTransform(d,0,0,d,0,0);c.strokeStyle=LINE;c.lineWidth=1.9;c.lineCap='round';
 let gap=GAP,cols=Math.ceil((w+gap)/gap),rows=Math.ceil((h+gap)/gap);
 while(cols*rows>MAXP){gap*=1.08;cols=Math.ceil((w+gap)/gap);rows=Math.ceil((h+gap)/gap)}
 const n=cols*rows,xs=(w-gap*(cols-1))/2,ys=(h-gap*(rows-1))/2;
 o.n=n;o.px=new Float32Array(n);o.py=new Float32Array(n);o.an=new Float32Array(n);
 o.cx=new Float32Array(n);o.cy=new Float32Array(n);o.vx=new Float32Array(n);o.vy=new Float32Array(n);
 let k=0;for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){o.px[k]=xs+gap*i;o.py[k]=ys+gap*j;k++}
 /* start already settled on the flow field so nothing "snaps" when the box first appears */
 const dr=o.time*MOVE*8e-6;for(let i=0;i<n;i++)o.an[i]=noise(o.px[i]*.004-dr,o.py[i]*.004)*PI*CURL;
 draw(o)}

function draw(o){
 const c=o.ctx,n=o.n,px=o.px,py=o.py,an=o.an,cx=o.cx,cy=o.cy;
 c.clearRect(0,0,o.w,o.h);c.beginPath();
 for(let i=0;i<n;i++){const x=px[i]+cx[i],y=py[i]+cy[i],ux=Math.cos(an[i])*HALF,uy=Math.sin(an[i])*HALF;c.moveTo(x-ux,y-uy);c.lineTo(x+ux,y+uy)}
 c.stroke()}

function step(o,t,dt){
 o.time=t;const k=dt/16.667;                     /* original constants were tuned per 60fps frame; scale by real elapsed time */
 /* pointer -> local box coordinates */
 let inside=false;
 if(FINE&&P.on){const r=o.host.getBoundingClientRect();const lx=P.x-r.left,ly=P.y-r.top;
  if(lx>=0&&ly>=0&&lx<=r.width&&ly<=r.height){inside=true;o.mx=lx;o.my=ly;if(o.act<.01){o.sx=lx;o.sy=ly;o.lx=lx;o.ly=ly;o.vs=0}}}
 o.act+=((inside?1:0)-o.act)*(1-Math.pow(.92,k));if(!inside&&o.act<.004)o.act=0;
 o.hot=inside||o.act>0;
 const sm=1-Math.pow(.9,k);
 if(o.act>0){o.sx+=(o.mx-o.sx)*sm;o.sy+=(o.my-o.sy)*sm;
  const d=Math.hypot(o.mx-o.lx,o.my-o.ly)/k;o.vs+=(d-o.vs)*sm;if(o.vs>100)o.vs=100;o.lx=o.mx;o.ly=o.my}
 const n=o.n,px=o.px,py=o.py,an=o.an,cx=o.cx,cy=o.cy,vx=o.vx,vy=o.vy;
 const drift=t*MOVE*8e-6,ease=1-Math.pow(.88,k),spring=.01*k,damp=Math.pow(.95,k);
 const act=o.act,l=Math.max(175,o.vs),l2=l*l,sx=o.sx,sy=o.sy,vs=o.vs;
 const infl=(FORCE/10)*.02,push=(FORCE/10)*7e-4;
 for(let i=0;i<n;i++){
  const target=noise(px[i]*.004-drift,py[i]*.004)*PI*CURL;let bend=0;
  if(act>0){const dx=px[i]-sx,dy=py[i]-sy,d2=dx*dx+dy*dy;
   if(d2<l2){const d=Math.sqrt(d2),s=1-d/l,at=Math.atan2(dy,dx);
    bend=(at+PI/2-target)*s*(.4+vs*infl)*act;
    const f=Math.cos(d*.001)*s*l*vs*push*act*k;vx[i]+=Math.cos(at)*f;vy[i]+=Math.sin(at)*f}}
  let diff=target+bend-an[i];
  if(diff>PI||diff<-PI){diff=(diff+PI)%TAU;if(diff<0)diff+=TAU;diff-=PI}
  an[i]+=diff*ease;
  vx[i]+=(0-cx[i])*spring;vy[i]+=(0-cy[i])*spring;vx[i]*=damp;vy[i]*=damp;
  let ax=cx[i]+vx[i]*k,ay=cy[i]+vy[i]*k;
  cx[i]=ax>50?50:ax<-50?-50:ax;cy[i]=ay>50?50:ay<-50?-50:ay}
 draw(o)}

/* one shared loop: only boxes that are on screen get updated; ambient drift at 30fps, 60fps while the pointer is over a box */
let raf=0;
function loop(t){raf=0;if(document.hidden)return;let any=false;
 for(const o of inst){if(!o.vis)continue;any=true;
  if(!o.hot&&o.last&&t-o.last<26)continue;          /* idle: ~30fps (threshold under 33ms so frame jitter never drops a tick); hovered: every frame */
  const dt=o.last?Math.min(64,t-o.last):16.7;o.last=t;step(o,t,dt)}
 if(any)raf=requestAnimationFrame(loop)}
function kick(){if(!raf&&!document.hidden&&!RMx)raf=requestAnimationFrame(loop)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden){inst.forEach(o=>o.last=0);kick()}});

const io='IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{const o=e.target.__rp;if(!o)return;o.vis=e.isIntersecting;if(o.vis){o.last=0;kick()}}),{rootMargin:'80px 0px'}):null;
const ro='ResizeObserver'in window?new ResizeObserver(es=>es.forEach(e=>{const o=e.target.__rp;if(!o||o.pend)return;o.pend=requestAnimationFrame(()=>{o.pend=0;if(Math.abs(o.host.clientWidth-o.w)>1||Math.abs(o.host.clientHeight-o.h)>1)build(o)})})):null;

HOSTS.forEach(host=>{
 const cv=document.createElement('canvas');cv.className='rp';cv.setAttribute('aria-hidden','true');host.prepend(cv);
 const ctx=cv.getContext('2d');if(!ctx){cv.remove();return}
 const o={host,cv,ctx,w:0,h:0,n:0,time:0,vis:!io,last:0,act:0,hot:false,mx:0,my:0,sx:0,sy:0,lx:0,ly:0,vs:0,pend:0};
 host.__rp=o;inst.push(o);build(o);
 /* the planner rewrites this box with innerHTML: put the canvas straight back so it never flickers or disappears */
 if(host.classList.contains('pl-res')){const dsc=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');
  Object.defineProperty(host,'innerHTML',{configurable:true,get(){return dsc.get.call(host)},set(v){dsc.set.call(host,v);host.prepend(cv)}})}
 if(io)io.observe(host);if(ro)ro.observe(host)});
kick();
})();

/* ===== Google reviews: live ones from /api/reviews (server keeps the Google key) + any real ones you add in /assets/reviews.json; section stays hidden if there are none ===== */
(()=>{const sec=document.getElementById('grv');if(!sec||!('fetch'in window))return;
const get=u=>fetch(u,{headers:{accept:'application/json'}}).then(r=>r.ok?r.json():null).catch(()=>null);
Promise.all([get('/api/reviews'),get('/assets/reviews.json')]).then(([d,own])=>{
 const live=d&&d.ok&&Array.isArray(d.reviews)?d.reviews:[],seen=new Set(),all=[],man=Array.isArray(own)?{reviews:own}:(own||{});
 /* reviews.json may be a plain list, or {rating,count,reviews:[...]} (rating/count used only when the live feed is unavailable) */
 (live.concat(Array.isArray(man.reviews)?man.reviews:[])).forEach(v=>{if(!v||!v.name||!v.text)return;const k=(v.name+'|'+v.text).toLowerCase().slice(0,80);if(seen.has(k))return;seen.add(k);
  all.push({name:String(v.name),rating:Math.min(5,Math.max(1,Math.round(+v.rating||5))),text:String(v.text).slice(0,420),when:v.when?String(v.when):''})});
 const rt=d&&d.ok&&d.rating?{rating:d.rating,count:d.count}:(man.rating?{rating:+man.rating,count:+man.count||0}:null);
 if(!all.length&&!rt)return;
 const stars=n=>'\u2605'.repeat(n)+'\u2606'.repeat(5-n),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
 const sum=document.getElementById('grv-sum'),list=document.getElementById('grv-list');
 if(rt){const s=el('div','grv-s');s.appendChild(el('b','grv-n',rt.rating.toFixed(1)));const st=el('span','grv-st',stars(Math.round(rt.rating)));st.setAttribute('aria-hidden','true');s.appendChild(st);
  s.appendChild(el('span','grv-cnt',rt.count?'from '+rt.count+' Google review'+(rt.count===1?'':'s'):'on Google'));s.setAttribute('aria-label','Rated '+rt.rating.toFixed(1)+' out of 5 on Google');sum.appendChild(s)}
 all.forEach(v=>{const c=el('figure','gl grv-c');const h=el('div','grv-h');const av=el('span','grv-a',v.name.trim().charAt(0).toUpperCase());av.setAttribute('aria-hidden','true');h.appendChild(av);
  const w=el('div');w.appendChild(el('b',null,v.name));w.appendChild(el('span','grv-m',v.when));h.appendChild(w);c.appendChild(h);
  const s2=el('div','grv-st',stars(v.rating));s2.setAttribute('role','img');s2.setAttribute('aria-label',v.rating+' out of 5 stars');c.appendChild(s2);
  c.appendChild(el('blockquote',null,v.text));list.appendChild(c)});
 if(all.length>=3&&!matchMedia('(prefers-reduced-motion:reduce)').matches){   /* moving strip: cards scroll sideways forever, pause on hover/touch */
  const mq=el('div','grv-mq'),tr=el('div','grv-tr');[...list.children].forEach(c=>tr.appendChild(c));
  [...tr.children].forEach(c=>{const k=c.cloneNode(true);k.setAttribute('aria-hidden','true');k.inert=true;tr.appendChild(k)});
  mq.appendChild(tr);list.replaceWith(mq);mq.setAttribute('role','region');mq.setAttribute('aria-label','Google reviews (drag or swipe to browse)');mq.tabIndex=0;drive(mq,tr,all.length)}
 else list.classList.add('grv-still');
 if(d&&d.url&&/^https:\/\//.test(d.url))document.getElementById('grv-link').href=d.url;
 sec.hidden=false})
/* reviews strip: keeps scrolling by itself (fast), and can be dragged with a mouse, swiped with a finger, scrolled sideways with a trackpad, or moved with the arrow keys; flicks coast, then it resumes on its own */
function drive(mq,tr,n){
 const AUTO=95,GAP=18;let L=0,pos=0,vel=0,drag=false,lx=0,lt=0,est=0,quiet=0,hover=false,run=0,last=0,vis=true,moved=0;
 const measure=()=>{const c=tr.children[n];L=c?c.offsetLeft:0};
 const wake=()=>{if(!run&&vis&&!document.hidden){run=1;last=performance.now();requestAnimationFrame(frame)}};
 function frame(now){const dt=Math.min(.05,Math.max(.001,(now-last)/1000));last=now;
  if(!L)measure();
  if(L){
   if(!drag){
    if(Math.abs(vel)>8){pos+=vel*dt;vel*=Math.exp(-dt*3.4)}else vel=0;
    if(!vel&&now-quiet>900&&!hover)pos+=AUTO*dt}
   pos=((pos%L)+L)%L;tr.style.transform='translate3d('+(-pos).toFixed(2)+'px,0,0)'}
  if(vis&&!document.hidden)requestAnimationFrame(frame);else run=0}
 mq.addEventListener('pointerdown',e=>{if(e.button!==0)return;drag=true;moved=0;lx=e.clientX;lt=performance.now();est=0;vel=0;try{mq.setPointerCapture(e.pointerId)}catch(_){}wake()});
 mq.addEventListener('pointermove',e=>{if(e.pointerType==='mouse')hover=true;if(!drag)return;
  const now=performance.now(),dx=e.clientX-lx,dt=Math.max(.001,(now-lt)/1000);pos-=dx;moved+=Math.abs(dx);
  est=est*.6+(-dx/dt)*.4;lx=e.clientX;lt=now;quiet=now});
 const up=()=>{if(!drag)return;drag=false;quiet=performance.now();vel=Math.max(-3500,Math.min(3500,performance.now()-lt<90?est:0))};
 mq.addEventListener('pointerup',up);mq.addEventListener('pointercancel',up);
 mq.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hover=false;});
 mq.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();pos+=e.deltaX;quiet=performance.now();wake()}},{passive:false});
 mq.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){vel=1400;quiet=performance.now();wake();e.preventDefault()}else if(e.key==='ArrowLeft'){vel=-1400;quiet=performance.now();wake();e.preventDefault()}});
 mq.addEventListener('dragstart',e=>e.preventDefault());
 if('IntersectionObserver'in window)new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)wake()},{rootMargin:'120px'}).observe(mq);
 if('ResizeObserver'in window)new ResizeObserver(measure).observe(tr);
 addEventListener('resize',measure);document.addEventListener('visibilitychange',wake);wake()}
})();

/* ===== Learner-car cursor: top-down car follows the pointer exactly, turns smoothly toward its direction of travel, steers its front wheels, rolls its wheels, brake-lights when slowing, headlights + zoom on clickable things, springy squash on press ===== */
(()=>{
if(matchMedia('(prefers-reduced-motion:reduce)').matches||!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
const NS='http://www.w3.org/2000/svg',root=document.documentElement;
const el=document.createElement('div');el.id='lcar';el.setAttribute('aria-hidden','true');
el.innerHTML='<img src="/assets/car-cursor.webp" alt="" width="122" height="232" decoding="async" draggable="false">'
+'<i class="lh l"></i><i class="lh r"></i><i class="bl l"></i><i class="bl r"></i>';
document.body.appendChild(el);
const lhs=[...el.querySelectorAll('.lh')],bls=[...el.querySelectorAll('.bl')];
new Image().src='/assets/car-cursor.webp';
let tx=-99,ty=-99,x=-99,y=-99,px=-99,py=-99,ang=-Math.PI/4,steer=0,sc=1,sv=0,tsc=1,vis=false,hover=false,press=false,brake=0,lh=0,spd=0,run=0,last=0,have=false;
const CL='a,button,summary,select,label,[role=button],input[type=submit],input[type=range],.cc,.gl[href]';
const set=(c,on)=>root.classList.toggle(c,on);
const norm=a=>{a%=Math.PI*2;if(a>Math.PI)a-=Math.PI*2;if(a<-Math.PI)a+=Math.PI*2;return a};
addEventListener('pointermove',e=>{
 const t=e.target,field=t&&t.closest&&t.closest('input:not([type=submit]):not([type=range]),textarea');
 if(field){vis=false;el.classList.remove('on');set('lcar',false);return}
 tx=e.clientX;ty=e.clientY;if(!have){x=px=tx;y=py=ty;have=true}
 hover=!!(t&&t.closest&&t.closest(CL));
 if(!vis){vis=true;el.classList.add('on');set('lcar',true)}
 wake()},{passive:true});
addEventListener('pointerdown',()=>{press=true;wake()},{passive:true});
addEventListener('pointerup',()=>{press=false;sv+=1.6;wake()},{passive:true});     /* spring overshoot on release = little hop */
root.addEventListener('pointerleave',()=>{vis=false;el.classList.remove('on');set('lcar',false)});
document.addEventListener('visibilitychange',()=>{if(document.hidden){vis=false;el.classList.remove('on');set('lcar',false)}});
function wake(){if(!run){run=1;last=performance.now();requestAnimationFrame(frame)}}
function frame(now){
 const dt=Math.min(.05,Math.max(.001,(now-last)/1000));last=now;
 x=tx;y=ty;                                            /* exact position: zero cursor lag */
 const dx=x-px,dy=y-py,dist=Math.hypot(dx,dy),v=dist/dt;px=x;py=y;
 if(dist>.6&&v>35){const want=Math.atan2(dy,dx)+Math.PI/2;             /* car's nose points up at angle 0 */
  const d=norm(want-ang),k=1-Math.exp(-dt*(v>300?16:11));ang=norm(ang+d*k);
  steer+=((Math.max(-26,Math.min(26,d*55)))-steer)*(1-Math.exp(-dt*18))}
 else steer+=(0-steer)*(1-Math.exp(-dt*10));
 const braking=spd>160&&v<spd*.82;spd+=(v-spd)*(1-Math.exp(-dt*9));
 brake+=((braking||press?1:0)-brake)*(1-Math.exp(-dt*(braking||press?30:8)));
 tsc=press?.86:hover?1.28:1;sv+=((tsc-sc)*260-sv*21)*dt;sc+=sv*dt;      /* spring */
 const b=brake;bls.forEach(t=>t.style.opacity=b.toFixed(2));
 {const h=hover?1:0;lh+=(h-lh)*(1-Math.exp(-dt*14));lhs.forEach(t=>t.style.opacity=lh.toFixed(2))}
 el.style.transform='translate3d('+x.toFixed(2)+'px,'+y.toFixed(2)+'px,0) rotate('+ang.toFixed(4)+'rad) scale('+sc.toFixed(3)+')';
 const idle=dist<.05&&Math.abs(steer)<.2&&b<.02&&Math.abs(sv)<.01&&Math.abs(tsc-sc)<.002;
 if(idle||document.hidden){run=0}else requestAnimationFrame(frame)}
})();

/* ===== quick booking form: name + phone + postcode -> same email function as the contact form (no email address needed) ===== */
(()=>{const f=document.getElementById('qf');if(!f)return;
const g=id=>document.getElementById(id),v=id=>(g(id).value||'').trim();
const PC=/^[A-Za-z]{1,2}\d[A-Za-z\d]?\s*\d[A-Za-z]{2}$/;
const flag=(id,m)=>{const e=g(id),r=e.nextElementSibling;if(r&&r.classList.contains('er'))r.textContent=m||'';e.setAttribute('aria-invalid',!!m);return m?1:0};
const wa=()=>{const A=window.AZ||{};return{wa:A.wa||'',phone:A.phone||'',phoneD:A.phoneD||'',email:A.email||''}};
f.addEventListener('submit',async e=>{e.preventDefault();
 let bad=0;bad+=flag('qn',v('qn').length<2?'Please enter your name.':'');bad+=flag('qp',!/^[+\d][\d\s()-]{7,}$/.test(v('qp'))?'Enter a valid phone number.':'');bad+=flag('qc',!PC.test(v('qc'))?'Enter a valid UK postcode.':'');
 const st=g('qst'),btn=f.querySelector('button[type=submit]');st.className='fine';
 if(bad){st.textContent='Please fix the highlighted fields.';return}
 const label=btn.textContent;btn.disabled=true;btn.textContent='Sending…';st.textContent='Sending your request…';
 const t=v('qt'),msg='Quick booking form ('+(f.dataset.src||'site')+'). Postcode: '+v('qc').toUpperCase()+'. Lesson type: '+t+'. Best times: '+v('qw')+'. Please call or WhatsApp to arrange.';
 try{
  const body=JSON.stringify({name:v('qn'),phone:v('qp'),email:'',course:t==='Not sure yet'?'First lessons (manual or automatic not decided)':t+' driving lessons',location:v('ql'),method:'Phone',message:msg,website:v('qweb')});
  const post=u=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body});
  let r=await post('/api/contact/');if(r.status===404||r.status===405)r=await post('/api/contact');
  const j=await r.json().catch(()=>({}));
  if(r.status===400&&j.fields){btn.disabled=false;btn.textContent=label;if(j.fields.name)flag('qn','Please enter your name.');if(j.fields.phone)flag('qp','Enter a valid phone number.');st.textContent='Please fix the highlighted fields.';return}
  if(!r.ok||!j.ok)throw new Error(j.error||'send_failed');
  const nm=v('qn').split(' ')[0];
  f.innerHTML='<div class="ok" role="status"><span class="okc" aria-hidden="true">✓</span><h3 style="font-size:1.6rem">Thank you, <span class="nm"></span>!</h3><p>Your request has been sent. We will call or message you soon to arrange your first lesson.</p></div>';
  f.querySelector('.nm').textContent=nm;f.scrollIntoView({behavior:'smooth',block:'center'});
 }catch(err){
  btn.disabled=false;btn.textContent=label;st.className='fine bad';
  const c=wa(),tx='Hi AZ Driving School, my name is '+v('qn')+'. Phone: '+v('qp')+'. Postcode: '+v('qc').toUpperCase()+'. Area: '+v('ql')+'. Lesson type: '+t+'. Best times: '+v('qw')+'.';
  const h=document.createElement('span');h.textContent='Sorry, we could not send that just now. Please ';
  const a1=document.createElement('a');a1.href='https://wa.me/'+c.wa+'?text='+encodeURIComponent(tx);a1.target='_blank';a1.rel='noopener';a1.textContent='send it on WhatsApp (already filled in)';
  const m=document.createElement('span');m.textContent=' or call ';const a2=document.createElement('a');a2.href='tel:'+c.phoneD;a2.textContent=c.phone;
  st.textContent='';st.append(h,a1,m,a2,'.')}});
})();

