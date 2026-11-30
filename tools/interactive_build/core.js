const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
/* theme */
function setTheme(t){document.documentElement.dataset.t=t;store.set('theme',t)}
setTheme(store.get('theme',matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'));
$('#theme').onclick=()=>setTheme(document.documentElement.dataset.t==='dark'?'light':'dark');
/* tabs */
function tab(n){$$('.pane').forEach(p=>p.classList.toggle('on',p.id===n));$$('.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.t===n));$('nav').style.visibility=n==='guide'?'visible':'hidden';scrollTo(0,0);store.set('tab',n)}
$$('.tabs button').forEach(b=>b.onclick=()=>tab(b.dataset.t));
/* guide structure */
const g=$('#guide');const tocEl=$('nav');let secs=[];
(function(){
 const kids=[...g.children];g.innerHTML='';let cur=null,det=null,ci=0;
 kids.forEach(k=>{
  if(k.tagName==='H1'){k.id='c'+(++ci);g.append(k);cur=k;det=null;const a=document.createElement('a');a.className='ch';a.href='#'+k.id;a.textContent=k.textContent.replace(/\s*(🔴|🟠|🟡|⚪).*/,'').slice(0,60);tocEl.append(a);}
  else if(k.tagName==='H2'){
   det=document.createElement('details');det.className='sec';const s=document.createElement('summary');
   const id='s'+secs.length;det.id=id;s.innerHTML=k.innerHTML+'<span class="dn"><label><input type="checkbox"> done</label></span>';
   const b=document.createElement('div');b.className='body';det.append(s,b);g.append(det);secs.push(det);
   const a=document.createElement('a');a.className='sub';a.href='#'+id;a.textContent=k.textContent.replace(/\s*(🔴|🟠|🟡|⚪).*/,'').slice(0,48);a.dataset.id=id;tocEl.append(a);
  } else (det?det.querySelector('.body'):g).append(k);
 });
 const done=store.get('done',{});
 secs.forEach(d=>{const cb=$('input',d);cb.checked=!!done[d.id];cb.onclick=e=>{e.stopPropagation()};cb.parentNode.onclick=e=>e.stopPropagation();
  cb.onchange=()=>{done[d.id]=cb.checked;store.set('done',done);upd()};
  d.dataset.imp=(d.querySelector('summary').textContent.match(/🔴|🟠|🟡|⚪/)||[''])[0]});
 function upd(){const n=secs.filter(d=>$('input',d).checked).length;$('#prog i').style.width=(100*n/secs.length)+'%';$('#pt').textContent=n+'/'+secs.length;
  $$('nav a.sub').forEach(a=>a.classList.toggle('done',!!done[a.dataset.id]))}
 upd();
})();
/* open on hash */
function openHash(){const h=location.hash.slice(1);if(!h)return;const e=document.getElementById(h);if(e&&e.tagName==='DETAILS'){e.open=true;tab('guide');e.scrollIntoView()}}
addEventListener('hashchange',openHash);
$('#exp').onclick=()=>secs.forEach(d=>d.open=true);$('#col').onclick=()=>secs.forEach(d=>d.open=false);
/* filters + search */
let imp='all';
$$('.chip[data-f]').forEach(c=>c.onclick=()=>{imp=c.dataset.f;$$('.chip[data-f]').forEach(x=>x.classList.toggle('on',x===c));filt()});
$('#q').oninput=filt;
function unmark(r){$$('mark',r).forEach(m=>m.replaceWith(document.createTextNode(m.textContent)));r.normalize()}
function mark(r,q){const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);const hits=[];let n;while(n=w.nextNode()){if(n.parentNode.closest('mark,script,style'))continue;if(n.nodeValue.toLowerCase().includes(q))hits.push(n)}
 hits.slice(0,60).forEach(n=>{const i=n.nodeValue.toLowerCase().indexOf(q);const m=document.createElement('mark');const t=n.splitText(i);t.splitText(q.length);m.textContent=t.nodeValue;t.replaceWith(m)})}
function filt(){const q=$('#q').value.trim().toLowerCase();let c=0;
 unmark(g);
 secs.forEach(d=>{let show=true;if(imp!=='all')show=d.dataset.imp===imp||(imp==='🔴'&&false);
  if(show&&q.length>1){show=d.textContent.toLowerCase().includes(q);if(show){d.open=true;mark(d,q)}}
  d.style.display=show?'':'none';if(show)c++});
 $('#cnt').textContent=(q||imp!=='all')?c+' sections':''}
document.addEventListener('keydown',e=>{if(e.key==='/'&&!/input|textarea/i.test(e.target.tagName)){e.preventDefault();tab('guide');$('#q').focus()}});
