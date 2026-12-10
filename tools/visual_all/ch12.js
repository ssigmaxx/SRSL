/* ===== CHAPTER 12 – Automatic speech recognition ===== */
chapter(12,'Automatic Speech Recognition (ASR)','🎙️','r','From HMM-GMM to CTC, AED, RNN-T, wav2vec 2.0, Whisper and Speech-LLMs — plus WER, forced alignment, SpecAugment.','Deck SRSL_12 + exercise 12 · [P][F][H] — CTC, forced alignment, wav2vec 2.0, augmentation, WER',
['Write the fundamental equation and say what each term is','Explain LM weight λ and why it is needed','Explain classical HMM ASR (words, phones, lexical tree, token passing)','Explain WFST H∘L∘G','Compare greedy and beam search with an N-best example','Do forced alignment (Viterbi trellis) and count C(T−1,U−1)','Explain CTC: blank, collapse, forward algorithm, loss, decoding','Compare CTC vs AED vs RNN-T','List augmentation methods and explain SpecAugment','Compute WER by hand (S, D, I)','Explain wav2vec 2.0 (masking, contrastive loss, numbers) and Whisper','Name current research directions']);

S('ASR landscape and why it got better','Task: audio X → word sequence W.',
 tiles([['Task','audio features X = x₁…x_T → words W = w₁…w_N (T ≫ N, ~100 frames/s vs ~3 words/s)'],['Why hard','variability (speaker, noise, channel), continuous, ambiguous, long sequences, no alignment given'],['Since 2012','HMM-GMM → DNN-HMM (hybrid) → end-to-end (CTC/AED/RNN-T) → self-supervised (wav2vec 2.0) → weak supervision at scale (Whisper) → Speech-LLMs']])
 +'<div class="box"><b>Timeline (click)</b><div id="asrtl" class="svgbox"></div><div id="asrti" class="hint">click a milestone</div></div>'
 +tbl(['Why neural nets won','Detail'],[['representation learning','replace hand-crafted MFCC + GMM by learned features'],['context','LSTM/Transformer/Conformer see long context'],['data + compute','GPUs, 10⁴–10⁶ h of audio'],['joint optimisation','end-to-end losses; one model instead of AM + lexicon + LM pipeline'],['self-supervision','pre-train on unlabeled audio']]),
 el=>{const T=[['1952','Audrey (digits, one speaker)'],['1970s','HMM + DTW'],['1980s','HMM-GMM + n-gram LM'],['2012','DNN-HMM hybrids (big WER drop)'],['2014','CTC / Deep Speech'],['2016','LAS (AED), RNN-T'],['2020','Conformer, wav2vec 2.0'],['2022','Whisper (680 k h)'],['2023+','Speech-LLMs']];
  $('#asrtl',el).innerHTML='<svg viewBox="0 0 760 90" width="100%"><line x1="20" y1="40" x2="740" y2="40" stroke="var(--ac)" stroke-width="3"/>'+T.map((t,i)=>{const x=40+i*84;return '<circle data-i="'+i+'" cx="'+x+'" cy="40" r="9" fill="var(--wr)" style="cursor:pointer"/><text x="'+x+'" y="68" text-anchor="middle" font-size="11" fill="var(--fg)">'+t[0]+'</text>'}).join('')+'</svg>';
  $$('circle[data-i]',el).forEach(c=>c.onclick=()=>{const t=T[+c.dataset.i];$('#asrti',el).innerHTML='<b>'+t[0]+'</b> — '+t[1]})},'o');

S('The fundamental equation 🔴🧮','Bayes: Ŵ = argmax P(W|X) = argmax P(X|W)·P(W).',
 '<div class="say"><b>Say it</b>"We want the most probable word sequence given the audio. By Bayes, P(W|X) ∝ P(X|W)·P(W), because P(X) is constant over W. P(X|W) is the acoustic model, P(W) the language model; the lexicon links words to phones. In practice we add a language-model weight λ and a word insertion penalty."</div>'
 +'<pre>Ŵ = argmax_W  log P(X|W) + λ·log P(W) + β·|W|</pre>'
 +tbl(['Part','Role','Classical','Modern'],[['P(X|W)','acoustic model','HMM-GMM','DNN / Conformer'],['P(W)','language model','n-gram','Transformer LM / LLM'],['Lexicon','word → phones','pronunciation dictionary','graphemes / BPE'],['Decoder','search','Viterbi / WFST','beam search']])
 +'<div class="box"><b>λ lab</b> two hypotheses for "recognise speech": H1 = "recognize speech", H2 = "wreck a nice beach".<br>log P(X|H1) = <input type="number" id="a1" value="-120" style="width:70px"> log P(H1) = <input type="number" id="l1" value="-8" style="width:60px"> · log P(X|H2) = <input type="number" id="a2" value="-118" style="width:70px"> log P(H2) = <input type="number" id="l2" value="-20" style="width:60px"><br>λ <input type="range" id="lam" min="0" max="3" step="0.1" value="0"> <b id="lamv"></b><div id="lamo"></div></div>'
 +why('Acoustic scores are summed over ~100 frames/s and have a much larger dynamic range than LM scores; without λ &gt; 1 the LM barely matters. Too large → ignores the audio. Tuned on dev set.')
 +trap('<b>P(X) is dropped</b> because it does not depend on W — not because it is 1.'),
 el=>{const run=()=>{const g=s=>+$(s,el).value,lam=g('#lam');$('#lamv',el).textContent=lam.toFixed(1);const s1=g('#a1')+lam*g('#l1'),s2=g('#a2')+lam*g('#l2');$('#lamo',el).innerHTML='score(H1) = '+f2(s1,1)+' · score(H2) = '+f2(s2,1)+' → <b>'+(s1>s2?'recognize speech ✅':'wreck a nice beach ❌ (acoustics win)')+'</b>'};$$('input',el).forEach(i=>i.oninput=run);run()},'r');

