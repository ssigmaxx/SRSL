from lib import *
from doc import *

def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def T(A): return [list(r) for r in zip(*A)]
def mat(M,nd=3): return tbl(['']+['c%d'%j for j in range(len(M[0]))],[['r%d'%i]+[f(v,nd) for v in r] for i,r in enumerate(M)])

def run():
    part('PART III — Neural network and Transformer algorithms (decks 07, 08, 09)','Forward passes, attention, tokenisation and routing.')
    # ---------------- 14 FFN ----------------
    algo(14,'Feed-forward layer, activations, softmax and cross-entropy, one gradient step','compute a small forward pass; softmax + loss; one gradient-descent update',
     'A layer computes **h = σ(Wx + b)**: a weighted sum of the inputs plus bias, passed through a non-linearity. Training minimises a loss by **gradient descent**; gradients come from the **chain rule (backpropagation)**.',
     ['**Linear part:** z = Wx + b.','**Activation:** sigmoid 1/(1+e^−z), tanh, ReLU max(0,z), softmax for class probabilities.','**Loss:** cross-entropy −ln p(correct class) or squared error.','**Gradient** of the loss w.r.t. each weight by the chain rule.','**Update:** w ← w − η·∂L/∂w (η = learning rate).'],
     'Without a non-linearity, stacked layers collapse to one linear map. Gradient descent moves the weights in the direction that reduces the loss; backpropagation computes all gradients efficiently.',
     'h = σ(Wx+b); w ← w − η ∂L/∂w; softmax pᵢ = e^zᵢ/Σe^zⱼ.',
     'Apply the bias **before** the activation. Softmax outputs sum to 1. ReLU can "die" (always 0). Keep track of shapes (W is out×in).')
    x=[1,2];w=[0.5,-1];b=0.5;z=sum(a*c for a,c in zip(x,w))+b
    ex(1,'One sigmoid neuron','Input x = (1, 2), weights w = (0.5, −1), bias b = 0.5. Compute the output with a sigmoid.','z = 0.5·1 + (−1)·2 + 0.5 = **%s**. Output = σ(z) = 1/(1+e^%s) = **%s**.'%(f(z),f(-z),f(sigmoid(z),4)),'%s'%f(sigmoid(z),4))
    W=[[1,-1],[0.5,2]];bb=[0,-1];xx=[2,1];zz=[sum(W[i][j]*xx[j] for j in range(2))+bb[i] for i in range(2)];hh=[max(0,v) for v in zz]
    ex(2,'A 2→2 layer with ReLU','W = [[1, −1],[0.5, 2]], b = (0, −1), x = (2, 1).','z₁ = 1·2 + (−1)·1 + 0 = %s; z₂ = 0.5·2 + 2·1 − 1 = %s. ReLU: max(0,z) → h = (%s, %s).'%(f(zz[0]),f(zz[1]),f(hh[0]),f(hh[1])),'h = (%s, %s)'%(f(hh[0]),f(hh[1])))
    lg=[2.0,1.0,0.1];p=softmax(lg);loss=-math.log(p[0])
    ex(3,'Softmax and cross-entropy','Logits (2.0, 1.0, 0.1); the correct class is class 0. Compute the probabilities and the cross-entropy loss.','e^2.0 = %s, e^1.0 = %s, e^0.1 = %s; sum = %s.\n\nProbabilities: (%s, %s, %s). Loss = −ln p₀ = −ln %s = **%s**.'%(f(math.exp(2),3),f(math.exp(1),3),f(math.exp(0.1),3),f(sum(math.exp(v) for v in lg),3),f(p[0],4),f(p[1],4),f(p[2],4),f(p[0],4),f(loss,4)),'p = (%s, %s, %s), loss = %s'%(f(p[0],3),f(p[1],3),f(p[2],3),f(loss,3)))
    wv=0.5;xv=2;tv=3;lr=0.1;pred=wv*xv;L=(pred-tv)**2;grad=2*(pred-tv)*xv;wn=wv-lr*grad
    ex(4,'One gradient-descent step','Model ŷ = w·x with w = 0.5, input x = 2, target t = 3, loss L = (ŷ − t)², learning rate 0.1. Do one update.','ŷ = 0.5·2 = %s; L = (%s − 3)² = %s.\n\nGradient (chain rule): ∂L/∂w = 2(ŷ − t)·x = 2·(%s)·2 = **%s**.\n\nUpdate: w ← 0.5 − 0.1·(%s) = **%s**. New prediction %s·2 = %s, new loss %s (smaller).'%(f(pred),f(pred),f(L),f(pred-tv),f(grad),f(grad),f(wn),f(wn),f(wn*2),f((wn*2-tv)**2)),'w = %s'%f(wn))
    W1=[[0.5,-0.5],[1,1]];b1=[0,0.5];W2=[[1,-1]];b2=[0.2];x=[1,2]
    z1=[sum(W1[i][j]*x[j] for j in range(2))+b1[i] for i in range(2)];h1=[math.tanh(v) for v in z1];z2=sum(W2[0][j]*h1[j] for j in range(2))+b2[0]
    ex(5,'Two layers with tanh then sigmoid','x = (1,2); layer 1: W₁ = [[0.5, −0.5],[1, 1]], b₁ = (0, 0.5) with tanh; layer 2: W₂ = [1, −1], b₂ = 0.2 with sigmoid. Compute the output.','z₁ = (0.5·1 − 0.5·2, 1·1 + 1·2 + 0.5) = (%s, %s). tanh → h = (%s, %s).\n\nz₂ = 1·%s − 1·%s + 0.2 = %s. Output σ(z₂) = **%s**.'%(f(z1[0]),f(z1[1]),f(h1[0],4),f(h1[1],4),f(h1[0],4),f(h1[1],4),f(z2,4),f(sigmoid(z2),4)),'%s'%f(sigmoid(z2),4))

    # ---------------- 15 word2vec ----------------
    algo(15,'Word2Vec skip-gram with negative sampling','generate training pairs; compute the score, loss and one update; subsampling probability',
     'A shallow network that learns **word embeddings**: for a target word it should give a high score to words that really occur nearby (**positives**) and a low score to random words (**negatives**).',
     ['Choose a window size c. For every target word, the words within ±c positions are **positive** context words (label 1).','Sample k random words as **negatives** (label 0), by frequency^(3/4).','**Score** = dot product of the target vector v and context vector u; probability σ(u·v).','**Loss** for one positive and k negatives: −ln σ(u₊·v) − Σ ln σ(−uₖ·v).','**Gradient step** updates v and the u vectors; after training the embedding matrix rows are the word vectors.','**Subsampling:** discard frequent word w with probability 1 − √(t/f(w)), t ≈ 10⁻⁵.'],
     'The full softmax over a vocabulary of 10⁵ words is too expensive; k+1 binary decisions give almost the same embeddings at a fraction of the cost. Words that share contexts get similar vectors (distributional hypothesis).',
     'L = −ln σ(u₊·v) − Σₖ ln σ(−uₖ·v); ∂L/∂v = (σ(u₊·v) − 1)u₊ + Σ σ(uₖ·v)uₖ.',
     'Negatives must not be in the true context. Two embedding matrices (target and context) exist; the lecture takes the hidden-layer rows as embeddings. Typical k: 5–20 (small data), 2–5 (large data).')
    sent="let's go see a movie at the cinema".split()
    c=2;ti=sent.index('movie');ctx=[sent[j] for j in range(max(0,ti-c),min(len(sent),ti+c+1)) if j!=ti]
    ex(1,'Training pairs from a sentence','Sentence: "%s". Window c = 2, target "movie". List the positive pairs.'%' '.join(sent),'Words: '+', '.join('%d:%s'%(i,wd) for i,wd in enumerate(sent))+'. The target is at position %d; positions %d to %d (excluding itself) are the context.\n\nPositive pairs (target, context, label 1): %s.\n\nNegative pairs (label 0) are random words that are **not** in this window, e.g. (movie, glass), (movie, autonomy).'%(ti,ti-c,ti+c,', '.join('(movie, %s)'%x for x in ctx)),'%d positive pairs: %s'%(len(ctx),', '.join(ctx)))
    v=[0.2,0.5,-0.1];u=[0.4,0.1,0.3];dot=sum(a*b for a,b in zip(u,v))
    ex(2,'Score of one pair','Target vector v = %s, context vector u = %s (3-dimensional for simplicity). Compute the dot product and the probability that the pair is a real neighbour.'%(v,u),'u·v = 0.4·0.2 + 0.1·0.5 + 0.3·(−0.1) = %s + %s − %s = **%s**.\n\nP(real) = σ(%s) = **%s**.'%(f(0.08,3),f(0.05,3),f(0.03,3),f(dot,3),f(dot,3),f(sigmoid(dot),4)),'dot = %s, probability = %s'%(f(dot,3),f(sigmoid(dot),4)))
    n1=[-0.3,0.2,0.4];n2=[0.1,-0.6,0.2]
    d1=sum(a*b for a,b in zip(n1,v));d2=sum(a*b for a,b in zip(n2,v))
    def loss_fn(v):
        s0=sum(a*b for a,b in zip(u,v));s1=sum(a*b for a,b in zip(n1,v));s2=sum(a*b for a,b in zip(n2,v))
        return -math.log(sigmoid(s0))-math.log(sigmoid(-s1))-math.log(sigmoid(-s2))
    L0=loss_fn(v)
    ex(3,'Loss with two negatives','Use v and u from example 2. Negatives: n₁ = %s, n₂ = %s. Compute the loss L = −ln σ(u·v) − ln σ(−n₁·v) − ln σ(−n₂·v).'%(n1,n2),'- positive: u·v = %s → −ln σ(%s) = %s\n- negative 1: n₁·v = %s → −ln σ(−%s) = %s\n- negative 2: n₂·v = %s → −ln σ(−%s) = %s\n\nLoss = %s + %s + %s = **%s**.'%(f(dot,3),f(dot,3),f(-math.log(sigmoid(dot)),4),f(d1,3),f(d1,3),f(-math.log(sigmoid(-d1)),4),f(d2,3),f(d2,3),f(-math.log(sigmoid(-d2)),4),f(-math.log(sigmoid(dot)),4),f(-math.log(sigmoid(-d1)),4),f(-math.log(sigmoid(-d2)),4),f(L0,4)),f(L0,4))
    g=[ (sigmoid(dot)-1)*u[i]+sigmoid(d1)*n1[i]+sigmoid(d2)*n2[i] for i in range(3)]
    vn=[v[i]-0.1*g[i] for i in range(3)];L1=loss_fn(vn)
    ex(4,'One gradient step on the target vector','Continue with example 3 and update v with learning rate 0.1 using ∂L/∂v = (σ(u·v) − 1)u + σ(n₁·v)n₁ + σ(n₂·v)n₂.','σ(u·v) = %s; σ(n₁·v) = %s; σ(n₂·v) = %s.\n\nGradient = (%s)·u + %s·n₁ + %s·n₂ = (%s, %s, %s).\n\nUpdate v ← v − 0.1·gradient = (%s, %s, %s). New loss = %s (was %s).'%(f(sigmoid(dot),4),f(sigmoid(d1),4),f(sigmoid(d2),4),f(sigmoid(dot)-1,4),f(sigmoid(d1),4),f(sigmoid(d2),4),f(g[0],4),f(g[1],4),f(g[2],4),f(vn[0],4),f(vn[1],4),f(vn[2],4),f(L1,4),f(L0,4)),'v = (%s, %s, %s); loss %s → %s'%(f(vn[0],3),f(vn[1],3),f(vn[2],3),f(L0,3),f(L1,3)))
    fr={'the':0.05,'movie':0.0002,'cinema':0.00001};t=1e-5
    neg={k:v_**0.75 for k,v_ in fr.items()};Z=sum(neg.values())
    ex(5,'Subsampling and the negative-sampling distribution','Word frequencies f: the = 5 %, movie = 0.02 %, cinema = 0.001 %. With t = 10⁻⁵: discard probabilities and negative-sampling probabilities (∝ f^0.75).',tbl(['word','f','P(discard) = 1 − √(t/f)','f^0.75','P(negative) = f^0.75 / Σ'],[[k,fr[k],f(max(0,1-math.sqrt(t/fr[k])),4),fp(neg[k],6),f(neg[k]/Z,4)] for k in fr])+'\n\n"the" is thrown away %s %% of the time; "cinema" (f = t) is never discarded. The 3/4 power flattens the distribution so that rare words are sampled more often as negatives than their raw frequency suggests.'%f(100*(1-math.sqrt(t/0.05)),1),'P(discard the) = %s, movie = %s, cinema = %s'%(f(1-math.sqrt(t/0.05),3),f(1-math.sqrt(t/0.0002),3),f(max(0,1-math.sqrt(t/0.00001)),3)))

    # ---------------- 16 attention ----------------
    algo(16,'Scaled dot-product attention (single head, masks, multi-head)','compute the attention output for given Q, K, V; explain the √d_k scaling; causal mask; shapes and parameter counts',
     'A differentiable look-up: each **query** is compared with all **keys**; the softmax of the scores gives weights; the output is the weighted sum of the **values**.',
     ['Compute scores S = Q·Kᵀ (queries × keys).','**Scale:** S ← S / √d_k.','**Mask** (decoder): set forbidden positions (future tokens) to −∞.','**Softmax** over the key dimension (each row sums to 1) → weights W.','**Output** = W·V.','**Multi-head:** do this h times with different projections (d_k = d_model/h), concatenate, multiply by W_O.'],
     'Dot products of d_k-dimensional vectors have variance d_k, so large d_k pushes softmax into saturation with tiny gradients. Dividing by √d_k restores unit variance. The whole computation is matrix multiplication → fully parallel.',
     'Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V; time O(n²·d), memory O(n²) for the score matrix.',
     'Softmax is **row-wise over keys**. Mask **before** softmax (−∞). Scale by √d_k (not d_k). Causal mask only in decoder self-attention.')
    Q=K=[[1,0],[0,1]];V=[[1,2],[3,4]];S_=[[v/math.sqrt(2) for v in r] for r in mm(Q,T(K))];Wt=[softmax(r) for r in S_];O=mm(Wt,V)
    ex(1,'Two tokens, identity queries and keys','Q = K = I (2×2), V = [[1,2],[3,4]], d_k = 2. Compute the output.','QKᵀ = I; ÷√2 → [[0.707, 0],[0, 0.707]].\n\nRow-wise softmax: e^0.707 = 2.028, e^0 = 1 → weights [%s, %s] and [%s, %s].\n\nOutput = W·V:\n\n%s'%(f(Wt[0][0],3),f(Wt[0][1],3),f(Wt[1][0],3),f(Wt[1][1],3),mat(O)),'output rows (%s, %s) and (%s, %s)'%(f(O[0][0],2),f(O[0][1],2),f(O[1][0],2),f(O[1][1],2)))
    q=[[1,2]];Kk=[[1,0],[0,1],[1,1]];Vv=[[1,0],[0,1],[1,1]]
    s=[sum(a*b for a,b in zip(q[0],k)) for k in Kk];ss=[x/math.sqrt(2) for x in s];wt=softmax(ss);out=[sum(wt[i]*Vv[i][j] for i in range(3)) for j in range(2)]
    ex(2,'One query, three keys','q = (1, 2); keys (1,0), (0,1), (1,1); values (1,0), (0,1), (1,1); d_k = 2.','Scores q·k = %s → ÷√2 = (%s). Softmax = (%s). Output = Σ wᵢ·vᵢ = (%s, %s).'%(s,', '.join(f(x,3) for x in ss),', '.join(f(x,3) for x in wt),f(out[0],3),f(out[1],3)),'(%s, %s)'%(f(out[0],3),f(out[1],3)))
    X=[[1,0],[0,1],[1,1]];Sc=[[sum(a*b for a,b in zip(r,k))/math.sqrt(2) for k in X] for r in X]
    Msk=[[Sc[i][j] if j<=i else -INF for j in range(3)] for i in range(3)];Wm=[softmax(r) if True else r for r in Msk]
    Om=mm(Wm,X)
    ex(3,'Causal mask (decoder self-attention)','Three tokens with Q = K = V = X = [[1,0],[0,1],[1,1]], d_k = 2. Compute the masked attention weights and the output.','Scores QKᵀ/√2:\n\n%s\n\nMask the upper triangle (future tokens) with −∞:\n\n%s\n\nRow-wise softmax (e^−∞ = 0):\n\n%s\n\nOutput = W·V:\n\n%s\n\nToken 1 can only see itself, so its output equals its value (1, 0).'%(mat(Sc),tbl(['','c0','c1','c2'],[['r%d'%i]+[('−∞' if v==-INF else f(v,3)) for v in r] for i,r in enumerate(Msk)]),mat(Wm),mat(Om)),'first row of the output = (1, 0); weights are lower-triangular')
    big=[16,8,0];small=[x/8 for x in big]
    pb=softmax(big);ps=softmax(small)
    ex(4,'Why divide by √d_k?','For d_k = 64 the raw dot products of random vectors have standard deviation √64 = 8. Suppose the raw scores of three keys are (16, 8, 0). Compare the softmax weights with and without scaling by √d_k = 8.',tbl(['','scores','softmax'],[['without scaling',big,', '.join(fp(x,4) for x in pb)],['with ÷8',small,', '.join(fp(x,4) for x in ps)]])+'\n\nWithout scaling the softmax is almost one-hot (%s), so the gradient (≈ p(1−p)) is almost 0 and learning stalls ("vanishing gradient"). With scaling the weights stay soft (%s) and the gradient is healthy.'%(fp(pb[0],4),', '.join(fp(x,3) for x in ps)),'scaling keeps weights (%s) instead of nearly one-hot (%s)'%(', '.join(fp(x,3) for x in ps),', '.join(fp(x,4) for x in pb)))
    dm=512;h=8
    ex(5,'Multi-head shapes and parameters','d_model = 512, h = 8 heads, sequence length n = 10. Give d_k, the shapes, and the number of attention parameters (ignoring biases). For cross-attention with an encoder of length 10 and a decoder of length 4, what is the score matrix shape?','- d_k = d_v = 512/8 = **64**.\n- Per head: Q, K, V are 10×64; scores QKᵀ are **10×10**; output is 10×64.\n- Concatenating 8 heads gives 10×512; multiplied by W_O (512×512) → 10×512.\n- Parameters: W_Q, W_K, W_V: 3 · 512 · 512 = %s (8 heads of 512×64 each); W_O: 512·512 = %s. **Total = 4·512² = %s.**\n- Cross-attention: queries come from the decoder (4×64), keys/values from the encoder (10×64) → scores **4×10**.'%(f(3*512*512,0),f(512*512,0),f(4*512*512,0)),'d_k = 64, scores 10×10, 1,048,576 parameters; cross-attention scores 4×10')

    # ---------------- 17 positional encoding ----------------
    algo(17,'Sinusoidal positional encoding','compute the encoding vector for a position; explain why it is needed',
     'A vector added to each token embedding so that the order of tokens is known (attention itself is order-blind).',
     ['For position pos and dimension pair i: PE(pos, 2i) = sin(pos / 10000^(2i/d)), PE(pos, 2i+1) = cos(pos / 10000^(2i/d)).','Compute the angle pos/10000^(2i/d) for every pair.','Fill even dimensions with sin, odd dimensions with cos.','Add the vector to the token embedding.'],
     'Every position gets a unique pattern; different dimensions use different wavelengths (from 2π to 10000·2π), and the difference between positions can be learned as a simple function. It also extrapolates to longer sequences.',
     'PE(pos,2i)=sin(pos/10000^{2i/d}); PE(pos,2i+1)=cos(pos/10000^{2i/d}).',
     'Use d (the model dimension) in the exponent, not the number of pairs. Angles are in radians. Modern LLMs use RoPE instead.')
    d=4
    def pe(pos): return [math.sin(pos/10000**(0)),math.cos(pos/10000**(0)),math.sin(pos/10000**(2/d)),math.cos(pos/10000**(2/d))]
    for k,pos in enumerate([0,1,2],1):
        v=pe(pos)
        ex(k,'Position %d, d_model = 4'%pos,'Compute PE(%d) for d_model = 4.'%pos,'Pair i = 0: divisor 10000^0 = 1 → angle = %d → sin = %s, cos = %s.\n\nPair i = 1: divisor 10000^(2/4) = 100 → angle = %s → sin = %s, cos = %s.\n\nPE(%d) = (%s).'%(pos,f(v[0],4),f(v[1],4),f(pos/100,4),f(v[2],4),f(v[3],4),pos,', '.join(f(x,4) for x in v)),'(%s)'%', '.join(f(x,4) for x in v))
    ex(4,'Positions differ','Compute the dot product PE(1)·PE(2) and PE(1)·PE(10) for d_model = 4 to show that nearby positions are more similar.','PE(1) = (%s), PE(2) = (%s), PE(10) = (%s).\n\nPE(1)·PE(2) = %s;  PE(1)·PE(10) = %s.'%(', '.join(f(x,3) for x in pe(1)),', '.join(f(x,3) for x in pe(2)),', '.join(f(x,3) for x in pe(10)),f(sum(a*b for a,b in zip(pe(1),pe(2))),3),f(sum(a*b for a,b in zip(pe(1),pe(10))),3)),'the nearer positions have the larger dot product (%s vs %s)'%(f(sum(a*b for a,b in zip(pe(1),pe(2))),3),f(sum(a*b for a,b in zip(pe(1),pe(10))),3)))
    dd=512
    ex(5,'Wavelengths for d_model = 512','What are the wavelength of the fastest and the slowest dimension pair for d_model = 512?','Wavelength of pair i = 2π · 10000^(2i/d). Fastest (i = 0): 2π ≈ **%s** positions. Slowest (i = 255): 2π · 10000^(510/512) ≈ **%s** positions.'%(f(2*math.pi,2),f(2*math.pi*10000**(510/512),0)),'about 6.28 and about 61,000 positions')

    # ---------------- 18 BPE ----------------
    algo(18,'Byte-Pair Encoding (BPE) tokenizer training and encoding','run the merges on a small word-frequency list; tokenise a new word',
     'A **subword tokenizer**: starts from characters and repeatedly **merges the most frequent adjacent pair** into a new symbol, recording the merge rules in order.',
     ['Write each word as a sequence of characters with its frequency.','**Count all adjacent pairs**, weighted by word frequency.','**Merge** the most frequent pair everywhere; record the rule; update the words.','Repeat until the desired vocabulary size (number of merges).','**Encode a new word:** split into characters, then apply the learned rules **in the order they were learned**.'],
     'Word vocabularies are huge and open-ended; character sequences are too long. BPE keeps frequent words whole and splits rare words into known pieces (no unknown-word problem with byte-level BPE).',
     'vocabulary size = base symbols + number of merges.',
     'Counts are weighted by word frequency. Rules are applied in learning order. State your tie-break rule (here: alphabetical). Unknown characters (e.g. "m" in "mug") give [UNK] unless bytes are the base alphabet.')
    def bpe_ex(k,title,words,nm,endmark=False,note=''):
        steps,Wf=bpe(words,nm,endmark)
        s='Start: '+', '.join('%s×%d'%(' '.join(list(w_)+(['</w>'] if endmark else [])),c) for w_,c in words.items())+'.\n\n'
        for i,((x,y),mx,pc,tie) in enumerate(steps,1):
            top=sorted(pc.items(),key=lambda kv:(-kv[1],kv[0]))[:4]
            s+='**Merge %d.** Pair counts (top): %s → merge **(%s, %s)** (count %d)%s → new symbol "%s".\n\n'%(i,', '.join('(%s,%s)=%d'%(a,b,v) for (a,b),v in top),x,y,mx,' [tie: alphabetical]' if tie else '',x+y)
        s+='Final corpus: '+', '.join('%s×%d'%(' '.join(w_),c) for w_,c in Wf.items())+'.'+note
        ex(k,title,'Run %d BPE merges on the word frequencies %s%s.'%(nm,words,' (with end-of-word marker `</w>`)' if endmark else ''),s,'merges: '+', '.join('%s+%s→%s'%(x,y,x+y) for (x,y),_,_,_ in steps))
        return steps,Wf
    st1,_=bpe_ex(1,'The exam example: (4 ah), (10 ha), (3 aha)',{'ah':4,'ha':10,'aha':3},3)
    st2,_=bpe_ex(2,'Lecture example: hug, pug, pun, bun, hugs',{'hug':10,'pug':5,'pun':12,'bun':4,'hugs':5},3)
    st3,_=bpe_ex(3,'Classic Sennrich corpus (low, lower, newest, widest)',{'low':5,'lower':2,'newest':6,'widest':3},6,endmark=True)
    enc=[(w_,bpe_encode(w_,st2)) for w_ in ['bug','mug','thug','hugs','pun']]
    ex(4,'Encoding new words with the rules of example 2','Rules (in order): %s. Tokenise bug, mug, thug, hugs, pun.'%', '.join('%s+%s'%(x,y) for (x,y),_,_,_ in st2),'Start from characters and apply the rules in order:\n\n'+tbl(['word','tokens'],[[w_,' '.join(t)] for w_,t in enc])+'\n\nTokens such as "m" or "t" that are not in the base alphabet are unknown ([UNK]) unless the base alphabet is all 256 bytes (byte-level BPE).','bug → [b, ug]; mug → [m(unknown), ug]; thug → [t(unknown), hug]; hugs → [hug, s]; pun → [p, un]')
    steps,Wf=bpe({'hug':10,'pug':5,'pun':12,'bun':4,'hugs':5},3)
    before=sum(len(w_)*c for w_,c in {'hug':10,'pug':5,'pun':12,'bun':4,'hugs':5}.items());after=sum(len(w_)*c for w_,c in Wf.items())
    base=len(set(''.join(['hug','pug','pun','bun','hugs'])))
    ex(5,'Vocabulary size and compression','For example 2 (3 merges): how big is the vocabulary and how many tokens does the corpus need before and after?','Base symbols: %d (b, g, h, n, p, s, u). After 3 merges: vocabulary = %d + 3 = **%d** (adds ug, un, hug).\n\nTokens needed for the whole corpus (weighted by frequency): before = %d, after = %d (**%.0f %% fewer tokens**).'%(base,base,base+3,before,after,100*(1-after/before)),'vocabulary %d, tokens %d → %d'%(base+3,before,after))

    # ---------------- 19 MoE ----------------
    algo(19,'Mixture-of-Experts routing (top-k gating)','route a token; compute active vs total parameters; capacity and load balancing',
     'A Transformer block whose feed-forward layer is replaced by **several expert FFNs** and a **router** that sends each token to its **top-k experts**; the experts\' outputs are combined with the gate weights.',
     ['Router: logits = W_g · x (one per expert).','Softmax → gate probabilities; keep the **top-k** and **renormalise** them.','Output y = Σ over chosen experts g_e · Expert_e(x).','Only the chosen experts run → compute per token is small, but **all experts must be in memory**.','Add an **auxiliary load-balancing loss** so that experts get similar numbers of tokens.'],
     'Capacity (number of parameters) grows without growing the FLOPs per token (conditional computation).',
     'y = Σ_{e∈top-k} g_e·E_e(x); active parameters = shared + k·(expert size).',
     'Memory = **total** parameters; compute = **active** parameters. Router collapse (few experts get everything) needs a balancing loss. Switch routing uses k = 1.')
    lg=[2.0,1.0,0.5,-1.0];pg=softmax(lg);order=sorted(range(4),key=lambda i:-pg[i])[:2];sg=sum(pg[i] for i in order);gw=[pg[i]/sg for i in order]
    ex(1,'Top-2 gate weights','Router logits for 4 experts: %s. Compute the gate weights with top-2 routing.'%lg,'Softmax: (%s).\n\nTop-2 = experts %s with %s and %s; sum %s. Renormalise: weights **%s** and **%s**.'%(', '.join(f(x,4) for x in pg),[i+1 for i in order],f(pg[order[0]],4),f(pg[order[1]],4),f(sg,4),f(gw[0],4),f(gw[1],4)),'experts %s with weights %s / %s'%([i+1 for i in order],f(gw[0],3),f(gw[1],3)))
    e1,e2=3.0,5.0;y=gw[0]*e1+gw[1]*e2
    ex(2,'Combining expert outputs','If the two chosen experts output the scalar values %s and %s for this token, what is the layer output?'%(e1,e2),'y = %s·%s + %s·%s = **%s**.'%(f(gw[0],4),e1,f(gw[1],4),e2,f(y,4)),f(y,4))
    tot,act=46.7,12.9;E=(tot-act)/6;Sh=act-2*E
    ex(3,'Mixtral 8×7B: total vs active parameters','Mixtral has 8 experts per layer and uses top-2. Total ≈ 46.7 B parameters, active per token ≈ 12.9 B. How large are the shared part and one expert-set?','Let S = shared parameters and E = parameters of all experts of one expert index (8 experts). Then S + 8E = 46.7 and S + 2E = 12.9 (two active experts).\n\nSubtract: 6E = %s → E = %s B; S = %s B.\n\nSo each expert holds ≈ %s B, the shared part (attention, embeddings) ≈ %s B.'%(f(tot-act,1),f(E,2),f(Sh,2),f(E,2),f(Sh,2)),'E ≈ %s B per expert, shared ≈ %s B'%(f(E,2),f(Sh,2)))
    ex(4,'Memory versus compute','For Mixtral (example 3) at 16-bit: how much memory do the weights need and how does the compute per token compare with a dense model of the same total size?','Memory: 46.7 B × 2 bytes = **%s GB** (all experts must be loaded).\n\nCompute per token ∝ active parameters: 12.9 B instead of 46.7 B → **%.0f %%** of the FLOPs of a dense 46.7 B model (about like a 13 B dense model).'%(f(46.7*2,1),100*act/tot),'93.4 GB memory, ≈28 % of the dense compute')
    tokens=16;experts=4;cf=1.25;cap=tokens/experts*cf;load=[7,5,3,1];drop=sum(max(0,l-cap) for l in load)
    ex(5,'Switch routing with capacity (k = 1)','16 tokens, 4 experts, capacity factor 1.25. The router sends %s tokens to experts 1–4. How many tokens are dropped, and what does load balancing aim for?'%load,'Capacity per expert = (16/4)·1.25 = **%s** tokens.\n\nExpert 1 receives 7 → %s overflow; expert 2 receives 5 → fits; experts 3, 4 are under-used.\n\nDropped tokens = **%d** (they pass through the residual connection unchanged). Perfect balance would be 4 tokens per expert; the auxiliary loss pushes the router towards that.'%(f(cap,1),f(7-cap,1),int(drop)),'capacity 5, %d tokens dropped'%int(drop))
