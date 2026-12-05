const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
document.documentElement.dataset.t=matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';
$('#theme').onclick=()=>document.documentElement.dataset.t=document.documentElement.dataset.t==='dark'?'light':'dark';
const L=(s,cls='')=>[...String(s)].map(c=>'<span class="lt '+cls+'">'+esc(c)+'</span>').join('');
const S=[];const add=(part,pages,title,sub,html,init)=>S.push({part,pages,title,sub,html,init});
const num=s=>s.split(/[,\s]+/).filter(x=>x!=='').map(Number);
const INF=Infinity;

/* ===== core DTW ===== */
function dtw(a,b,o={}){const N=a.length,M=b.length,mode=o.mode||'std',w=o.band||0,wm=o.wm??1,wi=o.wi??1,wd=o.wd??1;
 const D=Array.from({length:N+1},()=>Array(M+1).fill(INF));D[0][0]=0;const info={};
 const get=(i,j)=>(i<0||j<0)?INF:D[i][j];
 for(let i=1;i<=N;i++)for(let j=1;j<=M;j++){if(w>0&&Math.abs(i-j)>w){continue}
  const c=Math.abs(a[i-1]-b[j-1]);let cand;
  if(mode==='std')cand=[{k:'diag',pi:i-1,pj:j-1,v:get(i-1,j-1)*1},{k:'up',pi:i-1,pj:j,v:get(i-1,j)},{k:'left',pi:i,pj:j-1,v:get(i,j-1)}];
  else if(mode==='mod')cand=[{k:'diag',pi:i-1,pj:j-1,v:get(i-1,j-1)},{k:'(2,1)',pi:i-2,pj:j-1,v:get(i-2,j-1)},{k:'(1,2)',pi:i-1,pj:j-2,v:get(i-1,j-2)}];
  else cand=[{k:'diag',pi:i-1,pj:j-1,v:get(i-1,j-1)*wm},{k:'up',pi:i-1,pj:j,v:get(i-1,j)*wi},{k:'left',pi:i,pj:j-1,v:get(i,j-1)*wd}];
  let best=cand[0];cand.forEach(x=>{if(x.v<best.v)best=x});D[i][j]=c+best.v;info[i+','+j]={c,cand,best}}
 return{D,info,N,M}}
function trace(r){let i=r.N,j=r.M;if(r.D[i][j]===INF)return null;const path=[[i,j]];while(!(i===1&&j===1)){const b=r.info[i+','+j].best;if(b.pi<1||b.pj<1)break;i=b.pi;j=b.pj;path.push([i,j])}return path.reverse()}
const fv=v=>v===INF?'∞':(Number.isInteger(v)?v:(+v).toFixed(2));
function tableHTML(a,b,r,hl={}){let h='<table class="dp"><tr><td class="h"></td><td class="h">ε</td>'+b.map(x=>'<td class="h">'+x+'</td>').join('')+'</tr>';
 for(let i=0;i<=r.N;i++){h+='<tr><td class="h">'+(i?a[i-1]:'ε')+'</td>';for(let j=0;j<=r.M;j++){const v=r.D[i][j];h+='<td class="'+(hl[i+','+j]||'')+(v===null?' emp':'')+'">'+(v===null?'':fv(v))+'</td>'}h+='</tr>'}return h+'</table>'}
/* alignment figure */
function figure(a,b,pairs,opt={}){const W=Math.max(a.length,b.length),dx=Math.min(56,640/Math.max(a.length,b.length)),pad=30;const all=[...a,...b],mn=Math.min(...all),mx=Math.max(...all),rng=(mx-mn)||1;
 const ya=v=>90-(v-mn)/rng*60,yb=v=>200-(v-mn)/rng*60;const xa=i=>pad+i*dx,xb=j=>pad+j*dx;
 let s='<svg viewBox="0 0 '+(pad*2+W*dx)+' 230" width="100%" style="max-width:760px"><text x="2" y="22" font-size="12" fill="var(--mut)">sequence 1 (rows)</text><text x="2" y="225" font-size="12" fill="var(--mut)">sequence 2 (columns)</text>';
 (pairs||[]).forEach(([i,j])=>{s+='<line x1="'+xa(i-1)+'" y1="'+ya(a[i-1])+'" x2="'+xb(j-1)+'" y2="'+yb(b[j-1])+'" stroke="'+(opt.col||'var(--bad)')+'" stroke-width="1.6" opacity=".75"/>'});
 s+='<polyline fill="none" stroke="var(--ac)" stroke-width="2.5" points="'+a.map((v,i)=>xa(i)+','+ya(v)).join(' ')+'"/><polyline fill="none" stroke="var(--ok)" stroke-width="2.5" points="'+b.map((v,j)=>xb(j)+','+yb(v)).join(' ')+'"/>';
 a.forEach((v,i)=>{s+='<circle cx="'+xa(i)+'" cy="'+ya(v)+'" r="5" fill="var(--ac)"/><text x="'+xa(i)+'" y="'+(ya(v)-9)+'" font-size="11" text-anchor="middle" fill="var(--fg)">'+v+'</text>'});
 b.forEach((v,j)=>{s+='<circle cx="'+xb(j)+'" cy="'+yb(v)+'" r="5" fill="var(--ok)"/><text x="'+xb(j)+'" y="'+(yb(v)+19)+'" font-size="11" text-anchor="middle" fill="var(--fg)">'+v+'</text>'});
 return s+'</svg>'}

/* ===== 1 big picture ===== */
add('A · The idea','p. 1–2','The big picture','Deck 03 = the deck-02 table, applied to signals',`
<div class="flow"><div class="node">Deck 02<br>edit distance<br><small>letters, cost 0/1</small></div><span class="arrow">→</span><div class="node" style="background:var(--ac2)">Deck 03<br><b>DTW</b><br><small>numbers over time, cost |a−b|</small></div><span class="arrow">→</span><div class="node">Deck 04<br>Viterbi</div><span class="arrow">→</span><div class="node">Deck 12<br>CTC</div></div>
<div class="say"><b>One sentence:</b> DTW stretches and squeezes the time axis, like a rubber band, so that two similar-looking signals line up – then measures what is left over.</div>
<div class="box"><b>Deck 03 has 3 parts</b><ol><li><b>DTW itself</b>: definition, warping path, cost matrix, worked example, backtracking, variants, 1-NN classification (p. 3–34).</li><li><b>DTMF</b>: phone keypad tones and how to decode them (p. 35–40).</li><li><b>ggwave</b>: sending data as sound (p. 41–42).</li></ol></div>`);

