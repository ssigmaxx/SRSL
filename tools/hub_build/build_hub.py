S='/tmp/claude-0/-home-user-SRSL/091bdeb7-aa1d-5cef-8636-8e52baa628af/scratchpad/hub/'
raw=open(S+'res.txt',encoding='utf8').read()
js=open(S+'hub.js',encoding='utf8').read()+'\n'+open(S+'shortcut.js',encoding='utf8').read()
css='''
:root{--bg:#fff;--fg:#1b1f23;--mut:#5b6570;--card:#f6f8fa;--bd:#d0d7de;--ac:#0b57d0;--ac2:#e8f0fe;--ok:#1a7f37;--bad:#cf222e;--warn:#9a6700}
[data-t=dark]{--bg:#0f1318;--fg:#e6e9ee;--mut:#9aa5b1;--card:#171c23;--bd:#2b333d;--ac:#7aa7ff;--ac2:#1c2740;--ok:#3fb950;--bad:#ff7b72;--warn:#d29922}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--ac)}
header{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--bd);padding:8px 14px}
.hrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:3px 0}
h1{font-size:16px;margin:0 8px 0 0}
input,select,textarea,.btn,.chip{background:var(--card);color:var(--fg);border:1px solid var(--bd);border-radius:9px;padding:5px 10px;font:inherit;font-size:13px}
.btn,.chip{cursor:pointer;border-radius:16px}.chip.on,.btn.on,.btn.pri{background:var(--ac);color:#fff;border-color:var(--ac)}
main{max-width:1100px;margin:0 auto;padding:10px 16px 80px}
.note{background:var(--ac2);border-left:4px solid var(--ac);border-radius:8px;padding:8px 12px;font-size:13px;margin:10px 0}
#stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin:10px 0}
#stats div{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:8px 12px}#stats b{font-size:22px;display:block}#stats small{color:var(--mut);font-size:13px;font-weight:500}#stats span{font-size:12px;color:var(--mut)}
#prog{height:7px;background:var(--bd);border-radius:5px;overflow:hidden;flex:1;min-width:100px}#prog i{display:block;height:100%;background:var(--ok);width:0}
.card{border:1px solid var(--bd);border-radius:14px;padding:12px 14px;background:var(--card);margin:12px 0}
.card h3{margin:0 0 6px}#plan ol{padding-left:20px;margin:6px 0}#plan li{display:flex;justify-content:space-between;gap:8px;margin:4px 0}.pb button{border:1px solid var(--bd);background:var(--bg);color:var(--fg);border-radius:6px;cursor:pointer}
.tp{margin:22px 0;border-top:3px solid var(--ac);padding-top:6px}
.th{display:flex;justify-content:space-between;align-items:baseline;gap:8px}.th h2{margin:6px 0;font-size:1.25em}.star{color:#d29922}.cnt{font-size:12px;color:var(--mut)}
.bl{margin:2px 0 6px;color:var(--mut);font-size:.93em}.gl a{margin-right:6px;text-decoration:none;background:var(--ac2);border-radius:8px;padding:0 6px;font-size:12px}
.bar{height:5px;background:var(--bd);border-radius:4px;overflow:hidden;margin-bottom:10px}.bar i{display:block;height:100%;background:var(--ok)}
.rg{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:10px}
.rc{border:1px solid var(--bd);border-radius:12px;padding:10px 12px;background:var(--bg);display:flex;flex-direction:column;gap:6px}.rc.dn{opacity:.6}
.rh{display:flex;gap:8px}.ty{font-size:20px}.rt a{font-weight:600;text-decoration:none}.rt a:hover{text-decoration:underline}.by{font-size:12px;color:var(--mut)}
.rn{font-size:13.5px}.rf{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:auto}.sp{flex:1}
.lv{font-size:11px;border-radius:9px;padding:1px 8px;border:1px solid var(--bd)}.l0{color:var(--ok)}.l1{color:var(--ac)}.l2{color:#bc4c00}
.tr{font-size:11px;color:var(--mut)}.chk{font-size:12px;color:var(--mut);cursor:pointer}
.btn.q,.btn.play{padding:2px 9px;font-size:12px}
.emb iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:8px;margin-top:6px}
.nt{margin:10px 0}.nt textarea{width:100%;margin-top:6px}
.hint{color:var(--mut);font-size:12.5px}

.vt{font-weight:600}
.sc{border:1px solid var(--bd);border-radius:14px;padding:12px 14px;margin:12px 0;background:var(--card)}
.sct{display:flex;gap:8px;align-items:center;margin-bottom:4px}.sck{font-size:12px;border-radius:10px;padding:1px 9px;border:1px solid var(--bd);background:var(--bg)}.k-numeric{color:#8250df}.k-situation{color:#bc4c00}.k-concept{color:var(--ac)}.k-draw{color:var(--ok)}.scm{font-size:12px;color:var(--mut)}
.scq{font-weight:600;font-size:1.02em}.scs{margin:4px 0 6px}.scr{margin:6px 0;padding-left:22px}.scr li{margin:3px 0}.role{font-size:11px;background:var(--ac2);color:var(--ac);border-radius:8px;padding:1px 7px;margin-right:4px}
.scf{display:flex;gap:12px;flex-wrap:wrap;align-items:center;font-size:12.5px;color:var(--mut);margin-top:8px}.scf .sp{flex:1}
@media(max-width:700px){.rg{grid-template-columns:1fr}}
'''
shell='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SRSL Resource Hub</title><style>'''+css+'''</style></head><body>
<header><div class="hrow"><h1>📚 SRSL Resource Hub</h1><button class="btn vt on" data-v="res">📚 By topic</button><button class="btn vt" data-v="short">🎯 Exam shortcut</button><input id="fq" type="search" placeholder="search topics, authors, notes…" size="24"><span id="shown" class="hint"></span><span style="flex:1"></span><button class="btn" id="exp">export</button><label class="btn">import<input type="file" id="imp" hidden accept=".json"></label><button class="btn" id="theme">🌓</button></div>
<div class="hrow" id="filters"><select id="fch"></select><select id="flv"><option value="">all levels</option><option value="start">① start here</option><option value="core">② core</option><option value="deep">③ go deeper</option></select><select id="ftier"><option value="">all source types</option><option value="v">✅ verified by search</option><option value="s">📘 cited in your slides</option><option value="p">📄 paper citations</option></select><select id="fpri"><option value="">all topics</option><option value="1">★ high-priority topics</option><option value="2">other topics</option><option value="3">low priority</option></select><label class="hint"><input type="checkbox" id="fhide"> hide done</label><span id="ftype" class="hrow"></span></div></header>
<main><div id="shortview" hidden><div class="note"><b>Which resource for which exam question?</b> Pick the kind of question the prof asked (or search a keyword). Each card gives the concept to <b>say first</b>, a rough time budget, the resources in the order to use them (start → practise → reference), the guide sections and the lab or practice drill to use. “Add all” puts the whole set in <i>My plan</i> (tab “By topic”). Question types come from your notes and the past-exam reports; ✅/📘/📄 mean the same as in the other tab.</div><div class="hrow"><input id="scq" type="search" placeholder="search e.g. DTW, LoRA, spectrogram…" size="28"><span id="sck" class="hrow"><span class="chip" data-k="numeric">🧮 numeric</span><span class="chip" data-k="situation">🧩 situation</span><span class="chip" data-k="concept">💡 concept</span><span class="chip" data-k="draw">✏️ draw/explain</span></span><span id="scn" class="hint"></span></div><div id="sclist"></div></div><div id="resview">
<div class="note"><b>How to use:</b> work top-down inside each topic: ① start here (intuition) → ② core (what the prof expects) → ③ go deeper (papers, proofs). Tick “done”, queue items in <i>My plan</i>, play YouTube videos inline, and jot notes. Each topic links back to its sections in the interactive guide (keep both HTML files in the same folder).<br><b>About the links:</b> I could not open web pages from my sandbox, so links were collected with web search. ✅ = the page appeared in search results; 📘 = cited in your own lecture slides; 📄 = standard paper citation from memory (arXiv number not opened). Links can rot, and video lengths are only given where the search showed them.</div>
<div id="stats"></div><div class="hrow"><span class="hint">overall</span><div id="prog"><i></i></div></div>
<div class="card"><h3>🗓️ My plan</h3><div class="hrow"><button class="btn pri" id="auto">auto-fill from ★ topics</button><button class="btn" id="cpy">copy as text</button><button class="btn" id="clr">clear</button></div><div id="plan"></div></div>
<div id="list"></div></div>
</main><script>const RAW=`'''+raw.replace('\\','\\\\').replace('`','\\`').replace('${','\\${')+'''`;'''+js+'''</script></body></html>'''
open('/home/user/SRSL/SRSL_RESOURCE_HUB.html','w',encoding='utf8').write(shell)
print(len(shell))