S('Classical HMM ASR','Words → phones → HMM states; decode with Viterbi over a big graph.',
 steps(['<b>Isolated words</b>: one HMM per word (left-to-right, 3–10 states); pick the model with max P(X|M) — forward / Viterbi.','<b>Sub-word units</b>: phone models (3 states each) concatenated according to the <b>lexicon</b>; triphones capture coarticulation; state tying shares parameters.','<b>Continuous speech</b>: loop of words with LM probabilities on word-to-word arcs.','<b>Lexical tree</b>: share common prefixes of words (cat/cap/can) → fewer states.','<b>Token passing</b>: each state holds a token (score + history); at each frame tokens propagate, the best survive, history gives words.','<b>Pruning</b> (beam): drop tokens worse than best − beam width.'])
 +'<div class="cmp"><div><h4>HMM-GMM</h4><p>emission density of each state = <b>mixture of Gaussians over MFCCs</b> (diagonal covariance → needs decorrelated features = DCT). Trained with EM (Baum–Welch) and forced alignment.</p></div><div><h4>Why we moved on</h4><ul><li>frame independence (conditional independence) assumption</li><li>GMM poor at modelling non-linear manifolds</li><li>pipeline of separately trained parts, hand-built lexicon</li><li>short context</li></ul></div></div>'
 +'<h3>WFST composition</h3>'+flow(['H (HMM states → phones)','∘ C (context)','∘ L (lexicon: phones → words)','∘ G (grammar / n-gram LM)','= one big search graph'])
 +say('"A weighted finite-state transducer represents each knowledge source as a graph; composing H∘L∘G gives a single optimised graph on which a Viterbi beam search finds the best word sequence."')
 +tbl(['','HMM-GMM','DNN-HMM (hybrid)'],[['emission','GMM likelihood p(x|s)','DNN posterior p(s|x)/p(s) (scaled likelihood)'],['alignment','needed','still needed (from GMM forced alignment)']]),null,'r');

S('Greedy vs beam search','Keep the B best partial hypotheses instead of one.',
 '<div class="box"><b>Mini decoder</b> three steps, each with distribution over {a,b,c} (choose beam width)<br>beam B <input type="range" id="bb" min="1" max="4" value="2"> <b id="bbv"></b><div id="bo"></div></div>'
 +tbl(['','Greedy','Beam'],[['keeps','1 hypothesis','B hypotheses'],['cost','O(T·V)','O(T·B·V)'],['quality','may miss global optimum','better, still not exact'],['output','1-best','<b>N-best list</b> → rescoring with larger LM']])
 +ex('Greedy takes the highest probability at step 1 (0.5) and ends with 0.5·0.4 = 0.20; beam B=2 also keeps the 0.4 branch which is followed by 0.9 → 0.36 → beam wins.','🧮')
 +lay('Greedy = at every crossroads pick the most promising road. Beam = send B scouts along the best B roads and keep the best B after each crossing.'),
 el=>{const D=[{a:.5,b:.4,c:.1},{a:.4,b:.5,c:.1},{a:.45,b:.45,c:.1}];const P=[[{a:.5,b:.4,c:.1},{a:.4,b:.3,c:.3}],null];
  const trans=(h)=>{ // step2 distribution depends on previous char
   const t={a:{a:.4,b:.3,c:.3},b:{a:.9,b:.05,c:.05},c:{a:.34,b:.33,c:.33}};return t[h]};
  const run=()=>{const B=+$('#bb',el).value;$('#bbv',el).textContent=B;let beams=Object.entries({a:.5,b:.4,c:.1}).map(([k,p])=>[k,p]).sort((x,y)=>y[1]-x[1]).slice(0,B);const log=['step 1: '+beams.map(b=>b[0]+' '+f2(b[1],2)).join(' · ')];
   let c=[];beams.forEach(([s,p])=>{const t=trans(s[s.length-1]);Object.entries(t).forEach(([k,q])=>c.push([s+k,p*q]))});c.sort((x,y)=>y[1]-x[1]);beams=c.slice(0,B);log.push('step 2 (keep '+B+'): '+beams.map(b=>b[0]+' '+f2(b[1],3)).join(' · '));
   $('#bo',el).innerHTML='<div class="mono">'+log.join('<br>')+'</div><b>best: "'+beams[0][0]+'" with P = '+f2(beams[0][1],3)+'</b> '+(B===1?'(greedy: a→a = 0.20 — misses b→a = 0.36)':'')};$('#bb',el).oninput=run;run()},'o');

