import json,html
E=html.escape
d=json.load(open('plan.json'))
DAYS,BUF=d['days'],d['buf']
MAIL_ORIG="""Regarding the exam on 18 December, I would not advise focusing too narrowly on one particular chapter or topic. There is no single specific focus, but rather the exam will cover the broader material from the course. If I were preparing, I would work through last semester's lecture slides and complete the exercises. One resource worth looking at is the paper/technical report on the creation of Llama 2, as it is very open about what was done and why certain design choices were made.

The oral exam will take approximately 20 minutes and will be conducted in the style of a technical interview. Roughly 50% of the questions will be knowledge-based, while the remaining questions will be divided between applying that knowledge and demonstrating a deeper understanding of the underlying concepts.

I would also recommend asking classmates who have already taken the exam for their impressions of how it works in practice."""
MAIL_CLEAN=[
 ('📅 When','Exam on **18 December** (Friday).'),
 ('🎯 Scope','**No single focus chapter.** The exam covers the broad course material, so do not narrow in on one topic.'),
 ('📚 What to study','Work through **last semester\'s lecture slides** and **complete the exercises**.'),
 ('📄 Recommended reading','The **Llama 2 paper / technical report** — it is very open about what was done and **why** each design choice was made.'),
 ('🗣️ Format','**Oral, about 20 minutes, in the style of a technical interview.**'),
 ('⚖️ Question mix','Roughly **50 % knowledge** questions; the other half is split between **applying** that knowledge and showing **deeper understanding** of the concepts behind it.'),
 ('🤝 Tip','Ask **classmates who already took it** how the exam works in practice.')]
IMPL=[
 'Breadth beats depth: every chapter needs at least a solid "what / how / why". That is why the plan covers all 11 decks and keeps 2 h per day for mixed practice.',
 '20 minutes is short: about 6–8 questions, so aim for **60–90 second answers** — name the concept first, define it, then one "how" and one "why". The trainer\'s mock exam is now set to 20 minutes.',
 '**Knowledge (≈50 %)** = definitions, formulas, algorithms ("what is LoRA?", "write the Viterbi recurrence").  **Applying (≈25 %)** = situations and numericals ("which method for this time series?", "does 4 B at 32-bit fit in 16 GB?").  **Deeper understanding (≈25 %)** = "why" and trade-offs ("why divide by √d_k?", "why a blank token in CTC?").',
 'The slides and exercise notebooks in this repo are the primary source. Everything in the guide, labs and visuals is built from them.',
 'The Llama 2 paper is the one explicit reading tip: know its design choices **and the reasons** (checklist below).',
 'Ask classmates (tonight, 10 minutes): which topics came up, how deep the follow-ups went, whether numericals were asked.']
LLAMA=[
 ('Models and scale','7B, 13B and 70B models (a 34B was trained too but not released); pre-trained on **2 trillion tokens**, 40 % more than Llama 1; **context length 4k** (double Llama 1).','More data and longer context improve quality; compute budget is spent on tokens.'),
 ('Architecture','Same family as Llama 1: **pre-norm RMSNorm, SwiGLU, rotary position embeddings (RoPE)**; **grouped-query attention (GQA)** in the larger models; BPE tokenizer with 32k vocabulary.','GQA shrinks the key/value cache so big models are cheaper and faster to serve; pre-norm stabilises training; RoPE encodes relative position.'),
 ('Pre-training data','Only publicly available data, with sites known to contain lots of personal information removed.','Openness, privacy, reproducibility.'),
 ('Supervised fine-tuning (SFT)','Only about **27,500 high-quality** human-written examples; many millions of lower-quality third-party examples were set aside.','Quality matters more than quantity for SFT.'),
 ('RLHF','Humans compare two answers; **two separate reward models (helpfulness and safety)**; improved over several iterations with **rejection sampling** (sample several answers, keep the best by reward, fine-tune) and **PPO**.','Helpfulness and safety can conflict, so one reward model is not enough; rejection sampling is simple and effective.'),
 ('Ghost Attention (GAtt)','A method to keep an instruction from the first turn (e.g. "answer as a pirate") respected over a whole multi-turn dialogue.','Systems prompts otherwise get "forgotten" in long conversations.'),
 ('Safety','Safety-focused data/SFT, safety RLHF, **context distillation** (prepend a safety prompt, then train the model to behave that way without it) and red teaming; separate helpfulness and safety evaluations.','Reduce harmful outputs without making the model refuse everything.'),
 ('Openness','Released with a detailed report and a responsible-use guide.','Lets others reproduce and build on it.')]
