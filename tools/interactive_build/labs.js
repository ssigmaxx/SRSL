/* helpers */
const num=s=>s.split(/[,\s]+/).filter(x=>x!=='').map(Number);
function tbl(rows,rc,cc,hl={},cls='grid'){let h='<table class="'+cls+'"><tr><td></td>'+cc.map(x=>'<td><b>'+x+'</b></td>').join('')+'</tr>';rows.forEach((r,i)=>{h+='<tr><td><b>'+rc[i]+'</b></td>'+r.map((v,j)=>'<td class="'+(hl[i+','+j]||'')+'">'+(v===Infinity?'∞':(Number.isInteger(v)?v:(+v).toFixed(3)))+'</td>').join('')+'</tr>'});return h+'</table>'}
function smax(a){const m=Math.max(...a),e=a.map(x=>Math.exp(x-m)),s=e.reduce((x,y)=>x+y,0);return e.map(x=>x/s)}
const fmt=M=>M.map(r=>r.map(v=>(+v).toFixed(3)).join('  ')).join('\n');
/* DTW */
function labDTW(){const a=num($('#da').value),b=num($('#db').value),w=+$('#dw').value;const n=a.length,m=b.length;
 const D=Array.from({length:n+1},()=>Array(m+1).fill(Infinity));D[0][0]=0;
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){if(w>0&&Math.abs(i-j)>w)continue;D[i][j]=Math.abs(a[i-1]-b[j-1])+Math.min(D[i-1][j],D[i][j-1],D[i-1][j-1])}
 const hl={};let i=n,j=m;const path=[];
 if(D[n][m]<Infinity){while(i>0&&j>0){hl[i+','+j]='p';path.push([i,j]);const c=[[D[i-1][j-1],i-1,j-1],[D[i-1][j],i-1,j],[D[i][j-1],i,j-1]].sort((x,y)=>x[0]-y[0])[0];i=c[1];j=c[2]}}
 $('#dout').innerHTML=tbl(D,['ε',...a],['ε',...b],hl)+'<p><b>DTW distance = '+(D[n][m]===Infinity?'∞ (band too narrow)':D[n][m])+'</b> &nbsp; path (i,j): '+path.reverse().map(p=>'('+p+')').join('→')+'</p><p class="hint">cell = |aᵢ−bⱼ| + min(up, left, diagonal). Yellow = one optimal backtrace (ties possible).</p>'}
/* Levenshtein */
function labLev(){const s=$('#ls').value,t=$('#lt').value;const D=Array.from({length:s.length+1},(_,i)=>Array.from({length:t.length+1},(_,j)=>i?(j?0:i):j));
 for(let i=1;i<=s.length;i++)for(let j=1;j<=t.length;j++)D[i][j]=Math.min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(s[i-1]!==t[j-1]?1:0));
 let i=s.length,j=t.length;const hl={},ops=[];hl[i+','+j]='p';
 while(i>0||j>0){if(i>0&&j>0&&D[i][j]===D[i-1][j-1]+(s[i-1]!==t[j-1]?1:0)){ops.push(s[i-1]===t[j-1]?'match '+s[i-1]:'sub '+s[i-1]+'→'+t[j-1]);i--;j--}else if(i>0&&D[i][j]===D[i-1][j]+1){ops.push('delete '+s[i-1]);i--}else{ops.push('insert '+t[j-1]);j--}hl[i+','+j]='p'}
 $('#lout').innerHTML=tbl(D,['ε',...s],['ε',...t],hl)+'<p><b>Edit distance = '+D[s.length][t.length]+'</b><br>ops: '+ops.reverse().join(', ')+'</p>'}