S('Forced alignment 🔴🧮','Known transcript + audio → which frame belongs to which phone/word?',
 '<div class="box"><b>Trellis lab</b>: T frames, U labels (states in left-to-right order, each can stay or advance). Enter log-prob scores row-wise.<br>T <input type="number" id="ft" value="5" min="3" max="8" style="width:50px"> U <input type="number" id="fu" value="3" min="2" max="5" style="width:50px"> <button class="btn pri" id="fgo">random scores + align</button> <button class="btn" id="fcl">count paths</button><div id="fo"></div></div>'
 +steps(['Build the sequence of HMM states from the transcript via the lexicon (e.g. "cat" → k æ t → 3 phones × 3 states).','Trellis: rows = states, columns = frames; allowed moves: stay or advance one state.','Viterbi: best path from (state 1, frame 1) to (last state, last frame).','Backtrace → frame→state labels → <b>time stamps = frame index × hop (10 ms)</b>.'])
 +tbl(['Number of alignments','Formula'],[['monotonic, every label ≥ 1 frame','<b>C(T−1, U−1)</b>'],['T = 5, U = 3','C(4,2) = <b>6</b>'],['T = 10, U = 4','C(9,3) = 84']])
 +tiles([['Uses','HMM/DNN training targets (hybrid), subtitle/karaoke timing, phoneme labels, data cleaning, CTC alignment, TTS duration targets'],['Time stamp','frame 37 × 10 ms hop = 0.37 s']]),
 el=>{const C=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r)};
  $('#fcl',el).onclick=()=>{const T=+$('#ft',el).value,U=+$('#fu',el).value;$('#fo',el).innerHTML='<div class="mem">Alignments = C(T−1,U−1) = C('+(T-1)+','+(U-1)+') = <b>'+C(T-1,U-1)+'</b></div>'};
  const go=()=>{const T=+$('#ft',el).value,U=+$('#fu',el).value;let sd=T*13+U;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const L=Array.from({length:U},()=>Array.from({length:T},()=>-(r()*3+.2)));
   const V=Array.from({length:U},()=>Array(T).fill(-1e9)),B=Array.from({length:U},()=>Array(T).fill(0));V[0][0]=L[0][0];
   for(let t=1;t<T;t++)for(let u=0;u<U;u++){const stay=V[u][t-1],adv=u>0?V[u-1][t-1]:-1e9;if(stay>=adv){V[u][t]=stay+L[u][t];B[u][t]=0}else{V[u][t]=adv+L[u][t];B[u][t]=1}}
   const path=[];let u=U-1;for(let t=T-1;t>=0;t--){path[t]=u;if(B[u][t]===1)u--}
   let h='<table class="t"><tr><th></th>'+Array.from({length:T},(_,t)=>'<th>t'+(t+1)+'</th>').join('')+'</tr>';for(let s=0;s<U;s++){h+='<tr><th>state '+(s+1)+'</th>'+L[s].map((v,t)=>'<td style="'+(path[t]===s?'background:var(--ok);color:#fff;font-weight:700':'')+'">'+f2(v,2)+'</td>').join('')+'</tr>'}
   $('#fo',el).innerHTML=h+'</table><div class="mem">path (states per frame): <b>'+path.map(p=>p+1).join(' ')+'</b> · total log-prob = '+f2(V[U-1][T-1],2)+' · '+C(T-1,U-1)+' possible alignments</div>'};
  $('#fgo',el).onclick=go;go()},'r');

