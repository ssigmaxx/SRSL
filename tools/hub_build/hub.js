const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const hash=s=>{let h=5381;for(let i=0;i<s.length;i++)h=((h<<5)+h+s.charCodeAt(i))|0;return 'r'+(h>>>0).toString(36)};
document.documentElement.dataset.t=store.get('theme',matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');
$('#theme').onclick=()=>{const t=document.documentElement.dataset.t==='dark'?'light':'dark';document.documentElement.dataset.t=t;store.set('theme',t)};
/* ---- parse data ---- */
const TOP=[],RES=[];const byTopic={};
RAW.split('\n').forEach(l=>{if(!l||l[0]==='#')return;const f=l.split('|');
 if(f[0]==='T'){const t={id:f[1],title:f[2],ch:f[3],secs:f[4].split(','),pri:+f[5],blurb:f[6]};TOP.push(t);byTopic[t.id]=t;t.res=[]}
 else if(f[0]==='R'){const r={topic:f[1],type:f[2],level:f[3],tier:f[4],title:f[5],url:f[6],by:f[7],note:f[8],yt:f[9],min:+f[10]||0};r.id=hash(r.topic+r.url+r.title);RES.push(r);byTopic[r.topic].res.push(r)}});
const LV={start:0,core:1,deep:2},LVN={start:'① Start here',core:'② Core',deep:'③ Go deeper'};
const TY={video:'🎬',article:'📰',paper:'📄',interactive:'🕹️',docs:'📚',course:'🎓',code:'💻',book:'📖',tool:'🛠️'};
const TIER={v:['✅','verified by search'],s:['📘','cited in your course slides'],p:['📄','standard paper citation – not opened']};
const CHN={'0':'General','1':'Ch1 Regex','2':'Ch2 DP & edit distance','3':'Ch3 DTW & DTMF','4':'Ch4 Markov/HMM/n-gram','5':'Ch5 Classical NLP','7':'Ch7 NN & sequences','8':'Ch8 Embeddings & attention','9':'Ch9 LLMs','10':'Ch10 Agents & MCP','11':'Ch11 Speech','12':'Ch12 ASR'};
const GUIDE='SRSL_STUDY_GUIDE_INTERACTIVE.html';
/* ---- state ---- */
let done=store.get('done',{}),queue=store.get('queue',[]),notes=store.get('notes',{}),F={q:'',ch:'',types:new Set(),lv:'',tier:'',pri:'',hideDone:false};
const save=()=>{store.set('done',done);store.set('queue',queue);store.set('notes',notes)};
/* ---- filters UI ---- */
$('#fch').innerHTML='<option value="">all chapters</option>'+Object.entries(CHN).filter(([c])=>TOP.some(t=>t.ch===c)).map(([c,n])=>'<option value="'+c+'">'+n+'</option>').join('');
$('#ftype').innerHTML=Object.keys(TY).filter(t=>RES.some(r=>r.type===t)).map(t=>'<span class="chip" data-ty="'+t+'">'+TY[t]+' '+t+'</span>').join('');
$$('#ftype .chip').forEach(c=>c.onclick=()=>{const t=c.dataset.ty;F.types.has(t)?F.types.delete(t):F.types.add(t);c.classList.toggle('on');render()});
$('#fq').oninput=e=>{F.q=e.target.value.toLowerCase();render()};
$('#fch').onchange=e=>{F.ch=e.target.value;render()};
$('#flv').onchange=e=>{F.lv=e.target.value;render()};
$('#ftier').onchange=e=>{F.tier=e.target.value;render()};
$('#fpri').onchange=e=>{F.pri=e.target.value;render()};
$('#fhide').onchange=e=>{F.hideDone=e.target.checked;render()};
function pass(r){return(!F.types.size||F.types.has(r.type))&&(!F.lv||r.level===F.lv)&&(!F.tier||r.tier===F.tier)&&(!F.hideDone||!done[r.id])&&(!F.q||(r.title+r.by+r.note+byTopic[r.topic].title).toLowerCase().includes(F.q))}
/* ---- render topics ---- */
function card(r){const t=TIER[r.tier];const inQ=queue.includes(r.id);
 let h='<div class="rc'+(done[r.id]?' dn':'')+'" data-id="'+r.id+'"><div class="rh"><span class="ty">'+TY[r.type]+'</span><div class="rt"><a href="'+esc(r.url)+'" target="_blank" rel="noopener noreferrer">'+esc(r.title)+'</a><div class="by">'+esc(r.by)+(r.min?' · ⏱ ~'+(r.min>=60?Math.floor(r.min/60)+'h'+String(r.min%60).padStart(2,'0'):r.min+' min'):'')+'</div></div></div>'+
 '<div class="rn">'+esc(r.note)+'</div><div class="rf"><span class="lv l'+LV[r.level]+'">'+LVN[r.level]+'</span><span class="tr" title="'+t[1]+'">'+t[0]+' '+t[1]+'</span>'+
 '<span class="sp"></span>'+(r.yt?'<button class="btn play" data-yt="'+r.yt+'">▶ play here</button>':'')+'<button class="btn q'+(inQ?' on':'')+'">'+(inQ?'✓ in plan':'+ plan')+'</button><label class="chk"><input type="checkbox" '+(done[r.id]?'checked':'')+'> done</label></div><div class="emb"></div></div>';return h}
function render(){
 let tops=TOP.filter(t=>(!F.ch||t.ch===F.ch)&&(!F.pri||String(t.pri)===F.pri));
 let n=0,html='';
 tops.forEach(t=>{const rs=t.res.filter(pass).sort((a,b)=>LV[a.level]-LV[b.level]);if(!rs.length)return;n+=rs.length;
  const dn=t.res.filter(r=>done[r.id]).length;const secl=t.secs.map(s=>'<a href="'+GUIDE+'#sec-'+s+'" target="_blank" title="open guide §'+s+'">§'+s+'</a>').join(' ');
  html+='<section class="tp" id="t-'+t.id+'"><div class="th"><h2>'+(t.pri===1?'<span class="star" title="high priority for the exam">★</span> ':'')+esc(t.title)+'</h2><span class="cnt">'+dn+'/'+t.res.length+' done</span></div><p class="bl">'+esc(t.blurb)+' <span class="gl">Guide: '+secl+'</span></p><div class="bar"><i style="width:'+100*dn/t.res.length+'%"></i></div><div class="rg">'+rs.map(card).join('')+'</div><details class="nt"><summary>📝 My notes for this topic'+(notes[t.id]?' ✎':'')+'</summary><textarea data-t="'+t.id+'" rows="3" placeholder="What clicked? What is still unclear? Questions for the prof…">'+esc(notes[t.id]||'')+'</textarea></details></section>'});
 $('#list').innerHTML=html||'<p class="hint">No resources match these filters.</p>';
 $('#shown').textContent=n+' resources';wire();stats();plan()}
function wire(){
 $$('.rc').forEach(c=>{const id=c.dataset.id;
  $('.chk input',c).onchange=e=>{done[id]=e.target.checked;save();render()};
  $('.q',c).onclick=()=>{const i=queue.indexOf(id);i<0?queue.push(id):queue.splice(i,1);save();render()};
  const p=$('.play',c);if(p)p.onclick=()=>{const e=$('.emb',c);if(e.innerHTML){e.innerHTML='';p.textContent='▶ play here';return}e.innerHTML='<iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/'+p.dataset.yt+'" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="hint">If the player does not load (offline or blocked), use the title link to open YouTube.</div>';p.textContent='✕ close player'}});
 $$('.nt textarea').forEach(t=>t.oninput=()=>{notes[t.dataset.t]=t.value;save()})}
/* ---- stats ---- */
function stats(){const d=RES.filter(r=>done[r.id]).length;const vids=RES.filter(r=>r.type==='video');const vd=vids.filter(r=>done[r.id]).length;
 $('#stats').innerHTML='<div><b>'+d+'<small>/'+RES.length+'</small></b><span>resources done</span></div><div><b>'+vd+'<small>/'+vids.length+'</small></b><span>videos watched</span></div><div><b>'+queue.length+'</b><span>in my plan</span></div><div><b>'+TOP.filter(t=>t.res.every(r=>done[r.id])).length+'<small>/'+TOP.length+'</small></b><span>topics finished</span></div>';
 $('#prog i').style.width=(100*d/RES.length)+'%'}
/* ---- plan ---- */
function plan(){const items=queue.map(id=>RES.find(r=>r.id===id)).filter(Boolean);const mins=items.reduce((a,r)=>a+r.min,0);
 $('#plan').innerHTML=items.length?'<ol>'+items.map((r,i)=>'<li data-i="'+i+'"><span>'+TY[r.type]+' <a href="'+esc(r.url)+'" target="_blank" rel="noopener noreferrer">'+esc(r.title)+'</a> <small>('+esc(byTopic[r.topic].title)+(r.min?', ~'+r.min+' min':'')+')</small></span><span class="pb"><button data-a="up">↑</button><button data-a="dn">↓</button><button data-a="x">✕</button></span></li>').join('')+'</ol><p class="hint">'+items.length+' items'+(mins?' · known running time ≈ '+mins+' min (items without a time are not counted)':'')+'</p>':'<p class="hint">Nothing queued. Tap “+ plan” on any resource to build your own study playlist.</p>';
 $$('#plan li button').forEach(b=>b.onclick=()=>{const i=+b.closest('li').dataset.i,a=b.dataset.a;if(a==='x')queue.splice(i,1);else if(a==='up'&&i>0)[queue[i-1],queue[i]]=[queue[i],queue[i-1]];else if(a==='dn'&&i<queue.length-1)[queue[i+1],queue[i]]=[queue[i],queue[i+1]];save();render()})}
$('#cpy').onclick=()=>{const items=queue.map(id=>RES.find(r=>r.id===id)).filter(Boolean);const t='SRSL study plan\n'+items.map((r,i)=>(i+1)+'. '+r.title+' – '+r.url).join('\n');navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>{$('#cpy').textContent='copied ✓';setTimeout(()=>$('#cpy').textContent='copy as text',1500)},()=>prompt('Copy:',t))};
$('#clr').onclick=()=>{if(confirm('Clear plan?')){queue=[];save();render()}};
$('#auto').onclick=()=>{const ids=[];TOP.filter(t=>t.pri===1).forEach(t=>{const rs=t.res.filter(r=>!done[r.id]&&r.level!=='deep').sort((a,b)=>LV[a.level]-LV[b.level]).slice(0,2);rs.forEach(r=>ids.push(r.id))});queue=[...new Set([...queue,...ids])];save();render();$('#plan').scrollIntoView()};
/* ---- backup ---- */
$('#exp').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({done,queue,notes})],{type:'application/json'}));a.download='srsl-resources-progress.json';a.click()};
$('#imp').onchange=e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{try{const o=JSON.parse(t);done=o.done||{};queue=o.queue||[];notes=o.notes||{};save();render()}catch(x){alert('Invalid file')}})};
render();