/* Viterbi */
function labVit(){const pi=num($('#vpi').value),A=$('#vA').value.trim().split('\n').map(num),B=$('#vB').value.trim().split('\n').map(num),o=num($('#vo').value);const S=pi.length,T=o.length;
 const phi=[],bp=[];phi[0]=pi.map((p,j)=>p*B[j][o[0]]);bp[0]=Array(S).fill(-1);
 for(let t=1;t<T;t++){phi[t]=[];bp[t]=[];for(let j=0;j<S;j++){let best=-1,bi=0;for(let i=0;i<S;i++){const v=phi[t-1][i]*A[i][j];if(v>best){best=v;bi=i}}phi[t][j]=best*B[j][o[t]];bp[t][j]=bi}}
 let q=phi[T-1].indexOf(Math.max(...phi[T-1]));const seq=[q];for(let t=T-1;t>0;t--){q=bp[t][q];seq.push(q)}seq.reverse();
 const names=pi.map((_,i)=>'S'+i);
 let h='<table class="grid"><tr><td></td>'+o.map((x,t)=>'<td><b>t='+(t+1)+'<br>o='+x+'</b></td>').join('')+'</tr>';
 for(let j=0;j<S;j++)h+='<tr><td><b>'+names[j]+'</b></td>'+phi.map((r,t)=>'<td class="'+(seq[t]===j?'p':'')+'" style="width:90px">'+r[j].toPrecision(4)+(t?'<br><small>←S'+bp[t][j]+'</small>':'')+'</td>').join('')+'</tr>';
 $('#vout').innerHTML=h+'</table><p><b>Best state path: '+seq.map(s=>'S'+s).join(' → ')+'</b> &nbsp; P* = '+Math.max(...phi[T-1]).toPrecision(4)+'</p><p class="hint">φ_t(j)=max_i φ_{t-1}(i)·a_ij · b_j(o_t); "←Sk" is the backpointer.</p>'}
/* Attention */
function labAtt(){const P=s=>s.trim().split('\n').map(num);const Q=P($('#aq').value),K=P($('#ak').value),V=P($('#av').value);const dk=K[0].length,sc=$('#asc').checked,cz=$('#acz').checked;
 const S=Q.map((q,i)=>K.map((k,j)=>{let d=0;q.forEach((x,l)=>d+=x*k[l]);d=sc?d/Math.sqrt(dk):d;return(cz&&j>i)?-Infinity:d}));
 const W=S.map(smax),O=W.map(w=>V[0].map((_,c)=>w.reduce((s,x,j)=>s+x*V[j][c],0)));
 const heat=(M,rn,cn)=>{let h='<table class="grid"><tr><td></td>'+cn.map(x=>'<td><b>'+x+'</b></td>').join('')+'</tr>';M.forEach((r,i)=>{h+='<tr><td><b>'+rn[i]+'</b></td>'+r.map(v=>'<td style="background:rgba(11,87,208,'+(isFinite(v)?Math.min(1,v):0)*.6+');width:70px">'+(v===-Infinity?'−∞':v.toFixed(3))+'</td>').join('')+'</tr>'});return h+'</table>'};
 $('#aout').innerHTML='<b>scores = QKᵀ'+(sc?' / √'+dk+' = ÷'+Math.sqrt(dk).toFixed(3):' (unscaled)')+'</b>'+heat(S,Q.map((_,i)=>'q'+(i+1)),K.map((_,i)=>'k'+(i+1)))+'<b>weights = row-softmax</b>'+heat(W,Q.map((_,i)=>'q'+(i+1)),K.map((_,i)=>'k'+(i+1)))+'<b>output = weights · V</b><pre>'+fmt(O)+'</pre>'}
/* BPE */
let bpeState=null;
function bpeInit(){const w={};$('#bin').value.trim().split('\n').forEach(l=>{const[x,f]=l.trim().split(/\s+/);if(x)w[x]=(+f||1)});bpeState={words:Object.entries(w).map(([s,f])=>[s.split(''),f]),rules:[]};bpeShow()}
function bpePairs(){const c={};bpeState.words.forEach(([s,f])=>{for(let i=0;i<s.length-1;i++){const k=s[i]+'\u0001'+s[i+1];c[k]=(c[k]||0)+f}});return c}
function bpeShow(msg=''){const c=bpePairs();const es=Object.entries(c).sort((a,b)=>b[1]-a[1]);
 $('#bout').innerHTML='<p><b>Corpus:</b> '+bpeState.words.map(([s,f])=>'<code>'+s.join(' ')+'</code>×'+f).join(' &nbsp; ')+'</p><p><b>Pair counts:</b> '+(es.map(([k,v])=>'('+k.replace('\u0001',',')+')='+v).join(' &nbsp; ')||'none left')+'</p><p><b>Merge rules so far:</b> '+(bpeState.rules.map((r,i)=>(i+1)+'. '+r.join('+')).join(' &nbsp; ')||'—')+'</p><p class="ok">'+msg+'</p>'}
