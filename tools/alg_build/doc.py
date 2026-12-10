OUT=[]
def w(s=''): OUT.append(s)
def part(title,intro=''):
    w('\n\n# '+title+'\n')
    if intro: w(intro+'\n')
def algo(num,title,tags,what,how,why,key,traps):
    w('\n\n---\n\n## %s. %s\n'%(num,title))
    w('*Typical exam form: %s*\n'%tags)
    w('**🧠 What is it?** '+what+'\n')
    w('**⚙️ How does it work?**\n')
    for i,h in enumerate(how,1): w('%d. %s'%(i,h))
    w('')
    w('**❓ Why do we use it / why does it work?** '+why+'\n')
    w('**📐 Key formula / cost:** '+key+'\n')
    w('**⚠️ Exam traps:** '+traps+'\n')
    w('### Solved examples\n')
def ex(n,title,problem,solution,answer):
    w('#### Example %s — %s\n'%(n,title))
    w('**Problem.** '+problem+'\n')
    w('**Solution.**\n')
    w(solution+'\n')
    w('**✅ Answer: '+answer+'**\n')
