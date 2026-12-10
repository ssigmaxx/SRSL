const CHN={'0':'Exam intel','1':'Regex','2':'DP & edit distance','3':'DTW & DTMF','4':'Markov, n-gram, HMM, Viterbi','5':'Classical NLP','7':'NN for sequences','8':'Embeddings, attention, Transformer','9':'LLMs','10':'Agents & MCP','11':'Speech & spectrograms','12':'ASR','A':'Appendix'};
const chOf=s=>s.split('.')[0];
const examDate=()=>new Date((store.get('exam','2026-07-07'))+'T09:00:00');
const impOf=k=>{const d=document.getElementById('sec-'+k);return d?d.dataset.imp:''};
const secTitle=k=>{const d=document.getElementById('sec-'+k);return d?$('.ttl',d).textContent.replace(/\s*(🔴|🟠|🟡|⚪).*/,'').replace(/\[.*$/,'').replace(/^(\d+\.\d+|A\.\d)\s*/,'').slice(0,60):k};
/* ---------- HOME ---------- */
$('#home').innerHTML='<div id="hm"></div>';
let insIdx=Math.floor(Math.random()*INS.length);
function renderHome(){
 const done=window.__done,total=Q.length;
 const seen=Q.filter(x=>status(x.id)!=='new').length,mast=Q.filter(x=>status(x.id)==='mastered').length,due=Q.filter(x=>isDue(x.id)).length,miss=Q.filter(x=>status(x.id)==='missed').length;
 const nd=secs.filter(d=>done[d.id]).length;const days=Math.ceil((examDate()-new Date())/864e5);const streak=(()=>{const d=new Set(store.get('days',[]));let n=0,t=new Date();while(d.has(t.toISOString().slice(0,10))){n++;t=new Date(t-864e5)}return n})();
 const chap={};Q.forEach(x=>{const c=chOf(x.sec);(chap[c]=chap[c]||{n:0,m:0,s:0});chap[c].n++;if(status(x.id)==='mastered')chap[c].m++;if(status(x.id)!=='new')chap[c].s++});
 const weak={};Q.forEach(x=>{const st=status(x.id);if(st==='missed'||st==='shaky'){weak[x.sec]=(weak[x.sec]||0)+(st==='missed'?2:1)}});
 const weakL=Object.entries(weak).sort((a,b)=>b[1]-a[1]).slice(0,6);
 const next=secs.find(d=>d.dataset.imp==='🔴'&&!done[d.id]);
 const ins=INS[insIdx];
 $('#hm').innerHTML=
 '<div class="hero"><div><h2>Welcome back 👋</h2><p>'+(days>0?'<b>'+days+' days</b> until your exam':days===0?'<b>Exam day</b> — good luck':'Exam date has passed — set a new date')+' <input type="date" id="exd" value="'+store.get('exam','2026-07-07')+'"> · aim: 1.0.</p><div class="row"><button class="btn pri" data-go="drill">▶ Smart drill ('+(due||Math.min(10,total))+')</button><button class="btn" data-go="mock">🎓 Mock oral exam</button><button class="btn" data-go="cards">🃏 Flashcards</button><button class="btn" data-go="labs">🧪 Labs</button></div></div><div class="streak"><b>🔥 '+streak+'</b><span>day streak</span></div></div>'+
 '<div class="stats"><div class="st1"><b>'+nd+'<small>/'+secs.length+'</small></b><span>sections done</span></div><div class="st1"><b>'+mast+'<small>/'+total+'</small></b><span>questions mastered</span></div><div class="st1"><b>'+seen+'<small>/'+total+'</small></b><span>questions seen</span></div><div class="st1"><b>'+Object.values(TEACH).filter(Boolean).length+'<small>/'+Object.keys(LAY).length+'</small></b><span>topics I can teach</span></div><div class="st1 '+(due?'warn':'')+'"><b>'+due+'</b><span>due for review</span></div><div class="st1 '+(miss?'bad':'')+'"><b>'+miss+'</b><span>currently missed</span></div></div>'+
 '<div class="two"><div class="card"><h3>📊 Mastery by chapter</h3>'+Object.keys(CHN).filter(c=>chap[c]).map(c=>{const o=chap[c];return '<div class="bar"><span>'+CHN[c]+'</span><div><i style="width:'+100*o.s/o.n+'%;opacity:.35"></i><i style="width:'+100*o.m/o.n+'%"></i></div><b>'+o.m+'/'+o.n+'</b></div>'}).join('')+'<p class="hint">light = seen, solid = mastered (rated "got it" 3+ times in a row spaced out)</p></div>'+
 '<div><div class="card"><h3>🎯 Weak spots</h3>'+(weakL.length?weakL.map(([k,v])=>'<a class="wk" href="#sec-'+k+'">§'+k+' '+esc(secTitle(k))+' <b>'+v+'</b></a>').join(''):'<p class="hint">Rate practice questions as missed/shaky and your weak topics show up here.</p>')+'</div>'+
 '<div class="card"><h3>➡️ Next up</h3>'+(next?'<a class="wk" href="#'+next.id+'">'+esc(secTitle(next.dataset.key))+' 🔴</a><p class="hint">First unfinished must-know section.</p>':'<p>All 🔴 sections done 🎉 — switch to mock exams.</p>')+'</div></div></div>'+
 '<div class="card insc"><h3>💡 Prof-style insights <button class="btn" id="ninsight">next ▸</button></h3><p><b>'+IK[ins[1]][0]+' §'+ins[0]+':</b> '+esc(ins[2])+'</p></div>'+
 '<div class="card"><h3>🧭 How to use this trainer</h3><ol class="how"><li><b>Guide</b>: read a section (⏱ time shown), check “done”. 🔴 first.</li><li>At the end of each section answer the <b>🎤 exam practice</b> questions <i>out loud</i>, then reveal and rate honestly.</li><li><b>Smart drill</b> brings back missed/shaky questions on a spaced schedule (10 min → 1 → 3 → 7 → 14 days).</li><li>Use <b>Mock oral exam</b> for the real thing: situation question, follow-ups, 20-minute timer (as in the prof email).</li><li><b>Labs</b> let you replay every numerical with your own numbers.</li></ol><p class="hint">Shortcuts: / search · j / k next/prev section · t theme · Space/1/2/3 in drill.</p></div>'+
 '<div class="card"><h3>💾 Progress</h3><div class="row"><button class="btn" id="exph">Export backup</button><label class="btn">Import<input type="file" id="imph" hidden accept=".json"></label><button class="btn" id="rsth">Reset all</button></div><p class="hint">Progress is stored in this browser only — export a backup before clearing data.</p></div>';
 $$('[data-go]',$('#hm')).forEach(b=>b.onclick=()=>{const m=b.dataset.go;if(m==='drill'||m==='mock'){tab('practice');startMode(m)}else tab(m)});
 $('#exd').onchange=e=>{store.set('exam',e.target.value);renderHome()};
 $('#ninsight').onclick=()=>{insIdx=(insIdx+1)%INS.length;renderHome()};
 $('#exph').onclick=()=>{const blob=new Blob([JSON.stringify({qs:QS,done:store.get('done',{}),days:store.get('days',[]),known:store.get('known',{})})],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='srsl-progress.json';a.click()};
 $('#imph').onchange=e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{try{const o=JSON.parse(t);store.set('qs',o.qs||{});store.set('done',o.done||{});store.set('days',o.days||[]);store.set('known',o.known||{});location.reload()}catch(x){alert('Invalid file')}})};
 $('#rsth').onclick=()=>{if(confirm('Delete all progress?')){['qs','done','days','known'].forEach(k=>store.set(k,k==='days'?[]:{}));location.reload()}};
}
/* ---------- PRACTICE ---------- */
const P=$('#practice');
P.innerHTML='<div id="pf" class="card"><div class="row"><b>Practice bank</b> <span id="pc" class="hint"></span></div><div class="row"><select id="fch"><option value="">all chapters</option>'+Object.keys(CHN).map(c=>'<option value="'+c+'">'+CHN[c]+'</option>').join('')+'</select><select id="fkd"><option value="">all types</option>'+Object.entries(KIND).map(([k,v])=>'<option value="'+k+'">'+v+'</option>').join('')+'</select><select id="flv"><option value="">all levels</option><option value="e">basic</option><option value="m">core</option><option value="h">deep</option></select><select id="fst"><option value="">any status</option><option value="due">due now</option><option value="new">new</option><option value="missed">missed</option><option value="shaky">shaky</option><option value="learning">learning</option><option value="mastered">mastered</option></select><input id="fq" type="search" placeholder="search questions"></div><div class="row"><button class="btn pri" id="bdr">▶ Drill these</button><button class="btn" id="bmk">🎓 Mock oral exam</button></div></div><div id="pbody"></div>';
let shown=40;
function filtered(){const ch=$('#fch').value,kd=$('#fkd').value,lv=$('#flv').value,st=$('#fst').value,qq=$('#fq').value.toLowerCase();
 return Q.filter(x=>(!ch||chOf(x.sec)===ch)&&(!kd||x.kind===kd)&&(!lv||x.lvl===lv)&&(!st||(st==='due'?isDue(x.id):status(x.id)===st))&&(!qq||(x.q+x.a).toLowerCase().includes(qq)))}
