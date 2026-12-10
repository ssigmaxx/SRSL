const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const INF=Infinity;
document.documentElement.dataset.t=matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';
const LS={get(k,d){try{const v=localStorage.getItem('srslv_'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('srslv_'+k,JSON.stringify(v))}catch(e){}}};
/* ---------- registry ---------- */
const CH=[];let cur=null;
function chapter(n,title,icon,imp,blurb,deck,checklist){cur={n,title,icon,imp,blurb,deck,checklist:checklist||[],slides:[]};CH.push(cur);return cur}
function S(title,sub,html,init,imp){cur.slides.push({title,sub,html,init,imp:imp||'',ch:cur})}
/* ---------- html helpers ---------- */
const B=(h,t)=>'<div class="'+h+'"><b>'+t[0]+'</b>'+t[1]+'</div>';
const say=t=>B('say',['🗣️ Say it in the exam',t]);
const mem=t=>B('mem',['🧠 Remember',t]);
const ex=(t,h)=>B('ex',[h||'✍️ Example',t]);
const trap=t=>B('trap',['⚠️ Exam trap',t]);
const lay=t=>B('lay',['🧒 In plain words',t]);
const why=t=>B('say',['❓ Why?',t]);
const imp=l=>({r:'<span class="imp r">🔴 MUST</span>',o:'<span class="imp o">🟠 LIKELY</span>',y:'<span class="imp y">🟡 BRIEFLY</span>',g:'<span class="imp g">➕ BONUS</span>'}[l]||'');
const tbl=(h,rows)=>'<table class="t"><tr>'+h.map(x=>'<th>'+x+'</th>').join('')+'</tr>'+rows.map(r=>'<tr>'+r.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</table>';
const flow=(a,cls)=>'<div class="flow">'+a.map((x,i)=>(i?'<span class="arrow">➜</span>':'')+'<div class="node '+(cls||'')+'">'+x+'</div>').join('')+'</div>';
const cmp=(t1,h1,t2,h2)=>'<div class="cmp"><div><h4>'+t1+'</h4>'+h1+'</div><div><h4>'+t2+'</h4>'+h2+'</div></div>';
const steps=a=>'<ol class="steps">'+a.map(x=>'<li>'+x+'</li>').join('')+'</ol>';
const acc=(t,h,open)=>'<details class="acc"'+(open?' open':'')+'><summary>'+t+'</summary><div class="in">'+h+'</div></details>';
const tiles=a=>'<div class="grid3">'+a.map(x=>'<div class="tile"><h4>'+x[0]+'</h4>'+x[1]+'</div>').join('')+'</div>';
const chips=(a,c)=>a.map(x=>'<span class="pill">'+x+'</span>').join('');
let _u=0;const uid=p=>(p||'u')+(++_u);
const num=s=>String(s).split(/[,\s;]+/).filter(x=>x!=='').map(Number).filter(x=>!isNaN(x));
const f2=(v,n=2)=>v===INF?'∞':(Number.isInteger(v)?String(v):(+v).toFixed(n));
const sum=a=>a.reduce((x,y)=>x+y,0);
const softmax=(x,T=1)=>{const m=Math.max(...x),e=x.map(v=>Math.exp((v-m)/T)),s=sum(e);return e.map(v=>v/s)};
const sigm=x=>1/(1+Math.exp(-x));
/* self-check MCQ */
function mcq(items){const id=uid('mcq');return '<div id="'+id+'" data-mcq=\''+esc(JSON.stringify(items)).replace(/'/g,'&#39;')+'\'></div>'}
function initMcq(el){$$('[data-mcq]',el).forEach(d=>{const items=JSON.parse(d.dataset.mcq.replace(/&quot;/g,'"').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>'));let sc=0,done=0;
 d.innerHTML=items.map((it,i)=>'<div class="box"><b>Q'+(i+1)+'. '+it.q+'</b>'+it.o.map((o,j)=>'<button class="opt" data-i="'+i+'" data-j="'+j+'">'+o+'</button>').join('')+'<div class="why hint"></div></div>').join('')+'<div class="say" id="sc" style="display:none"></div>';
 $$('.opt',d).forEach(b=>b.onclick=()=>{const i=+b.dataset.i,j=+b.dataset.j,it=items[i],box=b.parentNode;if(box.dataset.done)return;box.dataset.done=1;done++;
  $$('.opt',box).forEach((o,k)=>{if(k===it.a)o.classList.add('c');else if(k===j)o.classList.add('w')});if(j===it.a)sc++;
  $('.why',box).innerHTML=(j===it.a?'✅ ':'❌ ')+it.w;if(done===items.length){const s=$('#sc',d);s.style.display='block';s.innerHTML='<b>Score: '+sc+' / '+items.length+'</b>'}})})}
/* ---------- QA drill + layman cards (auto) ---------- */
function qaSlide(ch){const n=ch.n;const items=QA.filter(q=>q[0].split('.')[0]==String(n));if(!items.length)return;
 const lv={e:'Easy',m:'Medium',h:'Hard'};
 S('Exam drill – '+items.length+' questions','Tap a question to reveal the model answer. Mark ✓ / ✗; your marks are saved in this browser.',
 '<div class="row"><b>Filter:</b><button class="btn on" data-f="all">All</button><button class="btn" data-f="e">Easy</button><button class="btn" data-f="m">Medium</button><button class="btn" data-f="h">Hard</button><button class="btn" data-f="bad">✗ Missed</button><button class="btn" data-f="F">Friend-reported</button><button class="btn" data-f="H">My list</button><span class="hint" id="qc"></span></div><div id="qal"></div>',
 el=>{const key='qa'+n,mk=LS.get(key,{});const lst=$('#qal',el);let flt='all';
  const render=()=>{const sh=items.map((q,i)=>[q,i]).filter(([q,i])=>flt==='all'||q[1]===flt||(flt==='bad'&&mk[i]===0)||(flt==='F'&&q[2]==='F')||(flt==='H'&&q[2]==='H'));
   lst.innerHTML=sh.map(([q,i])=>'<div class="qa'+(mk[i]===1?' k1':mk[i]===0?' k0':'')+'" data-i="'+i+'"><div class="q"><span class="tg '+q[1]+'">'+lv[q[1]]+'</span><span>'+q[3]+(q[2]&&q[2]!=='N'?' <span class="pill">'+({F:'👥 friend',P:'📝 prof note',H:'⭐ my list',W:'',S:'situation',N:''}[q[2]]||'')+'</span>':'')+'</span><span class="mk"><button data-m="1">✓</button><button data-m="0">✗</button></span></div><div class="a">'+q[4].replace(/\n/g,'<br>')+(q[5]?'<div class="hint" style="margin-top:6px">💡 '+q[5]+'</div>':'')+'</div></div>').join('');
   const k1=Object.values(mk).filter(v=>v===1).length,k0=Object.values(mk).filter(v=>v===0).length;$('#qc',el).textContent=sh.length+' shown · ✓ '+k1+' · ✗ '+k0;
   $$('.qa .q',lst).forEach(q=>q.onclick=e=>{if(e.target.dataset.m!==undefined){const i=+q.parentNode.dataset.i;mk[i]=+e.target.dataset.m;LS.set(key,mk);render();return}q.parentNode.classList.toggle('open')})};
  $$('[data-f]',el).forEach(b=>b.onclick=()=>{flt=b.dataset.f;$$('[data-f]',el).forEach(x=>x.classList.toggle('on',x===b));render()});render()},'r')}
function laySlide(ch){const keys=Object.keys(LAY).filter(k=>k.split('.')[0]==String(ch.n)).sort((a,b)=>parseFloat(a.split('.')[1])-parseFloat(b.split('.')[1]));if(!keys.length)return;
 S('Plain-words cards ('+keys.length+')','Every concept at 4 levels: child-simple → example → deeper → the sentence to say to the professor.',
  keys.map(k=>{const v=LAY[k];return '<div class="fc"><b>§'+k+'</b> '+(SEC[k]||'')+'<div class="tabs"><button class="on" data-l="0">🧒 Simple</button><button data-l="1">🔎 Example</button><button data-l="2">🔬 Deeper</button><button data-l="3">🗣️ Say it</button></div>'+v.map((t,i)=>'<div class="lv'+(i?'':' on')+'">'+t+'</div>').join('')+'</div>'}).join(''),
  el=>$$('.fc',el).forEach(c=>$$('.tabs button',c).forEach((b,i)=>b.onclick=()=>{$$('.tabs button',c).forEach(x=>x.classList.toggle('on',x===b));$$('.lv',c).forEach((l,j)=>l.classList.toggle('on',i===j))})),'o')}
function checkSlide(ch){if(!ch.checklist.length)return;S('Chapter checklist','Tick what you can already do out loud, without notes.',
 '<div class="cl" id="cl">'+ch.checklist.map((c,i)=>'<label><input type="checkbox" data-i="'+i+'"> '+c+'</label>').join('')+'</div><div class="pb"><i id="clp"></i></div>',
 el=>{const key='cl'+ch.n,st=LS.get(key,{});const upd=()=>{$('#clp',el).style.width=100*Object.values(st).filter(Boolean).length/ch.checklist.length+'%'};
  $$('input',el).forEach(c=>{c.checked=!!st[c.dataset.i];c.onchange=()=>{st[c.dataset.i]=c.checked;LS.set(key,st);upd()}});upd()},'g')}
/* ---------- app ---------- */
let FLAT=[],idx=0,SEEN=LS.get('seen',{});
function build(){FLAT=[];
 CH.forEach(ch=>{if(!ch._auto){ch._auto=1;const keep=cur;cur=ch;laySlide(ch);qaSlide(ch);checkSlide(ch);cur=keep}ch.slides.forEach((s,i)=>{s.i=FLAT.length;s.k=ch.n+'.'+i;FLAT.push(s)})});
 const nav=$('#nav');nav.innerHTML='<a class="home" data-g="-1"><span class="dot"></span>🏠 Home / roadmap</a>'+CH.map(ch=>'<div class="ch" data-c="'+ch.n+'">'+ch.icon+' Ch '+ch.n+' · '+ch.title+'<small id="cp'+ch.n+'"></small></div><div class="sl" id="sl'+ch.n+'">'+ch.slides.map(s=>'<a class="sl2" data-g="'+s.i+'" data-k="'+s.k+'"><span class="dot"></span><span>'+s.title+'</span></a>').join('')+'</div>').join('');
 $$('.ch',nav).forEach(c=>c.onclick=()=>{const o=$('#sl'+c.dataset.c);o.classList.toggle('open');c.classList.toggle('open')});
 $$('a[data-g]',nav).forEach(a=>a.onclick=()=>go(+a.dataset.g));
 $('#main').innerHTML='<section class="slide" id="s-1"></section>'+FLAT.map(s=>'<section class="slide" id="s'+s.i+'"></section>').join('')}
const inited={};
function render(i){const sec=$('#s'+i);if(inited[i])return;inited[i]=1;
 if(i<0){sec.innerHTML=homeHTML();initHome(sec);return}
 const s=FLAT[i],ch=s.ch;sec.innerHTML='<span class="pg">Chapter '+ch.n+' · '+ch.icon+' '+ch.title+'  ·  '+(ch.slides.indexOf(s)+1)+'/'+ch.slides.length+'</span> '+imp(s.imp)+'<h2>'+s.title+'</h2><p class="sub">'+(s.sub||'')+'</p>'+(typeof s.html==='function'?s.html():s.html);
 try{initMcq(sec);s.init&&s.init(sec)}catch(e){console.error('init',s.title,e);sec.insertAdjacentHTML('beforeend','<div class="trap">Widget error: '+esc(e.message)+'</div>')}}
function go(i){idx=Math.max(-1,Math.min(FLAT.length-1,i));$$('.slide').forEach(s=>s.classList.remove('on'));render(idx);$('#s'+idx).classList.add('on');
 if(idx>=0){SEEN[FLAT[idx].k]=1;LS.set('seen',SEEN)}
 $$('#nav a').forEach(a=>{a.classList.toggle('on',+a.dataset.g===idx);a.classList.toggle('seen',!!SEEN[a.dataset.k])});
 if(idx>=0){const c=FLAT[idx].ch.n;const hd=$('.ch[data-c="'+c+'"]');hd.classList.add('open');$('#sl'+c).classList.add('open');const on=$('#nav a.on');on&&on.scrollIntoView({block:'nearest'})}
 CH.forEach(ch=>{const n=ch.slides.filter(s=>SEEN[s.k]).length;const e=$('#cp'+ch.n);if(e)e.textContent=n+'/'+ch.slides.length});
 $('#bar i').style.width=(100*Object.keys(SEEN).length/FLAT.length)+'%';$('#cnt').textContent=idx<0?'Home':(idx+1)+' / '+FLAT.length;
 $('#prev').disabled=idx<0;$('#next').disabled=idx>=FLAT.length-1;scrollTo(0,0);history.replaceState(null,'','#'+idx)}
function homeHTML(){const tot=FLAT.length;
 return '<div class="banner"><h2>🎓 SRSL — Visual Exam Guide, Chapters 1–12</h2><p style="margin:4px 0 0">Speech Recognition &amp; Sequence Learning · TH Rosenheim · oral exam 18 Dec 2026 (≈20 min technical interview, ~50 % knowledge, rest applying + deeper understanding). '+tot+' visual cards, 12 interactive labs, all exam Q&amp;As.</p></div>'
 +'<div class="grid3">'+CH.map(ch=>'<div class="tile link" data-g="'+ch.slides[0].i+'"><h4>'+ch.icon+' Ch '+ch.n+' · '+ch.title+' '+imp(ch.imp)+'</h4><div class="hint">'+ch.blurb+'</div><div class="hint" style="margin-top:4px">'+ch.deck+'</div><div class="pb"><i style="width:'+(100*ch.slides.filter(s=>SEEN[s.k]).length/ch.slides.length)+'%"></i></div></div>').join('')+'</div>'
 +'<div class="box"><b>How to use</b><ul><li><b>Left menu</b> = chapters → cards. Green dot = seen. <b>← / →</b> keys move. 🔴 only = hide bonus cards.</li><li>Each card: <span class="say" style="padding:1px 8px">🗣️ say-it box</span> <span class="mem" style="padding:1px 8px">🧠 remember</span> <span class="trap" style="padding:1px 8px">⚠️ trap</span> <span class="lay" style="padding:1px 8px">🧒 plain words</span></li><li>Every chapter ends with <b>plain-words cards</b>, an <b>exam drill</b> (all Q&amp;As of that chapter) and a <b>checklist</b>.</li><li>No deck 06 exists (the classical-sentiment <i>exercise</i> sits at the end of Chapter 5).</li></ul></div>'
 +'<div class="box"><b>Marker legend</b> '+imp('r')+' know cold incl. by-hand numerics · '+imp('o')+' core content, plausible follow-up · '+imp('y')+' 2–3 sentences · '+imp('g')+' only with spare time</div>'
 +'<div class="box"><b>Companion files</b> (same repo): <code>EXAM_ALGORITHMS.html</code> (33 algorithms × ≥5 solved examples) · <code>SRSL_STUDY_GUIDE_INTERACTIVE.html</code> (practice, labs, mock exam) · <code>SRSL_RESOURCE_HUB.html</code> (videos/papers) · <code>EXAM_PLAN_5_DAYS.html</code></div>'}
function initHome(sec){$$('[data-g]',sec).forEach(a=>a.onclick=()=>go(+a.dataset.g))}
/* boot */
function boot(){build();
 $('#theme').onclick=()=>document.documentElement.dataset.t=document.documentElement.dataset.t==='dark'?'light':'dark';
 $('#prev').onclick=()=>go(idx-1);$('#next').onclick=()=>go(idx+1);
 let must=false;$('#must').onclick=e=>{must=!must;e.target.classList.toggle('on',must);$$('#nav a.sl2').forEach(a=>{const s=FLAT[+a.dataset.g];a.style.display=(must&&(s.imp==='g'||s.imp==='y'))?'none':''})};
 $('#q').oninput=e=>{const v=e.target.value.toLowerCase().trim();$$('#nav a.sl2').forEach(a=>{const s=FLAT[+a.dataset.g];const hit=!v||(s.title+' '+s.sub+' '+s.ch.title).toLowerCase().includes(v);a.style.display=hit?'':'none';if(v&&hit){a.parentNode.classList.add('open')}})};
 document.addEventListener('keydown',e=>{if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;if(e.key==='ArrowRight')go(idx+1);if(e.key==='ArrowLeft')go(idx-1)});
 const h=parseInt(location.hash.slice(1));go(isNaN(h)?-1:h)}
