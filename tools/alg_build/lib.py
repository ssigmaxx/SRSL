import math, itertools
from fractions import Fraction
INF=float('inf')

def f(x,nd=3):
    if x==INF: return '∞'
    if isinstance(x,int): return str(x)
    if abs(x-round(x))<1e-9: return str(int(round(x)))
    return ('%.'+str(nd)+'f')%x
def fp(x,nd=4):
    """probability style"""
    if x==0: return '0'
    if abs(x)<1e-3: return ('%.'+str(nd-1)+'e')%x
    return ('%.'+str(nd)+'f')%x

def tbl(header,rows,align=None):
    h='| '+' | '.join(str(x) for x in header)+' |'
    s='|'+'|'.join('---' for _ in header)+'|'
    r=['| '+' | '.join(str(x) for x in row)+' |' for row in rows]
    return '\n'.join([h,s]+r)

# ---------------- edit distance ----------------
def hamming(a,b):
    if len(a)!=len(b): return None
    return sum(x!=y for x,y in zip(a,b))
def lev(s,t):
    D=[[0]*(len(t)+1) for _ in range(len(s)+1)]
    for i in range(len(s)+1): D[i][0]=i
    for j in range(len(t)+1): D[0][j]=j
    for i in range(1,len(s)+1):
        for j in range(1,len(t)+1):
            D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(s[i-1]!=t[j-1]))
    return D
def lev_trace(s,t,D):
    i,j=len(s),len(t);ops=[];path=[(i,j)]
    while i>0 or j>0:
        if i>0 and j>0 and D[i][j]==D[i-1][j-1]+(s[i-1]!=t[j-1]):
            ops.append(('match '+s[i-1]) if s[i-1]==t[j-1] else ('substitute %s→%s'%(s[i-1],t[j-1])));i-=1;j-=1
        elif i>0 and D[i][j]==D[i-1][j]+1:
            ops.append('delete '+s[i-1]);i-=1
        else:
            ops.append('insert '+t[j-1]);j-=1
        path.append((i,j))
    return ops[::-1],set(path)
def grid_md(rowlab,collab,M,path=None,corner='',fmt=f):
    path=path or set()
    header=[corner,'ε']+list(collab)
    rows=[]
    for i,r in enumerate(M):
        lab='ε' if i==0 else rowlab[i-1]
        rows.append([lab]+[('**%s**'%fmt(v) if (i,j) in path else fmt(v)) for j,v in enumerate(r)])
    return tbl(header,rows)

# ---------------- Needleman-Wunsch ----------------
def nw(a,b,m=1,mm=-1,g=-2):
    F=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i in range(len(a)+1): F[i][0]=i*g
    for j in range(len(b)+1): F[0][j]=j*g
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1):
            F[i][j]=max(F[i-1][j-1]+(m if a[i-1]==b[j-1] else mm),F[i-1][j]+g,F[i][j-1]+g)
    return F
def nw_trace(a,b,F,m=1,mm=-1,g=-2):
    i,j=len(a),len(b);A='';B='';path={(i,j)}
    while i>0 or j>0:
        if i>0 and j>0 and F[i][j]==F[i-1][j-1]+(m if a[i-1]==b[j-1] else mm):
            A=a[i-1]+A;B=b[j-1]+B;i-=1;j-=1
        elif i>0 and F[i][j]==F[i-1][j]+g:
            A=a[i-1]+A;B='_'+B;i-=1
        else:
            A='_'+A;B=b[j-1]+B;j-=1
        path.add((i,j))
    return A,B,path

# ---------------- DTW ----------------
def dtw(a,b,band=0,mode='std'):
    N,M=len(a),len(b);D=[[INF]*(M+1) for _ in range(N+1)];D[0][0]=0
    pred={}
    def g(i,j): return INF if i<0 or j<0 else D[i][j]
    for i in range(1,N+1):
        for j in range(1,M+1):
            if band and abs(i-j)>band: continue
            c=abs(a[i-1]-b[j-1])
            if mode=='std': cand=[(g(i-1,j-1),i-1,j-1),(g(i-1,j),i-1,j),(g(i,j-1),i,j-1)]
            else: cand=[(g(i-1,j-1),i-1,j-1),(g(i-2,j-1),i-2,j-1),(g(i-1,j-2),i-1,j-2)]
            best=min(cand,key=lambda x:x[0])
            D[i][j]=c+best[0];pred[(i,j)]=(best[1],best[2])
    return D,pred
def dtw_path(D,pred):
    N=len(D)-1;M=len(D[0])-1
    if D[N][M]==INF: return None
    i,j=N,M;p=[(i,j)]
    while (i,j)!=(1,1):
        pi,pj=pred[(i,j)]
        if pi<1 or pj<1: break
        i,j=pi,pj;p.append((i,j))
    return p[::-1]
def dtw_md(a,b,D,path=None):
    path=set(path or [])
    header=['']+['ε']+[str(x) for x in b]
    rows=[]
    for i in range(len(D)):
        lab='ε' if i==0 else str(a[i-1])
        rows.append([lab]+[('**%s**'%f(v) if (i,j) in path else f(v)) for j,v in enumerate(D[i])])
    return tbl(header,rows)

