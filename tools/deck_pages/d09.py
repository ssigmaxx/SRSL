from lib import *
TITLE='Slide 09 – Large Language Models: page-by-page visual walkthrough'
SHORT='Slide 09 · LLMs: BERT, GPT, LLaMA, MoE, LoRA, RAG'
BANNER='🤖 Slide 09 — Large Language Models: BERT, GPT and beyond (147 pages)'
INTRO='Page-by-page walkthrough of SRSL_09: Transformer recap → BERT → GPT → LLaMA (BPE, SwiGLU, RoPE, GQA) → Mixture of Experts → fine-tuning, RLHF, DeepSeek-R1, LoRA → RAG → quantisation and memory → VLMs → prompt engineering.'
OUT='SLIDE09_VISUAL.html'
CHFILES=['ch09.js','ch09b.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,3,'Title and recap: skip-gram, attention, SSL','y',
 mem('Recap of Slide 08: Word2Vec (skip-gram + negative sampling), additive vs scaled dot-product attention, self-supervised learning. LLMs = <b>Transformers + self-supervised pre-training at huge scale</b>.'))

g(4,7,'Recap of the Transformer blocks','r',
 tbl(['Component','Role'],[['Self-attention','mix information between tokens, no recurrence'],['Feed-forward (2 layers)','position-wise non-linear transform, holds most parameters'],['Residual + LayerNorm','stable deep training: LayerNorm(x + Sublayer(x))'],['Encoder block','self-attention + FFN (bidirectional) — BERT'],['Decoder block','<b>masked</b> self-attention (+ cross-attention in seq2seq) + FFN — GPT keeps only this, no cross-attention']])
 +trap('Decoder-only models (GPT, LLaMA) have <b>no encoder and no cross-attention</b>; their single stack uses a causal mask.'))

g(8,10,'Types of LLMs: causal vs masked; "make your own tiny LLM"','r',
 cmp_('Causal LM (GPT, LLaMA)','<ul><li><b>autoregressive</b>: predict next token from previous tokens</li><li>unidirectional (past only) → can <b>generate</b></li><li>loss: cross-entropy, evaluated with perplexity</li></ul>','Masked LM (BERT, RoBERTa)','<ul><li>predict masked tokens using <b>both sides</b> (blank-filling)</li><li>bidirectional context → better <b>understanding</b></li><li>cannot generate fluent text left-to-right easily</li></ul>')
 +mem('GPT = decoder + causal mask + next-token loss. BERT = encoder + no causal mask + masked-token loss. (Encoder–decoder: T5, original Transformer.)')
 +'<p class="hint">Chapter 9 → LM family tree, BERT-vs-GPT masks. Page 10 is the live-coding "tiny LLM" session (notebook in the repo).</p>')

g(11,14,'BERT: overview and impact','r',
 ul('<b>B</b>idirectional <b>E</b>ncoder <b>R</b>epresentations from <b>T</b>ransformers (Devlin et al., Google 2018).','Pre-train once on unlabelled text, fine-tune for many tasks — set SOTA on 11 NLP tasks.','Used in Google Search; many derivatives (RoBERTa, DistilBERT, ALBERT, ELECTRA).')
 +say('"BERT is a multi-layer bidirectional Transformer encoder pre-trained with masked-language modelling and next-sentence prediction, then fine-tuned for downstream tasks."'))

g(15,20,'BERT architecture and contextual embeddings','r',
 tbl(['','BERT-base','BERT-large'],[['Layers','12','24'],['Hidden size','768','1024'],['Heads','12','16'],['Parameters','110 M','340 M']])
 +ul('Each position has <b>three embeddings added</b>: token + segment (sentence A/B) + position.','The whole sequence is processed in parallel; output = one vector (768/1024-d) <b>per token</b> → feed to a classifier.','Predecessor <b>ELMo</b> (bidirectional LSTMs, contextual embeddings); BERT does it with Transformer encoders.','Contextual embeddings: "bank" gets a <b>different vector</b> in "river bank" and "bank account" (static Word2Vec cannot).')
 +'<p class="hint">Chapter 9 → BERT card; Chapter 8 → static vs contextual.</p>')