WHY=['Why divide dot products by √d_k?','Why does BERT mask tokens instead of just using bidirectional attention?','Why use subword tokens (BPE) instead of words or characters?','Why does LoRA work (low intrinsic rank) and why is B initialised to zero?','Why is Viterbi allowed to throw away all but the best path into a state?','Why does DTW use a band, and what does it cost?','Why is edit distance never larger than Hamming distance?','Why does CTC need a blank symbol?','Why was forced alignment needed in classical ASR and not in CTC systems?','Why does wav2vec 2.0 mask ~49 % of frames when BERT masks 15 %?','Why can RAG fix the knowledge cutoff when fine-tuning is a poor fix?','Why does GQA help inference (KV cache) and what does it cost?']
TIPS=['Technical-interview style: **think aloud**, state assumptions, give the formula, then a tiny numeric example.','If you do not know something say so immediately — the prof moves on (friend reports).','For every topic prepare three layers: **what** (1 sentence), **how** (steps/formula), **why / trade-off**.','Do numericals on paper with units (GB vs GiB, Hz, ms) and say each step aloud.','Bridge between topics: "this is the same DP table as in edit distance" — it shows depth and steers him to what you know.']

def lnk(links):
    return ' '.join('<a href="%s" target="_blank">%s</a>'%(h,E(t)) for t,h in links)
def md_days():
    o=[]
    for name,title,blocks,chk in DAYS:
        o.append('### %s – %s'%(name,title))
        for tm,items in blocks:
            o.append('');o.append('**%s** (2.5 h)'%tm);o.append('')
            for h,txt,links,done in items:
                o.append('- [ ] **%s h** – %s%s'%(h,txt,(' _Done when:_ '+done) if done else ''))
        o.append('');o.append('> %s\n'%chk)
        o.append('_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._\n')
    return '\n'.join(o)
def md_buf():
    o=[]
    for name,title,blocks in BUF:
        o.append('### %s – %s'%(name,title))
        for tm,items in blocks:
            o.append('');o.append('**%s**'%tm);o.append('')
            for h,txt,links,done in items: o.append('- [ ] **%s h** – %s'%(h,txt))
    return '\n'.join(o)
md=['# 5-day exam plan (10 h/day) — oral exam 18 December','',
'> Built from your professor\'s email, the repo\'s slides/exercises, and the guide/trainer files. Default dates: **Fri 11 – Tue 15 Dec**, buffer **Wed 16 – Thu 17 Dec**, exam **Fri 18 Dec**. Shift the dates freely — the order matters, not the weekday.','',
'## 1. Your professor\'s message, cleaned up','']
md+=['- %s: %s'%(a,b) for a,b in MAIL_CLEAN]
md+=['','### What this means for your preparation','']+['%d. %s'%(i+1,t) for i,t in enumerate(IMPL)]
md+=['','## 2. The 5-day plan','','Hours per day: 4 blocks × 2.5 h = **10 h** (08:00–10:30, 10:45–13:15, 14:15–16:45, 17:00–19:30). Every day ends with **2 h of mixed practice + oral drill**, because the exam is oral.','',md_days(),'','## 3. Buffer days','',md_buf(),'',
'## 4. Llama 2 paper checklist (design choices and the reasons)','','_Written from memory of the paper (arXiv 2307.09288, linked in the Resource Hub) because I could not open the PDF from my sandbox. Verify each item while you read the real paper._','','| Topic | What was done | Why |','|---|---|---|']
md+=['| %s | %s | %s |'%r for r in LLAMA]
md+=['','## 5. The "deeper understanding" questions to rehearse','']+['%d. %s'%(i+1,q) for i,q in enumerate(WHY)]
md+=['','## 6. Technical-interview tips for the 20 minutes','']+['- '+t for t in TIPS]
md+=['','## 7. Original email (for reference)','','> '+MAIL_ORIG.replace('\n\n','\n>\n> ').replace('\n','\n> ').replace('\n> \n>','\n>')]
open('/home/user/SRSL/EXAM_PLAN_5_DAYS.md','w',encoding='utf8').write('\n'.join(md))