S('CTC — the idea 🔴🔴','Connectionist Temporal Classification: align-free training for T ≫ U.',
 lay('The network says one thing per frame — a letter or "nothing yet" (blank). Then we <b>merge repeated letters and delete blanks</b>. "hh-e-ll-lo" → "hello". Training adds up the probability of <i>every</i> frame-wise sequence that collapses to the right word.')
 +'<div class="box"><b>Collapse lab</b> frame sequence (use - for blank): <input id="cc" value="hh-e-ll-lo" style="width:200px"> → <b id="cco"></b><div class="hint">rule: 1) merge consecutive repeats, 2) remove blanks. "ll" needs a blank between: "l-l".</div></div>'
 +tbl(['Property','Meaning'],[['output','distribution over V+1 symbols (vocab + blank ∅) per frame'],['conditional independence','frames independent given the input (encoder carries context)'],['monotonic','alignment goes left to right, no re-ordering'],['T ≥ U (+ repeats)','need enough frames; double letters need a blank'],['loss','−log P(Y|X) = −log Σ_{π∈B⁻¹(Y)} Π_t p_t(π_t)'],['no LM inside','greedy CTC weak without external LM']])
 +trap('<b>The blank is NOT a space</b> (space is a normal character for word boundaries). The blank means "no new label emitted at this frame". Also asked: <i>what is the quantity computed by the forward algorithm called?</i> → forward variables <b>α<sub>t</sub>(s)</b> = total probability of all prefixes of length t that map to the first s extended labels.'),
 el=>{const run=()=>{const s=$('#cc',el).value;let o='',prev=null;for(const c of s){if(c!==prev&&c!=='-')o+=c;prev=c}$('#cco',el).textContent='"'+o+'"'};$('#cc',el).oninput=run;run()},'r');

S('CTC forward algorithm — a worked lab 🔴🧮','Insert blanks: "ab" → ∅ a ∅ b ∅ (extended labels, length 2U+1). Sum all paths with DP.',
 '<div class="box"><b>Presets</b> <button class="btn on" data-p="0">2 frames, "a"</button><button class="btn" data-p="1">3 frames, "ab"</button><button class="btn" data-p="2">4 frames, "ab"</button><button class="btn" data-p="3">3 frames "aa"</button><div id="fwl"></div></div>'
 +steps(['Extended sequence z = ∅ y₁ ∅ y₂ … y_U ∅ (length S = 2U+1).','Init: α₁(1) = p₁(∅), α₁(2) = p₁(y₁), others 0.','Recurrence: α_t(s) = (α_{t−1}(s) + α_{t−1}(s−1) [+ α_{t−1}(s−2) if z_s ≠ ∅ and z_s ≠ z_{s−2}]) · p_t(z_s).','Final: P(Y|X) = α_T(S) + α_T(S−1).','Backward β analogously; α·β / P gives posteriors for training (gradient).'])
 +why('There are exponentially many paths; α shares work, giving O(T·S) instead of O(Vᵗ). The same trick as the forward algorithm of HMMs.')
 +tiles([['Decoding','greedy: argmax per frame → collapse; beam: prefix beam search (+ LM)'],['More examples','EXAM_ALGORITHMS §30–31 (CTC P("ab")=0.5220 verified by brute force)']]),
 el=>{const L=['∅','a','b'];const PR=[
  {z:['a'],p:[{'∅':.4,a:.6},{'∅':.5,a:.5}]},
  {z:['a','b'],p:[{'∅':.1,a:.6,b:.3},{'∅':.3,a:.3,b:.4},{'∅':.2,a:.2,b:.6}]},
  {z:['a','b'],p:[{'∅':.1,a:.6,b:.3},{'∅':.3,a:.3,b:.4},{'∅':.2,a:.2,b:.6},{'∅':.5,a:.1,b:.4}]},
  {z:['a','a'],p:[{'∅':.3,a:.7,b:0},{'∅':.4,a:.6,b:0},{'∅':.3,a:.7,b:0}]}];
  const run=i=>{const {z,p}=PR[i];const ext=['∅'];z.forEach(c=>{ext.push(c);ext.push('∅')});const S_=ext.length,T=p.length;const a=Array.from({length:T},()=>Array(S_).fill(0));a[0][0]=p[0]['∅'];if(S_>1)a[0][1]=p[0][ext[1]];
   for(let t=1;t<T;t++)for(let s=0;s<S_;s++){let v=a[t-1][s]+(s>0?a[t-1][s-1]:0);if(s>1&&ext[s]!=='∅'&&ext[s]!==ext[s-2])v+=a[t-1][s-2];a[t][s]=v*p[t][ext[s]]}
   const P=a[T-1][S_-1]+(S_>1?a[T-1][S_-2]:0);
   let h='<h4>Frame probabilities p_t</h4><table class="t"><tr><th>t</th><th>∅</th><th>a</th><th>b</th></tr>'+p.map((r,t)=>'<tr><td>'+(t+1)+'</td><td>'+r['∅']+'</td><td>'+r.a+'</td><td>'+(r.b??0)+'</td></tr>').join('')+'</table><h4>α table (rows t, columns = extended labels)</h4><table class="t"><tr><th>t \\ s</th>'+ext.map((c,s)=>'<th>'+(s+1)+':'+c+'</th>').join('')+'</tr>'+a.map((r,t)=>'<tr><th>'+(t+1)+'</th>'+r.map(v=>'<td>'+f2(v,4)+'</td>').join('')+'</tr>').join('')+'</table>';
   // brute force
   const syms=['∅','a','b'];let bf=0;const rec=(t,path)=>{if(t===T){let o='',pr=null;for(const c of path){if(c!==pr&&c!=='∅')o+=c;pr=c}if(o===z.join(''))bf+=path.reduce((m,c,k)=>m*p[k][c],1);return}syms.forEach(c=>rec(t+1,path.concat(c)))};rec(0,[]);
   $('#fwl',el).innerHTML=h+'<div class="mem"><b>P("'+z.join('')+'"|X) = α_T(S)+α_T(S−1) = '+f2(P,4)+'</b> · brute-force over all '+Math.pow(3,T)+' paths = '+f2(bf,4)+' '+(Math.abs(P-bf)<1e-9?'✅ identical':'⚠')+'</div>'};
  $$('[data-p]',el).forEach(b=>b.onclick=()=>{$$('[data-p]',el).forEach(z=>z.classList.toggle('on',z===b));run(+b.dataset.p)});run(0)},'r');

