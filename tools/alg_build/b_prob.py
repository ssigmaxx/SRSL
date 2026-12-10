from lib import *
from doc import *
import re

def matpow(P,n):
    S=len(P);R=[[1 if i==j else 0 for j in range(S)] for i in range(S)]
    for _ in range(n):
        R=[[sum(R[i][k]*P[k][j] for k in range(S)) for j in range(S)] for i in range(S)]
    return R
def mat_md(M,names,nd=4):
    return tbl(['from \\ to']+names,[[names[i]]+[fp(v,nd) for v in M[i]] for i in range(len(M))])

def run():
    part('PART II — Probability, language models and decoding (decks 04, 05, 08, 09)','Counting, multiplying probabilities, and choosing the best path.')
    # ---------------- 6 Markov ----------------
    algo(6,'Markov chain probabilities','weather questions: probability of a sequence, of "rain in two days", long-run behaviour',
     'A model of a sequence of **observable states** where the next state depends **only on the current state** (Markov property). All probabilities are stored in a **transition matrix** whose rows sum to 1.',
     ['Write the transition matrix P (row = from, column = to).','**One step:** read P[i][j].','**A given sequence** s₀→s₁→…→sₖ: multiply the transitions P[s₀][s₁]·P[s₁][s₂]·….','**"State j after n days"** (any path): sum over all paths = the entry [i][j] of **Pⁿ** (matrix power).','**Long-run behaviour:** the stationary distribution π solves π = πP with Σπ = 1.','Check the order: a first-order chain ignores everything before "today".'],
     'The Markov assumption cuts the history to one step, so the whole model is just a small table. It is the basis of n-gram models (history of n−1 words) and HMMs (hidden states).',
     'P(s₀,…,sₖ) = Π P[sₜ][sₜ₊₁]; n-step probabilities = Pⁿ.',
     'Rows (from) sum to 1, columns do not. "Yesterday" does not matter for a first-order chain. Do not forget to sum over all intermediate states for n-step questions.')
    names=['Sunny','Cloudy','Rainy'];P=[[0.8,0.15,0.05],[0.2,0.5,0.3],[0.2,0.2,0.6]]
    pm='Transition matrix used in all examples (row = today, column = tomorrow):\n\n'+mat_md(P,names,2)+'\n\n'
    ex(1,'Probability of a given weather sequence','Today is sunny. What is the probability that the next three days are Sunny, Cloudy, Rainy (in this order)?',pm+'P = P[S][S]·P[S][C]·P[C][R] = 0.8 · 0.15 · 0.3 = **%s**.'%fp(0.8*0.15*0.3,4),'0.036')
    paths=[('Sunny','Rainy'),('Cloudy','Rainy'),('Rainy','Rainy')]
    tot=0;lines=[]
    for mid in names:
        p=P[1][names.index(mid)]*P[names.index(mid)][2];tot+=p;lines.append('Cloudy → %s → Rainy: %s · %s = %s'%(mid,fp(P[1][names.index(mid)],2),fp(P[names.index(mid)][2],2),fp(p,4)))
    ex(2,'Rain in two days (sum over paths)','Today is cloudy. What is the probability that it rains in two days?',pm+'All paths of length 2 ending in Rainy:\n\n'+'\n'.join('- '+l for l in lines)+'\n\nSum = **%s**. (This equals entry [Cloudy][Rainy] of P².)'%fp(tot,4),fp(tot,2))
    P2=matpow(P,2);P3=matpow(P,3)
    ex(3,'Three days ahead with matrix powers','Today is sunny. What is the probability that it is sunny in three days?',pm+'Compute P² and P³:\n\nP²\n\n'+mat_md(P2,names)+'\n\nP³\n\n'+mat_md(P3,names)+'\n\nEntry [Sunny][Sunny] of P³ = **%s**.'%fp(P3[0][0],4),fp(P3[0][0],3))
    ex(4,'"It rained yesterday and is cloudy today"','Given that it rained yesterday and is cloudy today, what is the probability of sun tomorrow (first-order chain)?',pm+'A first-order chain only looks at **today**: P[Cloudy][Sunny] = 0.2. Yesterday (rainy) is ignored; that is exactly the Markov property. (A second-order chain would need a table indexed by two days.)','0.2')
    # stationary
    pi=[1/3]*3
    for _ in range(2000): pi=[sum(pi[i]*P[i][j] for i in range(3)) for j in range(3)]
    # exact: solve
    import fractions
    ex(5,'Long-run (stationary) distribution','What fraction of days is sunny / cloudy / rainy in the long run?',pm+'Solve π = πP with π_S + π_C + π_R = 1:\n\n- π_S = 0.8π_S + 0.2π_C + 0.2π_R\n- π_C = 0.15π_S + 0.5π_C + 0.2π_R\n- π_R = 0.05π_S + 0.3π_C + 0.6π_R\n\nSolving (or multiplying a start vector by P many times) gives:\n\n'+tbl(names,[[fp(x,4) for x in pi]])+'\n\nCheck: sum = %s, and π·P = π.'%fp(sum(pi),4),'about %.0f %% sunny, %.0f %% cloudy, %.0f %% rainy'%(pi[0]*100,pi[1]*100,pi[2]*100))

    # ---------------- 7 n-gram ----------------
    algo(7,'N-gram language model: MLE, smoothing, interpolation, perplexity','compute bigram probabilities; probability of a sentence; add-1 / add-k; perplexity of a test set',
     'A language model that estimates the probability of the next word from the previous n−1 words using **counts** from a training corpus.',
     ['Add sentence markers `<s>` and `</s>` to every sentence.','**MLE:** P(w | prev) = count(prev w) / count(prev).','**Sentence probability:** chain rule + Markov assumption: multiply the bigram probabilities (use log-space in practice).','**Smoothing** (zero counts!): add-1: (c+1)/(count(prev)+V); add-k: (c+k)/(count(prev)+kV); or **interpolation** λ₁·P(w|prev)+λ₂·P(w).','**Perplexity** of a test set with N predicted words: PP = exp(−(1/N)·Σ ln P(wᵢ|prev)).'],
     'Counting is the maximum-likelihood estimate; it overfits (unseen n-grams get probability 0 and make perplexity infinite), so smoothing moves a little probability mass to unseen events. Perplexity is the standard intrinsic metric (average branching factor).',
     'P(wᵢ|wᵢ₋₁)=c(wᵢ₋₁wᵢ)/c(wᵢ₋₁); PP = P(W)^(−1/N). Lower perplexity = better.',
     'V counts word types **including** `</s>` (and sometimes `<s>`; state what you use). Count N for perplexity = predicted tokens (`</s>` included, `<s>` not). Never train on the test set.')
    corpus=['<s> I am Sebastian </s>','<s> Sebastian I am </s>','<s> I do not like cauliflower </s>']
    uni={};bi={}
    for s in corpus:
        t=s.split()
        for a in t: uni[a]=uni.get(a,0)+1
        for a,b in zip(t,t[1:]): bi[(a,b)]=bi.get((a,b),0)+1
    V=len(uni)
    cm='Training corpus (3 sentences):\n\n'+'\n'.join('- `%s`'%s for s in corpus)+'\n\nCounts: '+', '.join('c(%s)=%d'%(k,v) for k,v in sorted(uni.items()))+'.  V = %d word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).\n\n'%V
    mle=lambda a,b: bi.get((a,b),0)/uni[a]
    ex(1,'Bigram MLE probabilities',cm+'Compute P(I | `<s>`), P(am | I), P(do | I), P(Sebastian | am).','',"")
    OUT.pop();OUT.pop();OUT.pop();OUT.pop();OUT.pop()  # remove placeholder (rewritten below)
    rows=[]
    for a,b in [('<s>','I'),('I','am'),('I','do'),('am','Sebastian')]:
        rows.append(['P(%s | %s)'%(b,a),'c(%s %s)=%d'%(a,b,bi.get((a,b),0)),'c(%s)=%d'%(a,uni[a]),str(Fraction(bi.get((a,b),0),uni[a])),fp(mle(a,b),4)])
    ex(1,'Bigram MLE probabilities',cm+'Compute P(I | `<s>`), P(am | I), P(do | I), P(Sebastian | am).',tbl(['quantity','numerator','denominator','fraction','value'],rows),'2/3, 2/3, 1/3, 1/2')
    sent=['<s>','I','am','Sebastian','</s>'];pr=1;fl=[];lg=0
    for a,b in zip(sent,sent[1:]):
        p=mle(a,b);pr*=p;lg+=math.log(p);fl.append('P(%s|%s)=%s'%(b,a,str(Fraction(bi[(a,b)],uni[a]))))
    ex(2,'Probability of a sentence',cm+'What is the probability of `<s> I am Sebastian </s>`?','Chain rule with the bigram approximation:\n\n'+' · '.join(fl)+' = **%s** = %s.\n\nIn log space: ln P = %s (add logs instead of multiplying to avoid underflow).'%(str(Fraction(round(pr*36),36)) if False else str(Fraction(pr).limit_denominator(100)),fp(pr,4),f(lg,4)),'1/9 ≈ 0.111')
    unseen=('do','like');add1=lambda a,b:(bi.get((a,b),0)+1)/(uni[a]+V)
    ex(3,'Add-1 (Laplace) smoothing',cm+'Without smoothing P(like | do) = 0 because "do like" never occurs. Compute add-1 estimates for P(am | I), P(like | do) and P(not | do).',tbl(['quantity','MLE','add-1 formula','add-1 value'],[['P(am|I)',fp(mle('I','am'),4),'(%d+1)/(%d+%d)'%(bi[('I','am')],uni['I'],V),fp(add1('I','am'),4)],['P(like|do)',fp(mle('do','like'),4),'(%d+1)/(%d+%d)'%(bi.get(('do','like'),0),uni['do'],V),fp(add1('do','like'),4)],['P(not|do)',fp(mle('do','not'),4),'(%d+1)/(%d+%d)'%(bi.get(('do','not'),0),uni['do'],V),fp(add1('do','not'),4)]])+'\n\nAdd-1 takes mass from seen bigrams (0.667 → 0.25 for "I am") and gives it to unseen ones — a very large shift, which is why it is not used for real n-gram LMs.','P(am|I)=0.25, P(like|do)=0.1, P(not|do)=0.2')
    Ntok=sum(v for k,v in uni.items() if k!='<s>')
    lam1,lam2=0.7,0.3;pu=uni['am']/Ntok;pb=mle('I','am');pint=lam1*pb+lam2*pu
    ex(4,'Linear interpolation',cm+'Interpolate bigram and unigram with λ₁ = 0.7, λ₂ = 0.3 for P(am | I). The unigram probability is P(am) = c(am)/N with N = %d tokens (all tokens except `<s>`).'%Ntok,'P(am) = %d/%d = %s.\n\nP̂(am | I) = 0.7·P(am|I) + 0.3·P(am) = 0.7·%s + 0.3·%s = **%s**.\n\nAlso for an unseen bigram, e.g. P̂(like | do) = 0.7·0 + 0.3·%s = %s > 0.'%(uni['am'],Ntok,fp(pu,4),fp(pb,4),fp(pu,4),fp(pint,4),fp(uni['like']/Ntok,4),fp(0.3*uni['like']/Ntok,4)),fp(pint,4))
    test=['<s>','I','do','like','</s>']
    mlp=[mle(a,b) for a,b in zip(test,test[1:])]
    a1=[add1(a,b) for a,b in zip(test,test[1:])]
    pp=lambda ps: math.exp(-sum(math.log(p) for p in ps if p>0)/len(ps)) if all(p>0 for p in ps) else INF
    ex(5,'Perplexity of a test sentence',cm+'Test sentence `<s> I do like </s>` (N = 4 predicted words: I, do, like, `</s>`). Compute the perplexity (a) with MLE and (b) with add-1 smoothing.',tbl(['bigram','MLE','add-1'],[['P(%s|%s)'%(b,a),fp(m,4),fp(x,4)] for (a,b),m,x in zip(zip(test,test[1:]),mlp,a1)])+'\n\n(a) MLE: P(like | do) = 0, so P(sentence) = 0 and PP = (0)^(−1/4) = **∞**.\n\n(b) add-1: P(sentence) = %s, so PP = P^(−1/4) = **%s**.'%(fp(math.prod(a1),6),f(pp(a1),2)),'MLE → ∞ (smoothing needed), add-1 → %s'%f(pp(a1),2))

    # ---------------- 8 sampling ----------------
    algo(8,'Decoding by sampling: softmax, temperature, top-k, top-p','given logits compute probabilities, change the temperature, apply top-k/top-p',
     'How a language model turns **logits** (raw scores) into the **next token**: softmax gives probabilities; greedy picks the largest; sampling draws from the distribution, optionally reshaped by temperature, top-k or top-p.',
     ['**Softmax:** pᵢ = exp(zᵢ/T) / Σ exp(zⱼ/T).','**Temperature T:** T<1 sharpens (more greedy), T>1 flattens (more random), T→0 = greedy, T→∞ = uniform.','**Top-k:** keep the k most probable tokens, set the rest to 0, renormalise.','**Top-p (nucleus):** keep the smallest set of tokens whose cumulative probability ≥ p, renormalise.','**Sample** by drawing u∈[0,1) and picking the first token whose cumulative probability exceeds u.'],
     'Greedy is repetitive and dull; pure sampling can pick nonsense from the long tail. Temperature/top-k/top-p trade off coherence against diversity.',
     'softmax(z/T); top-k keeps k tokens; top-p keeps the smallest set with cumulative ≥ p.',
     'Dividing by T happens **before** softmax. Top-k/top-p renormalise afterwards. Greedy = argmax (no randomness).')
    z=[2.0,1.0,0.1,-1.0];tk=['the','a','cat','xyz']
    p1=softmax(z)
    ex(1,'Softmax and greedy','Logits z = %s for tokens %s. Give the probabilities and the greedy choice.'%(z,tk),'exp(z−max) = %s → normalise.\n\n'%[fp(math.exp(v-max(z)),4) for v in z]+tbl(['token']+tk,[['logit']+z,['probability']+[fp(x,4) for x in p1]])+'\n\nGreedy takes the largest probability: **%s**.'%tk[p1.index(max(p1))],'p = %s; greedy = "%s"'%([fp(x,3) for x in p1],tk[0]))
    rows=[]
    for T in [0.5,1,2]: rows.append(['T = %s'%T]+[fp(x,4) for x in softmax(z,T)])
    ex(2,'Temperature','Recompute the probabilities with T = 0.5, 1 and 2.',tbl(['']+tk,rows)+'\n\nLow temperature concentrates probability on "%s" (%s at T=0.5); high temperature spreads it (only %s at T=2).'%(tk[0],fp(softmax(z,0.5)[0],3),fp(softmax(z,2)[0],3)),'T=0.5 → %s, T=1 → %s, T=2 → %s for the top token'%(fp(softmax(z,0.5)[0],3),fp(softmax(z,1)[0],3),fp(softmax(z,2)[0],3)))
    order=sorted(range(4),key=lambda i:-p1[i]);k2=order[:2];s2=sum(p1[i] for i in k2)
    ex(3,'Top-k (k = 2)','Apply top-k = 2 to the T = 1 distribution from example 1.','Keep the two largest: %s (%s and %s). Their sum is %s. Renormalise: %s.'%(', '.join(tk[i] for i in k2),fp(p1[k2[0]],4),fp(p1[k2[1]],4),fp(s2,4),', '.join('%s: %s'%(tk[i],fp(p1[i]/s2,4)) for i in k2)),', '.join('%s %s'%(tk[i],fp(p1[i]/s2,3)) for i in k2))
    cum=0;keep=[]
    for i in order:
        keep.append(i);cum+=p1[i]
        if cum>=0.9: break
    sk=sum(p1[i] for i in keep)
    ex(4,'Top-p / nucleus (p = 0.9)','Apply top-p = 0.9 to the same distribution.','Sort descending and add up: '+', '.join('%s (cum %s)'%(tk[i],fp(sum(p1[j] for j in order[:n+1]),4)) for n,i in enumerate(order))+'.\n\nThe smallest set with cumulative ≥ 0.9 is {%s} (cum %s). Renormalise: %s.'%(', '.join(tk[i] for i in keep),fp(sk,4),', '.join('%s: %s'%(tk[i],fp(p1[i]/sk,4)) for i in keep)),'nucleus = {%s}'%', '.join(tk[i] for i in keep))
    kk=keep;ps=[p1[i]/sk for i in kk];cs=[];c=0
    for q in ps: c+=q;cs.append(c)
    u=[0.30,0.80,0.95]
    def pick(u): return next(kk[i] for i,c in enumerate(cs) if u<c) if u<cs[-1] else kk[-1]
    ex(5,'Drawing a sample','Using the nucleus distribution from example 4, which token is chosen for the random numbers u = 0.30, 0.80, 0.95?','Cumulative probabilities: '+', '.join('%s: %s'%(tk[i],fp(c_,4)) for i,c_ in zip(kk,cs))+'.\n\nPick the first token whose cumulative value exceeds u:\n\n'+tbl(['u','chosen token'],[[x,tk[pick(x)]] for x in u]),', '.join('u=%s → %s'%(x,tk[pick(x)]) for x in u))

    # ---------------- 9 Viterbi ----------------
    algo(9,'Viterbi algorithm (and the forward algorithm)','run Viterbi on a small HMM; give the best state sequence and its probability; compare with forward',
     'Dynamic programming for an **HMM**: finds the **most likely sequence of hidden states** for a sequence of observations. The **forward algorithm** is the same table with a sum instead of a max and gives the total likelihood of the observations.',
     ['Given π (start), A (transitions), B (emissions) and observations o₁…o_T.','**Init:** φ₁(j) = πⱼ · bⱼ(o₁).','**Recursion:** φₜ(j) = maxᵢ [ φₜ₋₁(i)·aᵢⱼ ] · bⱼ(oₜ); store the argmax i as backpointer ψₜ(j).','**End:** P* = maxⱼ φ_T(j) and the last state qⱼ.','**Backtrack** through ψ to get the state sequence.','(Forward: replace max by Σ; the result P(O) = Σⱼ α_T(j).)'],
     'The best path into a state at time t must extend the best path into some previous state (Bellman). So only one path per state has to be kept: T·S² work instead of Sᵀ paths.',
     'Time O(T·S²), memory O(T·S). In practice use log probabilities.',
     'Do not forget the emission factor at t=1. Break ties consistently. Viterbi gives the best **path**; forward gives the probability of the **observations** (sum over all paths), which is larger.')
    S2=['Sunny','Rainy'];O2=['no-umbrella','umbrella'];pi2=[0.6,0.4];A2=[[0.7,0.3],[0.4,0.6]];B2=[[0.9,0.1],[0.2,0.8]]
    def vit_example(pi,A,B,obs,sn,on,title,problem_extra,nd=5):
        phi,bp,path=viterbi(pi,A,B,obs)
        rows=[]
        for t in range(len(obs)):
            rows.append(['t=%d (%s)'%(t+1,on[obs[t]])]+[fp(phi[t][j],nd)+('' if t==0 else ' ← '+sn[bp[t][j]]) for j in range(len(pi))])
        T=len(obs);j=path[-1]
        return tbl(['']+sn,rows)+'\n\nBest final value = %s in state %s. Backtracking through the arrows gives **%s**.'%(fp(phi[-1][j],nd),sn[j],' → '.join(sn[q] for q in path)),path,phi
    m1='HMM: π = %s, transitions A = %s, emissions B (rows = state; columns = %s).\n\n'%(pi2,A2,O2)+tbl(['']+O2,[[S2[i]]+B2[i] for i in range(2)])+'\n\n'
    obs=[0,1,1];body,path,phi=vit_example(pi2,A2,B2,obs,S2,O2,'','')
    ex(1,'Two states, three observations (the lecture style)',m1+'Observations: no-umbrella, umbrella, umbrella. Find the most likely weather sequence.','**Init** φ₁(S)=0.6·0.9=0.54, φ₁(R)=0.4·0.2=0.08. **Recursion** φₜ(j)=max over i of φₜ₋₁(i)·aᵢⱼ times b. The table shows φ and the backpointer (arrow = best previous state):\n\n'+body,'%s with probability %s'%(' → '.join(S2[q] for q in path),fp(max(phi[-1]),5)))
    obs=[1,1,0,0];body,path,phi=vit_example(pi2,A2,B2,obs,S2,O2,'','')
    ex(2,'Same HMM, four different observations',m1+'Observations: umbrella, umbrella, no-umbrella, no-umbrella.',body,'%s'%(' → '.join(S2[q] for q in path)))
    S3=['Sunny','Cloudy','Rainy'];A3=P;B3=[[0.9,0.1],[0.6,0.4],[0.2,0.8]];pi3=[1/3,1/3,1/3];obs=[1,1,0]
    body,path,phi=vit_example(pi3,A3,B3,obs,S3,O2,'','')
    ex(3,'Three hidden states (weather chain from lecture 04)','Transitions: the weather matrix of algorithm 6. Emissions P(umbrella): Sunny 0.1, Cloudy 0.4, Rainy 0.8. Uniform start. Observations: umbrella, umbrella, no-umbrella.',body,' → '.join(S3[q] for q in path))
    # CpG Durbin
    SH=['H','L'];piC=[0.5,0.5];AC=[[0.5,0.5],[0.4,0.6]];BC=[[0.2,0.3,0.3,0.2],[0.3,0.2,0.2,0.3]];seq='GGCACTGAA';idx={'A':0,'C':1,'G':2,'T':3}
    obsC=[idx[c] for c in seq]
    phi,bp,path=viterbi(piC,AC,BC,obsC,logspace=True,base=2)
    rows=[]
    for t,c in enumerate(seq): rows.append(['%d %s'%(t+1,c)]+[f(phi[t][j],2)+('' if t==0 else ' ← '+SH[bp[t][j]]) for j in range(2)])
    ex(4,'Log-space Viterbi on DNA (CpG islands)','Two hidden states: H (high GC content) and L (low). π = (0.5, 0.5); A: H→H 0.5, H→L 0.5, L→H 0.4, L→L 0.6. Emissions: H: A 0.2, C 0.3, G 0.3, T 0.2; L: A 0.3, C 0.2, G 0.2, T 0.3. Sequence `%s`. Use log₂ probabilities.'%seq,'In log space products become sums: φₜ(j) = max [ φₜ₋₁(i) + log₂ aᵢⱼ ] + log₂ bⱼ(oₜ).\n\n'+tbl(['t, symbol','H','L'],rows)+'\n\nBest final log₂ probability: %s. Backtrack: **%s** (probability %s).'%(f(max(phi[-1]),2),''.join(SH[q] for q in path),fp(2**max(phi[-1]),8)),'%s, log₂P = %s'%(''.join(SH[q] for q in path),f(max(phi[-1]),2)))
    al=forward(pi2,A2,B2,[0,1,1]);Pf=sum(al[-1])
    phi1,_,_=viterbi(pi2,A2,B2,[0,1,1])
    ex(5,'Forward algorithm (likelihood of the observations)',m1+'What is the probability of observing no-umbrella, umbrella, umbrella (summing over all hidden weather sequences)? Compare with the Viterbi probability.',tbl(['']+S2,[['t=%d α'%(t+1)]+[fp(al[t][j],6) for j in range(2)] for t in range(3)])+'\n\nα₁(j) = πⱼbⱼ(o₁); αₜ(j) = [ Σᵢ αₜ₋₁(i)aᵢⱼ ] · bⱼ(oₜ). Total P(O) = α₃(Sunny) + α₃(Rainy) = %s.\n\nViterbi probability of the best path: %s. The forward value is larger because it includes **all** paths.'%(fp(Pf,6),fp(max(phi1[-1]),6)),'P(O) = %s (best single path %s)'%(fp(Pf,5),fp(max(phi1[-1]),5)))

    # ---------------- 10 TF-IDF ----------------
    algo(10,'TF-IDF and document ranking','compute TF, IDF, TF-IDF; rank documents for a query; compare documents',
     'A weighting for words in documents: a word is important if it is **frequent in this document (TF)** but **rare across the collection (IDF)**.',
     ['Tokenise (lower-case words).','**TF(t,d)** = count of t in d, normalised: here count / (max count in d) as on the slide (or count/length).','**IDF(t)** = ln(N / df(t)); N = #documents, df = #documents containing t.','**TF-IDF(t,d)** = TF · IDF.','**Query score** of a document = sum of TF-IDF of the query terms (bag of words: order irrelevant).','Compare documents with cosine similarity of their TF-IDF vectors.'],
     'Words that appear everywhere (the, wine in wine reviews) do not distinguish documents; IDF → 0 for them. Rare, specific words get high weight.',
     'TF-IDF = (count/max count) · ln(N/df).',
     'State the log base and the TF normalisation. A term in all documents has IDF = 0. df counts documents, not occurrences.')
    docs={'D1':'the red car stops at the red traffic light','D2':'the red bus stops at the yellow traffic light','D3':'the blue bus stops at the yellow traffic light'}
    toks={d:t.split() for d,t in docs.items()};N=len(docs)
    vocab=sorted(set(w_ for t in toks.values() for w_ in t))
    df={w_:sum(1 for t in toks.values() if w_ in t) for w_ in vocab}
    idf={w_:math.log(N/df[w_]) for w_ in vocab}
    def tf(d):
        c={};
        for w_ in toks[d]: c[w_]=c.get(w_,0)+1
        m=max(c.values());return {w_:c.get(w_,0)/m for w_ in vocab},c
    tfv={d:tf(d)[0] for d in docs};cnt={d:tf(d)[1] for d in docs}
    tfidf={d:{w_:tfv[d][w_]*idf[w_] for w_ in vocab} for d in docs}
    dm='Collection (N = 3):\n\n'+'\n'.join('- **%s**: %s'%(d,t) for d,t in docs.items())+'\n\n'
    ex(1,'Term frequency (normalised by the maximum count)',dm+'Compute TF for every term of D1.',tbl(['term','count in D1','TF = count / max count (max = %d)'%max(cnt['D1'].values())],[[w_,cnt['D1'].get(w_,0),f(tfv['D1'][w_],3)] for w_ in vocab if cnt['D1'].get(w_,0)]),'TF(red,D1)=1, TF(the,D1)=1, all others 0.5')
    ex(2,'Inverse document frequency',dm+'Compute df and IDF = ln(3/df) for all terms.',tbl(['term','df','IDF = ln(3/df)'],[[w_,df[w_],f(idf[w_],3)] for w_ in vocab])+'\n\n"the", "stops", "at", "traffic", "light" appear in every document → IDF 0 (useless for ranking). "car" and "blue" appear in one document → IDF = ln 3 = %s (most distinctive).'%f(math.log(3),3),'IDF(the)=0, IDF(red)=IDF(bus)=IDF(yellow)=0.405, IDF(car)=IDF(blue)=1.099')
    ex(3,'TF-IDF vectors',dm+'Compute the TF-IDF vectors of all three documents.',tbl(['term']+list(docs),[[w_]+[f(tfidf[d][w_],3) for d in docs] for w_ in vocab]),'e.g. TF-IDF(car,D1)=0.549, TF-IDF(red,D1)=0.405, TF-IDF(the,·)=0')
    def score(q,d): return sum(tfidf[d][w_] for w_ in q.split())
    q1='red car';sc={d:score(q1,d) for d in docs}
    ex(4,'Ranking for a query',dm+'Rank the documents for the query "%s" (sum of TF-IDF of the query terms). Does the order of the query words matter?'%q1,tbl(['document','TF-IDF(red)','TF-IDF(car)','score'],[[d,f(tfidf[d]['red'],3),f(tfidf[d]['car'],3),f(sc[d],3)] for d in docs])+'\n\nRanking: %s. The order of query words does **not** matter (bag of words).'%' > '.join(sorted(docs,key=lambda d:-sc[d])),' > '.join('%s (%s)'%(d,f(sc[d],3)) for d in sorted(docs,key=lambda d:-sc[d])))
    def cos(u,v):
        dot=sum(a*b for a,b in zip(u,v));nu=math.sqrt(sum(a*a for a in u));nv=math.sqrt(sum(b*b for b in v));return dot/(nu*nv) if nu*nv else 0
    vec={d:[tfidf[d][w_] for w_ in vocab] for d in docs}
    pairs=[('D1','D2'),('D2','D3'),('D1','D3')]
    ex(5,'Document similarity with cosine',dm+'Compute the cosine similarity of the TF-IDF vectors for every pair.',tbl(['pair','cosine'],[['%s–%s'%p,f(cos(vec[p[0]],vec[p[1]]),3)] for p in pairs])+'\n\nD2 and D3 share "bus", "yellow" (the distinctive words), so they are the most similar pair.',', '.join('cos(%s,%s)=%s'%(a,b,f(cos(vec[a],vec[b]),3)) for a,b in pairs))

    # ---------------- 11 cosine / retrieval / MMR ----------------
    algo(11,'Cosine similarity, top-k retrieval (RAG) and MMR','compute cosine; rank chunks for a query; choose diverse results with MMR',
     '**Cosine similarity** measures the **angle** between two vectors (direction = content). In RAG, the query and the document chunks are embedded as vectors and the **top-k most similar chunks** are retrieved. **MMR** re-ranks to avoid redundant results.',
     ['**cos(a,b)** = (a·b) / (‖a‖·‖b‖).','Embed the query and all chunks; compute cos(query, chunk) for every chunk.','Sort descending and keep the top-k.','**MMR:** repeatedly select the chunk maximising λ·sim(q,d) − (1−λ)·max over already selected s of sim(d,s).'],
     'Cosine ignores vector length (long documents are not favoured) and works well in high dimensions where Euclidean distances become similar. MMR trades relevance against redundancy.',
     'cos ∈ [−1,1]; 1 = same direction, 0 = orthogonal. MMR(d) = λ·sim(q,d) − (1−λ)·max_s sim(d,s).',
     'Do not confuse cosine **similarity** (large = similar) with a distance. Normalising vectors makes cosine equal to the dot product.')
    a=[1,2];b=[2,4];c=[2,-1];d_=[-1,-2]
    ex(1,'Direction, not length','Compute cos((1,2),(2,4)), cos((1,2),(2,−1)) and cos((1,2),(−1,−2)).','- (1,2)·(2,4) = 10; ‖(1,2)‖=√5, ‖(2,4)‖=√20 → 10/(√5·√20) = %s (same direction, different length).\n- (1,2)·(2,−1) = 0 → cos = %s (orthogonal).\n- (1,2)·(−1,−2) = −5 → cos = %s (opposite).'%(f(cos(a,b),3),f(cos(a,c),3),f(cos(a,d_),3)),'1, 0, −1')
    q=[1,1,0];chunks={'c1':[2,2,0],'c2':[1,0,1],'c3':[0,1,0],'c4':[1,1,1],'c5':[0,0,3]}
    simq={k:cos(q,v) for k,v in chunks.items()};rk=sorted(simq,key=lambda k:-simq[k])
    ex(2,'Top-2 retrieval','Query vector q = %s. Chunk embeddings: %s. Which two chunks does a top-k = 2 retriever return?'%(q,chunks),tbl(['chunk','vector','q·chunk','‖chunk‖','cosine'],[[k,v,sum(x*y for x,y in zip(q,v)),f(math.sqrt(sum(x*x for x in v)),3),f(simq[k],3)] for k,v in chunks.items()])+'\n\n‖q‖ = √2. Ranking: %s. Top-2 = **%s, %s**. Note that c1 is just a longer copy of q (cosine 1) while its Euclidean distance would be larger.'%(', '.join('%s (%s)'%(k,f(simq[k],3)) for k in rk),rk[0],rk[1]),'%s and %s'%(rk[0],rk[1]))
    short=[1,1];long=[10,10];other=[3,0]
    eu=lambda u,v:math.sqrt(sum((x-y)**2 for x,y in zip(u,v)))
    ex(3,'Cosine vs Euclidean distance','Query (1,1). Document A = (10,10) (same topic, long), document B = (3,0) (different topic, short). Which is closer by cosine, which by Euclidean distance?',tbl(['document','cosine with query','Euclidean distance'],[['A (10,10)',f(cos(short,long),3),f(eu(short,long),3)],['B (3,0)',f(cos(short,other),3),f(eu(short,other),3)]])+'\n\nCosine says A is perfectly similar (same direction). Euclidean distance says B is closer because A is long. For topics/meaning, cosine is the right choice.','cosine → A, Euclidean → B')
    ex(4,'Cosine = dot product after normalisation','Normalise (3,4) and (4,3) to unit length and compute their dot product.','‖(3,4)‖ = 5 → (0.6, 0.8); ‖(4,3)‖ = 5 → (0.8, 0.6).\n\nDot product = 0.6·0.8 + 0.8·0.6 = **%s**. Directly: (3·4+4·3)/(5·5) = 24/25 = 0.96, the same number.'%f(0.96,2),'0.96')
    lam=0.7;sel=[];cand=list(chunks)
    def simcc(x,y): return cos(chunks[x],chunks[y])
    rows=[];
    first=max(cand,key=lambda k:simq[k]);sel.append(first);cand.remove(first)
    rows.append(['step 1',first,'–','–',f(simq[first],3)])
    mm={k:lam*simq[k]-(1-lam)*max(simcc(k,s) for s in sel) for k in cand}
    pick2=max(mm,key=mm.get)
    ex(5,'MMR (λ = 0.7)',"Use the chunks of example 2. First pick the most relevant chunk; then choose the second with MMR(d) = 0.7·sim(q,d) − 0.3·max sim(d, selected).",'First pick: **%s** (cos %s).\n\n'%(first,f(simq[first],3))+tbl(['candidate','sim(q,d)','max sim(d, %s)'%first,'MMR'],[[k,f(simq[k],3),f(simcc(k,first),3),f(mm[k],3)] for k in mm])+'\n\nHighest MMR → **%s**. (With λ = 1 we would simply take the next most similar chunk; a smaller λ prefers chunks that differ from what is already selected.)'%pick2,'select %s then %s'%(first,pick2))

    # ---------------- 12 chunking ----------------
    algo(12,'Chunking with overlap and context budgeting (RAG)','how many chunks; how much context fits; effect of overlap',
     'Splitting documents into **chunks** of fixed size with **overlap** before embedding them, and checking that the retrieved chunks fit into the model\'s **context window**.',
     ['Choose chunk size s and overlap o (in tokens).','The chunk stride is s − o.','Number of chunks for a document of N tokens (N > s): 1 + ⌈(N − s)/(s − o)⌉.','Context budget: system prompt + question + k·s (retrieved chunks) + answer ≤ context window.'],
     'Too-large chunks dilute the relevant signal; too-small chunks lose context; overlap keeps a sentence from being cut off at a boundary. Retrieved text must fit in the context.',
     'chunks = 1 + ⌈(N−s)/(s−o)⌉; prompt tokens ≈ k·s + overhead.',
     'Overlap increases the number of chunks (more storage and cost). Count the question and the answer in the context budget.')
    def nchunks(N,s,o): return 1 if N<=s else 1+math.ceil((N-s)/(s-o))
    cases=[(1000,200,0),(1000,200,50),(5000,500,100),(300,500,50),(12000,400,80)]
    ex(1,'Chunks without overlap','A document has 1000 tokens. Chunk size 200, overlap 0. How many chunks?','Stride = 200 − 0 = 200. 1 + ⌈(1000−200)/200⌉ = 1 + 4 = **5** chunks.','5')
    ex(2,'Adding overlap','Same document, chunk size 200 but overlap 50. How many chunks and what are the start positions?','Stride = 150. Chunks = 1 + ⌈800/150⌉ = 1 + ⌈5.33⌉ = **%d**.\n\nStart positions: %s (the last chunk is shorter).'%(nchunks(1000,200,50),', '.join(str(i*150) for i in range(nchunks(1000,200,50)))),str(nchunks(1000,200,50)))
    ex(3,'Larger document','5000 tokens, size 500, overlap 100: how many chunks, and how many extra tokens does overlap cost in storage?','Stride 400 → 1 + ⌈4500/400⌉ = 1 + 12 = **%d** chunks.\n\nTokens stored ≈ %d chunks × 500 = %d vs the original 5000 (%.0f %% more because of overlap).'%(nchunks(5000,500,100),nchunks(5000,500,100),nchunks(5000,500,100)*500,100*(nchunks(5000,500,100)*500/5000-1)),str(nchunks(5000,500,100)))
    ex(4,'Short document','A note of 300 tokens, chunk size 500: how many chunks?','N ≤ s, so the whole document is **1** chunk (no splitting needed).','1')
    ex(5,'Context budget','Context window 4096 tokens, system prompt 200, question 50, answer reserved 500, chunk size 400. How many chunks (top-k) can you retrieve?','Free space = 4096 − 200 − 50 − 500 = %d tokens. k = ⌊%d / 400⌋ = **%d** chunks.'%(4096-750,4096-750,(4096-750)//400),str((4096-750)//400))

    # ---------------- 13 precision recall ----------------
    algo(13,'Precision, recall, F1 (regex and classifiers)','compute them from counts; fix a regex; choose the metric',
     'Metrics for **retrieval/matching/classification**: **precision** = how many of my positives are correct; **recall** = how many of the real positives I found; **F1** = harmonic mean.',
     ['Count TP (found and correct), FP (found but wrong = false positive), FN (missed = false negative).','Precision = TP/(TP+FP). Recall = TP/(TP+FN).','F1 = 2·P·R/(P+R).','Regex fixing: false negatives → loosen the pattern (raise recall); false positives → tighten it (raise precision).'],
     'Accuracy hides problems on imbalanced data; precision and recall show the two kinds of errors separately. The lecture uses them to improve a regex iteratively.',
     'P = TP/(TP+FP), R = TP/(TP+FN), F1 = 2PR/(P+R).',
     'FP hurts precision, FN hurts recall. High accuracy can be meaningless when one class is rare. F1 uses the harmonic, not the arithmetic, mean.')
    text='The other theology teacher said the idea is there, but The end of the thing then came.'
    targets=[m.start() for m in re.finditer(r'\b[tT]he\b',text)]
    def evalre(pat):
        found=[m.start() for m in re.finditer(pat,text)]
        TP=len(set(found)&set(targets));FP=len(found)-TP;FN=len(targets)-TP
        return found,TP,FP,FN
    for k,pat,desc in [(1,r'the','"the" (lowercase, no boundaries)'),(2,r'[tT]he','[tT]he (adds capital)'),(3,r'\b[tT]he\b','\\b[tT]he\\b (word boundaries)')]:
        found,TP,FP,FN=evalre(pat);P_=TP/(TP+FP);R_=TP/(TP+FN);F=2*P_*R_/(P_+R_)
        ex(k,'Regex iteration: %s'%desc,'Text: "%s"\n\nGoal: find every word "the"/"The" (there are %d). Pattern `%s`. Compute TP, FP, FN, precision, recall, F1.'%(text,len(targets),pat),'Matches found: %d (positions %s).\n\nTP = %d, FP = %d (e.g. "other", "theology", "there", "then", "thing"), FN = %d.\n\nPrecision = %d/%d = %s; recall = %d/%d = %s; F1 = %s.'%(len(found),found,TP,FP,FN,TP,TP+FP,f(P_,3),TP,TP+FN,f(R_,3),f(F,3)),'P = %s, R = %s, F1 = %s'%(f(P_,3),f(R_,3),f(F,3)))
    TP,FP,FN,TN=40,10,20,930
    P_=TP/(TP+FP);R_=TP/(TP+FN);F=2*P_*R_/(P_+R_);acc=(TP+TN)/(TP+FP+FN+TN)
    ex(4,'Spam filter on imbalanced data','1000 emails: TP = 40, FP = 10, FN = 20, TN = 930. Compute accuracy, precision, recall, F1.','Accuracy = (40+930)/1000 = %s.\n\nPrecision = 40/50 = %s. Recall = 40/60 = %s. F1 = 2·%s·%s/(%s+%s) = %s.\n\nAccuracy looks great (97 %%) although one third of the spam is missed (recall 0.667): accuracy is misleading when classes are imbalanced.'%(f(acc,3),f(P_,3),f(R_,3),f(P_,3),f(R_,3),f(P_,3),f(R_,3),f(F,3)),'accuracy %s, precision %s, recall %s, F1 %s'%(f(acc,3),f(P_,3),f(R_,3),f(F,3)))
    ex(5,'Retrieval: top-5 results','A search returns 5 documents, 3 of them relevant. There are 6 relevant documents in total. Compute precision@5 and recall@5.','Precision@5 = 3/5 = 0.6. Recall@5 = 3/6 = 0.5. F1 = 2·0.6·0.5/(0.6+0.5) = %s.'%f(2*0.6*0.5/1.1,3),'P@5 = 0.6, R@5 = 0.5, F1 = %s'%f(2*0.6*0.5/1.1,3))