g(21,23,'BERT pre-training: masked LM and next-sentence prediction','r',
 steps('<b>MLM</b>: choose 15 % of tokens; of those 80 % → [MASK], 10 % → random token, 10 % unchanged; predict the original token (cross-entropy only on those positions).','<b>NSP</b>: given sentence A and B, is B the actual next sentence (50 %) or random (50 %)? Uses the [CLS] output.','Data: BooksCorpus (800 M words) + English Wikipedia (2 500 M words), document-level corpus (not shuffled sentences).')
 +why('Why not mask 100 %? [MASK] never appears at fine-tuning time; random/unchanged tokens prevent a train/test mismatch.')
 +ex('"The cat [MASK] on the mat" → predict "sat" using both "cat" (left) and "on the mat" (right).')
 +trap('Later work (RoBERTa) showed NSP is not helpful and removed it.')
 +'<p class="hint">Chapter 9 → MLM masking demo.</p>')

g(24,30,'Fine-tuning, feature extraction, input format, WordPiece','r',
 tbl(['Task','Input','Output used'],[['Classification','[CLS] sentence [SEP]','[CLS] vector → softmax'],['Sentence pair (entailment)','[CLS] A [SEP] B [SEP]','[CLS]'],['QA (SQuAD)','[CLS] question [SEP] passage','start/end span logits'],['NER / tagging','single sentence','every token vector'],['Feature extraction','—','use (concatenated) layer outputs as features without fine-tuning']])
 +ul('<b>[CLS]</b> = special classification token at the start; <b>[SEP]</b> separates segments.','<b>WordPiece</b> sub-words: start with characters, iteratively merge pairs by a score (likelihood-based); no unknown words; continuation pieces start with ##: "playing" → play ##ing. Vocabulary ≈ 30 000.')
 +say('"Fine-tuning BERT is straightforward because the self-attention architecture handles single sentences and sentence pairs alike — add one small output layer per task and train end-to-end."'))

g(31,33,'GPT: generative pre-training and history','r',
 tbl(['Model','Params','Architecture / data','Date'],[['GPT-1','117 M','12-layer decoder, BookCorpus (7 000 books, 4.5 GB)','June 2018'],['GPT-2','1.5 B','modified normalisation, WebText 40 GB (8 M docs)','Feb/Nov 2019'],['GPT-3','175 B','499 B tokens, few-shot in-context learning','2020']])
 +ul('<b>Generative pre-training</b>: language modelling on unlabelled text, then discriminative fine-tuning (GPT-1).','Scaling parameters, data and compute gave qualitatively new abilities: <b>zero-/few-shot</b> learning without gradient updates.')
 +mem('GPT-1 117 M → GPT-2 1.5 B → GPT-3 175 B: <b>×13 and ×117</b> increases.'))

g(34,40,'GPT-4: what we know, evaluation, limitations and risks','o',
 cmp_('We know','<ul><li>Transformer, fine-tuned with <b>RLHF</b></li><li>multimodal input (image + text) → text output</li><li>strong on professional exams (bar, SAT…) — mostly from pre-training, RLHF mainly shapes behaviour</li></ul>','We do not know','<ul><li>exact architecture, size, data, compute, training method — withheld for "competitive" and safety reasons</li></ul>')
 +ul('Limitations: <b>hallucinations</b>, limited context window, no learning from experience, can be confidently wrong, biases, jailbreaks.','Risks: harmful content, disinformation, over-reliance, privacy.')
 +trap('Do not state GPT-4\'s parameter count as fact — it is <b>not published</b>.'))

g(41,43,'Truthfulness of LLMs (TruthfulQA)','o',
 ul('<b>TruthfulQA</b>: 817 questions in 38 categories where humans often believe falsehoods (misconceptions).','Results 2021/22: <b>94 %</b> human vs <b>58 %</b> best model (GPT-3-175B).','<b>Paradox</b>: larger models were <b>less truthful</b> — they imitate human text more faithfully, including its misconceptions (inverse scaling). RLHF improved truthfulness.')
 +say('"Truthfulness does not automatically improve with scale; alignment training such as RLHF and grounding such as RAG are needed."'))