/* ===== 2 what does DTW tell us ===== */
function mkSig(n,shift,stretch){return Array.from({length:n},(_,i)=>{const t=i/(n-1);const u=Math.pow(t,stretch);return +(Math.sin(2*Math.PI*(u*0.9+shift))+0.4*Math.sin(5*Math.PI*u)).toFixed(2)})}
add('A · The idea','p. 3–6','What does DTW tell us?','Two questions: how similar? which points belong together?',`
<div class="cols"><div class="box"><h3>1️⃣ How similar are two signals?</h3><p>→ a single number: the <b>DTW distance</b>.</p></div><div class="box"><h3>2️⃣ Which points correspond?</h3><p>→ the <b>warping path</b>: a list of matched pairs.</p></div></div>
<div class="tab" id="mt"><button class="btn on" data-m="eu">Lock-step (Euclid): point i ↔ point i</button><button class="btn" data-m="dtw">DTW: stretch time to match shapes</button></div>
<div id="fig2"></div><div class="box" id="fig2n"></div>
<div class="row">slow ↔ fast <input type="range" id="stre" min="10" max="30" value="18"> <span class="hint">(changes how the second signal is stretched in time)</span></div>
<div class="say"><b>Example from the slide:</b> the word "one" said by two speakers. Same word, different speed → lock-step compares the wrong moments; DTW matches the same moments.</div>`,
()=>{let m='eu';const up=()=>{const n=24,s1=mkSig(n,0,1),s2=mkSig(n,0,+$('#stre').value/10);let pairs,note;
 if(m==='eu'){pairs=s1.map((_,i)=>[i+1,i+1]);const e=Math.sqrt(s1.reduce((a,v,i)=>a+(v-s2[i])**2,0));note='Euclidean distance = <b>'+e.toFixed(2)+'</b>. Each red line connects points at the <i>same position</i> – but they are at different phases of the shape.'}
 else{const r=dtw(s1,s2);pairs=trace(r);note='DTW distance = <b>'+r.D[n][n].toFixed(2)+'</b> (sum of remaining differences along the best path). Red lines now connect <i>matching moments</i>; the same point may connect to several partners (the signal is stretched there).'}
 $('#fig2').innerHTML=figure(s1,s2,pairs);$('#fig2n').innerHTML=note};
 $$('#mt .btn').forEach(b=>b.onclick=()=>{m=b.dataset.m;$$('#mt .btn').forEach(x=>x.classList.toggle('on',x===b));up()});$('#stre').oninput=up;up()});

/* ===== 3 definition + why ===== */
add('A · The idea','p. 7–8','Definition and why DTW?','What it is and why people love it',`
<div class="box"><b>Definition (p. 7):</b> a method to compare two sequences that may differ in <b>length</b> and/or <b>speed</b>. It finds the best alignment by warping the time axis <b>non-linearly</b>. The DTW distance quantifies similarity; the warping path shows the point-to-point correspondences.</div>
<div class="cols">${[['🌍','Many applications','speech, gestures, biometrics, robotics…'],['⚡','Efficient','dynamic programming, O(N·M)'],['💪','Effective','a hard baseline to beat'],['🛡️','Robust','insensitive to local timing shifts'],['📐','Multi-dimensional','works on vectors, e.g. MFCC frames'],['🧸','Simple','try easy methods first']].map(([e,t,d])=>'<div class="box"><span class="big" style="font-size:1.6em">'+e+'</span> <b>'+t+'</b><br><span class="hint">'+d+'</span></div>').join('')}</div>
<div class="ex"><b>Slide examples:</b> 1-NN DTW on head profiles: 90 %+ accuracy with no parameters · facial tracking: 70–80 % (10 classes) · aligning gorilla skulls in biology.</div>`);

/* ===== 4 alignment ===== */
add('A · The idea','p. 9–10','What is an alignment?','A list of matched pairs – with rules',`
<p>An alignment connects elements of sequence 1 to elements of sequence 2. Which of these three are <b>legal</b>? Click each one.</p>
<div id="al3"></div>
<div class="mem"><b>Legal alignments</b> connect <i>every</i> element, never go <i>backwards</i> in time and never <i>skip</i> an element.</div>`,
()=>{const a=[1,3,4,2,1],b=[1,4,2,2,1];const ex=[{t:'A',pairs:[[1,1],[2,2],[3,2],[4,3],[4,4],[5,5]],ok:true,why:'✅ Legal: starts at (1,1), ends at (5,5), moves forward only; points 3 and 4 are used twice (stretching).'},{t:'B',pairs:[[1,1],[2,3],[3,2],[4,4],[5,5]],ok:false,why:'❌ Not legal: the pair (2,3) is followed by (3,2) – time runs <b>backwards</b> in sequence 2 (monotonicity violated).'},{t:'C',pairs:[[1,1],[2,2],[4,4],[5,5]],ok:false,why:'❌ Not legal: element 3 of sequence 1 (and 3 of sequence 2) is <b>skipped</b> (step too big).'}];
 $('#al3').innerHTML=ex.map((e,i)=>'<div class="box"><div class="row"><b>Alignment '+e.t+'</b> <button class="btn" data-i="'+i+'">reveal verdict</button></div>'+figure(a,b,e.pairs,{col:'var(--wr)'})+'<div class="verdict" hidden>'+e.why+'</div></div>').join('');$$('#al3 .btn').forEach(b=>b.onclick=()=>{b.closest('.box').querySelector('.verdict').hidden=false})});