# ---------- HTML ----------
def blk(day_i,b_i,tm,items):
    rows=[]
    for k,(h,txt,links,done) in enumerate(items):
        cid='d%d_b%d_i%d'%(day_i,b_i,k)
        rows.append('<li><label><input type="checkbox" data-id="%s"> <b class="hh">%s h</b> %s</label><div class="lk">%s</div>%s</li>'%(cid,h,E(txt),lnk(links),('<div class="dw">✔ Done when: %s</div>'%E(done)) if done else ''))
    return '<div class="blk"><div class="bt">⏰ %s <span>2.5 h</span></div><ul>%s</ul></div>'%(tm,''.join(rows))
days_html=[]
for i,(name,title,blocks,chk) in enumerate(DAYS):
    days_html.append('<details class="day" open data-day="%d"><summary><span class="dn">%s</span> <span class="dd" data-off="%d"></span> <b>%s</b><span class="dp"><i></i></span><span class="dc"></span></summary><div class="dbody">%s<div class="chk">%s</div><p class="hint">Lunch 13:15–14:15 · 15-minute breaks between blocks · 10 h of study.</p></div></details>'%(i,name,i,E(title),''.join(blk(i,j,tm,items) for j,(tm,items) in enumerate(blocks)),E(chk)))
buf_html=[]
for i,(name,title,blocks) in enumerate(BUF):
    j0=10+i
    buf_html.append('<details class="day" data-day="%d"><summary><span class="dn">%s</span> <span class="dd" data-off="%d"></span> <b>%s</b><span class="dp"><i></i></span><span class="dc"></span></summary><div class="dbody">%s</div></details>'%(j0,E(name),5+i,E(title),''.join(blk(j0,j,tm,items) for j,(tm,items) in enumerate(blocks))))
def md2html(s):
    import re
    s=E(s);return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