g(44,48,'LLaMA family and the changes to the original Transformer','r',
 tbl(['','LLaMA 1','LLaMA 2'],[['Sizes','7B, 13B, 33B, 65B','7B, 13B, 70B (+ Chat versions)'],['Context','2 k tokens','4 k tokens'],['Training tokens','1.4 T','2 T'],['Data','publicly available only','publicly available mix (not detailed)'],['Attention','MHA','<b>GQA</b> only in the large (70B) models']])
 +tbl(['Change','What / why'],[['Pre-normalisation + <b>RMSNorm</b>','normalise the input of each sub-layer (stability); RMSNorm: x/√(mean(x²)+ε)·g — no mean subtraction, cheaper'],['<b>SwiGLU</b> instead of ReLU','gated activation, better quality (from PaLM)'],['<b>RoPE</b> instead of absolute position embeddings','rotary relative positions (from GPT-Neo/RoFormer)'],['BPE tokenisation','byte-pair encoding'],['<b>GQA</b>','smaller KV cache, faster inference']])
 +trap('Llama 2 specifics beyond these slides (e.g. exact hyper-parameters, safety RLHF rounds) are from the paper — verify before quoting numbers. Required reading: Touvron et al. 2023.')
 +'<p class="hint">Chapter 9 → LLaMA card with GQA slider.</p>')

g(49,53,'Byte-pair encoding (BPE) with a worked example','r',
 steps('Normalise + pre-tokenise (split into words).','Base vocabulary = all symbols (characters or <b>bytes</b> → byte-level BPE has no unknown tokens).','Count adjacent symbol pairs weighted by word frequency; <b>merge the most frequent pair</b> into a new token.','Repeat until the target vocabulary size.')
 +'<p>Corpus (word, frequency): hug 10, pug 5, pun 12, bun 4, hugs 5. Base vocab {b,g,h,n,p,s,u}.</p>'
 +tbl(['Step','Pair counts','Merge'],[['1','(u,g): 10+5+5 = <b>20</b>; (u,n): 12+4 = 16; (h,u): 15; (p,u): 17','u g → <b>ug</b>'],['2','(u,n) = 16 (largest now)','u n → <b>un</b>'],['3','(h,ug) = 10+5 = 15','h ug → <b>hug</b>'],['4 (next!)','(p,un) = 12; (p,ug) = 5; (hug,s) = 5; (b,un) = 4','p un → <b>pun</b> (12)']])
 +ex('Tokenise with the learned rules: "bug" → [b, ug]; "mug" → [UNK, ug] (m unknown in a character-level vocabulary); "thug" → [UNK, hug].')
 +trap('Ties and the exact order change the result; always apply merges <b>in the order they were learned</b>. Byte-level BPE avoids [UNK] completely. Used by GPT, GPT-2, RoBERTa, BART (WordPiece in BERT, SentencePiece/BPE in LLaMA).')
 +'<p class="hint">Chapter 9 → BPE trainer lab (type your own corpus).</p>')

g(54,57,'SwiGLU, RoPE, grouped-query attention','r',
 tbl(['Technique','Idea','Benefit'],[['<b>SwiGLU</b>','FFN(x) = (Swish(xW₁) ⊙ (xV))·W₂ — component-wise product of two linear maps, one gated (Swish/SiLU = x·σ(x))','better quality than ReLU at equal compute (layer rather than just an activation)'],['<b>RoPE</b>','rotate query and key vectors by an angle proportional to position; dot product then depends on the <b>relative</b> offset and decays with distance','relative positions, good length behaviour'],['<b>MQA</b>','all heads share <b>one</b> K and V','tiny KV cache, but quality loss'],['<b>GQA</b>','heads split into G groups, each group shares K,V','between MHA (G = H) and MQA (G = 1); small quality loss, fast inference']])
 +ex('KV-cache size ∝ number of KV heads: MHA with 32 heads vs GQA with 8 KV groups → cache is <b>4× smaller</b>; MQA (1 KV head) → 32× smaller.')
 +why('Decoding is memory-bandwidth bound: every new token must load all cached keys and values; fewer KV heads = less loading = faster generation.'))

g(58,62,'LLaMA training data, compute and use','o',
 ul('Only <b>publicly available</b> data (LLaMA-1: CommonCrawl, C4, GitHub, Wikipedia, Books, arXiv, StackExchange); 1.4 T tokens (LLaMA-1), 2 T (LLaMA-2); each token ≈ once (Wikipedia/Books ≈ 2 epochs).','LLaMA-65B: ~380 tokens/s/GPU on 2048 A100-80GB → 1.4 T tokens ≈ <b>21 days</b>.','Usage with Hugging Face: <code>AutoTokenizer</code> + <code>AutoModelForCausalLM</code> → <code>generate()</code>.')
 +ex('Check: 2048 GPUs × 380 tok/s = 778 240 tok/s → 1.4 × 10¹² / 778 240 = 1.8 × 10⁶ s ≈ <b>20.8 days</b> ✓.'))