/* ===== 5 warping path builder ===== */
add('A · The idea','p. 12–13','The warping path – build one yourself','Three rules: boundary, monotonicity, step size',`
<p>Sequence 1 has N=6 points (rows), sequence 2 has M=5 (columns). <b>Click cells</b> in order to build a path from (1,1). The checker reads your path.</p>
<div class="row"><button class="btn" id="pclr">Clear</button><button class="btn" id="pgood">Show a valid path</button><button class="btn" id="pbad1">Show a path that goes backwards</button><button class="btn" id="pbad2">Show a path that jumps</button></div>
<div class="cols"><div id="pgrid"></div><div class="box" id="pchk"></div></div>
<div class="say"><b>The 3 rules (p. 13):</b><br>1️⃣ <b>Boundary:</b> start (1,1), end (N,M).<br>2️⃣ <b>Monotonicity:</b> indices never decrease.<br>3️⃣ <b>Step size:</b> each step is (1,0), (0,1) or (1,1).</div>`,
()=>{const N=6,M=5;let path=[];const render=()=>{let h='<table class="dp">';for(let i=N;i>=1;i--){h+='<tr><td class="h">'+i+'</td>'+[...Array(M)].map((_,k)=>{const j=k+1;const idx=path.findIndex(p=>p[0]===i&&p[1]===j);return '<td data-i="'+i+'" data-j="'+j+'" class="'+(idx>=0?'path':'')+'" style="cursor:pointer">'+(idx>=0?(idx+1):'')+'</td>'}).join('')+'</tr>'}h+='<tr><td class="h"></td>'+[...Array(M)].map((_,k)=>'<td class="h">'+(k+1)+'</td>').join('')+'</tr></table><div class="hint">rows = sequence 1 (1…6, bottom to top), columns = sequence 2 (1…5). Numbers show the click order.</div>';$('#pgrid').innerHTML=h;$$('#pgrid td[data-i]').forEach(td=>td.onclick=()=>{path.push([+td.dataset.i,+td.dataset.j]);render()});
  const ok1=path.length>0&&path[0][0]===1&&path[0][1]===1;const last=path[path.length-1];const ok1b=path.length>0&&last[0]===N&&last[1]===M;let mono=true,step=true,bad='';for(let k=1;k<path.length;k++){const di=path[k][0]-path[k-1][0],dj=path[k][1]-path[k-1][1];if(di<0||dj<0){mono=false;bad=bad||'step '+k+'→'+(k+1)+' goes backwards ('+di+','+dj+')'}else if(!((di===1&&dj===0)||(di===0&&dj===1)||(di===1&&dj===1))){step=false;bad=bad||'step '+k+'→'+(k+1)+' is ('+di+','+dj+') – not allowed'}}
  const li=(ok,t)=>'<div>'+(ok?'✅':'❌')+' '+t+'</div>';
  $('#pchk').innerHTML='<b>Rule check</b>'+li(ok1,'Starts at (1,1)')+li(ok1b,'Ends at ('+N+','+M+')')+li(mono,'Monotone (never goes back)')+li(step,'Steps are (1,0), (0,1) or (1,1)')+(bad?'<p style="color:var(--bad)">'+bad+'</p>':'')+(path.length&&ok1&&ok1b&&mono&&step?'<p class="ok" style="color:var(--ok)"><b>🎉 Valid warping path of length '+path.length+'!</b></p>':'<p class="hint">path so far: '+path.map(p=>'('+p+')').join(' ')+'</p>')};
 $('#pclr').onclick=()=>{path=[];render()};$('#pgood').onclick=()=>{path=[[1,1],[2,2],[3,2],[4,3],[5,4],[6,5]];render()};$('#pbad1').onclick=()=>{path=[[1,1],[2,2],[3,3],[3,2],[4,3]];render()};$('#pbad2').onclick=()=>{path=[[1,1],[3,2],[5,4],[6,5]];render()};render()});

/* ===== 6 cost ===== */
function delannoy(n){let a=[1];let D=Array.from({length:n+1},()=>Array(n+1).fill(1));for(let i=1;i<=n;i++)for(let j=1;j<=n;j++)D[i][j]=D[i-1][j]+D[i][j-1]+D[i-1][j-1];return D[n][n]}
add('B · The algorithm','p. 14','Cost of a path, and why brute force fails','Local cost, path cost, best path',`
<div class="box"><b>Local cost</b> c(x,y) = how different two points are, e.g. |x−y|. <b>Path cost</b> = add up c along the path. <b>DTW distance</b> = the cheapest path.</div>
<div class="row">a = <input id="ca" type="text" value="1, 2, 3"> b = <input id="cb" type="text" value="1, 2, 2, 3"></div><div id="cmat"></div><div class="box" id="cnote"></div>
<div class="box"><b>Why not try all paths?</b> The number of valid paths grows explosively:<div class="bars" id="npaths"></div></div>
<div class="say">So DTW doesn't enumerate paths; it uses dynamic programming (next pages).</div>`,
()=>{const up=()=>{const a=num($('#ca').value),b=num($('#cb').value);const r=dtw(a,b);const p=trace(r);let h='<table class="dp"><tr><td class="h">c</td>'+b.map(x=>'<td class="h">'+x+'</td>').join('')+'</tr>';a.forEach((x,i)=>{h+='<tr><td class="h">'+x+'</td>'+b.map((y,j)=>'<td class="'+(p.some(q=>q[0]===i+1&&q[1]===j+1)?'path':'')+'">'+Math.abs(x-y)+'</td>').join('')+'</tr>'});$('#cmat').innerHTML=h+'</table>';$('#cnote').innerHTML='Yellow = best path. Its cost = '+p.map(q=>Math.abs(a[q[0]-1]-b[q[1]-1])).join(' + ')+' = <b>'+r.D[a.length][b.length]+'</b> = DTW distance.'};['ca','cb'].forEach(i=>$('#'+i).oninput=up);up();
 $('#npaths').innerHTML=[3,5,10,20].map(n=>'<span>N=M='+n+'</span><div class="b" style="background:var(--bad);width:'+Math.max(2,Math.log10(delannoy(n))/16*100)+'%"></div><b>'+delannoy(n).toLocaleString('en',{notation:n>10?'compact':'standard'})+'</b>').join('')});