page='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>5-day exam plan</title><style>
:root{--bg:#fff;--fg:#1b1f23;--mut:#5b6570;--card:#f6f8fa;--bd:#d0d7de;--ac:#0b57d0;--ac2:#e8f0fe;--ok:#1a7f37;--okb:#dcf5e3;--wr:#bc4c00;--wrb:#fff1de}
[data-t=dark]{--bg:#0f1318;--fg:#e6e9ee;--mut:#9aa5b1;--card:#171c23;--bd:#2b333d;--ac:#7aa7ff;--ac2:#1c2740;--ok:#3fb950;--okb:#12301b;--wr:#f0883e;--wrb:#3a2412}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}
header{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--bd);padding:8px 14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}header h1{font-size:16px;margin:0}
.btn,input[type=date]{border:1px solid var(--bd);background:var(--card);color:var(--fg);border-radius:16px;padding:5px 12px;font:inherit;font-size:14px;cursor:pointer}
#bar{flex:1;min-width:120px;height:9px;background:var(--card);border:1px solid var(--bd);border-radius:6px;overflow:hidden}#bar i{display:block;height:100%;background:var(--ok);width:0}
main{max-width:980px;margin:0 auto;padding:12px 18px 80px}h2{border-bottom:3px solid var(--ac);padding-bottom:4px;margin-top:1.8em}
.box{border:1px solid var(--bd);background:var(--card);border-radius:14px;padding:12px 16px;margin:12px 0}.mail{display:grid;grid-template-columns:150px 1fr;gap:6px 12px}.mail div:nth-child(odd){font-weight:700}
.orig{border-left:4px solid var(--mut);padding:2px 14px;color:var(--mut);white-space:pre-line}
details.day{border:1px solid var(--bd);border-radius:14px;margin:12px 0;background:var(--bg)}details.day>summary{cursor:pointer;padding:10px 14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:var(--card);border-radius:14px;list-style:none}
details.day.today>summary{box-shadow:inset 0 0 0 2px var(--ac)}.dn{background:var(--ac);color:#fff;border-radius:10px;padding:1px 10px;font-weight:700}.dd{color:var(--mut);font-size:13px}.dp{margin-left:auto;width:90px;height:8px;background:var(--bd);border-radius:5px;overflow:hidden}.dp i{display:block;height:100%;background:var(--ok);width:0}.dc{font-size:12px;color:var(--mut);min-width:60px;text-align:right}
.dbody{padding:4px 14px 12px}.blk{border:1px solid var(--bd);border-radius:12px;margin:10px 0;overflow:hidden}.bt{background:var(--ac2);padding:5px 12px;font-weight:700;display:flex;justify-content:space-between}.bt span{color:var(--mut);font-weight:500}
.blk ul{list-style:none;margin:0;padding:6px 12px}.blk li{padding:7px 0;border-bottom:1px dashed var(--bd)}.blk li:last-child{border:none}.hh{display:inline-block;min-width:46px;color:var(--ok)}.lk{margin:3px 0 0 24px;font-size:13px}.lk a{margin-right:10px}.dw{margin-left:24px;font-size:13px;color:var(--wr)}
li.done label{opacity:.5;text-decoration:line-through}.chk{background:var(--wrb);border-left:5px solid var(--wr);border-radius:8px;padding:6px 12px;margin:10px 0}.hint{color:var(--mut);font-size:13px}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid var(--bd);padding:6px 9px;vertical-align:top}th{background:var(--card)}
a{color:var(--ac)}ol li,ul.t li{margin:4px 0}
@media print{header{display:none}details.day{break-inside:avoid}}
</style></head><body><header><h1>🗓️ 5-day plan · oral exam 18 Dec</h1>start <input type="date" id="start" value="2026-12-11"><div id="bar"><i></i></div><span id="ov" class="hint"></span><button class="btn" id="th">🌓</button></header><main>
<h2>1 · Your professor's message, cleaned up</h2><div class="box mail">'''+''.join('<div>%s</div><div>%s</div>'%(E(a),md2html(b)) for a,b in MAIL_CLEAN)+'''</div>
<h3>What this means for your preparation</h3><ol>'''+''.join('<li>%s</li>'%md2html(t) for t in IMPL)+'''</ol>
<details><summary class="hint" style="cursor:pointer">Show the original email text</summary><div class="orig">'''+E(MAIL_ORIG)+'''</div></details>
<h2>2 · The 5-day plan (10 h per day)</h2><p class="hint">4 blocks × 2.5 h (08:00–10:30, 10:45–13:15, 14:15–16:45, 17:00–19:30). Each day ends with 2 h of mixed practice + an oral drill. Tick the boxes — progress is saved in this browser. Keep this file in the same folder as the other HTML files so the links work.</p>'''+''.join(days_html)+'''
<h2>3 · Buffer days</h2>'''+''.join(buf_html)+'''
<h2>4 · Llama 2 paper checklist</h2><p class="hint">Written from memory of the paper (arXiv 2307.09288, in the Resource Hub). I could not open the PDF from my sandbox, so verify each item while you read the real paper.</p><table><tr><th>Topic</th><th>What was done</th><th>Why</th></tr>'''+''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>'%tuple(E(x) for x in r) for r in LLAMA)+'''</table>
<h2>5 · "Deeper understanding" questions to rehearse</h2><ol>'''+''.join('<li>%s</li>'%E(q) for q in WHY)+'''</ol>
<h2>6 · Technical-interview tips for the 20 minutes</h2><ul class="t">'''+''.join('<li>%s</li>'%md2html(t) for t in TIPS)+'''</ul>
</main><script>
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const st={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
document.documentElement.dataset.t=matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';$('#th').onclick=()=>document.documentElement.dataset.t=document.documentElement.dataset.t==='dark'?'light':'dark';
let done=st.get('plan_done',{});$('#start').value=st.get('plan_start','2026-12-11');
function dates(){const s=new Date($('#start').value+'T00:00:00');const today=new Date();today.setHours(0,0,0,0);$$('.dd').forEach(e=>{const d=new Date(s);d.setDate(d.getDate()+ +e.dataset.off);e.textContent=d.toLocaleDateString('en',{weekday:'short',day:'numeric',month:'short'});const dt=e.closest('details');dt.classList.toggle('today',d.getTime()===today.getTime())})}
function upd(){let tot=0,dn=0;$$('details.day').forEach(d=>{const bx=$$('input[type=checkbox]',d);const c=bx.filter(b=>b.checked).length;tot+=bx.length;dn+=c;$('.dp i',d).style.width=(100*c/bx.length)+'%';$('.dc',d).textContent=c+'/'+bx.length+' tasks'});$('#bar i').style.width=(100*dn/tot)+'%';$('#ov').textContent=dn+'/'+tot+' tasks';$$('.blk li').forEach(li=>li.classList.toggle('done',$('input',li).checked))}
$$('input[type=checkbox]').forEach(b=>{b.checked=!!done[b.dataset.id];b.onchange=()=>{done[b.dataset.id]=b.checked;st.set('plan_done',done);upd()}});
$('#start').onchange=()=>{st.set('plan_start',$('#start').value);dates()};dates();upd();
</script></body></html>'''
open('/home/user/SRSL/EXAM_PLAN_5_DAYS.html','w',encoding='utf8').write(page)
print(len(page))