S('CTC vs AED vs RNN-T 🔴','Three end-to-end families — the comparison table the professor loves.',
 tbl(['','CTC','AED (LAS / Transformer seq2seq)','RNN-T (Transducer)'],[
  ['Idea','frame-wise labels + blank, marginalise alignments','encoder + attention decoder generates tokens autoregressively','encoder + prediction network (LM) + joint network over (t,u) grid'],
  ['Alignment','implicit, monotonic','soft attention (not monotonic)','monotonic, explicit blank/emit'],
  ['Output dependence','conditionally independent frames','full dependence on previous tokens','depends on previous tokens (not previous frames\' alignment)'],
  ['Streaming','✅ yes','❌ needs whole input (or chunked/MoChA)','✅ yes — industry standard on-device'],
  ['Internal LM','❌','✅','✅ (prediction net)'],
  ['Weakness','needs external LM, independence','hallucination, loops, no streaming','complex training, memory (T×U×V)'],
  ['Typical use','Deep Speech, wav2vec fine-tune','Whisper, LAS, ESPnet','Google/Apple on-device, Conformer-T']])
 +say('"CTC is fast and streaming-friendly but assumes frame independence; AED conditions each token on all previous ones and uses attention, giving the best accuracy but no natural streaming; RNN-T combines monotonic alignment of CTC with the internal language model of AED, so it is the choice for streaming."')
 +flow(['Audio','Conformer encoder','→ CTC head (softmax per frame)','or → attention decoder','or → joint network + prediction net'])
 +tiles([['Hybrid','joint CTC/attention training (ESPnet): CTC regularises attention alignment'],['Conformer','self-attention (global) + convolution (local) + macaron FFN; 4× subsampling'],['LAS','Listen (pyramidal BLSTM), Attend, Spell (chars)']]),null,'r');

S('Data augmentation 🔴 and SpecAugment','~10 % of the exercise-12 grade questions.',
 tbl(['Method','What','Effect'],[['Noise addition','mix real noise at random SNR','robustness'],['Room impulse response (RIR)','convolve with measured/simulated RIR','reverberation robustness'],['Speed perturbation','resample ×0.9 / 1.0 / 1.1 (changes pitch and tempo)','speaker/rate variation; 3× data'],['Pitch / tempo shift','change one factor only','speaker variation'],['Codec/bandwidth','telephone, MP3','channel robustness'],['<b>SpecAugment</b>','mask the log-mel spectrogram','regularises, +big WER gain'],['Synthetic speech','TTS data','low-resource languages']])
 +ex('Speed perturbation ×1.5: a 440 Hz tone becomes <b>660 Hz</b> and the clip becomes 1/1.5 as long (Mickey-Mouse effect on purpose).','🧮')
 +'<div class="box"><b>SpecAugment lab</b> — freq masks <input type="range" id="fm" min="0" max="3" value="1"> <b id="fmv">1</b> (width ≤ 12 bins) · time masks <input type="range" id="tm" min="0" max="3" value="1"> <b id="tmv">1</b> (width ≤ 20 frames) <button class="btn" id="sre">new mask</button>'+specBox('sa',560,200)+'</div>'
 +tiles([['Time warping','locally stretch/compress along time (least important)'],['Frequency masking','zero f₀…f₀+f channels (horizontal band)'],['Time masking','zero t₀…t₀+t frames (vertical band)'],['Why','forces the model to use context & redundancy — like dropout on the input']]),
 el=>{const x=synthVoice(1.2);const M0=stft(x,200,40,80,4000);const run=()=>{const M=M0.map(r=>Float32Array.from(r));const nf=+$('#fm',el).value,nt=+$('#tm',el).value;$('#fmv',el).textContent=nf;$('#tmv',el).textContent=nt;const mn=Math.min(...M.flat?M.flat():[0]);let lo=1e9;M.forEach(r=>r.forEach(v=>{if(v<lo)lo=v}));
   for(let k=0;k<nf;k++){const w=2+Math.floor(Math.random()*10),f0=Math.floor(Math.random()*(80-w));M.forEach(r=>{for(let f=f0;f<f0+w;f++)r[f]=lo})}
   for(let k=0;k<nt;k++){const w=2+Math.floor(Math.random()*18),t0=Math.floor(Math.random()*(M.length-w));for(let t=t0;t<t0+w;t++)M[t].fill(lo)}
   drawSpec($('#sa',el),M)};$$('#fm,#tm',el).forEach(i=>i.oninput=run);$('#sre',el).onclick=run;setTimeout(run,40)},'r');

