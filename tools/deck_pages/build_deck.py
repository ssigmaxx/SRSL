import sys,os,re,json,glob,base64,subprocess,importlib
sys.path.insert(0,'.');sys.path.insert(0,'../interactive_build')
from parseqa import parse
deck=sys.argv[1]               # e.g. 04
cfg=importlib.import_module('d'+deck)
pdf=glob.glob('../../srsl26-main/slides/SRSL_%s_*.pdf'%deck)[0]
VA='../visual_all'
imgdir='/tmp/pg/img/'+deck
imgs=sorted(glob.glob(imgdir+'/p-*.jpg'))
npg=len(imgs)
def ptext(p):
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-layout',pdf,'-'],capture_output=True,text=True).stdout
    L=[re.sub(r'\s+',' ',l).strip() for l in t.replace('\f','').split('\n')]
    return [l for l in L if l and not l.startswith('Sebastian Bayerl - Sequence Learning')]
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
slides=[];covered=set()
for (a,b,title,imp,html) in cfg.G:
    pages=list(range(a,b+1)); covered.update(pages)
    th=''.join('<figure class="pgf"><img data-pg="%d" alt="page %d"><figcaption>p.%d</figcaption></figure>'%(p,p,p) for p in pages)
    raw=''.join('<p class="rawp"><b>p.%d</b> '%p+' · '.join(esc(l) for l in ptext(p))+'</p>' for p in pages)
    rng='%d'%a if a==b else '%d–%d'%(a,b)
    full='<div class="pgstrip">'+th+'</div><div class="hint">click a page image to enlarge · pages '+rng+' of '+str(npg)+'</div>'+html+'<details class="acc"><summary>📄 Raw text of these slide pages (what the lecturer wrote)</summary><div class="in">'+raw+'</div></details>'
    slides.append((('p.%d'%a if a==b else 'pp.%s'%rng)+' · '+title,'Lecture pages '+rng,full,imp))
missing=[p for p in range(1,npg+1) if p not in covered]
print('pages',npg,'groups',len(slides),'uncovered',missing)
PG={i:base64.b64encode(open(f,'rb').read()).decode() for i,f in enumerate(imgs,1)}
pgjs='const PG='+json.dumps(PG)+';'
pages_js='/* generated */\n{const n0=cur.slides.length;\n'
for (t,sub,html,imp) in slides:
    pages_js+='S(%s,%s,%s,el=>{$$("img[data-pg]",el).forEach(i=>{i.src="data:image/jpeg;base64,"+PG[i.dataset.pg];i.onclick=()=>i.classList.toggle("big")})},%s);\n'%(json.dumps(t,ensure_ascii=False),json.dumps(sub),json.dumps(html,ensure_ascii=False),json.dumps(imp))
pages_js+='const k=cur.slides.splice(n0);cur.slides.unshift(...k)}\n'
qa,ins,lay=parse(glob.glob('../interactive_build/qa*.txt')+glob.glob('../interactive_build/lay*.txt'))
sec={}
for l in open('../../SRSL_STUDY_GUIDE.md',encoding='utf8'):
    m=re.match(r'^## (\d+\.\d+) (.*)',l)
    if m: sec[m.group(1)]=re.sub(r'[🔴🟠🟡⚪🧮🗣️➕]|`[^`]*`|\(.*','',m.group(2)).strip()
css=open(VA+'/base.css',encoding='utf8').read()+open(VA+'/extra.css',encoding='utf8').read()+open('pages.css',encoding='utf8').read()
core=open(VA+'/core.js',encoding='utf8').read().replace("'srslv_'","'srsl%s_'"%deck)
banner='<div class="banner"><h2>'+cfg.BANNER+'</h2><p style="margin:4px 0 0">'+cfg.INTRO+' \'+tot+\' cards: page-by-page lecture tour + interactive labs + exam drill.</p></div>\''
core,n=re.subn(r"<div class=\"banner\"><h2>.*?</p></div>'",lambda m:banner,core,count=1,flags=re.S)
assert n==1
pre=''.join(open(f,encoding='utf8').read()+'\n' for f in getattr(cfg,'PRE',[]))
chjs=pre+'\n'.join(open(VA+'/'+f,encoding='utf8').read() for f in cfg.CHFILES)
data='const QA=%s;const LAY=%s;const SEC=%s;\n'%(json.dumps(qa,ensure_ascii=False),json.dumps(lay,ensure_ascii=False),json.dumps(sec,ensure_ascii=False))
html='''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<style>%s</style></head><body>
<header><h1>🎓 %s</h1><button class="btn" id="prev">◀</button><button class="btn pri" id="next">▶</button><div id="bar"><i></i></div><span id="cnt" class="hint"></span><input type="search" id="q" placeholder="🔍 search"><button class="btn" id="must">🔴 core only</button><button class="btn" id="theme">🌓</button></header>
<div class="wrap"><nav id="nav"></nav><main id="main"></main></div>
<script>%s
%s
%s
%s
%s
boot();</script></body></html>'''%(cfg.TITLE,css,cfg.SHORT,pgjs,data,core,chjs,pages_js)
out='../../'+cfg.OUT
open(out,'w',encoding='utf8').write(html)
print(out,len(html))