/* ===== 7 cost matrix + recurrence ===== */
add('B · The algorithm','p. 15–16','The cost matrix and the recurrence','Same picture as Levenshtein – but add the local cost',`
<div class="cols"><div><table class="dp big" style="margin:auto"><tr><td class="d">D[i−1][j−1]<br><small>diagonal<br>"match"</small></td><td class="u">D[i−1][j]<br><small>above<br>"insertion"</small></td></tr><tr><td class="l">D[i][j−1]<br><small>left<br>"deletion"</small></td><td class="cur">D[i][j] = c + min(…)</td></tr></table></div>
<div class="box"><b>Recurrence (p. 16)</b><br><code>D[i][j] = c(xᵢ, yⱼ) + min( D[i−1][j−1], D[i−1][j], D[i][j−1] )</code><p><b>Initialisation:</b> D[0][0] = 0, and the rest of row 0 / column 0 = <b>∞</b> (so the path must start at (1,1)).</p><p>Answer = D[N][M]. Then trace back to D[0][0].</p></div></div>
<div class="box"><b>🧮 Try one cell</b><div class="row">a = <input id="r1" type="number" value="3" style="width:60px"> b = <input id="r2" type="number" value="2" style="width:60px"> diag <input id="rd" type="number" value="1" style="width:60px"> above <input id="ru" type="number" value="3" style="width:60px"> left <input id="rl" type="number" value="2" style="width:60px"></div><div id="rout"></div></div>
<div class="mem"><b>Difference to edit distance:</b> there, each step costs +1 (or 0 on a match). Here, each cell <u>always</u> pays its local cost |a−b| – the more different the values, the more it costs – and repeating a point is free apart from that.</div>`,
()=>{const u=()=>{const a=+$('#r1').value,b=+$('#r2').value,d=+$('#rd').value,up=+$('#ru').value,l=+$('#rl').value;const c=Math.abs(a-b);const m=Math.min(d,up,l);$('#rout').innerHTML='local cost c = |'+a+' − '+b+'| = <b>'+c+'</b>; min(diag '+d+', above '+up+', left '+l+') = <b>'+m+'</b> → D[i][j] = '+c+' + '+m+' = <span class="chip c-m">'+(c+m)+'</span>'};['r1','r2','rd','ru','rl'].forEach(i=>$('#'+i).oninput=u);u()});

/* ===== DTW widget ===== */
function dtwWidget(root,cfg={}){
 root.innerHTML=`<div class="row">sequence 1 (rows) <input type="text" data-k="a" value="${cfg.a||'0, 0, 1, 1, 1, 0, -1'}" size="22"> sequence 2 (columns) <input type="text" data-k="b" value="${cfg.b||'0, 1, 1, 1, 0, 0, -1, 2'}" size="22"> <button class="btn" data-a="go">Load</button></div>
 ${cfg.presets?'<div class="row">presets: '+cfg.presets.map((p,i)=>'<button class="btn" data-p="'+i+'">'+p[0]+'</button>').join('')+'</div>':''}
 ${cfg.variants?'<div class="row"><b>Variant:</b> <select data-k="mode"><option value="std">standard steps</option><option value="mod">modified steps (2,1),(1,2),(1,1)</option><option value="wt">weighted (×w on the predecessor)</option></select> band w (0 = off) <input type="number" data-k="band" value="0" min="0" style="width:60px"> <span class="wts">wm <input type="number" data-k="wm" value="1" step="0.1" style="width:55px"> wi <input type="number" data-k="wi" value="1" step="0.1" style="width:55px"> wd <input type="number" data-k="wd" value="1" step="0.1" style="width:55px"></span></div>':''}
 <div class="row"><button class="btn" data-a="reset">⏮ Reset</button><button class="btn pri" data-a="step">Next cell ▶</button><button class="btn" data-a="play">⏵ Play</button><button class="btn" data-a="all">Fill all</button><button class="btn" data-a="trace" disabled>🔍 Backtrace</button></div>
 <div class="legend"><span><i style="background:var(--wr)"></i>current</span><span><i style="background:var(--ok)"></i>diagonal</span><span><i style="background:var(--bad)"></i>above</span><span><i style="background:var(--blue)"></i>left</span><span><i style="background:var(--y)"></i>optimal path</span></div>
 <div class="tb"></div><div class="box msg" style="min-height:64px"></div><div class="fg"></div>`;
 const q=s=>$(s,root);let st,timer;
 const rd=()=>({a:num(q('[data-k=a]').value),b:num(q('[data-k=b]').value),mode:q('[data-k=mode]')?q('[data-k=mode]').value:'std',band:q('[data-k=band]')?+q('[data-k=band]').value:0,wm:q('[data-k=wm]')?+q('[data-k=wm]').value:1,wi:q('[data-k=wi]')?+q('[data-k=wi]').value:1,wd:q('[data-k=wd]')?+q('[data-k=wd]').value:1});
 function init(){clearInterval(timer);const p=rd();const full=dtw(p.a,p.b,p);const r={D:Array.from({length:p.a.length+1},()=>Array(p.b.length+1).fill(null)),N:p.a.length,M:p.b.length};r.D[0][0]=0;for(let j=1;j<=r.M;j++)r.D[0][j]=INF;for(let i=1;i<=r.N;i++)r.D[i][0]=INF;
  const cells=[];for(let i=1;i<=r.N;i++)for(let j=1;j<=r.M;j++)cells.push([i,j]);st={p,full,r,cells,k:0,path:null};q('[data-a=trace]').disabled=true;q('.fg').innerHTML='';q('.msg').innerHTML='Press <b>Next cell</b> to fill the matrix one cell at a time.';if(q('.wts'))q('.wts').style.opacity=p.mode==='wt'?1:.35;draw()}
 function draw(cur){let hl={};if(cur){hl[cur[0]+','+cur[1]]='cur';const inf=st.full.info[cur[0]+','+cur[1]];if(inf)inf.cand.forEach(c=>{if(c.pi>=0&&c.pj>=0&&c.v!==INF)hl[c.pi+','+c.pj]=({diag:'d',up:'u',left:'l','(2,1)':'u','(1,2)':'l'})[c.k]||''})}
  if(st.path)st.path.forEach(x=>hl[x[0]+','+x[1]]='path');q('.tb').innerHTML=tableHTML(st.p.a,st.p.b,st.r,hl)}
 function fillCell(i,j){const inf=st.full.info[i+','+j];st.r.D[i][j]=inf?st.full.D[i][j]:INF;return inf}
 function expl(i,j,inf){const p=st.p;if(!inf)return 'Cell ('+i+','+j+') is outside the allowed band → stays ∞.';const names={diag:'diagonal',up:'above',left:'left','(2,1)':'step (2,1)','(1,2)':'step (1,2)'};const col={diag:'c-m',up:'c-d',left:'c-i','(2,1)':'c-d','(1,2)':'c-i'};
  return '<b>Cell ('+p.a[i-1]+', '+p.b[j-1]+')</b>: local cost c = |'+p.a[i-1]+' − '+p.b[j-1]+'| = <b>'+inf.c+'</b><br>'+inf.cand.map(c=>'<span class="chip '+col[c.k]+'">'+names[c.k]+'</span> '+fv(c.v)).join(' &nbsp; ')+'<br>➡️ D = '+inf.c+' + min = '+inf.c+' + '+fv(inf.best.v)+' = <b>'+fv(st.full.D[i][j])+'</b>'}
 function step(){if(st.k>=st.cells.length)return false;const [i,j]=st.cells[st.k++];const inf=fillCell(i,j);draw([i,j]);q('.msg').innerHTML=expl(i,j,inf)+'<div class="hint" style="margin-top:6px">cell '+st.k+' of '+st.cells.length+'</div>';if(st.k===st.cells.length)done();return true}
 function done(){q('[data-a=trace]').disabled=false;const d=st.full.D[st.r.N][st.r.M];q('.msg').innerHTML+='<br>✅ <b>Matrix complete. DTW distance = '+fv(d)+'</b>'+(d===INF?' (no valid path with these settings)':'')}
 function all(){clearInterval(timer);while(st.k<st.cells.length){const [i,j]=st.cells[st.k++];fillCell(i,j)}draw();q('.msg').innerHTML='';done()}
 function doTrace(){const path=trace(st.full);if(!path){q('.msg').innerHTML+='<br>No path exists.';return}st.path=path;draw();const p=st.p;
  q('.fg').innerHTML='<div class="box"><b>The optimal path as an alignment of the two signals</b>'+figure(p.a,p.b,path)+'<p>Path (i,j): '+path.map(x=>'('+x+')').join(' → ')+'<br>Cost along the path: '+path.map(x=>Math.abs(p.a[x[0]-1]-p.b[x[1]-1])).join(' + ')+' = '+fv(path.reduce((s,x)=>s+Math.abs(p.a[x[0]-1]-p.b[x[1]-1]),0))+(p.mode==='std'&&!p.band?'':' <span class="hint">(variants change the recurrence, so path cost and D can differ)</span>')+'</p>'+(cfg.cover?coverage(p,path):'')+'</div>'}
 function coverage(p,path){const ua=new Set(path.map(x=>x[0])),ub=new Set(path.map(x=>x[1]));return '<p>Elements of sequence 1 used: <b>'+ua.size+'/'+p.a.length+'</b> · of sequence 2: <b>'+ub.size+'/'+p.b.length+'</b> '+((ua.size<p.a.length||ub.size<p.b.length)?'<span class="hint">→ with modified steps some elements are not assigned (partial coverage, the trade-off on p. 31).</span>':'')+'</p>'}
 root.addEventListener('click',e=>{const a=e.target.dataset.a;if(e.target.dataset.p!==undefined){const pr=cfg.presets[+e.target.dataset.p];q('[data-k=a]').value=pr[1];q('[data-k=b]').value=pr[2];init();return}if(!a)return;if(a==='go'||a==='reset')init();if(a==='step')step();if(a==='all')all();if(a==='trace')doTrace();if(a==='play'){clearInterval(timer);timer=setInterval(()=>{if(!step())clearInterval(timer)},450)}});
 root.addEventListener('change',e=>{if(e.target.dataset.k)init()});init();return{all,trace:doTrace}}