g(63,63,'Foundation models','y',
 ul('Trained on broad, diverse data at scale and <b>adaptable to many downstream tasks</b> (Bommasani et al.): BERT, GPT, LLaMA, CLIP, wav2vec 2.0, Whisper.'))

g(64,73,'Mixture of Experts (MoE)','r',
 lay('A hospital with specialists. A receptionist (the <b>router / gate</b>) sends each patient (token) to the 1–2 best doctors (<b>experts</b>) — not to everyone. The hospital has huge total knowledge, but each patient only uses a small part of it.')
 +ul('Idea: Jacobs, Jordan, Nowlan, Hinton 1991 (adaptive mixtures of local experts).','In a Transformer the <b>FFN is replaced by N expert FFNs</b> + a gating network; top-k experts (k = 1 or 2) process each token; outputs combined weighted by gate scores.','<b>Sparse</b> = conditional computation: only active experts run; <b>dense</b> models use all parameters for every token.','Challenges: routing is hard to learn; <b>load balancing</b> — the gate collapses onto a few experts (self-reinforcing) → add an <b>auxiliary loss</b> for equal importance; fine-tuning overfits; effective batch size per expert shrinks; all experts must sit in memory.','Switch Transformer (Fedus 2022): top-1 routing, simplification for stability.')
 +ex('Mixtral 8×7B: 8 experts, 2 active per token: total ≈ 46.7 B parameters but ≈ 12.9 B active per token — memory of a big model, compute of a small one.')
 +say('"MoE decouples total parameters from compute per token: a router sends each token to its top-k experts. The gains are cheaper pre-training and fast inference at high throughput; the costs are memory, load balancing and fine-tuning instability."')
 +'<p class="hint">Chapter 9b → MoE router lab (balance loss).</p>')

g(74,76,'Tangent: data vs model parallelism','y',
 tbl(['','Data parallelism','Model parallelism'],[['Split','the <b>batch</b> across GPUs; full model copy on each','the <b>model</b> (layers or tensors) across GPUs'],['Sync','average gradients (all-reduce)','pass activations between devices'],['Limit','model must fit on one GPU','communication cost, pipeline bubbles']])
 +mem('Real LLM training uses <b>hybrid</b> parallelism (data + tensor + pipeline + experts).'))

g(77,82,'Adapting foundation models: fine-tuning and supervised fine-tuning (SFT)','r',
 steps('Choose a pre-trained model that fits the task.','Prepare labelled data; <b>SFT</b>: input–output pairs (&lt;QUERY&gt; → &lt;RESPONSE&gt;), cross-entropy on the response tokens.','Evaluate; optionally continue with preference optimisation (DPO, PPO, CPO).')
 +tbl(['Pitfall','Meaning'],[['Overfitting','small data → memorises'],['Catastrophic forgetting','fine-tuning overwrites general knowledge → use low learning rate, LoRA, mix in general data']])
 +say('"How did GPT-3.5 become ChatGPT? SFT on instruction–response pairs written by humans to teach the format, then RLHF to align with preferences."'))

g(83,84,'RLHF — reinforcement learning from human feedback','r',
 steps('SFT model generates several answers for a prompt.','Humans <b>rank</b> the answers (which of two is better?).','Train a <b>reward model</b> to predict the human preference.','Optimise the policy (LLM) with RL (<b>PPO</b>) to maximise reward, with a KL penalty to stay close to the SFT model.')
 +ul('Christiano et al. 2017 (Atari, robotics) — no need for a hand-written reward function.','Systems are only as good as the human feedback; annotators need support.')
 +trap('RLHF does not add knowledge; it shapes style, helpfulness and safety.'))

g(85,91,'DeepSeek-R1 and reasoning models','r',
 tbl(['Route','What','R1 example'],[['Inference-time scaling','spend more compute at inference: chain-of-thought, majority vote, search','—'],['Pure RL','no SFT "cold start"; rewards: <b>accuracy</b> (math checker, code compiler) + <b>format</b> (thinking tags); reasoning emerges','<b>R1-Zero</b>'],['SFT + RL','cold-start SFT, RL, then curate ≈ <b>600 k</b> CoT samples, SFT again, RL again','<b>R1</b>'],['Distillation','SFT of small models (Llama 8B/70B, Qwen 1.5–30B) on R1-generated data','R1-Distill — "not distillation in the traditional sense" (no logits)']])
 +ul('R1 has <b>671 B</b> parameters (MoE). Rule-based verifiable rewards replace a learned reward model.')
 +trap('Traditional distillation trains the student on the teacher\'s <b>logits</b>; here the student is SFT-trained on the teacher\'s <b>outputs</b>.'))

