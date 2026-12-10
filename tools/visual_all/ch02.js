/* ===== CHAPTER 2 – DP & edit distance ===== */
chapter(2,'Dynamic programming & edit distance','🧩','r','Overlapping subproblems, Fibonacci, Hamming vs Levenshtein, the table, backtrace, Needleman–Wunsch.','Deck SRSL_02 · [P][F][H] — "dynamic programming solve karna pada"',
['State the 2 DP conditions (overlapping subproblems, optimal substructure)','Explain memoization (top-down) vs tabulation (bottom-up)','Fill a Levenshtein table by hand and backtrace the edits','Write the recurrence D(i,j)=min(…) from memory','Explain Hamming vs Levenshtein and give 3 applications','Do Needleman–Wunsch with match/mismatch/gap scores','Give the 5-step DP recipe for an unseen problem']);

function lev(a,b,sub=1){const N=a.length,M=b.length,D=Array.from({length:N+1},(_,i)=>Array(M+1).fill(0));for(let i=0;i<=N;i++)D[i][0]=i;for(let j=0;j<=M;j++)D[0][j]=j;
 for(let i=1;i<=N;i++)for(let j=1;j<=M;j++)D[i][j]=Math.min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1]===b[j-1]?0:sub));return D}
function levPath(a,b,D,sub=1){let i=a.length,j=b.length;const P=[[i,j]],ops=[];while(i>0||j>0){if(i>0&&j>0&&D[i][j]===D[i-1][j-1]+(a[i-1]===b[j-1]?0:sub)){ops.push(a[i-1]===b[j-1]?['match',a[i-1],b[j-1]]:['sub',a[i-1],b[j-1]]);i--;j--}else if(i>0&&D[i][j]===D[i-1][j]+1){ops.push(['del',a[i-1],'']);i--}else{ops.push(['ins','',b[j-1]]);j--}P.push([i,j])}return{P,ops:ops.reverse()}}
function dpTable(a,b,D,path){const on={};(path||[]).forEach(p=>on[p[0]+','+p[1]]=1);let h='<table class="dp"><tr><td class="h"></td><td class="h">ε</td>'+[...b].map(x=>'<td class="h">'+esc(x)+'</td>').join('')+'</tr>';
 for(let i=0;i<=a.length;i++){h+='<tr><td class="h">'+(i?esc(a[i-1]):'ε')+'</td>';for(let j=0;j<=b.length;j++)h+='<td class="'+(on[i+','+j]?'path':'')+'">'+D[i][j]+'</td>';h+='</tr>'}return h+'</table>'}