/* ===== 8 worked example ===== */
add('C · Worked example and backtracking','p. 17–24','The slide example, cell by cell','dtw_1 = [0,1,1,1,0,0,−1,2] and dtw_2 = [0,0,1,1,1,0,−1] → DTW = 3',`<div id="dw1"></div>
<div class="mem"><b>Read the slide's matrix like this:</b> the first row/column hold ∞ (except D[0][0]=0); row 1 is just cumulative differences from the first element; the bottom-right cell is the DTW distance = <b>3</b>.</div>
<div class="ex"><b>Orientation:</b> on the slide the 7-element dtw_2 runs down the rows and the 8-element dtw_1 across the columns, exactly as here.</div>`,
()=>dtwWidget($('#dw1'),{presets:[['slide example','0, 0, 1, 1, 1, 0, -1','0, 1, 1, 1, 0, 0, -1, 2'],['exam example (→ 4)','3, 2, 4, 2, 2','2, 3, 4, 3'],['same shape, different speed','1, 2, 3, 3, 3, 2, 1','1, 2, 3, 2, 1']]}));

/* ===== 9 backtracking ===== */
add('C · Worked example and backtracking','p. 25–29','Backtracking: from the corner back to the start','Which points correspond? Follow the cheapest predecessor',`
<div class="box">Start at the <b>bottom-right</b> cell (N,M). Repeatedly move to the predecessor with the <b>smallest value</b> among diagonal / above / left until you reach (1,1).</div>
<div id="dw2"></div>
<div class="say"><b>Ambiguity (slide p. 28):</b> there is often <b>no single best alignment</b>: several paths share the same minimum cost. All are correct. The widget breaks ties by preferring the diagonal.</div>
<div class="mem"><b>Result:</b> the red lines in the figure answer the second key question – which points correspond.</div>`,
()=>{const w=dtwWidget($('#dw2'),{});w.all();w.trace()});

