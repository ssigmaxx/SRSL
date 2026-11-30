import re,json,glob
def parse(files):
    QA=[];INS=[];LAY={}
    for f in sorted(files):
        for line in open(f,encoding='utf8'):
            line=line.rstrip('\n')
            m=re.match(r"^(q|ins|lay)\('(.*)'\);\s*(/\*.*)?$",line)
            if not m: continue
            fields=[x.replace("\\'","'").replace('\\\\','\\') for x in m.group(2).split("','")]
            if m.group(1)=='q':
                if len(fields)<5: print('BAD',line[:80]);continue
                QA.append(fields)
            elif m.group(1)=='lay':
                if len(fields)!=5: print('BADLAY',fields[0],len(fields))
                LAY[fields[0]]=fields[1:]
            else: INS.append(fields)
    return QA,INS,LAY
if __name__=='__main__':
    qa,ins,lay=parse(glob.glob('qa*.txt')+glob.glob('lay*.txt'));print(len(qa),len(ins),len(lay))