function bpeStep(){if(!bpeState)bpeInit();const es=Object.entries(bpePairs()).sort((a,b)=>b[1]-a[1]);if(!es.length){bpeShow('No more pairs.');return}
 const[k,v]=es[0];const[x,y]=k.split('\u0001');bpeState.rules.push([x,y]);
 bpeState.words=bpeState.words.map(([s,f])=>{const o=[];for(let i=0;i<s.length;i++){if(i<s.length-1&&s[i]===x&&s[i+1]===y){o.push(x+y);i++}else o.push(s[i])}return[o,f]});
 bpeShow('Merged ('+x+','+y+') → "'+x+y+'" (count '+v+')')}
function bpeEnc(){if(!bpeState)return;let s=$('#benc').value.split('');bpeState.rules.forEach(([x,y])=>{const o=[];for(let i=0;i<s.length;i++){if(i<s.length-1&&s[i]===x&&s[i+1]===y){o.push(x+y);i++}else o.push(s[i])}s=o});$('#bencout').textContent='tokens: ['+s.join(', ')+']'}
/* CTC */
const collapse=s=>{let o='',p=null;for(const c of s){if(c!==p&&c!=='-')o+=c;p=c}return o};
function labCTC(){const s=$('#cs').value;$('#cco').innerHTML='B("'+s+'") = <b>"'+collapse(s)+'"</b>';
 const y=$('#cy').value,T=+$('#ct').value,al=[...new Set(y.split('').concat('-'))];let cnt=0;const ex=[];
 if(Math.pow(al.length,T)<2e6){(function rec(p){if(p.length===T){if(collapse(p)===y){cnt++;if(ex.length<12)ex.push(p)}return}al.forEach(c=>rec(p+c))})('');
 $('#cco2').innerHTML='Valid alignments of <b>"'+y+'"</b> in T='+T+' frames (alphabet '+al.join('')+', "-"=blank): <b>'+cnt+'</b><br><code>'+ex.join('  ')+(cnt>12?' …':'')+'</code>'}else $('#cco2').textContent='too large — lower T'}
/* memory */
function labMem(){const P=+$('#mp').value*1e9,Q=+$('#mq').value,ov=+$('#mo').value,gpu=+$('#mg').value;const w=P*Q/8,wo=w*ov;
 const L=+$('#ml').value,kv=+$('#mk').value,dh=+$('#md').value,seq=+$('#ms').value,bs=+$('#mb').value;const kvb=2*L*kv*dh*seq*bs*(Q>=16?2:Q/8);
 const tr=P*16,tr2=P*20;const r=+$('#mr').value,dm=+$('#mdm').value,nm=+$('#mn').value;const lp=nm*2*dm*r;
 const G=x=>(x/1e9).toFixed(2)+' GB ('+(x/1024**3).toFixed(2)+' GiB)';
 $('#mout').innerHTML='<table><tr><td>Weights (P·Q/8)</td><td><b>'+G(w)+'</b></td></tr><tr><td>× overhead '+ov+'</td><td><b>'+G(wo)+'</b></td></tr><tr><td>KV-cache (fp16 above 8-bit)</td><td><b>'+G(kvb)+'</b></td></tr><tr><td>Inference total ≈ weights·'+ov+' + KV</td><td><b>'+G(wo+kvb)+'</b> → '+(wo+kvb<=gpu*1e9?'<span class=ok>fits</span>':'<span class=bad>does NOT fit</span>')+' in '+gpu+' GB</td></tr><tr><td>Full fine-tune (Adam, 16–20 B/param)</td><td><b>'+G(tr)+' – '+G(tr2)+'</b> → '+(tr<=gpu*1e9?'<span class=ok>fits</span>':'<span class=bad>does NOT fit</span>')+'</td></tr><tr><td>LoRA: '+nm+' matrices, d='+dm+', r='+r+'</td><td><b>'+lp.toLocaleString()+' trainable params</b> ('+(100*lp/P).toFixed(3)+'% of model); LoRA fine-tune ≈ '+G(w+lp*16+0.15*w)+' (weights + adapters + rough activations)</td></tr></table>'}
