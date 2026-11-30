/* Flashcards */
let deck=[],fi=0,flip=false,known=store.get('known',{});
function fcInit(){const h=$$('#guide h3').find(x=>x.textContent.includes('flash cards'));if(!h)return;let t=h.nextElementSibling;while(t&&t.tagName!=='TABLE')t=t.nextElementSibling;if(!t)return;
 deck=$$('tr',t).slice(1).map(r=>{const c=$$('td',r);return{q:c[0].innerHTML,a:c[1].innerHTML,id:c[0].textContent}});fcShow()}
function fcShow(){if(!deck.length)return;const pool=deck.filter(d=>$('#fcu').checked?!known[d.id]:true);if(!pool.length){$('#fcc').innerHTML='🎉 All cards known!';$('#fcn').textContent='';return}
 const d=pool[fi%pool.length];$('#fcc').className=flip?'a':'';$('#fcc').innerHTML=flip?'<div><small class=hint>ANSWER</small><br>'+d.a+'</div>':'<div><small class=hint>QUESTION</small><br>'+d.q+'</div>';
 $('#fcn').textContent=(fi%pool.length+1)+' / '+pool.length+'  ·  known '+Object.keys(known).filter(k=>known[k]).length+'/'+deck.length;fcShow.cur=d}
$('#fcc').onclick=()=>{flip=!flip;fcShow()};
$('#fcgot').onclick=()=>{known[fcShow.cur.id]=true;store.set('known',known);flip=false;fcShow()};
$('#fcagain').onclick=()=>{fi++;flip=false;fcShow()};
$('#fcshuf').onclick=()=>{deck.sort(()=>Math.random()-.5);fi=0;flip=false;fcShow()};
$('#fcreset').onclick=()=>{known={};store.set('known',known);fi=0;fcShow()};
$('#fcu').onchange=()=>{fi=0;fcShow()};
document.addEventListener('keydown',e=>{if($('#cards').classList.contains('on')&&!/input|textarea/i.test(e.target.tagName)){if(e.key===' '){e.preventDefault();flip=!flip;fcShow()}if(e.key==='ArrowRight'){fi++;flip=false;fcShow()}if(e.key==='Enter')$('#fcgot').click()}});
/* Quiz */
const QZ=[
["Which DTW value results for 3,2,4,2,2 vs 2,3,4,3 (cost |a−b|)?",["3","4","5","6"],1,"The bottom-right cell of the cost matrix is 4 (several optimal paths)."],
["Hamming vs Levenshtein for equal-length strings:",["edit ≥ Hamming","edit ≤ Hamming","always equal","unrelated"],1,"Substitutions alone are one possible edit script, so edit distance ≤ Hamming."],
["Viterbi time complexity for S states and T steps:",["O(T·S)","O(T·S²)","O(S^T)","O(T²)"],1,"For each of T steps and S states look at S predecessors."],
["Why is the dot product divided by √d_k?",["to make it faster","its variance grows with d_k and saturates softmax (vanishing gradients)","to normalise values","to enable masking"],1,"Var(q·k)=d_k → large logits → near one-hot softmax → tiny gradients."],
["Where is the causal mask used?",["encoder self-attention","decoder self-attention","cross-attention","FFN"],1,"Only decoder self-attention (no peeking at future tokens)."],
["BERT masks how many tokens in pre-training?",["5 %","15 %","30 %","49 %"],1,"15 % (80 % [MASK], 10 % random, 10 % unchanged). wav2vec 2.0 masks ≈49 % of frames."],
["First BPE merge for (4 ah),(10 ha),(3 aha)?",["a+h","h+a → ha","aha","ah+a"],1,"(h,a)=10+3=13 beats (a,h)=4+3=7."],
["Which is NOT a LLaMA change over the original Transformer?",["RoPE","SwiGLU","RMSNorm pre-norm","Sinusoidal absolute positions + post-LN"],3,"LLaMA replaced those with RoPE, SwiGLU and RMSNorm pre-norm (+GQA in large LLaMA-2)."],
["LoRA trains…",["all weights","only a low-rank update ΔW=(α/r)BA with W₀ frozen","only the embeddings","only the last layer"],1,"B is zero-initialised so training starts at the pretrained model."],
["7 B parameters at FP16 need roughly (weights only):",["3.5 GB","7 GB","14 GB","28 GB"],2,"7e9 × 2 bytes = 14 GB."],
["Does a 4 B FP32 model fit a 16 GB GPU for inference?",["Yes, exactly 16 GB","No – overhead/KV-cache push it above 16 GB","Yes, with 1.2 overhead","Only with Adam"],1,"16 GB weights alone; ×1.2 ≈ 19.2 GB."],
["Best first answer to 'LLM knowledge cutoff Dec 2023, keep it current':",["retrain from scratch","RAG / tools with fresh sources","bigger context only","lower temperature"],1,"RAG + web-search tools; fine-tune only for behaviour/style."],
["Full fine-tuning a 7 B model with Adam needs about:",["14 GB","28 GB","112–140 GB","1 TB"],2,"16–20 bytes/parameter."],
["In a spectrogram, narrowband (long window) shows…",["formant bands & pulses","harmonics as horizontal lines","only noise","nothing"],1,"Long window → good frequency resolution; wideband shows glottal pulses/formants."],
["A horizontal AND vertical solid rectangle in a log-mel spectrogram indicates…",["reverberation","SpecAugment masks","clipping","aliasing"],1,"Frequency masking = horizontal band, time masking = vertical band."],
["What does CTC's blank token allow?",["speed up decoding","separating doubled letters and absorbing silence","language modelling","streaming"],1,"'l ε l' → 'll'; without blank 'l l' collapses to 'l'."],
["Which ASR paradigm streams natively and has an internal LM?",["CTC","AED (LAS/Whisper)","RNN-T","HMM-GMM"],2,"RNN-T: prediction network = internal LM, frame-synchronous."],
["Forced alignment was used in classical training because…",["CTC requires it","HMM-GMM/hybrid DNN needed frame-level state labels","it replaces the LM","it computes WER"],1,"Bootstrapped EM and frame targets for hybrid DNN-HMM."],
["WER can exceed 100 % when…",["never","many insertions","many deletions","numbers are used"],1,"WER=(S+D+I)/N, insertions are not bounded by N."],
["DTMF key '5' consists of:",["770 + 1336 Hz","697 + 1209 Hz","852 + 1477 Hz","941 + 1336 Hz"],0,"Row 770 Hz, column 1336 Hz."],
["Aliasing: 6 kHz tone sampled at 8 kHz appears at:",["6 kHz","4 kHz","2 kHz","1 kHz"],2,"|6 − 8| = 2 kHz."],
["MoE: Mixtral 8×7B memory vs compute?",["memory of 13 B, compute of 47 B","memory of ~47 B, compute of ~13 B","both 47 B","both 13 B"],1,"All experts must be loaded; only top-2 are active per token."],
["Trick to distinguish stemming from lemmatisation:",["stem always a real word","lemma uses dictionary+POS (went→go); stem may be non-word (flies→fli)","identical","stems need parsing"],1,""],
["Perplexity of a uniform model over V words:",["1","V","log V","V²"],1,"Branching factor V."]];
let qi=0,qs=0,qo=[];
function qzStart(){qo=QZ.map((_,i)=>i).sort(()=>Math.random()-.5);qi=0;qs=0;qzShow()}
function qzShow(){const el=$('#qzb');if(qi>=qo.length){el.innerHTML='<h3>Score: '+qs+' / '+qo.length+'</h3><p>'+(qs/qo.length>.85?'🏆 Exam-ready on this set — now do the mock exams out loud.':'Review the 🔴 sections you missed and retry.')+'</p>';return}
 const [q,o,c,e]=QZ[qo[qi]];el.innerHTML='<p class=hint>Question '+(qi+1)+' / '+qo.length+' · score '+qs+'</p><h3>'+q+'</h3>'+o.map((x,i)=>'<button class=opt data-i='+i+'>'+x+'</button>').join('')+'<p id=qe></p>';
 $$('.opt',el).forEach(b=>b.onclick=()=>{if(b.dataset.done)return;const i=+b.dataset.i;$$('.opt',el).forEach(x=>x.dataset.done=1);b.classList.add(i===c?'c':'w');$$('.opt',el)[c].classList.add('c');if(i===c)qs++;$('#qe').innerHTML=(i===c?'<b class=ok>Correct.</b> ':'<b class=bad>Not quite.</b> ')+e+'<br><br><button class="btn pri" id=qn>Next →</button>';$('#qn').onclick=()=>{qi++;qzShow()}})}
$('#qzs').onclick=qzStart;
/* init labs */
const bind=(ids,fn)=>ids.split(' ').forEach(i=>{const e=document.getElementById(i);e.addEventListener('input',fn);e.addEventListener('change',fn)});
bind('da db dw',labDTW);bind('ls lt',labLev);bind('vpi vA vB vo',labVit);bind('aq ak av asc acz',labAtt);bind('cs cy ct',labCTC);bind('mp mq mo mg ml mk md ms mb mr mdm mn',labMem);bind('nfs nf',labNy);bind('wr wh',labWER);bind('st sf sw smel saug',labSpec);
$('#bgo').onclick=bpeInit;$('#bstep').onclick=bpeStep;$('#benc').oninput=bpeEnc;$('#bencb').onclick=bpeEnc;$('#splay').onclick=playSig;$('#sre').onclick=labSpec;
[labDTW,labLev,labVit,labAtt,labCTC,labMem,labNy,labWER,labSpec,bpeInit,fcInit,qzStart].forEach(f=>{try{f()}catch(e){console.error(f.name,e)}});
tab(store.get('tab','home'));refreshAll();openHash();