function renderList(){const f=filtered();$('#pc').textContent=f.length+' questions';$('#pbody').innerHTML=f.slice(0,shown).map(x=>qcard(x,true)).join('')+(f.length>shown?'<button class="btn" id="more">show more ('+(f.length-shown)+')</button>':'');wireCards($('#pbody'));const m=$('#more');if(m)m.onclick=()=>{shown+=40;renderList()}}
['fch','fkd','flv','fst'].forEach(i=>$('#'+i).onchange=()=>{shown=40;renderList()});$('#fq').oninput=()=>{shown=40;renderList()};
$('#bdr').onclick=()=>startMode('drill');$('#bmk').onclick=()=>startMode('mock');
/* drill / mock engine */
let D=null,tmr=null;
function startMode(m){let queue;
 if(m==='mock')queue=buildMock();
 else{const f=filtered();const due=f.filter(x=>isDue(x.id)),nw=f.filter(x=>status(x.id)==='new'),rest=f.filter(x=>!isDue(x.id)&&status(x.id)!=='new');
  queue=[...due,...nw.sort(()=>Math.random()-.5),...rest.sort(()=>Math.random()-.5)].slice(0,m==='drill'?20:10)}
 if(!queue.length){alert('No questions match — change the filters.');return}
 D={m,q:queue,i:0,res:[],t0:now()};if(m==='mock'){clearInterval(tmr);tmr=setInterval(tick,1000)}
 $('#pf').hidden=true;$('#pbody').innerHTML='';drillShow()}
