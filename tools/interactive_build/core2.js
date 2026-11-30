const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const hash=s=>{let h=5381;for(let i=0;i<s.length;i++)h=((h<<5)+h+s.charCodeAt(i))|0;return 'q'+(h>>>0).toString(36)};
function setTheme(t){document.documentElement.dataset.t=t;store.set('theme',t)}
setTheme(store.get('theme',matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'));
$('#theme').onclick=()=>setTheme(document.documentElement.dataset.t==='dark'?'light':'dark');
const SIZES=['15px','17px','19px'];let fs=store.get('fs',0);
const setFs=n=>{fs=(n+3)%3;document.documentElement.style.setProperty('--fs',SIZES[fs]);store.set('fs',fs)};setFs(fs);
$('#fsz').onclick=()=>setFs(fs+1);
function tab(n){$$('.pane').forEach(p=>p.classList.toggle('on',p.id===n));$$('button[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===n));document.body.dataset.tab=n;scrollTo(0,0);store.set('tab',n);if(window.onTab)onTab(n)}
$$('button[data-t]').forEach(b=>b.onclick=()=>tab(b.dataset.t));
/* ---- study state (Leitner spaced repetition) ---- */
const QS=store.get('qs',{});const INTERVAL=[0,1,3,7,14];
const DAY=864e5,now=()=>Date.now();
function qstate(id){return QS[id]||{b:-1,d:0,n:0,m:0}}
function rate(id,sc){const s=qstate(id);s.n++;s.l=now();
 if(sc===0){s.b=0;s.d=now()+10*60e3;s.m++}
 else if(sc===1){s.b=Math.max(1,Math.min(s.b,1));s.d=now()+DAY}
 else{s.b=Math.min(4,Math.max(0,s.b)+1);s.d=now()+INTERVAL[s.b]*DAY}
 s.last=sc;QS[id]=s;store.set('qs',QS);markDay();refreshAll()}
const status=id=>{const s=qstate(id);if(s.b<0)return'new';if(s.last===0)return'missed';if(s.b>=3)return'mastered';if(s.last===1||s.b<=1)return'shaky';return'learning'};
const isDue=id=>{const s=qstate(id);return s.b>=0&&s.d<=now()};
function markDay(){const d=store.get('days',[]);const t=new Date().toISOString().slice(0,10);if(!d.includes(t)){d.push(t);store.set('days',d)}}
/* ---- data ---- */
const Q=QA.map(a=>({sec:a[0],lvl:a[1],kind:a[2],q:a[3],a:a[4],tip:a[5]||'',id:hash(a[0]+a[3])}));
const KIND={W:'What',H:'How',Y:'Why',N:'Numeric',S:'Situation',F:'Follow-up'},LVL={e:'basic',m:'core',h:'deep'};
const bySec={};Q.forEach(x=>(bySec[x.sec]=bySec[x.sec]||[]).push(x));
const insBy={};INS.forEach(i=>(insBy[i[0]]=insBy[i[0]]||[]).push(i));
const IK={i:['💡','Insight'],t:['⚠️','Trap'],c:['🔗','Connection']};
function qcard(x,showSec){const st=status(x.id);
 return '<div class="qc s-'+st+'" data-id="'+x.id+'"><div class="qtags"><span class="tg k'+x.kind+'">'+KIND[x.kind]+'</span><span class="tg l'+x.lvl+'">'+LVL[x.lvl]+'</span>'+(showSec?'<a class="tg sec" href="#sec-'+x.sec+'">§'+x.sec+'</a>':'')+'<span class="st">'+st+'</span></div><div class="qq">'+esc(x.q)+'</div><button class="btn show">Show model answer</button><div class="qa" hidden><div class="aa">'+esc(x.a)+'</div>'+(x.tip?'<div class="tip">🎯 '+esc(x.tip)+'</div>':'')+'<div class="rate"><span class="hint">How well did you answer?</span><button class="r0" data-r="0">😵 Missed</button><button class="r1" data-r="1">😐 Shaky</button><button class="r2" data-r="2">✅ Got it</button></div></div></div>'}
function wireCards(root){$$('.qc',root).forEach(c=>{if(c.dataset.w)return;c.dataset.w=1;$('.show',c).onclick=()=>{$('.qa',c).hidden=false;$('.show',c).hidden=true};$$('.rate button',c).forEach(b=>b.onclick=()=>{rate(c.dataset.id,+b.dataset.r)})})}
/* ---- build guide ---- */
const TEACH=store.get('teach',{});
const g=$('#guide'),navEl=$('#nav');const secs=[];const chs=[];
(function(){
 const kids=[...g.children];g.innerHTML='';let det=null,cur=null,ci=0;
 const done=store.get('done',{});
 kids.forEach(k=>{
  if(k.tagName==='H1'){ci++;k.id='c'+ci;g.append(k);const grp=document.createElement('div');grp.className='ng open';const h=document.createElement('a');h.className='nh';h.href='#'+k.id;
   const title=k.textContent.replace(/\s*(🔴|🟠|🟡|⚪).*/,'').replace(/\s*\(SRSL.*$/,'').split(':')[0].slice(0,60);h.innerHTML='<span>'+esc(title)+'</span><b class="cp"></b>';grp.append(h);navEl.append(grp);
   cur={el:k,grp,h,secs:[],title};chs.push(cur);
   const c=document.createElement('div');c.className='nc';grp.append(c);cur.list=c;
   h.onclick=e=>{e.preventDefault();tab('guide');k.scrollIntoView();grp.classList.toggle('open')};det=null}
  else if(k.tagName==='H2'){
   const txt=k.textContent;const m=txt.match(/^(\d+\.\d+|A\.\d)/);const key=m?m[1]:('x'+secs.length);
   det=document.createElement('details');det.className='sec';det.id='sec-'+key;det.dataset.key=key;
   const imp=(txt.match(/🔴|🟠|🟡|⚪/)||[''])[0];det.dataset.imp=imp;
   const s=document.createElement('summary');s.innerHTML='<span class="ttl">'+k.innerHTML+'</span><span class="meta"><span class="qn"></span><label class="dn"><input type="checkbox"> done</label></span>';
   const body=document.createElement('div');body.className='body';det.append(s,body);g.append(det);secs.push(det);cur.secs.push(det);
   const a=document.createElement('a');a.href='#sec-'+key;a.dataset.k=key;a.innerHTML='<i></i>'+esc(txt.replace(/\s*(🔴|🟠|🟡|⚪).*/,'').slice(0,62));cur.list.append(a);
  } else (det?det.querySelector('.body'):g).append(k);
 });
 secs.forEach(d=>{const key=d.dataset.key,body=$('.body',d);
  const words=body.textContent.split(/\s+/).length;const rt=Math.max(1,Math.round(words/190));
  const tech=document.createElement('div');tech.className='tech';while(body.firstChild)tech.append(body.firstChild);
  let html='';(insBy[key]||[]).forEach(i=>{html+='<div class="ins ik'+i[1]+'"><b>'+IK[i[1]][0]+' '+IK[i[1]][1]+'</b> '+esc(i[2])+'</div>'});
  const top=document.createElement('div');top.className='top';top.innerHTML='<div class="rt">⏱ '+rt+' min read'+(LAY[key]?' · 🧸 plain-words explanation included':'')+'</div>'+html;
  const cols=document.createElement('div');cols.className='cols';cols.append(tech);
  if(LAY[key]){const L=LAY[key];const lay=document.createElement('aside');lay.className='lay';
   lay.innerHTML='<h4>🧸 In plain words</h4><p>'+esc(L[0])+'</p><h5>🧩 Example</h5><p>'+esc(L[1])+'</p><h5>🔍 Going deeper — why it works</h5><p>'+esc(L[2])+'</p><div class="say"><b>🗣️ Say it to the prof</b><p>'+esc(L[3])+'</p></div><label class="teach"><input type="checkbox"> I can explain this without looking</label>';
   const tc=$('.teach input',lay);tc.checked=!!TEACH[key];tc.onchange=()=>{TEACH[key]=tc.checked;store.set('teach',TEACH);markDay();refreshAll()};cols.append(lay)}
  body.append(top,cols);
  const qs=bySec[key]||[];
  if(qs.length){const wrap=document.createElement('div');wrap.className='pq';wrap.innerHTML='<h4>🎤 Exam practice <small>'+qs.length+' questions the prof could ask on this topic</small></h4><div class="pqlist">'+qs.map(x=>qcard(x)).join('')+'</div>';body.append(wrap);wireCards(wrap)}
  const cb=$('input',d);cb.checked=!!done[d.id];cb.onclick=e=>e.stopPropagation();cb.parentNode.onclick=e=>e.stopPropagation();
  cb.onchange=()=>{done[d.id]=cb.checked;store.set('done',done);markDay();refreshAll()};
 });
 window.__done=done;
})();
function refreshAll(){
 const done=window.__done;
 $$('.qc').forEach(c=>{const st=status(c.dataset.id);c.className=c.className.replace(/ s-\w+/,'')+' s-'+st;const s=$('.st',c);if(s)s.textContent=st});
 secs.forEach(d=>{const qs=bySec[d.dataset.key]||[];const m=qs.filter(x=>status(x.id)==='mastered').length;const el=$('.qn',d);el.textContent=qs.length?m+'/'+qs.length+' ✓':'';el.className='qn'+(qs.length&&m===qs.length?' full':'');
  const a=$('a[data-k="'+d.dataset.key+'"]',navEl);if(a){a.classList.toggle('done',!!done[d.id]);const p=qs.length?m/qs.length:0;a.firstChild.style.background='conic-gradient(var(--ok) '+p*360+'deg,var(--bd) 0)'}});
 chs.forEach(c=>{const n=c.secs.filter(d=>done[d.id]).length;c.h.querySelector('.cp').textContent=n+'/'+c.secs.length});
 const n=secs.filter(d=>done[d.id]).length;$('#prog i').style.width=(100*n/secs.length)+'%';$('#pt').textContent=n+'/'+secs.length;
 if(window.renderHome)renderHome();
}
function openHash(){const h=location.hash.slice(1);if(!h)return;const e=document.getElementById(h);if(e){if(e.tagName==='DETAILS'){e.open=true;}tab('guide');setTimeout(()=>e.scrollIntoView(),30)}}
addEventListener('hashchange',openHash);
$('#exp').onclick=()=>secs.forEach(d=>d.open=true);$('#col').onclick=()=>secs.forEach(d=>d.open=false);
let imp='all';
$$('.chip[data-f]').forEach(c=>c.onclick=()=>{imp=c.dataset.f;$$('.chip[data-f]').forEach(x=>x.classList.toggle('on',x===c));filt()});
$('#q').oninput=()=>{if(document.body.dataset.tab!=='guide')tab('guide');filt()};
function unmark(r){$$('mark',r).forEach(m=>m.replaceWith(document.createTextNode(m.textContent)));r.normalize()}
function mark(r,q){const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);const hits=[];let n;while(n=w.nextNode()){if(n.parentNode.closest('mark,script,style,button'))continue;if(n.nodeValue.toLowerCase().includes(q))hits.push(n)}
 hits.slice(0,40).forEach(n=>{const i=n.nodeValue.toLowerCase().indexOf(q);const m=document.createElement('mark');const t=n.splitText(i);t.splitText(q.length);m.textContent=t.nodeValue;t.replaceWith(m)})}
function filt(){const q=$('#q').value.trim().toLowerCase();let c=0;unmark(g);
 secs.forEach(d=>{let show=imp==='all'||d.dataset.imp===imp;
  if(show&&q.length>1){show=d.textContent.toLowerCase().includes(q);if(show){d.open=true;mark(d,q)}}
  d.style.display=show?'':'none';if(show)c++});
 $('#cnt').textContent=(q||imp!=='all')?c+' sections':''}
let LM=store.get('lm','side');const LMN={side:'side',top:'on top',off:'hidden'};const setLM=m=>{LM=m;document.body.dataset.lay=m;$('#laym').textContent='🧸 plain words: '+LMN[m];store.set('lm',m)};setLM(LM);
$('#laym').onclick=()=>setLM(LM==='side'?'top':LM==='top'?'off':'side');
$('#focus').onclick=()=>document.body.classList.toggle('focus');
function visSecs(){return secs.filter(d=>d.style.display!=='none')}
document.addEventListener('keydown',e=>{if(/input|textarea|select/i.test(e.target.tagName))return;
 if(e.key==='/'){e.preventDefault();$('#q').focus();return}
 if(document.body.dataset.tab==='guide'&&(e.key==='j'||e.key==='k')){const v=visSecs();let i=v.findIndex(d=>d.getBoundingClientRect().top>70);if(i<0)i=v.length-1;i=e.key==='j'?i:Math.max(0,i-2);const d=v[Math.min(v.length-1,i)];if(d){d.open=true;d.scrollIntoView()}}
 if(e.key==='t')$('#theme').click()});
let pt=null,pl=25*60;const pbtn=$('#pomo');const pf=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
pbtn.onclick=()=>{if(pt){clearInterval(pt);pt=null;pbtn.classList.remove('on');pbtn.textContent='⏱ '+pf(pl);return}
 pbtn.classList.add('on');pt=setInterval(()=>{pl--;pbtn.textContent='⏱ '+pf(pl);if(pl<=0){clearInterval(pt);pt=null;pl=5*60;pbtn.classList.remove('on');pbtn.textContent='☕ break '+pf(pl);document.title='⏰ Break time!'}},1000)};
pbtn.textContent='⏱ 25:00';
