from lib import *
from doc import *

def run():
    # ---------------- 20 LoRA ----------------
    algo(20,'LoRA / QLoRA parameter-efficient fine-tuning','count trainable parameters; compute the merged weight; memory of LoRA vs full fine-tuning',
     'Instead of updating a big weight matrix W (d×k), **freeze W** and learn a small **low-rank update ΔW = B·A** with B (d×r), A (r×k), r ≪ d. The layer computes **h = Wx + (α/r)·B·A·x**.',
     ['Freeze the pretrained W. Add two small trainable matrices A (r×k, random init) and B (d×r, **zero init**) → ΔW = 0 at the start.','Train only A and B (typically on the attention matrices W_Q, W_V, or on all linear layers).','Scale the update by α/r.','**Inference:** merge W\' = W + (α/r)·B·A → no extra latency; adapters are tiny files and can be swapped per task.','**QLoRA:** keep the frozen W in **4-bit (NF4)**, train LoRA adapters in 16-bit; plus double quantization and paged optimizers.'],
     'Fine-tuning updates have low intrinsic rank, so a rank-r update captures most of the benefit with a fraction of the parameters. Fewer trainable parameters means far less optimizer/gradient memory and less overfitting.',
     'Params per adapted matrix = r·(d+k) instead of d·k; trainable fraction ≈ r(d+k)/(dk).',
     'B is initialised to **zero** (not A). Optimizer states are needed only for the LoRA parameters. The base weights still have to sit in memory (QLoRA shrinks them). Rank r and α are hyper-parameters.')
    d=k=4096
    ex(1,'Parameters of one matrix','W is 4096×4096. How many parameters does a full update need and how many does LoRA with r = 8 need?','Full: 4096·4096 = **%s**.\n\nLoRA: A is 8×4096 = %s, B is 4096×8 = %s → **%s** parameters = %s %% of the full matrix (%.0f× fewer).'%(f(d*k,0),f(8*k,0),f(d*8,0),f(8*(d+k),0),f(100*8*(d+k)/(d*k),2),d*k/(8*(d+k))),'%s vs %s (0.39 %%)'%(f(8*(d+k),0),f(d*k,0)))
    nl=32;per=8*(d+k)*2*nl;tot=7e9
    ex(2,'LLaMA-7B, only W_Q and W_V, r = 8','32 layers, d = 4096. LoRA on W_Q and W_V in each layer with r = 8. How many trainable parameters and which share of 7 B?','Per matrix 65,536; 2 matrices per layer → 131,072; 32 layers → **%s** trainable parameters.\n\nShare = %s / 7·10⁹ = **%s %%**.'%(f(per,0),f(per,0),f(100*per/tot,3)),'%s parameters ≈ 0.06 %%'%f(per,0))
    ff=11008;allm=32*(4*8*(d+d)+3*8*(d+ff))
    ex(3,'All linear layers (QLoRA style)','Same model, r = 8, adapters on W_Q, W_K, W_V, W_O (4096×4096) and on the three MLP matrices (4096×11008) in all 32 layers.','Attention: 4 matrices · 8·(4096+4096) = %s per layer.\n\nMLP: 3 matrices · 8·(4096+11008) = %s per layer.\n\nPer layer %s; ×32 = **%s** ≈ %s %% of 7 B.'%(f(4*8*(d+d),0),f(3*8*(d+ff),0),f(4*8*(d+d)+3*8*(d+ff),0),f(allm,0),f(100*allm/tot,2)),'%s trainable ≈ %s %%'%(f(allm,0),f(100*allm/tot,2)))
    W=[[1.0,2.0],[0.0,1.0]];B=[[1.0],[0.5]];A=[[0.2,0.4]];alpha=2;r=1;sc=alpha/r
    dW=[[sc*B[i][0]*A[0][j] for j in range(2)] for i in range(2)];Wm=[[W[i][j]+dW[i][j] for j in range(2)] for i in range(2)]
    x=[1,2];h1=[sum(W[i][j]*x[j] for j in range(2)) for i in range(2)];Ax=A[0][0]*x[0]+A[0][1]*x[1];h2=[h1[i]+sc*B[i][0]*Ax for i in range(2)];h3=[sum(Wm[i][j]*x[j] for j in range(2)) for i in range(2)]
    ex(4,'Merging the adapter by hand','W = [[1,2],[0,1]], B = [[1],[0.5]] (2×1), A = [[0.2, 0.4]] (1×2), r = 1, α = 2 (scale α/r = 2), x = (1, 2). Compute the output both ways.','BA = [[0.2, 0.4],[0.1, 0.2]]; ×2 → ΔW = [[%s, %s],[%s, %s]].\n\nMerged: W\' = W + ΔW = [[%s, %s],[%s, %s]].\n\nTwo-path: Wx = (%s, %s); Ax = 0.2·1 + 0.4·2 = %s; B·Ax scaled = 2·(1, 0.5)·%s = (%s, %s); sum = (%s, %s).\n\nMerged: W\'x = (%s, %s). **Identical** — so LoRA adds no inference cost after merging.'%(f(dW[0][0]),f(dW[0][1]),f(dW[1][0]),f(dW[1][1]),f(Wm[0][0]),f(Wm[0][1]),f(Wm[1][0]),f(Wm[1][1]),f(h1[0]),f(h1[1]),f(Ax),f(Ax),f(sc*B[0][0]*Ax),f(sc*B[1][0]*Ax),f(h2[0]),f(h2[1]),f(h3[0]),f(h3[1])),'output (%s, %s) both ways'%(f(h3[0]),f(h3[1])))
    P=7e9
    full=P*(2+2+4+4+4)/1e9;lora=P*2/1e9;qlo=P*0.5/1e9
    ex(5,'Memory: full fine-tuning vs LoRA vs QLoRA (7 B model)','Estimate the memory for weights/gradients/optimizer (ignore activations). Full fine-tuning with mixed precision and Adam: 16-bit weights (2 B), 16-bit gradients (2 B), fp32 master weights (4 B), Adam m and v (4 B + 4 B).','- **Full:** (2+2+4+4+4) = 16 bytes per parameter → 7·10⁹·16 = **%s GB**.\n- **LoRA (16-bit base):** frozen weights 7·10⁹·2 = **%s GB** + tiny adapter states (4.2 M·16 B ≈ 0.07 GB).\n- **QLoRA (4-bit base):** 7·10⁹·0.5 = **%s GB** + adapters + activations → fits a single 24 GB (even 16 GB) GPU.'%(f(full,0),f(lora,0),f(qlo,1)),'full ≈ 112 GB, LoRA ≈ 14 GB, QLoRA ≈ 3.5 GB (plus overhead)')

    # ---------------- 21 quantization ----------------
    algo(21,'Quantization (absmax int8, zero-point, 4-bit, group-wise)','quantise and dequantise a vector; compute the rounding error; memory savings',
     'Store weights with fewer bits (float32/16 → int8/int4) plus a **scale factor** so that they can be mapped back approximately.',
     ['**Absmax (symmetric):** scale s = max|x| / (2^(b−1) − 1) (127 for int8, 7 for int4).','Quantise: q = round(x / s). Dequantise: x̂ = q · s.','**Zero-point (asymmetric):** s = (max − min)/(2^b − 1), z = round(−min/s), q = round(x/s) + z.','**Group-wise:** use a separate scale per block of e.g. 64 weights, so a single outlier does not ruin the others.','Error per value ≤ s/2 (rounding).'],
     'Memory and bandwidth are the bottleneck of LLM inference; 4× smaller weights (fp32 → int8) or 8× (→ int4) make big models fit and run faster, at a small accuracy loss.',
     'memory = parameters × bits / 8; |error| ≤ s/2.',
     'One outlier inflates the scale and crushes the resolution of all other values (→ group-wise scales, LLM.int8() outlier handling). Quantisation levels are 2^b. Do not confuse bits with bytes.')
    xs=[0.5,-1.2,3.0,0.01];s=3.0/127;q=[round(v/s) for v in xs];xh=[v*s for v in q]
    ex(1,'Absmax int8','Quantise x = %s to int8 with absmax and dequantise.'%xs,'max|x| = 3.0 → s = 3.0/127 = %s.\n\n'%f(s,5)+tbl(['x','x/s','q = round','x̂ = q·s','error'],[[v,f(v/s,2),qq,f(xx,4),f(abs(v-xx),4)] for v,qq,xx in zip(xs,q,xh)]),'q = %s'%q)
    xs=[0.5,-1.2,3.0,0.01];s7=3.0/7;q7=[round(v/s7) for v in xs];xh7=[v*s7 for v in q7]
    ex(2,'Same vector in 4-bit (symmetric, levels −7…7)','Quantise the same vector with 4 bits.','s = 3.0/7 = %s.\n\n'%f(s7,4)+tbl(['x','x/s','q','x̂','error'],[[v,f(v/s7,2),qq,f(xx,3),f(abs(v-xx),3)] for v,qq,xx in zip(xs,q7,xh7)])+'\n\nThe small value 0.01 becomes 0 and 0.5 becomes 0.429: 4-bit is much coarser (max error s/2 = %s) than int8 (%s).'%(f(s7/2,3),f(s/2,4)),'q = %s'%q7)
    xs=[0.0,1.0,2.5,6.0];mn,mx=0.0,6.0;sa=(mx-mn)/255;z=round(-mn/sa);qa=[round(v/sa)+z for v in xs]
    xs2=[-1.0,0.0,1.0,3.0];mn2,mx2=-1.0,3.0;sb=(mx2-mn2)/255;zb=round(-mn2/sb);qb=[round(v/sb)+zb for v in xs2];xb=[(qq-zb)*sb for qq in qb]
    ex(3,'Zero-point (asymmetric) uint8','Quantise x = %s with min −1 and max 3 to uint8 (0…255).'%xs2,'s = (3 − (−1))/255 = %s; zero-point z = round(−min/s) = round(%s) = **%d**.\n\n'%(f(sb,5),f(1/sb,2),zb)+tbl(['x','x/s','q = round(x/s)+z','x̂ = (q − z)·s'],[[v,f(v/sb,2),qq,f(xx,4)] for v,qq,xx in zip(xs2,qb,xb)])+'\n\nThe real value 0 maps exactly to q = z = %d (important for zero padding / ReLU outputs).'%zb,'q = %s, z = %d'%(qb,zb))
    big=[0.1,0.2,-0.15,0.05,20.0,0.12,-0.08,0.18]
    def absq(v,levels=127):
        sc=max(abs(t) for t in v)/levels;return [round(t/sc)*sc for t in v],sc
    h1,s1=absq(big);ga,sa_=absq(big[:4]);gb,sb_=absq(big[4:])
    e1=sum(abs(a-b) for a,b in zip(big,h1))/len(big);e2=sum(abs(a-b) for a,b in zip(big,ga+gb))/len(big)
    ex(4,'Why group-wise? (outlier)','Weights = %s, int8. Compare one global scale with two groups of four.'%big,'**Global:** s = 20/127 = %s. Small weights 0.1, 0.2, … become round(0.1/0.157) = 1 etc. → x̂ = %s → mean abs error %s.\n\n**Groups of 4:** group 1 (max 0.2) s = %s, group 2 (max 20) s = %s. Dequantised: %s.\n\nMean abs error = **%s** (%.0f× smaller). Only the group containing the outlier is coarse.'%(f(s1,4),[f(t,3) for t in h1],f(e1,4),f(sa_,5),f(sb_,3),[f(t,3) for t in ga+gb],f(e2,4),e1/e2),'global error %s vs group error %s'%(f(e1,4),f(e2,4)))
    P=[(4e9,32,'4 B parameters, float32'),(7e9,16,'7 B, float16'),(70e9,16,'70 B, float16'),(7e9,8,'7 B, int8'),(70e9,4,'70 B, int4'),(4e9,16,'4 B, float16'),(4e9,8,'4 B, int8')]
    ex(5,'Memory table (exam style: "does it fit into 16 GB?")','Weights only (1 GB = 10⁹ bytes).',tbl(['model','bytes/param','memory (GB)','fits 16 GB?'],[[n,b/8,f(p*b/8/1e9,1),'only just (no room for activations!)' if p*b/8/1e9==16 else ('yes' if p*b/8/1e9<16 else 'no')] for p,b,n in P])+'\n\n4 B × 4 bytes = 16 GB exactly fills the card but leaves nothing for the KV cache and activations → in practice use 16-bit (8 GB) or 8-bit (4 GB).','4B fp32 = 16 GB (fits only on paper), 7B fp16 = 14 GB, 70B fp16 = 140 GB, 70B int4 = 35 GB')

    # ---------------- 22 memory & KV cache ----------------
    algo(22,'GPU memory estimate and KV cache','weights, training memory, KV-cache size; will a model fit?',
     'A back-of-the-envelope calculation of how much GPU memory a model needs: **weights + (training: gradients + optimizer states) + activations + KV cache**.',
     ['**Weights** = parameters × bytes per parameter (fp32 4, fp16/bf16 2, int8 1, int4 0.5).','**Training with Adam (mixed precision)** ≈ 16 bytes per parameter (2 weights + 2 grads + 4 master + 4 + 4 Adam).','**KV cache per token** = 2 (K and V) × layers × kv_heads × head_dim × bytes.','KV cache for a batch = per token × sequence length × batch size.','Compare with GPU memory (1 GB = 10⁹ B, 1 GiB = 2³⁰ B).'],
     'Autoregressive decoding re-uses the keys and values of all previous tokens; caching them avoids recomputation but the cache grows linearly with the context length and batch size. **Grouped-query attention (GQA)** shrinks it by sharing K/V heads.',
     'weights = N·b; KV = 2·L·h_kv·d_head·b·T·B.',
     'Always say the units. 7 B in fp16 = 14 GB, not 7 GB. KV cache is per sequence → multiply by batch. GQA reduces h_kv. Activations during training are extra.')
    ex(1,'Inference weights','How much memory do the weights of a 7 B model need in fp32, fp16, int8, int4?',tbl(['precision','bytes','memory'],[['fp32',4,'28 GB'],['fp16 / bf16',2,'14 GB'],['int8',1,'7 GB'],['int4',0.5,'3.5 GB']]),'28 / 14 / 7 / 3.5 GB')
    ex(2,'The WhatsApp question: 4 B model on 16 GB','Does a 4-billion-parameter model fit into 16 GB in 32-bit? What would you do?','4·10⁹ × 4 B = **16 GB** → it equals the memory of the card, so **nothing is left** for activations and KV cache: it does not really fit. Options: 16-bit (8 GB), 8-bit (4 GB) or 4-bit (2 GB) quantisation, or a bigger GPU.','16 GB exactly → not practical; use fp16 (8 GB) or quantise')
    Lc,hk,dh,Tt=32,32,128,4096
    kv=2*Lc*hk*dh*2
    ex(3,'KV cache of LLaMA-2-7B','L = 32 layers, 32 K/V heads, head dimension 128, fp16, context 4096, batch 1 and 8.','Per token: 2·32·32·128·2 B = **%s bytes (0.5 MB)**.\n\nOne sequence of 4096 tokens: %s B = **%s GB**. Batch 8: **%s GB** (more than the 14 GB model itself would suggest!).'%(f(kv,0),f(kv*Tt,0),f(kv*Tt/1e9,2),f(kv*Tt*8/1e9,1)),'0.5 MB/token, ≈2.1 GB per sequence, ≈17 GB for batch 8')
    kv70=2*80*8*128*2
    ex(4,'GQA: LLaMA-2-70B','L = 80, 8 K/V heads (GQA) instead of 64, head dimension 128, fp16, context 4096.','Per token: 2·80·8·128·2 = **%s B (0.31 MB)**; per 4096-token sequence **%s GB**. Without GQA (64 K/V heads) it would be 8× larger: %s GB.'%(f(kv70,0),f(kv70*Tt/1e9,2),f(kv70*8*Tt/1e9,1)),'≈1.34 GB per sequence (vs ≈10.7 GB without GQA)')
    ex(5,'Training memory for 7 B and 70 B','Full fine-tuning with mixed-precision Adam (16 bytes per parameter). How many 80 GB GPUs are needed for the model state alone?','7 B: 7·10⁹·16 = **112 GB** → at least 2 × 80 GB. 70 B: 70·10⁹·16 = **1120 GB** → at least 14 × 80 GB (before activations). This is why LoRA/QLoRA and ZeRO-style sharding are used.','7B ≈ 112 GB (2 GPUs), 70B ≈ 1.12 TB (14 GPUs)')