g(92,94,'LoRA — low-rank adaptation','r',
 pre('h = W₀x + (α/r)·B·A·x        W₀: d×k frozen,  B: d×r,  A: r×k,  r ≪ min(d,k)')
 +ul('Freeze W₀; train only the small matrices <b>A</b> (random Gaussian init) and <b>B</b> (<b>zero init</b> → ΔW = 0 at the start).','Rank r small (4–64), problem dependent; scaling α/r.','After training merge W = W₀ + (α/r)BA → <b>no extra inference latency</b>; different adapters per task can be swapped.')
 +ex('d = k = 4096, r = 8: full update 4096² = <b>16 777 216</b> parameters; LoRA 2·4096·8 = <b>65 536</b> (0.39 %), i.e. 256× fewer. Per 7B model with adapters on q,v in 32 layers ≈ 4 M trainable parameters.')
 +say('"LoRA constrains the weight update to a low-rank product BA, freezing the pre-trained weights. This cuts trainable parameters and optimiser memory by orders of magnitude without inference overhead; QLoRA additionally keeps the frozen base in 4-bit."')
 +trap('Why B = 0? So that training starts exactly from the pre-trained model. Why not just a smaller model? The hypothesis (Aghajanyan) is that fine-tuning updates have low <b>intrinsic rank</b>.')
 +'<p class="hint">Chapter 9b → LoRA calculator.</p>')

g(95,104,'Retrieval-augmented generation (RAG)','r',
 ex('"How many moons does Neptune have?" — a model with a knowledge cutoff may answer with an old number (14 instead of today\'s count) or hallucinate. With RAG the system first <b>retrieves</b> a current document and the LLM answers from it.')
 +flow(['documents → clean → <b>chunk</b>','embed → vector DB (<b>indexing</b>)','query → embed → <b>retrieve</b> top-k','query + chunks → prompt','LLM → grounded answer (<b>generation</b>)'])
 +ul('LLM challenges: hallucination, outdated knowledge, non-transparent reasoning, <b>no source attribution</b>.','Naive RAG = "retrieve-read": index, retrieve, generate. Problems: low precision/recall of retrieval, redundant or irrelevant chunks, hallucination despite context.','Advanced RAG: pre-retrieval (query rewriting, expansion, metadata, finer granularity) and post-retrieval (re-ranking, compression). Modular RAG: new modules (search, memory, routing, multi-query, DB/API/knowledge-graph access).')
 +tbl(['','Fine-tuning','RAG'],[['Knowledge','baked into weights (static)','external, <b>real-time updatable</b>'],['Strength','style, format, behaviour','factual, knowledge-intensive tasks, citations'],['Cost','training resources, data preparation','retrieval infrastructure, higher latency'],['Hallucination','can reduce','reduces via grounding'],['Together','complementary — fine-tune for behaviour, RAG for facts','']])
 +say('"For facts that change or that are private, RAG is better than fine-tuning: it needs no retraining, can cite sources and keeps data separate. The two are complementary."')
 +'<p class="hint">Chapter 9b → RAG pipeline and chunking lab.</p>')

g(105,108,'Deployment and quantisation','r',
 ul('<b>Quantisation</b> = lower numeric precision of weights (fp32 → fp16/bf16 → int8 → int4): smaller model, less memory bandwidth, faster inference — at the price of some accuracy/robustness.','Methods: post-training (GPTQ, AWQ, GGUF Q4), quantisation-aware training; <b>QLoRA</b> = 4-bit base + LoRA.')
 +tbl(['Precision','Bytes/param','7 B model'],[['float32','4','28 GB'],['float16 / bf16','2','14 GB'],['int8','1','7 GB'],['int4','0.5','3.5 GB']])
 +ex('A 24 GB consumer GPU cannot hold the 28 GB fp32 weights of LLaMA-7B, but easily 14 GB fp16 or 3.5 GB int4.'))

