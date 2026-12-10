const FS=8000;
function synthVoice(dur=1.2,f0a=115,f0b=150){const N=Math.floor(FS*dur),x=new Float32Array(N);let ph=0,seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647-.5};let prev=0;
 for(let n=0;n<N;n++){const t=n/FS;let v=0;
  if(t>=.08&&t<.58){const u=(t-.08)/.5,f0=f0a+(f0b-f0a)*u,F1=700-420*u,F2=1250+950*u,F3=2800;ph+=2*Math.PI*f0/FS;const env=Math.min(1,(t-.08)/.03)*Math.min(1,(.58-t)/.03);
   for(let k=1;k*f0<3800;k++){const fk=k*f0;const g=Math.exp(-Math.pow((fk-F1)/110,2))+.7*Math.exp(-Math.pow((fk-F2)/150,2))+.35*Math.exp(-Math.pow((fk-F3)/200,2))+.02;v+=env*g/Math.pow(k,.6)*Math.sin(k*ph)}v*=.5}
  else if(t>=.63&&t<.645)v=rnd()*3;
  else if(t>=.72&&t<.78){const u=(t-.72)/.06,f0=140,F1=500,F2=1500;ph+=2*Math.PI*f0/FS;for(let k=1;k*f0<3800;k++){const fk=k*f0;v+=u*(Math.exp(-Math.pow((fk-F1)/120,2))+.6*Math.exp(-Math.pow((fk-F2)/150,2)))/k*Math.sin(k*ph)}v*=.45}
  else if(t>=.86&&t<1.06){const r=rnd();v=(r-prev)*1.4;prev=r}
  x[n]=v+rnd()*.004}
 return x}
function stft(x,win,hop,nF=100,fmax=FS/2){const w=Array.from({length:win},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/(win-1)));const fr=Math.floor((x.length-win)/hop)+1;const C=[],Sn=[];
 for(let r=0;r<nF;r++){const f=r*fmax/nF;C.push(Float32Array.from({length:win},(_,n)=>Math.cos(2*Math.PI*f*n/FS)*w[n]));Sn.push(Float32Array.from({length:win},(_,n)=>Math.sin(2*Math.PI*f*n/FS)*w[n]))}
 const M=[];for(let t=0;t<fr;t++){const o=t*hop,row=new Float32Array(nF);for(let r=0;r<nF;r++){let a=0,b=0;const c=C[r],s=Sn[r];for(let n=0;n<win;n++){const v=x[o+n];a+=v*c[n];b+=v*s[n]}row[r]=20*Math.log10(Math.hypot(a,b)+1e-6)}M.push(row)}return M}
function drawSpec(cv,M,range=65){const T=M.length,F=M[0].length;cv.width=T;cv.height=F;const ctx=cv.getContext('2d'),img=ctx.createImageData(T,F);let mx=-1e9;M.forEach(r=>r.forEach(v=>{if(v>mx)mx=v}));
 for(let t=0;t<T;t++)for(let r=0;r<F;r++){const u=Math.max(0,Math.min(1,(M[t][r]-(mx-range))/range)),i=((F-1-r)*T+t)*4;const g=Math.round(255*(1-u));img.data[i]=g;img.data[i+1]=Math.round(g*.93);img.data[i+2]=Math.round(g*.85+30*u);img.data[i+3]=255}
 ctx.putImageData(img,0,0)}
function specBox(id,w=760,h=240){return '<div style="position:relative"><canvas id="'+id+'" style="width:100%;max-width:'+w+'px;height:'+h+'px;image-rendering:auto;border:1px solid var(--bd);border-radius:8px;background:#fff"></canvas></div>'}