S('Word error rate (WER) 🔴🧮','WER = (S + D + I) / N — minimum edit distance on words.',
 '<div class="box"><b>WER lab</b><br>reference: <input id="wr" value="the cat sat on the mat" style="width:70%"><br>hypothesis: <input id="wh" value="the cat sit on mat now" style="width:70%"><div id="wo"></div></div>'
 +tbl(['Symbol','Meaning'],[['S','substitutions'],['D','deletions'],['I','insertions'],['N','number of words in the <b>reference</b>']])
 +ex('Ref "the cat sat on the mat" (N=6), Hyp "the cat sit on mat now": the minimum number of edits is 3 (e.g. sat→sit, "the" deleted, "now" inserted — or 3 substitutions; same cost) → WER = 3/6 = <b>50 %</b>.','🧮')
 +trap('WER can exceed 100 % (many insertions). It treats all words equally and ignores meaning. <b>CER</b> for languages without spaces. Normalise case/punctuation first (Whisper normaliser). Same algorithm as <b>Levenshtein on words</b> → EXAM_ALGORITHMS §3.')
 +tbl(['Typical WER','System'],[['LibriSpeech clean ≈ 1.8–3 %','wav2vec2 960 h / Whisper large'],['LibriSpeech other ≈ 3–6 %',''],['Human parity claim ≈ 5 %','Switchboard (conversational)'],['Noisy / far-field 10–30 %+','CHiME']]),
 el=>{const run=()=>{const r=$('#wr',el).value.trim().split(/\s+/).filter(Boolean),h=$('#wh',el).value.trim().split(/\s+/).filter(Boolean);const D=Array.from({length:r.length+1},(_,i)=>Array(h.length+1).fill(0));for(let i=0;i<=r.length;i++)D[i][0]=i;for(let j=0;j<=h.length;j++)D[0][j]=j;
   for(let i=1;i<=r.length;i++)for(let j=1;j<=h.length;j++)D[i][j]=Math.min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(r[i-1]===h[j-1]?0:1));
   let i=r.length,j=h.length,S_=0,De=0,In=0;const ops=[];while(i>0||j>0){if(i>0&&j>0&&D[i][j]===D[i-1][j-1]+(r[i-1]===h[j-1]?0:1)){if(r[i-1]!==h[j-1]){S_++;ops.push('S: '+r[i-1]+'→'+h[j-1])}else ops.push('✓ '+r[i-1]);i--;j--}else if(i>0&&D[i][j]===D[i-1][j]+1){De++;ops.push('D: '+r[i-1]);i--}else{In++;ops.push('I: '+h[j-1]);j--}}
   $('#wo',el).innerHTML='<div class="mono">'+ops.reverse().join(' | ')+'</div><div class="mem">S = '+S_+', D = '+De+', I = '+In+', N = '+r.length+' → <b>WER = '+f2(100*(S_+De+In)/Math.max(1,r.length),1)+' %</b> (edit distance '+D[r.length][h.length]+')</div>'};$$('input',el).forEach(i=>i.oninput=run);run()},'r');