function buildMock(){const pool=Object.keys(bySec).filter(k=>chOf(k)!=='A'&&chOf(k)!=='0');
 const sc=k=>(impOf(k)==='🔴'?3:impOf(k)==='🟠'?1.5:.5)*(1+bySec[k].filter(x=>['new','missed','shaky'].includes(status(x.id))).length/bySec[k].length)*Math.random();
 const picks=pool.filter(k=>bySec[k].length>=3).sort((a,b)=>sc(b)-sc(a)).slice(0,4);const out=[];
 picks.forEach(k=>{const L=bySec[k].slice();const first=L.find(x=>x.kind==='S')||L.find(x=>x.lvl==='m')||L[0];out.push(first);L.filter(x=>x!==first).sort((a,b)=>(b.lvl==='h')-(a.lvl==='h')||Math.random()-.5).slice(0,2).forEach(x=>out.push(x))});
 return out.slice(0,8)}
function tick(){const el=$('#mt');if(!el){clearInterval(tmr);return}const left=Math.max(0,20*60-Math.floor((now()-D.t0)/1000));el.textContent=Math.floor(left/60)+':'+String(left%60).padStart(2,'0');if(!left)clearInterval(tmr)}
function drillShow(){if(D.i>=D.q.length){return drillEnd()}
 const x=D.q[D.i];const mock=D.m==='mock';
 $('#pbody').innerHTML='<div class="drill"><div class="dh"><button class="btn" id="dx">✕ exit</button><span>'+(mock?'🎓 Mock oral exam':'▶ Drill')+' · question '+(D.i+1)+' / '+D.q.length+'</span>'+(mock?'<b id="mt">20:00</b>':'')+'</div><div class="dbar"><i style="width:'+100*D.i/D.q.length+'%"></i></div>'+
 '<div class="dc"><div class="qtags"><span class="tg k'+x.kind+'">'+KIND[x.kind]+'</span><span class="tg l'+x.lvl+'">'+LVL[x.lvl]+'</span><a class="tg sec" href="#sec-'+x.sec+'">§'+x.sec+' '+esc(secTitle(x.sec))+'</a></div>'+
 (mock&&x.kind==='S'?'<p class="hint">Prof gives you a situation. Name the concept first, then define it, explain how/why, offer the bridge.</p>':'')+
 '<div class="qq big">'+esc(x.q)+'</div><p class="hint">'+(mock?'Answer aloud, as if in front of the prof.':'Say your answer out loud before revealing.')+' (Space = reveal)</p><button class="btn pri" id="dshow">Show model answer</button>'+
 '<div id="dans" hidden><div class="aa">'+esc(x.a)+'</div>'+(x.tip?'<div class="tip">🎯 '+esc(x.tip)+'</div>':'')+'<div class="rate"><button class="r0" data-r="0">1 😵 Missed</button><button class="r1" data-r="1">2 😐 Shaky</button><button class="r2" data-r="2">3 ✅ Got it</button></div></div></div></div>';
 $('#dx').onclick=exitDrill;$('#dshow').onclick=reveal;$$('#dans .rate button').forEach(b=>b.onclick=()=>drillRate(+b.dataset.r));if(mock)tick()}