/* Nyquist */
function labNy(){const fs=+$('#nfs').value,f=+$('#nf').value;const k=Math.round(f/fs),al=Math.abs(f-k*fs);$('#nout').innerHTML=f<=fs/2?'<span class=ok>f ≤ fs/2 = '+fs/2+' Hz → sampled correctly.</span>':'<span class=bad>f > fs/2 → aliasing! Appears as |'+f+' − '+k+'·'+fs+'| = <b>'+al+' Hz</b>.</span>'}
/* WER */
function labWER(){const r=$('#wr').value.trim().split(/\s+/),h=$('#wh').value.trim().split(/\s+/);const D=Array.from({length:r.length+1},(_,i)=>Array.from({length:h.length+1},(_,j)=>i?(j?0:i):j));
 for(let i=1;i<=r.length;i++)for(let j=1;j<=h.length;j++)D[i][j]=Math.min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(r[i-1]!==h[j-1]?1:0));
 let i=r.length,j=h.length,S=0,De=0,I=0;while(i>0||j>0){if(i>0&&j>0&&D[i][j]===D[i-1][j-1]+(r[i-1]!==h[j-1]?1:0)){if(r[i-1]!==h[j-1])S++;i--;j--}else if(i>0&&D[i][j]===D[i-1][j]+1){De++;i--}else{I++;j--}}
 $('#wout').innerHTML='S='+S+' D='+De+' I='+I+' N='+r.length+' → <b>WER = '+((S+De+I)/r.length*100).toFixed(1)+'%</b>'}
/* Spectrogram */
const SR=16000;let sig=null,spec=null;
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
 for(let l=2;l<=n;l<<=1){const a=-2*Math.PI/l;for(let i=0;i<n;i+=l)for(let k=0;k<l/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),u=i+k,v=i+k+l/2,tr=re[v]*c-im[v]*s,ti=re[v]*s+im[v]*c;re[v]=re[u]-tr;im[v]=im[u]-ti;re[u]+=tr;im[u]+=ti}}}
function synth(type,f0){const T=type==='dtmf'?1.6:type==='sweep'?1.5:1.6,N=Math.floor(T*SR),x=new Float32Array(N);let ph=0;const rnd=()=>Math.random()*2-1;
 const voiced=(t0,t1,F0a,F0b,F)=>{for(let n=Math.floor(t0*SR);n<Math.floor(t1*SR)&&n<N;n++){const u=(n/SR-t0)/(t1-t0),f=F0a+(F0b-F0a)*u;ph+=f/SR;const env=Math.sin(Math.PI*Math.min(1,u*1.0));let s=0;for(let h=1;h*f<7500;h++){const hf=h*f;let g=0;F.forEach(([c,bw,a])=>g+=a*Math.exp(-(((hf-c)/bw)**2)));s+=g/h**.7*Math.sin(2*Math.PI*h*ph)}x[n]+=0.25*env*s}};
 const noise=(t0,t1,hp,amp)=>{let p=0;for(let n=Math.floor(t0*SR);n<Math.floor(t1*SR)&&n<N;n++){const u=(n/SR-t0)/(t1-t0),e=Math.sin(Math.PI*u),r=rnd();let y=r;if(hp)y=r-p*0.95;p=r;x[n]+=amp*e*y}};
 if(type==='speech'){voiced(.05,.45,f0,f0*.9,[[700,150,1],[1200,200,.7],[2600,300,.3]]);noise(.5,.8,true,.3);x.fill(0,Math.floor(.82*SR),Math.floor(.9*SR));for(let n=Math.floor(.9*SR);n<Math.floor(.915*SR);n++)x[n]=.5*rnd()*Math.exp(-(n-.9*SR)/60);voiced(.95,1.5,f0*.9,f0*1.3,[[280,70,1],[2300,250,.9],[3000,300,.3]])}
 else if(type==='a'){voiced(.1,1.5,f0,f0,[[700,150,1],[1200,200,.7],[2600,300,.3]])}
 else if(type==='i'){voiced(.1,1.5,f0,f0*1.4,[[280,70,1],[2300,250,.9],[3000,300,.3]])}
 else if(type==='s'){noise(.1,1.5,true,.4)}
 else if(type==='dtmf'){const seq=[[697,1209],[770,1336],[852,1477],[941,1336]];seq.forEach((p,k)=>{for(let n=Math.floor((.05+k*.4)*SR);n<Math.floor((.3+k*.4)*SR);n++)x[n]=.3*(Math.sin(2*Math.PI*p[0]*n/SR)+Math.sin(2*Math.PI*p[1]*n/SR))})}
 else if(type==='sweep'){let p=0;for(let n=0;n<N;n++){const f=200+7000*n/N;p+=f/SR;x[n]=.4*Math.sin(2*Math.PI*p)}}
 else if(type==='clap'){[.3,.7,1.1].forEach(t=>{for(let n=Math.floor(t*SR);n<Math.floor((t+.02)*SR);n++)x[n]=rnd()*Math.exp(-(n-t*SR)/80)});}
 return x}