g(109,112,'Hardware requirements: weights, KV cache, training memory','r',
 pre('weights   M ≈ P × (bits/8) × overhead(≈1.2)\nKV cache  = 2 × layers × KV-heads × head-dim × context × bytes × batch\ntraining  ≈ 16–20 bytes per parameter (Adam, mixed precision)')
 +ex('LLaMA-2-7B, fp16, <b>32 k context, batch 1</b>: 2 · 32 layers · 32 KV heads · 128 · 32 768 · 2 bytes = 17.2 × 10⁹ B ≈ <b>16 GB</b> — more than the 14 GB weights! GQA/MQA or int8 KV cache shrink it.')
 +ex('Training with Adam: weights (2–4 B) + gradients (2–4 B) + optimiser states (momentum + variance in fp32 = 8 B) + fp32 master copy (4 B) ≈ 16–20 B/param → 7 B model needs ≈ <b>112–140 GB</b> for full fine-tuning.')
 +trap('At short context the weights dominate; at long context (≥ 32 k) the KV cache dominates. Per-token KV cache for the example = 2·32·32·128·2 B = 0.5 MB.')
 +'<p class="hint">Chapter 9b → memory and KV-cache calculators.</p>')

g(113,114,'LLM OS (Karpathy)','y',
 ul('View the LLM as the <b>kernel of an operating system</b>: context window = RAM, retrieval/disk = file system, tools/browser/code interpreter = peripherals, multimodality = I/O.'))

g(115,120,'Vision-language models (VLMs)','o',
 tbl(['Training','Idea','Example'],[['Contrastive','shared image–text embedding space; matching pairs close','<b>CLIP</b> (400 M image–caption pairs, zero-shot classification)'],['Masking','predict hidden words given image, or hidden pixels given caption','FLAVA'],['Pre-trained building blocks','LLM + vision encoder + projection layer','<b>LLaVA</b> = Vicuna + CLIP ViT + linear projector'],['Generative','text→image diffusion (DALL·E, Stable Diffusion), image→text captions','—']])
 +ul('Use cases: captioning, VQA, document understanding, retrieval, segmentation.','Challenges: bias inherited from data, poor generalisation, hallucination, cost.'))

g(121,130,'Case study: Qwen2.5-VL, benchmarks and ARC-AGI','y',
 ul('Qwen2.5-VL: vision encoder + MLP projector ("merger") + Qwen LLM; <b>dynamic resolution</b> (variable image size → variable token count) and dynamic FPS for video with absolute-time <b>MRoPE</b>; capabilities: bounding-box localisation, OCR/documents, long video.','Training: pre-training in three stages, then SFT + preference post-training.','ARC-AGI (p.130–131): o3 reached 88 % at ≈ 170× the compute (~$1k/task) of the low-compute version (~$20/task) → a lot of <b>inference-time search</b> over chains of thought.')
 +mem('Slides 121–131 are context, not core exam material: know the idea "LLM + vision encoder + projector".'))

g(131,132,'What we know… and sources','y',ul('Summary of o3/ARC facts, then the reference list (Vaswani 2017, Devlin 2018, Touvron 2023, Hu 2021, Gao 2024 …).'))

g(133,140,'Prompt engineering patterns, zero-shot and few-shot','o',
 tbl(['Pattern','Description'],[['Instruction-based','state the task clearly'],['Few-shot','1–5 input→output examples'],['Chain-of-thought','"let\'s think step by step" → intermediate reasoning'],['Role / persona','"You are an expert…"'],['Zero-shot','task without examples; relies on pre-training']])
 +ul('Today prompts are increasingly handled with <b>system messages</b> and tool use.'))

g(141,147,'In-context learning, common challenges, tips, applications','o',
 ul('<b>In-context learning</b>: examples in the prompt change behaviour with <b>no weight update</b>; static vs <b>dynamic</b> few-shot (select examples per input).','Zero-shot: no examples, cheap but less reliable; few-shot: better format/accuracy, uses context tokens.','Challenges: ambiguity, hallucination, prompt sensitivity, context limits. Tips: iterate, be specific, give format, break into steps, test on edge cases.','Multi-turn prompts and applications: customer support, content creation, code assistance, education.')
 +say('"Prompting adapts a frozen model through its input; it is the cheapest adaptation method, then RAG, then LoRA fine-tuning, then full fine-tuning — ordered by cost and by how deeply they change behaviour."'))