S('Neural acoustic models: DNN-HMM, TDNN, Deep Speech, LAS, Conformer','How neural nets entered ASR.',
 tbl(['Model','Idea','Key facts'],[['DNN-HMM (2012)','DNN predicts HMM-state posteriors per frame (context of ±5 frames)','−20…30 % relative WER vs GMM'],['TDNN / Kaldi chain','dilated 1-D convolutions over time, subsampling','fast, strong hybrid'],['Deep Speech (Baidu 2014)','RNN + CTC on spectrograms, huge data + augmentation','end-to-end, no phoneme lexicon'],['LAS','pyramidal BLSTM encoder, attention decoder, chars','first strong AED'],['RNN-T','streaming transducer','on-device'],['Transformer/Conformer','self-attention + conv','current encoder standard'],['Streaming','chunked attention, limited look-ahead, latency vs accuracy','']])
 +lay('Old systems = a team of specialists (acoustic expert, dictionary expert, grammar expert) who pass notes. End-to-end = one student who listens and writes — but needs far more practice material.')
 +tiles([['Subword units','characters, BPE/word-pieces (reduces output length, OOV-free)'],['Subsampling','stack/skip frames ×4 or ×8 → shorter sequence (T = 100/s → 25/s or 12.5/s)']]),null,'o');

S('wav2vec 2.0 — self-supervised speech 🔴','Learn from unlabeled audio, fine-tune with minutes of labels.',
 '<div class="svgbox"><svg viewBox="0 0 760 210" width="100%"><defs><marker id="wv" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0L7,3.5L0,7z" fill="var(--mut)"/></marker></defs>'
 +[['raw waveform 16 kHz',10,'var(--ac2)'],['CNN feature encoder (7 blocks, strides 5,2,2,2,2,2,2 → 320× = 20 ms)',120,'var(--ac2)'],['mask ~49 % of frames (p = 0.065, M = 10)',260,'var(--wr)'],['Transformer context network',400,'var(--ac2)'],['contrastive loss vs quantised target (+ diversity loss)',540,'var(--ok)']].map((b,i)=>'<rect x="'+(b[1])+'" y="'+(30+(i%2)*60)+'" width="'+(i===1?250:150)+'" height="44" rx="8" fill="'+b[2]+'" opacity=".6" stroke="var(--ac)"/><text x="'+(b[1]+(i===1?125:75))+'" y="'+(52+(i%2)*60)+'" text-anchor="middle" font-size="10.5" fill="var(--fg)">'+b[0].replace(/(.{26,}?) /g,'$1|').split('|').map((t,k)=>'<tspan x="'+(b[1]+(i===1?125:75))+'" dy="'+(k?13:0)+'">'+t+'</tspan>').join('')+'</text>').join('')+'<text x="380" y="195" text-anchor="middle" font-size="12" fill="var(--mut)">pre-train on unlabeled audio → fine-tune with CTC head on small labelled set</text></svg></div>'
 +tbl(['Item','Fact'],[['Masking','sample start frames with p = 0.065, mask M = 10 consecutive frames → ≈ 49 % of frames masked'],['Targets','Gumbel-softmax product quantiser (codebooks) of the CNN features'],['Loss','<b>contrastive</b>: identify the true quantised vector among distractors (K = 100) by cosine similarity + <b>diversity loss</b> (use all codebook entries) + small feature penalty'],['CNN','temporal strides 5·2·2·2·2·2·2 = 320 → 20 ms per frame, receptive field 25 ms'],['Pre-training data','960 h LibriSpeech or 53 k h LibriVox'],['10 min labels','WER ≈ 4.8 / 8.2 (test clean/other) with LM vs 5.2 / 8.6 for wav2vec 1 setups; full 960 h → 1.8 / 3.3'],['Fine-tune','add linear layer + <b>CTC</b>; freeze CNN']])
 +trap('Headline WER numbers differ between paper versions/LM settings — quote the pattern ("a few percent with only 10 minutes of labels") and the key numbers 49 % / p = 0.065 / M = 10 / 960 h 1.8 &amp; 3.3.')
 +tiles([['Why it works','predicting missing context forces phonetic representations'],['Family','wav2vec → wav2vec 2.0 → <b>HuBERT</b> (k-means clusters as targets) → <b>WavLM</b> (denoising, speaker) → w2v-BERT, XLS-R (128 languages)']]),null,'r');

S('Whisper 🔴','Weak supervision at scale: 680 000 hours of web audio.',
 tbl(['Item','Fact'],[['Data','<b>680 k h</b> (≈ 117 k h non-English in 96 languages, 125 k h X→English translation)'],['Architecture','plain encoder–decoder <b>Transformer</b> (AED)'],['Input','16 kHz, <b>30 s chunks</b>, <b>80-channel log-mel</b> (25 ms window, 10 ms hop), two conv layers, sinusoidal PE'],['Output','BPE tokens with <b>task tokens</b>: &lt;|startoftranscript|&gt; &lt;|lang|&gt; &lt;|transcribe/translate|&gt; &lt;|notimestamps|&gt;'],['Sizes','tiny 39 M · base 74 M · small 244 M · medium 769 M · large 1.55 B'],['Robustness','good zero-shot; not tuned to LibriSpeech so benchmark number slightly worse but far more robust'],['Weak spots','hallucination on silence/noise, repetition loops, long-form drift, timestamps, low-resource languages']])
 +flow(['audio 30 s','log-mel 80×3000','encoder','decoder: &lt;lang&gt; &lt;task&gt; text tokens'])
 +say('"Whisper shows that scale and diversity of weakly-supervised data can replace careful curation: a standard Transformer encoder–decoder trained multitask on 680 000 hours generalises zero-shot across languages and domains."'),null,'r');