S('The idea of dynamic programming','"Remember what you already solved."',
 lay('You climb stairs and every time somebody asks "how many ways to reach step 5?" you recount from scratch. DP is writing the answer for steps 1,2,3,4 on a sticky note so you never recount.')
 +tiles([['1 · Overlapping subproblems','The same small problem appears again and again (fib(3) inside fib(5) and fib(4)).'],['2 · Optimal substructure','The best solution is built from best solutions of smaller parts (Bellman\'s principle).'],['Result','Exponential brute force → polynomial: store each subproblem <b>once</b>.']])
 +'<div class="cmp"><div><h4>Top-down = memoization</h4>Recursion + a dictionary/cache. Only computes needed subproblems. Natural to write.</div><div><h4>Bottom-up = tabulation</h4>Fill a table from smallest to largest in a loop. No recursion depth limit, easy to reduce memory.</div></div>'
 +'<div class="box"><b>Fibonacci call-tree lab</b> <label>n = <input type="range" id="fn" min="2" max="9" value="6"> <b id="fnv">6</b></label><div id="fib" class="svgbox"></div><div id="fibt"></div></div>'
 +mem('Naive fib(n) makes ≈ 2<sup>n</sup> calls (fib(6): <b>25</b> calls); memoised fib(6): <b>11</b> calls; tabulated: n additions. Runtime goes from exponential O(2<sup>n</sup>) to O(n).')
 +say('"Dynamic programming applies when a problem has overlapping subproblems and optimal substructure. We solve every subproblem once, store the result in a table, and combine them — either top-down with memoization or bottom-up with tabulation. Edit distance, DTW, Viterbi and CTC are all instances of this idea."'),
 el=>{const draw=()=>{const n=+$('#fn',el).value;$('#fnv',el).textContent=n;const calls=[];let id=0;
   const naive=(k,d)=>{const me=id++;calls.push({me,k,d});if(k>=2){naive(k-1,d+1);naive(k-2,d+1)}};naive(n,0);
   const seen=new Set();let memoCalls=0;const memo=k=>{memoCalls++;if(k<2||seen.has(k))return;seen.add(k);memo(k-1);memo(k-2)};memo(n);
   const levels={};calls.forEach(c=>(levels[c.d]=levels[c.d]||[]).push(c));const maxd=Math.max(...calls.map(c=>c.d));const W=Math.max(300,Math.min(900,calls.length*14)),H=40+maxd*48;
   const cnt={};let s='<svg viewBox="0 0 '+W+' '+H+'" width="100%" style="max-width:'+W+'px">';const pos={};
   Object.keys(levels).forEach(d=>levels[d].forEach((c,i)=>{pos[c.me]={x:(i+.5)*W/levels[d].length,y:24+d*48}}));
   // parent links by order: reconstruct via stack
   let st=[];calls.forEach(c=>{while(st.length&&st[st.length-1].d>=c.d)st.pop();if(st.length){const p=pos[st[st.length-1].me];s+='<line x1="'+p.x+'" y1="'+p.y+'" x2="'+pos[c.me].x+'" y2="'+pos[c.me].y+'" stroke="var(--bd)"/>'}st.push(c)});
   calls.forEach(c=>{cnt[c.k]=(cnt[c.k]||0)+1;const dup=cnt[c.k]>1;s+='<circle cx="'+pos[c.me].x+'" cy="'+pos[c.me].y+'" r="'+(n>7?9:12)+'" class="fibn'+(dup?' dup':'')+'"/><text x="'+pos[c.me].x+'" y="'+(pos[c.me].y+4)+'" font-size="'+(n>7?9:12)+'" text-anchor="middle" fill="var(--fg)">'+c.k+'</text>'});
   $('#fib',el).innerHTML=s+'</svg>';$('#fibt',el).innerHTML='<span class="chip c-s">naive calls: '+calls.length+'</span><span class="chip c-m">memoised calls: '+memoCalls+'</span><span class="hint"> red circles = repeated work</span>'};
  $('#fn',el).oninput=draw;draw()},'r');

S('Hamming vs Levenshtein distance','Same idea (how different are two strings?), very different power.',
 cmp('Hamming distance','<p>Number of <b>positions</b> where two <u>equal-length</u> strings differ. Only substitutions.</p><p class="mono">karolin / kathrin → <b>3</b><br>10<b>1</b>1<b>1</b>01 / 10<b>0</b>1<b>0</b>01 → 2</p><p class="hint">O(n), needs equal length, no shifts.</p>','Levenshtein (edit) distance','<p>Minimum number of <b>insertions, deletions, substitutions</b> turning s into t. Works for any lengths.</p><p class="mono">kitten → sitting = <b>3</b> (k→s, e→i, +g)<br>Saturday → Sunday = <b>3</b></p><p class="hint">O(n·m) time, DP table.</p>')
 +'<div class="box"><b>Why Hamming fails</b> — one insertion shifts everything:<div class="mono" style="line-height:2">a b c d e f<br>b c d e f g &nbsp;→ Hamming = 6 (all differ!) but Levenshtein = <b>2</b> (delete a, insert g)</div></div>'
 +tbl(['Variant','Costs','Used in'],[['Levenshtein','ins = del = 1, sub = 1 (or 2)','spell-check, WER'],['Weighted edit','costs by letter/keyboard distance','autocorrect'],['Damerau–Levenshtein','+ transposition (teh→the)','typo models'],['Needleman–Wunsch','+ scores, gaps, maximise','DNA alignment (global)'],['Smith–Waterman','local alignment','DNA/protein motifs']])
 +'<h3>Applications — 🔴 asked in oral exams</h3>'+tiles([['Spell-correction / autocorrect','nearest dictionary word'],['ASR evaluation','WER = edit distance on words ÷ N'],['DNA / bio','Needleman–Wunsch alignment'],['Plagiarism, diff, OCR','near-duplicate detection'],['Name matching','fuzzy join of records']])
 +trap('Slide convention: substitution cost 1 (classic) <i>or</i> 2 (insert+delete). Always state which you use. The lecture DNA example gave distance 2 where the notebook (different strings) had 3.'),null,'r');

