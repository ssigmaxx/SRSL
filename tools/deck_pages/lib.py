def box(c,h,t): return '<div class="%s"><b>%s</b>%s</div>'%(c,h,t)
def say(t): return box('say','🗣️ Say it in the exam',t)
def mem(t): return box('mem','🧠 Remember',t)
def trap(t): return box('trap','⚠️ Exam trap',t)
def lay(t): return box('lay','🧒 In plain words',t)
def ex(t,h='✍️ Example'): return box('ex',h,t)
def why(t): return box('say','❓ Why?',t)
def ul(*a): return '<ul>'+''.join('<li>%s</li>'%x for x in a)+'</ul>'
def steps(*a): return '<ol class="steps">'+''.join('<li>%s</li>'%x for x in a)+'</ol>'
def tbl(h,rows): return '<table class="t"><tr>'+''.join('<th>%s</th>'%x for x in h)+'</tr>'+''.join('<tr>'+''.join('<td>%s</td>'%x for x in r)+'</tr>' for r in rows)+'</table>'
def flow(a): return '<div class="flow">'+'<span class="arrow">➜</span>'.join('<div class="node">%s</div>'%x for x in a)+'</div>'
def tiles(a): return '<div class="grid3">'+''.join('<div class="tile"><h4>%s</h4>%s</div>'%(x,y) for x,y in a)+'</div>'
def pre(t): return '<pre>%s</pre>'%t
def cmp_(t1,h1,t2,h2): return '<div class="cmp"><div><h4>%s</h4>%s</div><div><h4>%s</h4>%s</div></div>'%(t1,h1,t2,h2)