/* ===== 10 variants ===== */
add('D · Variants and uses','p. 30–32','DTW variants: bands, step sizes, weights','Change the rules of the game – see what happens',`
<div class="box"><b>1) Sakoe–Chiba band</b> (from the exercise): only cells with |i−j| ≤ w are allowed – no wild warping, faster.<br><b>2) Modified step size (p. 31):</b> steps (2,1), (1,2), (1,1) instead of (1,0), (0,1), (1,1) – avoids the path getting "stuck" horizontally/vertically, but not every element gets matched.<br><b>3) Weighted operations (p. 32):</b> multiply the predecessor by a weight wₘ / wᵢ / w_d, e.g. to punish repeated points.</div>
<div id="dw3"></div>
<div class="ex"><b>Try:</b> load "same shape, different speed", set variant = modified steps and look at the coverage line; then set the band w = 1 and see the distance change (or become ∞ if the path cannot reach the corner).</div>`,
()=>dtwWidget($('#dw3'),{variants:true,cover:true,a:'1, 2, 3, 3, 3, 2, 1',b:'1, 2, 3, 2, 1',presets:[['same shape, different speed','1, 2, 3, 3, 3, 2, 1','1, 2, 3, 2, 1'],['slide example','0, 0, 1, 1, 1, 0, -1','0, 1, 1, 1, 0, 0, -1, 2']]}));

/* ===== 11 1-NN ===== */
const TPL={'bump':t=>Math.exp(-(((t-.5)/.14)**2)),'two bumps':t=>Math.exp(-(((t-.28)/.09)**2))+Math.exp(-(((t-.72)/.09)**2)),'ramp':t=>t};
function sample(f,n,g,noise,seed){let s=seed;const rnd=()=>{s=(s*9301+49297)%233280;return s/233280-.5};return Array.from({length:n},(_,i)=>{const t=i/(n-1);return +(f(Math.pow(t,g))+noise*rnd()).toFixed(3)})}
function euclid(a,b){return Math.sqrt(a.reduce((s,v,i)=>s+(v-b[i])**2,0))}
add('D · Variants and uses','p. 11, 33–34','1-NN DTW classification','The recipe on p. 34 – try to fool Euclid',`
<div class="box"><b>Recipe (p. 34):</b> ① keep ≥1 reference series per class ② compute DTW(test, each reference) ③ the class with the <b>smallest</b> distance wins.</div>
<div class="row">true class <select id="nc"><option>bump</option><option>two bumps</option><option>ramp</option></select> time-warp <input type="range" id="ng" min="6" max="22" value="14"> noise <input type="range" id="nn" min="0" max="6" value="2"></div>
<div id="nnfig"></div><div class="cols"><div class="box"><h3>📏 Euclid (lock-step)</h3><div class="bars" id="nbe"></div><div id="nde"></div></div><div class="box"><h3>〰️ DTW</h3><div class="bars" id="nbd"></div><div id="ndd"></div></div></div>
<div class="say">Raise the <b>time-warp</b> slider: the test series gets stretched in time. Euclid starts to prefer the wrong template; DTW still finds the right one. That is why 1-NN DTW is such a hard baseline (p. 33).</div>
<div class="hint">Applications on p. 33: robotics, biometrics, bioinformatics, games, gestures, music, speech, anthropology. UCR archive for experiments; isolated word recognition with MFCC features as the multivariate case.</div>`,
()=>{const up=()=>{const n=30,cls=$('#nc').value,g=+$('#ng').value/10,nz=+$('#nn').value/10;const test=sample(TPL[cls],n,g,nz,7);const refs=Object.entries(TPL).map(([k,f])=>[k,sample(f,n,1,0,1)]);
 const E=refs.map(([k,r])=>[k,euclid(test,r)]),Dd=refs.map(([k,r])=>[k,dtw(test,r).D[n][n]]);const bar=(arr,id,out)=>{const mx=Math.max(...arr.map(x=>x[1]));const best=arr.reduce((p,x)=>x[1]<p[1]?x:p);$(id).innerHTML=arr.map(([k,v])=>'<span>'+k+'</span><div class="b" style="background:'+(k===best[0]?'var(--ok)':'var(--mut)')+';width:'+(v/mx*100)+'%"></div><b>'+v.toFixed(2)+'</b>').join('');$(out).innerHTML='Predicts <b>'+best[0]+'</b> '+(best[0]===cls?'✅':'❌')};bar(E,'#nbe','#nde');bar(Dd,'#nbd','#ndd');
 const W=n,dx=20,mn=Math.min(...test,0),mx=Math.max(...test,1.2);const pt=(v,i,y0)=>(10+i*dx)+','+(y0-(v-mn)/(mx-mn)*60);
 let s='<svg viewBox="0 0 '+(n*dx+20)+' 190" width="100%" style="max-width:700px">';s+='<text x="4" y="14" font-size="11" fill="var(--mut)">test series (class "'+cls+'", warped)</text><polyline fill="none" stroke="var(--bad)" stroke-width="2.5" points="'+test.map((v,i)=>pt(v,i,85)).join(' ')+'"/>';
 const cols=['var(--ac)','var(--ok)','var(--wr)'];s+='<text x="4" y="108" font-size="11" fill="var(--mut)">reference templates</text>';refs.forEach(([k,r],ri)=>{s+='<polyline fill="none" stroke="'+cols[ri]+'" stroke-width="2" points="'+r.map((v,i)=>pt(v,i,180)).join(' ')+'"/>'});s+='</svg><div class="legend">'+refs.map(([k],ri)=>'<span><i style="background:'+cols[ri]+'"></i>'+k+'</span>').join('')+'</div>';$('#nnfig').innerHTML=s};
 ['nc','ng','nn'].forEach(i=>$('#'+i).oninput=up);up()});