function reveal(){if(!$('#dans'))return;$('#dans').hidden=false;$('#dshow').hidden=true}
function drillRate(r){const x=D.q[D.i];rate(x.id,r);D.res.push([x,r]);D.i++;drillShow()}
function exitDrill(){clearInterval(tmr);D=null;$('#pf').hidden=false;renderList()}
function drillEnd(){clearInterval(tmr);const n=D.res.length,s=D.res.reduce((a,[,r])=>a+r,0);const bad=D.res.filter(([,r])=>r<2).map(([x])=>x);const mins=Math.round((now()-D.t0)/60000);
 $('#pbody').innerHTML='<div class="drill"><div class="card"><h3>'+(D.m==='mock'?'🎓 Mock exam finished':'✅ Drill finished')+'</h3><p><b>'+Math.round(100*s/(2*n))+'%</b> self-score · '+n+' questions · '+mins+' min'+(D.m==='mock'?' ('+(mins<=20?'inside':'over')+' the 20-minute limit)':'')+'</p>'+(bad.length?'<p>Revisit these (already scheduled for review):</p>'+bad.map(x=>'<a class="wk" href="#sec-'+x.sec+'">§'+x.sec+' '+esc(secTitle(x.sec))+'</a><div class="hint">'+esc(x.q)+'</div>').join(''):'<p class="ok">Everything solid — try another mock or a deeper-level filter.</p>')+'<div class="row"><button class="btn pri" id="again">Again</button><button class="btn" id="back">Back to bank</button></div></div></div>';
 const m=D.m;$('#again').onclick=()=>startMode(m);$('#back').onclick=exitDrill}
document.addEventListener('keydown',e=>{if(!D||!$('#practice').classList.contains('on')||/input|textarea|select/i.test(e.target.tagName))return;
 if(e.key===' '){e.preventDefault();reveal()}
 if($('#dans')&&!$('#dans').hidden&&['1','2','3'].includes(e.key))drillRate(+e.key-1)});
window.onTab=n=>{if(n==='practice'&&!D){$('#pf').hidden=false;renderList()}if(n==='home')renderHome()};