S('Levenshtein lab — fill the table yourself','Type two words. See the DP table, the highlighted backtrace path and the edit script.',
 lay('Each cell asks one question: "What is the cheapest way to turn the first <b>i</b> letters of A into the first <b>j</b> letters of B?" You answer it from three neighbours you already know.')
 +'<div class="box"><div class="row"><b>A</b><input type="text" id="la" value="Saturday" size="12"> <b>B</b><input type="text" id="lb" value="Sunday" size="12"> <label>substitution cost <select id="ls"><option>1</option><option>2</option></select></label><button class="btn" data-x="kitten|sitting">kitten/sitting</button><button class="btn" data-x="intention|execution">intention/execution</button><button class="btn" data-x="saturday|sunday">saturday/sunday</button></div><div class="row"><div id="ltab"></div></div><div id="lops"></div><div id="lsum"></div></div>'
 +'<div class="box"><b>Recurrence</b> (memorise!)<pre>D(i,0)=i   D(0,j)=j\nD(i,j) = min( D(i-1,j) + 1        ← delete a[i]\n              D(i,j-1) + 1        ← insert b[j]\n              D(i-1,j-1) + (a[i]==b[j] ? 0 : 1) )   ← match / substitute</pre><div class="flow"><div class="node">↖ diagonal<br><small>match/sub</small></div><div class="node">↑ up<br><small>deletion</small></div><div class="node">← left<br><small>insertion</small></div></div></div>'
 +steps(['Write ε row and column: costs 0,1,2,… (turn string into empty string).','Fill row by row; each cell = min of the three neighbours + their cost.','Bottom-right cell = the distance.','Backtrace from bottom-right: follow the neighbour that produced the min → edit script.','Note ties: several optimal alignments can exist.'])
 +say('"I fill an (n+1)×(m+1) table. Cell (i,j) is the edit distance between the prefixes. It is the minimum of deletion from the cell above, insertion from the left, and match or substitution from the diagonal. The bottom-right cell is the distance; following the back-pointers gives the alignment. Time and space O(nm)."'),
 el=>{const run=()=>{const a=$('#la',el).value,b=$('#lb',el).value,sc=+$('#ls',el).value;if(a.length>14||b.length>14){$('#lsum',el).innerHTML='<div class="trap">Max 14 letters for display.</div>';return}
   const D=lev(a,b,sc),{P,ops}=levPath(a,b,D,sc);$('#ltab',el).innerHTML=dpTable(a,b,D,P);
   $('#lops',el).innerHTML='<div>'+ops.map(o=>'<span class="chip '+(o[0]==='match'?'c-m':o[0]==='sub'?'c-s':'c-i')+'">'+({match:'keep '+esc(o[1]),sub:esc(o[1])+'→'+esc(o[2]),del:'delete '+esc(o[1]),ins:'insert '+esc(o[2])})[o[0]]+'</span>').join('')+'</div>';
   $('#lsum',el).innerHTML='<b>Distance = '+D[a.length][b.length]+'</b> · cells = '+(a.length+1)*(b.length+1)+' · alignment length '+ops.length+' · edits '+ops.filter(o=>o[0]!=='match').length};
  ['#la','#lb','#ls'].forEach(s=>$(s,el).oninput=run);$$('[data-x]',el).forEach(b=>b.onclick=()=>{const [x,y]=b.dataset.x.split('|');$('#la',el).value=x;$('#lb',el).value=y;run()});run()},'r');

S('Hand-worked example: Saturday → Sunday','The exam-style walk-through, with the cell logic spelled out.',
 '<div id="sw"></div>'
 +ex('Take the cell where row = "Sat" (3 letters) and column = "Su" (2 letters). Its three neighbours: diagonal D(2,1) = 1 ("Sa"→"S"), up D(2,2) = 1 ("Sa"→"Su"), left D(3,1) = 2 ("Sat"→"S"). Last letters t ≠ u → diagonal + 1 = 2, up + 1 = 2, left + 1 = 3 → <b>D(3,2) = 2</b> (delete a, t→u or similar).','Reading one cell')
 +mem('Distance <b>3</b> = delete <b>a</b>, delete <b>t</b>, substitute <b>r→n</b>:<br>Saturday → Sturday (−a) → Surday (−t) → Sunday (r→n).')
 +say('"Saturday to Sunday needs three edits: delete a, delete t and substitute r by n. I get that from the bottom-right cell of the table and confirm by backtracing."'),
 el=>{const a='Saturday',b='Sunday',D=lev(a,b),{P,ops}=levPath(a,b,D);$('#sw',el).innerHTML='<div class="row">'+dpTable(a,b,D,P)+'</div><div>'+ops.map(o=>'<span class="chip '+(o[0]==='match'?'c-m':o[0]==='sub'?'c-s':'c-i')+'">'+({match:'keep '+o[1],sub:o[1]+'→'+o[2],del:'delete '+o[1],ins:'insert '+o[2]})[o[0]]+'</span>').join('')+'</div><p class="hint">Yellow = backtrace path (one of possibly several optimal ones).</p>'},'r');