S('Speech-LLMs and research directions','Where the field is heading.',
 tiles([['Speech-LLM','audio encoder (Whisper/wav2vec) → adapter/projector → LLM; e.g. SALMONN, Qwen-Audio, GPT-4o voice: ASR + understanding + dialogue in one model'],['Discrete audio tokens','codec tokens (EnCodec, SoundStream), semantic tokens (HuBERT) → speech language models, TTS'],['Low-resource','XLS-R, MMS (1 000+ languages), cross-lingual transfer'],['Streaming / on-device','RNN-T, chunk Conformer, quantisation'],['Robustness','noise, accents, far-field, multi-speaker (diarisation + overlapped ASR)'],['Beyond text','emotion, speaker, paralinguistics, speech translation, spoken QA'],['Risks','hallucination, privacy, deepfakes, bias across dialects']])
 +why('Exam answer: "The trend is one pre-trained speech encoder + task-specific heads or an LLM — representation learning from unlabeled/weakly labelled data replaces hand-engineered pipelines."'),null,'o');

S('Exercise 12 facts to know','Quick sheet from the practical.',
 tbl(['Topic','Fact'],[['Audio loading','16 kHz mono float32; resample if needed'],['CTC alignment','torchaudio forced_align / trellis; frame × hop → seconds'],['Collapse rule','merge repeats, drop blank'],['wav2vec2 inference','processor → logits → argmax → collapse → text'],['Augmentation','noise at SNR, RIR conv, speed ×1.5 → pitch ×1.5'],['SpecAugment','torchaudio FrequencyMasking / TimeMasking'],['WER','jiwer / Levenshtein on words']])
 +tiles([['Practice','EXAM_ALGORITHMS §28–33 (WER, forced alignment, CTC, beam search, SpecAugment, attention)']]),null,'o');

S('Summary of Chapter 12','',
 say('"ASR maps audio to words by maximising P(X|W)P(W). Classical systems chain HMM-GMM acoustic models, a lexicon and an n-gram LM in a WFST. Neural end-to-end systems — CTC, attention encoder-decoder, RNN-T — learn it directly; self-supervised models like wav2vec 2.0 and weakly-supervised ones like Whisper reduce labelled data needs. Evaluation is WER; robustness comes from augmentation such as SpecAugment."')
 +tbl(['Concept','One-liner'],[['Equation','argmax P(X|W)·P(W), plus λ'],['Forced alignment','Viterbi on known transcript; C(T−1,U−1) paths'],['CTC','blank + collapse; forward α sums paths'],['AED','attention decoder; no streaming'],['RNN-T','joint net; streaming'],['WER','(S+D+I)/N'],['wav2vec 2.0','mask 49 %, contrastive, 960 h → 1.8/3.3'],['Whisper','680 k h, 30 s, 80 log-mel, task tokens']]),null,'r');

S('Self-check','Chapter 12 in eight questions.',mcq([
 {q:'Why is P(X) dropped in the fundamental equation?',o:['it equals 1','it is constant over candidate W','it is unknown'],a:1,w:'argmax over W does not depend on it.'},
 {q:'How many monotonic alignments of T = 5 frames to U = 3 labels?',o:['6','10','3'],a:0,w:'C(T−1,U−1) = C(4,2) = 6.'},
 {q:'In CTC, "ll" in "hello" requires…',o:['two spaces','a blank between the two l','nothing'],a:1,w:'Without a blank the repeats merge.'},
 {q:'Which system is streaming-friendly AND has an internal LM?',o:['CTC','AED','RNN-T'],a:2,w:'RNN-T = CTC-like monotonic alignment + prediction network.'},
 {q:'Ref has 8 words; hyp has 1 sub, 1 del, 2 ins → WER?',o:['25 %','50 %','12.5 %'],a:1,w:'(1+1+2)/8 = 50 %.'},
 {q:'wav2vec 2.0 masks about…',o:['15 %','49 %','80 %'],a:1,w:'p = 0.065, M = 10.'},
 {q:'Whisper input window?',o:['10 s raw','30 s log-mel 80 channels','1 s MFCC'],a:1,w:'80-channel log-mel, 30 s chunks.'},
 {q:'Speed perturbation ×1.5 of a 440 Hz tone gives…',o:['440 Hz','660 Hz','293 Hz'],a:1,w:'All frequencies scale by 1.5.'}]),null,'g');