/* ===== 12 DTMF ===== */
const KEYS=[['1','2','3','A'],['4','5','6','B'],['7','8','9','C'],['*','0','#','D']],ROWF=[697,770,852,941],COLF=[1209,1336,1477,1633];
let actx=null;function tone(f1,f2){try{actx=actx||new(window.AudioContext||window.webkitAudioContext)();const o1=actx.createOscillator(),o2=actx.createOscillator(),g=actx.createGain();o1.frequency.value=f1;o2.frequency.value=f2;g.gain.value=.12;o1.connect(g);o2.connect(g);g.connect(actx.destination);o1.start();o2.start();o1.stop(actx.currentTime+.25);o2.stop(actx.currentTime+.25)}catch(e){}}
add('E · DTMF and ggwave','p. 35–37','DTMF: the touch-tone keypad','Every key is two notes played at once',`
<div class="cols"><div><table class="dp" style="margin:auto"><tr><td class="h"></td>${COLF.map(f=>'<td class="h" style="width:70px">'+f+'<br>Hz</td>').join('')}</tr>${KEYS.map((r,i)=>'<tr><td class="h" style="width:60px">'+ROWF[i]+' Hz</td>'+r.map((k,j)=>'<td data-r="'+i+'" data-c="'+j+'" style="cursor:pointer;font-size:20px;width:70px;height:54px">'+k+'</td>').join('')+'</tr>').join('')}</table><p class="hint" style="text-align:center">click a key (it also plays the sound)</p></div>
<div class="box" id="dkey"><p class="hint">Click a key.</p></div></div>
<div class="say"><b>Encoding:</b> each key = row tone + column tone, sent together over the phone's voice band. <b>Decoding:</b> find the two strong frequencies (Fourier / spectrogram), look them up. 8 frequencies → 16 keys (digits 0–9, * #, A–D).</div>
<div class="mem"><b>Why two tones?</b> A single tone can appear in speech by accident; the exact pair almost never does. All tones are below 4 kHz → fits 8 kHz telephone sampling (Nyquist).</div>`,
()=>{$$('#s11 td[data-r]').forEach(td=>td.onclick=()=>{const r=+td.dataset.r,c=+td.dataset.c;$$('#s11 td[data-r]').forEach(x=>x.classList.remove('path'));td.classList.add('path');const f1=ROWF[r],f2=COLF[c];tone(f1,f2);const X=f=>40+(f-600)/1100*440;$('#dkey').innerHTML='<h3>Key <b>'+KEYS[r][c]+'</b> = '+f1+' Hz + '+f2+' Hz</h3><svg viewBox="0 0 520 110" width="100%"><line x1="30" y1="85" x2="500" y2="85" stroke="var(--mut)"/>'+ROWF.concat(COLF).map(f=>'<line x1="'+X(f)+'" y1="85" x2="'+X(f)+'" y2="'+((f===f1||f===f2)?20:70)+'" stroke="'+((f===f1||f===f2)?'var(--bad)':'var(--bd)')+'" stroke-width="'+((f===f1||f===f2)?5:2)+'"/><text x="'+X(f)+'" y="100" font-size="9" text-anchor="middle" fill="var(--mut)">'+f+'</text>').join('')+'</svg><p class="hint">What a spectrogram frame of this key shows: exactly two peaks (red).</p>'})});

/* ===== 13 DTMF decoding with states ===== */
function smooth(obs,sw){const states=[...new Set([...obs,'-'])];const T=obs.length,S2=states.length;const D=Array.from({length:T},()=>Array(S2).fill(INF)),B=Array.from({length:T},()=>Array(S2).fill(0));
 for(let s=0;s<S2;s++)D[0][s]=states[s]===obs[0]?0:1;
 for(let t=1;t<T;t++)for(let s=0;s<S2;s++){let best=INF,bi=0;for(let p=0;p<S2;p++){const c=D[t-1][p]+(p===s?0:sw);if(c<best){best=c;bi=p}}D[t][s]=best+(states[s]===obs[t]?0:1);B[t][s]=bi}
 let s=0;for(let k=1;k<S2;k++)if(D[T-1][k]<D[T-1][s])s=k;const out=[];for(let t=T-1;t>=0;t--){out[t]=states[s];s=B[t][s]}return out}
add('E · DTMF and ggwave','p. 38–40','Decoding DTMF with states and DP','Noisy frame decisions → clean key sequence',`
<div class="box"><b>Idea (p. 38–40):</b> model each key (and the pause) as a <b>state</b>. A phone number is a <b>path through the states</b> over time. Left-to-right in time; at each time step choose the <b>cheapest</b> state, considering the previous column – the same DP as DTW/Viterbi.</div>
<div class="flow"><div class="node">pause</div><span class="arrow">⇄</span><div class="node">1</div><span class="arrow">⇄</span><div class="node">2</div><span class="arrow">⇄</span><div class="node">…</div><span class="arrow">⇄</span><div class="node">#</div></div>
<div class="box"><b>Try it:</b> each character is the key a noisy frame-by-frame detector reported ('-' = pause). The DP cleans it up. Costs: 1 for disagreeing with the detector, <i>s</i> for switching state.<div class="row"><input id="dobs" type="text" value="--1114111--55-5555--7777277--" size="34"> switch cost s <input id="dsw" type="number" value="0.8" step="0.1" style="width:70px"></div><div id="dout"></div></div>
<div class="mem">Larger s = smoother but slower to react. The decoded number is the collapsed run of states ignoring pauses.</div>`,
()=>{const up=()=>{const obs=[...$('#dobs').value.replace(/\s/g,'')],sw=+$('#dsw').value;if(!obs.length)return;const out=smooth(obs,sw);const dec=out.join('').replace(/-+/g,' ').trim().split(' ').map(x=>x[0]).filter(Boolean).join('');
 $('#dout').innerHTML='<div class="row"><span class="lbl">detector</span>'+obs.map((c,i)=>'<span class="lt '+(c!==out[i]?'x':'m')+'" style="width:24px;height:30px;font-size:14px">'+esc(c)+'</span>').join('')+'</div><div class="row"><span class="lbl">DP result</span>'+out.map(c=>'<span class="lt '+(c==='-'?'g':'')+'" style="width:24px;height:30px;font-size:14px">'+esc(c)+'</span>').join('')+'</div><p>Decoded keys: <b style="font-size:1.3em">'+esc(dec)+'</b> <span class="hint">(red = frames the DP overruled)</span></p>'};['dobs','dsw'].forEach(i=>$('#'+i).oninput=up);up()});

