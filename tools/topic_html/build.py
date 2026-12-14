import re,json,html
src=open('../../EXAM_TOPIC_LIST.md',encoding='utf8').read().split('\n')
def inline(t):
    t=html.escape(t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
    t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t)
    return t
chs=[];cur=None;extra=[];ext=None;intro=[]
for l in src:
    m=re.match(r'^## (Ch \d+) — (.*)',l)
    if m:
        title=m.group(2);pr='r' if '🔴' in title else 'o' if '🟠' in title else 'y'
        title=re.sub(r'\s*[🔴🟠🟡]+.*$','',title).strip()
        cur={'id':m.group(1),'title':title,'pr':pr,'items':[]};chs.append(cur);ext=None;continue
    m=re.match(r'^## (.*)',l)
    if m and not l.startswith('## Ch'):
        cur=None;ext={'t':m.group(1),'l':[]};extra.append(ext);continue
    if cur is not None:
        m=re.match(r'^(\s*)- (.*)',l)
        if m: cur['items'].append({'lvl':1 if m.group(1) else 0,'h':inline(m.group(2)),'must':('🔴' in m.group(2)) or (cur['pr']=='r' and not m.group(1)),'calc':'🧮' in m.group(2)})
    elif ext is not None and l.strip() and l.strip()!='---': ext['l'].append(inline(l))
    elif cur is None and ext is None and l.startswith('**') : intro.append(inline(l))
data=json.dumps({'chs':chs,'extra':extra,'intro':intro},ensure_ascii=False)
page='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SRSL Exam Topic Checklist</title>
<style>
:root{--bg:#f6f7fb;--fg:#1b1f2a;--mut:#667;--card:#fff;--bd:#dfe3ee;--ac:#2f5fe3;--r:#d6342c;--o:#e08a00;--y:#b59a00;--ok:#1f9d55}
:root[data-t=dark]{--bg:#12151d;--fg:#e8ebf3;--mut:#9aa3b8;--card:#1b2030;--bd:#2c3348;--ac:#7aa2ff;--r:#ff6b63;--o:#ffb340;--y:#e6cf4a;--ok:#4cd488}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 system-ui,Segoe UI,Roboto,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--bd);padding:10px 16px;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
h1{font-size:17px;margin:0 8px 0 0}.bar{flex:1 1 160px;height:10px;background:var(--bd);border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;background:var(--ok);width:0}
button,input[type=search]{font:inherit;border:1px solid var(--bd);background:var(--card);color:var(--fg);border-radius:8px;padding:5px 10px}button{cursor:pointer}button.on{background:var(--ac);color:#fff;border-color:var(--ac)}
main{max-width:980px;margin:0 auto;padding:16px}.intro{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:12px 16px;margin-bottom:14px;color:var(--mut)}
.ch{background:var(--card);border:1px solid var(--bd);border-radius:12px;margin:12px 0;overflow:hidden}.ch>summary{cursor:pointer;padding:12px 16px;font-weight:700;display:flex;gap:10px;align-items:center;list-style:none}
.ch>summary::-webkit-details-marker{display:none}.tag{font-size:11px;padding:2px 8px;border-radius:10px;color:#fff}.tag.r{background:var(--r)}.tag.o{background:var(--o)}.tag.y{background:var(--y)}
.cnt{margin-left:auto;font-weight:400;font-size:12px;color:var(--mut)}ul{list-style:none;margin:0;padding:4px 16px 12px}li{padding:4px 0}li.l1{margin-left:28px;font-size:14px;color:var(--mut)}
li label{display:flex;gap:8px;cursor:pointer;align-items:flex-start}li input{margin-top:5px}li.done span{opacity:.5;text-decoration:line-through}.must{border-left:3px solid var(--r);padding-left:6px}.calc::after{content:"";}
code{background:var(--bd);padding:0 5px;border-radius:4px;font-size:13px}.ex{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:10px 16px;margin:12px 0}.ex p{margin:6px 0}
@media(max-width:600px){main{padding:10px}}
</style></head><body>
<header><h1>🎓 SRSL exam topics</h1><div class="bar"><i id="pb"></i></div><b id="pt"></b>
<button data-f="all" class="on">all</button><button data-f="must">🔴 must</button><button data-f="calc">🧮 calculations</button><button data-f="todo">not done</button>
<input type="search" id="q" placeholder="search"><button id="th">🌓</button><button id="rs">reset</button></header>
<main><div class="intro" id="intro"></div><div id="chs"></div><div id="extra"></div></main>
<script>
const D=__DATA__;const $=s=>document.querySelector(s);
let ST={};try{ST=JSON.parse(localStorage.getItem('srsl_topics')||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem('srsl_topics',JSON.stringify(ST))}catch(e){}};
$('#intro').innerHTML='<b>Oral exam 18 Dec 2026</b> · ~20 min technical interview · ~50 % knowledge, rest applying + deeper understanding · broad scope, no single focus chapter · read the Llama 2 paper.<br>🔴 = must (asked in past exams / flagged) · 🧮 = be able to calculate by hand. Tick topics as you master them — progress is saved in this browser.';
let filt='all';
function render(){const q=$('#q').value.toLowerCase();let tot=0,dn=0;
 $('#chs').innerHTML=D.chs.map((c,ci)=>{let n=0,d=0;const li=c.items.map((it,ii)=>{const k=ci+'.'+ii;tot++;n++;const ck=!!ST[k];if(ck){dn++;d++}
  const txt=it.h.replace(/<[^>]+>/g,'').toLowerCase();
  const show=(!q||txt.includes(q))&&(filt==='all'||(filt==='must'&&it.must)||(filt==='calc'&&it.calc)||(filt==='todo'&&!ck));
  return show?'<li class="l'+it.lvl+(ck?' done':'')+(it.must?' must':'')+'"><label><input type="checkbox" data-k="'+k+'"'+(ck?' checked':'')+'><span>'+it.h+'</span></label></li>':''}).join('');
  return '<details class="ch" open><summary><span>'+c.id+' · '+c.title+'</span><span class="tag '+c.pr+'">'+{r:'MUST',o:'LIKELY',y:'BRIEF'}[c.pr]+'</span><span class="cnt">'+d+' / '+n+'</span></summary><ul>'+li+'</ul></details>'}).join('');
 $('#pb').style.width=(100*dn/tot)+'%';$('#pt').textContent=dn+' / '+tot;
 document.querySelectorAll('input[data-k]').forEach(i=>i.onchange=()=>{ST[i.dataset.k]=i.checked;if(!i.checked)delete ST[i.dataset.k];save();render()})}
$('#extra').innerHTML=D.extra.map(e=>'<div class="ex"><b>'+e.t+'</b>'+e.l.map(x=>'<p>'+x+'</p>').join('')+'</div>').join('');
document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{filt=b.dataset.f;document.querySelectorAll('[data-f]').forEach(z=>z.classList.toggle('on',z===b));render()});
$('#q').oninput=render;$('#th').onclick=()=>document.documentElement.dataset.t=document.documentElement.dataset.t==='dark'?'light':'dark';
$('#rs').onclick=()=>{if(confirm('Clear all ticks?')){ST={};save();render()}};
if(matchMedia('(prefers-color-scheme:dark)').matches)document.documentElement.dataset.t='dark';
render();
</script></body></html>'''
open('../../EXAM_TOPIC_LIST.html','w',encoding='utf8').write(page.replace('__DATA__',data))
print(len(chs),sum(len(c['items']) for c in chs),[e['t'] for e in extra])
