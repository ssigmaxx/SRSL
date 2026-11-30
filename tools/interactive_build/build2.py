import subprocess,json,sys
sys.path.insert(0,'.')
from parseqa import parse
import glob
S='/tmp/claude-0/-home-user-SRSL/091bdeb7-aa1d-5cef-8636-8e52baa628af/scratchpad/'
qa,ins,lay=parse(glob.glob(S+'ia/qa*.txt')+glob.glob(S+'ia/lay*.txt'))
body=subprocess.run(['pandoc',S+'guide.md','-f','gfm','-t','html5'],capture_output=True,text=True).stdout
old=open(S+'ia/shell.html').read()
panes=old[old.index('<div id="labs"'):old.index('</main>')]
shell='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SRSL 1.0 Trainer</title><style>/*CSS*/</style></head><body data-tab="home">
<header><h1>🎯 SRSL 1.0 Trainer</h1>
<div class="tabs"><button data-t="home" class="on">🏠 Home</button><button data-t="guide">📖 Guide</button><button data-t="practice">🎤 Practice</button><button data-t="labs">🧪 Labs</button><button data-t="cards">🃏 Cards</button><button data-t="quiz">❓ Quiz</button></div>
<div class="tools"><input id="q" type="search" placeholder="Search guide ( / )" size="16"><button class="btn" id="pomo"></button><button class="btn" id="focus" title="focus mode">◧</button><button class="btn" id="fsz" title="font size">Aa</button><button class="btn" id="theme" title="theme">🌓</button></div></header>
<div class="sub-h"><span class="chip on" data-f="all">all</span><span class="chip" data-f="🔴">🔴 must</span><span class="chip" data-f="🟠">🟠 likely</span><span class="chip" data-f="🟡">🟡 brief</span><button class="btn" id="exp">expand all</button><button class="btn" id="col">collapse all</button><button class="btn" id="laym">🧸 plain words: side</button><span id="cnt" class="hint"></span><span style="flex:1"></span><span class="hint">sections done</span><div id="prog" style="max-width:160px"><i></i></div><span id="pt" class="hint"></span></div>
<div class="wrap"><nav id="nav"></nav><main>
<div id="home" class="pane on"></div>
<div id="guide" class="pane">/*GUIDE*/</div>
<div id="practice" class="pane"></div>
'''+panes+'''</main></div><script>/*JS*/</script></body></html>'''
data='const QA='+json.dumps(qa,ensure_ascii=False)+';const INS='+json.dumps(ins,ensure_ascii=False)+';const LAY='+json.dumps(lay,ensure_ascii=False)+';\n'
js=data+''.join(open(S+'ia/'+f).read()+'\n' for f in ['core2.js','labs.js','practice.js','study.js'])
css=open(S+'ia/app.css').read()+open(S+'ia/extra.css').read()
out=shell.replace('/*CSS*/',css).replace('/*GUIDE*/',body).replace('/*JS*/',js.replace('</script>','<\\/script>'))
open('/home/user/SRSL/SRSL_STUDY_GUIDE_INTERACTIVE.html','w').write(out);print(len(out),len(qa),len(ins),len(lay))