/* ===== 14 ggwave ===== */
add('E · DTMF and ggwave','p. 41–42','ggwave / Gibberlink: data over sound','The bigger sibling of DTMF',`
<div class="flow"><div class="node">data<br>bytes</div><span class="arrow">→</span><div class="node">Reed–Solomon<br>error-correcting code</div><span class="arrow">→</span><div class="node">split into<br><b>4-bit chunks</b></div><span class="arrow">→</span><div class="node">6 simultaneous tones<br>(1 per chunk)</div><span class="arrow">→</span><div class="node">🔊 sound</div></div>
<div class="cols"><div class="box"><h3>Sending (Tx)</h3><ul><li>multi-frequency <b>FSK</b> (frequency-shift keying)</li><li>6 tones per time slot = 3 bytes</li><li><b>96</b> equally spaced frequencies in a <b>4.5 kHz</b> range</li><li>Reed–Solomon codes: number of check bytes depends on message length</li></ul></div><div class="box"><h3>Receiving (Rx)</h3><ul><li>special <b>start/end sound markers</b></li><li>record everything in between</li><li><b>Fourier transform</b> → spectrum</li><li>detected frequencies → bits (same mapping reversed)</li></ul></div></div>
<div class="ex"><b>Compare with DTMF:</b> DTMF = 2 tones from 8 frequencies = 1 key (about 4 bits). ggwave = 6 tones from 96 frequencies = 24 bits per slot, plus error correction.</div>`);

/* ===== 15 recap ===== */
const QZ=[['What does the DTW warping path tell you?',['only how similar two signals are','which points of one signal correspond to which of the other','the speed of the signal','the noise level'],1],['Which is NOT a rule for a warping path?',['starts at (1,1), ends at (N,M)','indices never decrease','steps are (1,0), (0,1), (1,1)','path must be a straight diagonal'],3],['DTW cell formula?',['min(neighbours) + 1','c(x,y) + min(D[i−1][j−1], D[i−1][j], D[i][j−1])','max(neighbours)','sum of all neighbours'],1],['DTW time complexity for lengths N and M?',['O(N+M)','O(N·M)','O(2^N)','O(N log N)'],1],['DTW distance of 3,2,4,2,2 vs 2,3,4,3?',['2','3','4','5'],2],['How does 1-NN DTW classify?',['trains a neural network','picks the class of the reference with the smallest DTW distance','votes over all references','uses the average length'],1],['How many tones form one DTMF key?',['1','2','3','4'],1]];
add('F · Recap','p. 43','Recap and quick quiz','Everything from deck 03',`
<div class="cols"><div class="box"><h3>〰️ DTW</h3>compare sequences of different speed/length<br>distance + warping path<br>D = c + min(↖, ↑, ←) · O(N·M)</div><div class="box"><h3>🧭 Path rules</h3>boundary · monotone · steps (1,0),(0,1),(1,1)</div><div class="box"><h3>🧩 Variants</h3>band · steps (2,1),(1,2),(1,1) · weights</div><div class="box"><h3>🎯 1-NN DTW</h3>smallest DTW distance wins · hard baseline</div><div class="box"><h3>☎️ DTMF</h3>row tone + column tone · decode with FFT + DP over states</div><div class="box"><h3>🔊 ggwave</h3>FSK, 6 tones, 96 frequencies, Reed–Solomon</div></div>
<div class="box"><b>Sources (p. 43):</b> Jurafsky &amp; Martin · Müller, <i>Fundamentals of Music Processing</i> · Bagnall et al. (Bake-off) · Mueen &amp; Keogh DTW notes · Tavenard's DTW blog · Herman Kamper's DTW videos · Avik Das (DP). <span class="hint">All in the Resource Hub.</span></div>
<div class="box"><h3>❓ Quick quiz</h3><div id="qz"></div></div>`,
()=>{let i=0,s=0;const show=()=>{if(i>=QZ.length){$('#qz').innerHTML='<h3>Score '+s+' / '+QZ.length+'</h3><button class="btn pri" id="qr">again</button>';$('#qr').onclick=()=>{i=0;s=0;show()};return}const [q,o,c]=QZ[i];$('#qz').innerHTML='<p><b>'+(i+1)+'/'+QZ.length+'</b> '+q+'</p>'+o.map((x,k)=>'<button class="opt" data-k="'+k+'">'+x+'</button>').join('')+'<p id="qm"></p>';$$('#qz .opt').forEach(b=>b.onclick=()=>{if(b.dataset.d)return;$$('#qz .opt').forEach(x=>x.dataset.d=1);const k=+b.dataset.k;b.classList.add(k===c?'c':'w');$$('#qz .opt')[c].classList.add('c');if(k===c)s++;$('#qm').innerHTML='<button class="btn pri" id="qn">Next →</button>';$('#qn').onclick=()=>{i++;show()}})};show()});

/* ===== shell ===== */
const main=$('#main'),nav=$('#nav');let cur=0;
S.forEach((s,i)=>{const d=document.createElement('section');d.className='slide';d.id='s'+i;d.innerHTML='<span class="pg">PDF '+s.pages+'</span><h2>'+s.title+'</h2><p class="sub">'+s.sub+'</p>'+s.html;main.append(d)});
let lastPart='';S.forEach((s,i)=>{if(s.part!==lastPart){lastPart=s.part;nav.insertAdjacentHTML('beforeend','<div class="pt">'+s.part+'</div>')}const a=document.createElement('a');a.textContent=s.pages+' · '+s.title;a.onclick=()=>go(i);a.dataset.i=i;nav.append(a)});
const inited={};
function go(i){cur=Math.max(0,Math.min(S.length-1,i));$$('.slide').forEach((e,k)=>e.classList.toggle('on',k===cur));$$('nav a').forEach(a=>a.classList.toggle('on',+a.dataset.i===cur));
 if(!inited[cur]){inited[cur]=1;if(S[cur].init)try{S[cur].init()}catch(e){console.error(e)}}
 $('#bar i').style.width=100*(cur+1)/S.length+'%';$('#cnt').textContent=(cur+1)+' / '+S.length;$('#prev').disabled=cur===0;$('#next').disabled=cur===S.length-1;scrollTo(0,0);location.hash='p'+cur}
$('#prev').onclick=()=>go(cur-1);$('#next').onclick=()=>go(cur+1);
document.addEventListener('keydown',e=>{if(/input|textarea|select/i.test(e.target.tagName))return;if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
go(+(location.hash.replace('#p',''))||0);
