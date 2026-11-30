import re,json,glob
def parse(files):
    QA=[];INS=[]
    for f in sorted(files):
        for line in open(f,encoding='utf8'):
            line=line.rstrip('\n')
            m=re.match(r"^(q|ins)\('(.*)'\);\s*(/\*.*)?$",line)
            if not m: continue
            fields=[x.replace("\\'","'").replace('\\\\','\\') for x in m.group(2).split("','")]
            if m.group(1)=='q':
                if len(fields)<5: print('BAD',line[:80]);continue
                QA.append(fields)
            else: INS.append(fields)
    return QA,INS
if __name__=='__main__':
    qa,ins=parse(glob.glob('qa*.txt'));print(len(qa),len(ins))