function labSpec(){const type=$('#st').value,f0=+$('#sf').value,wms=+$('#sw').value,mel=$('#smel').checked;sig=synth(type,f0);
 const Nw=Math.floor(wms*SR/1000);let nf=1;while(nf<Nw)nf<<=1;nf=Math.max(nf,256);const hop=Math.floor(SR*.005),fr=Math.floor((sig.length-Nw)/hop);
 const cv=$('#scv'),ctx=cv.getContext('2d');cv.width=fr;const H=cv.height=256;const img=ctx.createImageData(fr,H);const bins=nf/2;const mags=[];let mx=-1e9;
 for(let f=0;f<fr;f++){const re=new Float64Array(nf),im=new Float64Array(nf);for(let n=0;n<Nw;n++)re[n]=sig[f*hop+n]*(0.5-0.5*Math.cos(2*Math.PI*n/(Nw-1)));fft(re,im);const m=new Float64Array(bins);for(let k=0;k<bins;k++){m[k]=10*Math.log10(re[k]**2+im[k]**2+1e-9);mx=Math.max(mx,m[k])}mags.push(m)}
 const melf=h=>2595*Math.log10(1+h/700),imel=m=>700*(10**(m/2595)-1);
 let aug=$('#saug').checked;let fm=null,tm=null;if(aug){const fw=30+Math.floor(Math.random()*25),f0b=Math.floor(Math.random()*(H-fw));fm=[f0b,f0b+fw];const tw=Math.floor(fr*(.06+Math.random()*.08)),t0=Math.floor(Math.random()*(fr-tw));tm=[t0,t0+tw]}
 for(let f=0;f<fr;f++)for(let y=0;y<H;y++){const frac=1-y/(H-1);const hz=mel?imel(frac*melf(SR/2)):frac*SR/2;const k=Math.min(bins-1,Math.floor(hz/(SR/2)*bins));let v=(mags[f][k]-(mx-80))/80;v=Math.max(0,Math.min(1,v));
  let masked=aug&&((y>=fm[0]&&y<fm[1])||(f>=tm[0]&&f<tm[1]));if(masked)v=0.12;
  const i=4*(y*fr+f);const c=heatc(v);img.data[i]=c[0];img.data[i+1]=c[1];img.data[i+2]=c[2];img.data[i+3]=255}
 ctx.putImageData(img,0,0);cv.style.width='100%';cv.style.height='320px';
 $('#sinfo').innerHTML='window = '+wms+' ms ('+(wms<10?'<b>wideband</b>: good time resolution, formants & pitch pulses':'<b>narrowband</b>: good frequency resolution, harmonics resolved')+'); Δf ≈ '+(SR/Math.max(Nw,1)).toFixed(0)+' Hz; y-axis '+(mel?'mel':'linear')+' 0–8 kHz'+(aug?'; <b>SpecAugment</b>: 1 frequency mask (horizontal band) + 1 time mask (vertical band)':'')}
function heatc(v){const s=[[0,0,4],[60,10,110],[160,40,100],[230,90,50],[250,200,60],[252,255,200]];const p=v*(s.length-1),i=Math.min(s.length-2,Math.floor(p)),u=p-i;return s[i].map((a,k)=>a+(s[i+1][k]-a)*u)}
let actx=null;function playSig(){if(!sig)labSpec();actx=actx||new(window.AudioContext||window.webkitAudioContext)();const b=actx.createBuffer(1,sig.length,SR);b.getChannelData(0).set(sig);const s=actx.createBufferSource();s.buffer=b;s.connect(actx.destination);s.start()}
