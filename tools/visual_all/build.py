import re,json,glob,sys,os
sys.path.insert(0,'../interactive_build')
from parseqa import parse
qa,ins,lay=parse(glob.glob('../interactive_build/qa*.txt')+glob.glob('../interactive_build/lay*.txt'))
sec={}
for l in open('../../SRSL_STUDY_GUIDE.md',encoding='utf8'):
    m=re.match(r'^## (\d+\.\d+) (.*)',l)
    if m: sec[m.group(1)]=re.sub(r'[🔴🟠🟡⚪🧮🗣️➕]|`[^`]*`|\(.*','',m.group(2)).strip()
css=open('base.css',encoding='utf8').read()+open('extra.css',encoding='utf8').read()
files=sorted(glob.glob('ch*.js'))
js=open('core.js',encoding='utf8').read()+'\n'+'\n'.join(open(f,encoding='utf8').read() for f in files)
data='const QA=%s;const LAY=%s;const SEC=%s;\n'%(json.dumps(qa,ensure_ascii=False),json.dumps(lay,ensure_ascii=False),json.dumps(sec,ensure_ascii=False))
html='''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SRSL Visual Exam Guide</title>
<style>%s</style></head><body>
<header><h1>🎓 SRSL visual guide</h1><button class="btn" id="prev">◀</button><button class="btn pri" id="next">▶</button><div id="bar"><i></i></div><span id="cnt" class="hint"></span><input type="search" id="q" placeholder="🔍 search topics"><button class="btn" id="must" title="hide bonus/brief cards">🔴 core only</button><button class="btn" id="theme">🌓</button></header>
<div class="wrap"><nav id="nav"></nav><main id="main"></main></div>
<script>%s
%s
boot();</script></body></html>'''%(css,data,js)
open('../../SRSL_VISUAL_GUIDE.html','w',encoding='utf8').write(html)
print(len(html),len(files),'chapters;',len(qa),'qa;',len(lay),'lay')