S('Needleman–Wunsch — global alignment','Edit distance, but maximise a score. Bioinformatics (1970).',
 lay('Two DNA strands: line them up like zipper teeth. A match earns points, a mismatch loses points, a <b>gap</b> (skipped letter) costs the most.')
 +'<div class="box"><div class="row"><b>A</b><input type="text" id="na" value="AATGC" size="10"> <b>B</b><input type="text" id="nb" value="ATGC" size="10"> match <input type="number" id="nm" value="1" style="width:56px"> mismatch <input type="number" id="nx" value="-1" style="width:56px"> gap <input type="number" id="ng" value="-2" style="width:56px"></div><div id="ntab"></div><div id="nal" class="mono" style="font-size:20px;line-height:1.5"></div><div id="nsc"></div></div>'
 +pre2()+tbl(['','Edit distance','Needleman–Wunsch'],[['Goal','minimise cost','<b>maximise</b> score'],['Gap','cost 1','usually negative, e.g. −2'],['Init','D(i,0)=i','F(i,0)=i·gap'],['Recurrence','min of 3','max of 3']])
 +trap('Slide matrix final value was 3 because the lecture added extra "," boundary symbols (+1); the true score of the alignment is 2 (AATGC / A-TGC: 4 matches ×1 + 1 gap × −2 = 2).')
 +say('"Needleman–Wunsch is global alignment by DP: F(i,j) is the max of diagonal plus match/mismatch score, up plus gap, left plus gap. It is the maximisation twin of Levenshtein distance. Smith–Waterman is the local version (scores floor at 0)."'),
 el=>{const run=()=>{const a=$('#na',el).value,b=$('#nb',el).value,m=+$('#nm',el).value,x=+$('#nx',el).value,g=+$('#ng',el).value;if(a.length>12||b.length>12)return;
   const F=Array.from({length:a.length+1},(_,i)=>Array(b.length+1).fill(0));for(let i=0;i<=a.length;i++)F[i][0]=i*g;for(let j=0;j<=b.length;j++)F[0][j]=j*g;
   for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)F[i][j]=Math.max(F[i-1][j-1]+(a[i-1]===b[j-1]?m:x),F[i-1][j]+g,F[i][j-1]+g);
   let i=a.length,j=b.length,A='',Bs='',mid='';const P=[[i,j]];while(i>0||j>0){if(i>0&&j>0&&F[i][j]===F[i-1][j-1]+(a[i-1]===b[j-1]?m:x)){A=a[i-1]+A;Bs=b[j-1]+Bs;mid=(a[i-1]===b[j-1]?'|':'·')+mid;i--;j--}else if(i>0&&F[i][j]===F[i-1][j]+g){A=a[i-1]+A;Bs='-'+Bs;mid=' '+mid;i--}else{A='-'+A;Bs=b[j-1]+Bs;mid=' '+mid;j--}P.push([i,j])}
   $('#ntab',el).innerHTML=dpTable(a,b,F,P);$('#nal',el).innerHTML=A+'<br>'+mid+'<br>'+Bs;$('#nsc',el).innerHTML='<b>Optimal score = '+F[a.length][b.length]+'</b>'};
  ['#na','#nb','#nm','#nx','#ng'].forEach(s=>$(s,el).oninput=run);run()},'o');
function pre2(){return '<pre>F(i,j) = max( F(i-1,j-1) + s(a[i],b[j]),   // match +1 / mismatch -1\n             F(i-1,j)   + gap,           // gap in B\n             F(i,j-1)   + gap )          // gap in A</pre>'}