# ---------------- HMM ----------------
def viterbi(pi,A,B,obs,logspace=False,base=2):
    S=len(pi);T=len(obs)
    phi=[[0]*S for _ in range(T)];bp=[[0]*S for _ in range(T)]
    lg=(lambda x: math.log(x,base)) if logspace else None
    for j in range(S):
        phi[0][j]=(lg(pi[j])+lg(B[j][obs[0]])) if logspace else pi[j]*B[j][obs[0]]
    for t in range(1,T):
        for j in range(S):
            if logspace: c=[phi[t-1][i]+lg(A[i][j]) for i in range(S)]
            else: c=[phi[t-1][i]*A[i][j] for i in range(S)]
            k=max(range(S),key=lambda i:c[i]);bp[t][j]=k
            phi[t][j]=(c[k]+lg(B[j][obs[t]])) if logspace else c[k]*B[j][obs[t]]
    q=max(range(S),key=lambda j:phi[T-1][j]);path=[q]
    for t in range(T-1,0,-1):
        q=bp[t][q];path.append(q)
    return phi,bp,path[::-1]
def forward(pi,A,B,obs):
    S=len(pi);T=len(obs);al=[[0]*S for _ in range(T)]
    for j in range(S): al[0][j]=pi[j]*B[j][obs[0]]
    for t in range(1,T):
        for j in range(S):
            al[t][j]=sum(al[t-1][i]*A[i][j] for i in range(S))*B[j][obs[t]]
    return al

# ---------------- LM ----------------
def softmax(x,T=1.0):
    m=max(x);e=[math.exp((v-m)/T) for v in x];s=sum(e);return [v/s for v in e]
def sigmoid(x): return 1/(1+math.exp(-x))

# ---------------- BPE ----------------
def bpe(words,k,endmark=False,verbose=True):
    W={tuple(w+('</w>' if endmark else '')) if not endmark else tuple(list(w)+['</w>']):c for w,c in words.items()}
    steps=[]
    for _ in range(k):
        pc={}
        for w,c in W.items():
            for x,y in zip(w,w[1:]): pc[(x,y)]=pc.get((x,y),0)+c
        if not pc: break
        mx=max(pc.values());cands=sorted([p for p,v in pc.items() if v==mx])
        best=cands[0]
        steps.append((best,mx,dict(pc),len(cands)>1))
        nw_={}
        for w,c in W.items():
            o=[];i=0
            while i<len(w):
                if i<len(w)-1 and (w[i],w[i+1])==best: o.append(w[i]+w[i+1]);i+=2
                else: o.append(w[i]);i+=1
            nw_[tuple(o)]=nw_.get(tuple(o),0)+c
        W=nw_
    return steps,W
def bpe_encode(word,steps,endmark=False):
    s=list(word)+(['</w>'] if endmark else [])
    for (x,y),_,_,_ in steps:
        o=[];i=0
        while i<len(s):
            if i<len(s)-1 and s[i]==x and s[i+1]==y: o.append(x+y);i+=2
            else: o.append(s[i]);i+=1
        s=o
    return s

# ---------------- CTC ----------------
def collapse(s,blank='-'):
    o='';p=None
    for c in s:
        if c!=p and c!=blank: o+=c
        p=c
    return o
def ctc_bruteforce(probs,target,alphabet,blank='-'):
    # probs: list over time of dict symbol->prob
    T=len(probs);tot=0;al=[]
    for path in itertools.product(alphabet,repeat=T):
        if collapse(''.join(path),blank)==target:
            p=1
            for t,c in enumerate(path): p*=probs[t][c]
            tot+=p;al.append((''.join(path),p))
    return tot,al
def ctc_forward(probs,target,blank='-'):
    Y=[blank]
    for c in target: Y+= [c,blank]
    S=len(Y);T=len(probs)
    al=[[0.0]*S for _ in range(T)]
    al[0][0]=probs[0][blank]
    if S>1: al[0][1]=probs[0][Y[1]]
    for t in range(1,T):
        for s in range(S):
            v=al[t-1][s]
            if s>=1: v+=al[t-1][s-1]
            if s>=2 and Y[s]!=blank and Y[s]!=Y[s-2]: v+=al[t-1][s-2]
            al[t][s]=v*probs[t][Y[s]]
    P=al[T-1][S-1]+(al[T-1][S-2] if S>=2 else 0)
    return Y,al,P

# ---------------- WER ----------------
def wer_ops(ref,hyp):
    D=lev(ref,hyp);i,j=len(ref),len(hyp);S=De=I=0;ops=[]
    while i>0 or j>0:
        if i>0 and j>0 and D[i][j]==D[i-1][j-1]+(ref[i-1]!=hyp[j-1]):
            if ref[i-1]!=hyp[j-1]: S+=1;ops.append('sub %s→%s'%(ref[i-1],hyp[j-1]))
            i-=1;j-=1
        elif i>0 and D[i][j]==D[i-1][j]+1:
            De+=1;ops.append('del '+ref[i-1]);i-=1
        else:
            I+=1;ops.append('ins '+hyp[j-1]);j-=1
    return S,De,I,ops[::-1]

# ---------------- forced alignment (monotonic) ----------------
def forced_align(logp):  # logp[t][s]: log prob of token s at time t ; each frame to one token, tokens in order, each >=1 frame
    T=len(logp);S=len(logp[0])
    V=[[-INF]*S for _ in range(T)];B=[[0]*S for _ in range(T)]
    V[0][0]=logp[0][0]
    for t in range(1,T):
        for s in range(S):
            stay=V[t-1][s];adv=V[t-1][s-1] if s>0 else -INF
            if stay>=adv: V[t][s]=stay+logp[t][s];B[t][s]=s
            else: V[t][s]=adv+logp[t][s];B[t][s]=s-1
    s=S-1;path=[s]
    for t in range(T-1,0,-1):
        s=B[t][s];path.append(s)
    return V,path[::-1]