S('Saving memory & complexity','Linearisation and the cheat-sheet.',
 tbl(['Algorithm','Time','Space','Remarks'],[['Hamming','O(n)','O(1)','equal lengths'],['Levenshtein (table)','O(nm)','O(nm)','needs full table for backtrace'],['Levenshtein (distance only)','O(nm)','<b>O(min(n,m))</b>','keep only the previous row ("linearisation")'],['Hirschberg','O(nm)','O(n+m)','divide & conquer, still gives alignment'],['Fibonacci memo','O(n)','O(n)','naive O(2ⁿ)']])
 +ex('Distance only? Keep two rows: row i-1 and row i. Need the alignment? Keep the table (or use Hirschberg).','💾 Memory trick')
 +why('Row i only depends on row i-1 (and itself) → older rows can be discarded. This is why DTW with a Sakoe–Chiba band and Viterbi also need only O(S) memory when no backtrace is required.'),null,'o');

S('"Solve it with DP" — the 5-step recipe','Use this for any unseen DP question (coin change, stairs, grid paths, knapsack, LCS…).',
 steps(['<b>State</b> – what does one table cell mean? (e.g. f(i) = min coins for amount i)','<b>Recurrence</b> – how is a cell built from smaller cells?','<b>Base cases</b> – the smallest cells (f(0)=0).','<b>Order</b> – fill so dependencies are ready (increasing i).','<b>Answer + backtrace</b> – which cell holds the answer? remember argmax for the path.'])
 +'<div class="box"><b>Mini lab: coin change</b> coins <input type="text" id="cc" value="1,3,4" size="8"> amount <input type="number" id="ca" value="6" style="width:60px"><div id="cco" class="mono"></div></div>'
 +tbl(['Problem','State','Recurrence'],[['Stairs (1 or 2 steps)','f(n)=ways','f(n)=f(n-1)+f(n-2)'],['Coin change (min coins)','f(a)','1+min f(a-c)'],['Grid paths','f(r,c)','f(r-1,c)+f(r,c-1)'],['LCS','f(i,j)','match: f(i-1,j-1)+1 else max(f(i-1,j),f(i,j-1))'],['0/1 knapsack','f(i,w)','max(skip, take)'],['Edit distance','D(i,j)','min of 3'],['DTW','D(i,j)','cost + min of 3'],['Viterbi','φ_t(j)','max_i φ_{t-1}(i)a_ij · b_j(o_t)']])
 +'<p class="hint">Solved examples of all of these: <code>EXAM_ALGORITHMS.html</code> §2–5.</p>',
 el=>{const run=()=>{const c=num($('#cc',el).value),A=+$('#ca',el).value;if(A>60)return;const f=[0],p=[0];for(let a=1;a<=A;a++){f[a]=INF;c.forEach(x=>{if(a>=x&&f[a-x]+1<f[a]){f[a]=f[a-x]+1;p[a]=x}})}
   let rem=A,use=[];while(rem>0&&f[A]<INF){use.push(p[rem]);rem-=p[rem]}$('#cco',el).innerHTML='f = ['+f.map(v=>v===INF?'∞':v).join(', ')+']<br><b>f('+A+') = '+f2(f[A])+'</b> using coins '+use.join(' + ')+' <span class="hint">(greedy would take 4+1+1 = 3 coins for 6 with {1,3,4}; DP finds 3+3 = 2)</span>'};
  ['#cc','#ca'].forEach(s=>$(s,el).oninput=run);run()},'r');

S('Self-check','Five exam-style questions.',mcq([
 {q:'Which two properties must a problem have for DP to apply?',o:['Sorted input and a graph','Overlapping subproblems and optimal substructure','Linear time and constant memory'],a:1,w:'Only then storing sub-results saves work and they combine to the optimum.'},
 {q:'Edit distance of "kitten" and "sitting" (sub = 1)?',o:['2','3','4'],a:1,w:'k→s, e→i, insert g.'},
 {q:'Why is Hamming distance not enough for strings of different length / shifted content?',o:['It is O(n²)','It only counts position-wise mismatches and needs equal length','It ignores letters'],a:1,w:'One insertion shifts all later characters.'},
 {q:'Space needed if you only want the Levenshtein <i>distance</i> (no alignment)?',o:['O(nm)','O(min(n,m)) — two rows','O(2ⁿ)'],a:1,w:'Row i depends on row i−1 only.'},
 {q:'Fibonacci: naive vs memoised complexity?',o:['O(n) vs O(1)','O(2ⁿ) vs O(n)','O(n²) vs O(n)'],a:1,w:'Each subproblem is computed once.'}]),null,'g');
