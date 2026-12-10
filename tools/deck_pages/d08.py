from lib import *
TITLE='Slide 08 – Neural NLP: page-by-page visual walkthrough'
SHORT='Slide 08 · Embeddings, attention, Transformer'
BANNER='⚡ Slide 08 — Neural NLP: Pre-training, Word Embeddings, Attention, Transformer (93 pages)'
INTRO='Page-by-page walkthrough of SRSL_08: terminology of pre-training → self-supervised learning → one-hot vs distributed representations → Word2Vec (skip-gram, negative sampling) → attention (additive vs scaled dot-product) → Transformer → multi-head → positional encoding.'
OUT='SLIDE08_VISUAL.html'
CHFILES=['ch08.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,2,'Title and general idea of pre-training','r',
 lay('Learn to <b>read</b> first from lots of cheap, unlabelled text, then learn the <b>specific job</b> (sentiment, translation) from a few labelled examples — like going to school before starting a job.')
 +ul('Multiple problems share common features / patterns → learn them once (<b>pre-training</b>), reuse many times (<b>fine-tuning / transfer learning</b>).')
 +flow(['large unlabelled data','pre-train (self-supervised)','pre-trained model','fine-tune on small labelled set','task model']))

g(3,4,'Terminology (know these definitions)','r',
 tbl(['Term','Meaning'],[['Supervised','all training data has labels; loss measures correctness against labels'],['Unsupervised','no labels (clustering, dimensionality reduction)'],['Semi-supervised','a small part labelled; use class distribution, clustering, Bayes rule to assess labels'],['<b>Self-supervised</b>','labels are created from the data itself (mask a word and predict it)'],['Self-training','model labels unlabelled data (pseudo-labels), then retrains on them'],['Pre-training','first training stage on a generic task/data'],['Fine-tuning','continue training on the target task'],['Transfer learning','reuse knowledge from one task/domain for another'],['Representation learning','learn features/embeddings instead of hand-crafting them']])
 +trap('Self-supervised ≠ unsupervised: there <b>is</b> a supervised-style loss, but the labels come for free from the input. Self-training ≠ self-supervised: it uses a <b>previous model\'s predictions</b> as labels.'))

g(5,6,'Self-supervised learning: contrastive vs non-contrastive','r',
 cmp_('Contrastive SSL','<ul><li>show <b>positive</b> pairs (two views of the same thing) and unlabelled <b>negatives</b></li><li>loss pulls positives together, pushes negatives apart (e.g. <b>triplet loss</b> on cosine similarity)</li><li>used in wav2vec 2.0, CLIP, SimCLR</li></ul>','Non-contrastive SSL','<ul><li>only positive examples</li><li>needs an extra <b>predictor</b> on the online side; no gradient into the target side (stop-gradient / non-trainable target) to avoid collapse</li><li>BYOL (Bootstrap Your Own Latent)</li></ul>')
 +why('Without negatives or stop-gradient the trivial solution "output the same constant for everything" makes the loss zero — representation <b>collapse</b>.'))

g(7,9,'Self-training with pseudo-labels (audio example)','o',
 steps('Train a supervised model with all labelled data you have.','Get quality unlabelled audio data.','Run the model → <b>pseudo-labels</b> (inference); keep confident ones.','Retrain on labelled + pseudo-labelled data; repeat.')
 +trap('Risk: <b>confirmation bias</b> — the model reinforces its own mistakes; filter by confidence.')
 +ex('Noisy-student / Whisper-style data: transcripts produced by a strong model train a smaller model.'))

g(10,15,'Pre-training in images, audio and NLP','o',
 tbl(['Domain','Model','Point'],[['Image','VGG16 (Simonyan 2015, ImageNet winner 2014), ResNet (He 2015: residual connections), <b>ViT</b> (Dosovitskiy 2021: Transformer on 16×16 patches + position embeddings)','ImageNet supervised pre-training became the default starting point'],['Audio','<b>x-vectors</b> (Snyder 2018: TDNN + global pooling → speaker embedding), <b>wav2vec 2.0</b> (Baevski 2020, Transformer contextual audio embeddings)','multi-purpose audio representations'],['NLP','"no ImageNet equivalent" for text → but plenty of unlabelled text (Wikipedia, StackOverflow)','→ self-supervised objectives: Word2Vec, BERT, GPT']])
 +mem('Pattern across modalities: <b>big generic pre-training → small task-specific fine-tuning</b>.'))

g(16,18,'Why word embeddings? Waveform vs words','r',
 ul('A waveform is already numbers (samples ~16 000/s). A word is a <b>symbol</b> — the network needs a numeric vector.','Example: classify "very enjoyable nonsense, this movie" → positive/negative: each word needs a vector first.','Idea: map each word to a vector so that <b>similar words get similar vectors</b>.'))

g(19,22,'One-hot representation and its problems','r',
 tbl(['Word','one-hot (V=5)'],[['very','1 0 0 0 0'],['enjoyable','0 1 0 0 0'],['nonsense','0 0 1 0 0'],['this','0 0 0 1 0'],['movie','0 0 0 0 1']])
 +ul('Dimension = vocabulary size V (50 000+), <b>extremely sparse</b>.','Every pair of words is orthogonal: cosine(movie, film) = <b>0</b> — no notion of similarity.','Adding a new word (film, exploding) changes the vector size → fixed-size problem.')
 +say('"One-hot vectors are sparse, high-dimensional and carry no similarity information; the dot product of any two different words is zero. We want dense, low-dimensional vectors where distance means similarity."'))

g(23,27,'Distributed representations — the idea','r',
 tbl(['Dimension ("meaning")','dog','movie','film'],[['moves','0.9','0.8','0.8'],['art','0.0','0.6','0.6'],['us-english','0.9','0.8','0.2'],['is alive','0.0','0.0','1.0'],['noun','1.0','1.0','0.5']])
 +ul('Each word = a vector of <b>feature values</b>; movie and film have similar vectors → similar meaning.','Meaning is <b>distributed</b> across many dimensions — no single dimension is "the" meaning.','Question of pp.24–27: how to generate such vectors <b>automatically</b>? → from context (<i>distributional hypothesis</i>: "you shall know a word by the company it keeps").')
 +ex('cos(movie, film) high; cos(dog, film) low — computed with dot product / norms exactly as in Slide 05.'))

g(28,31,'Word2Vec: learn embeddings from context','r',
 ul('Mikolov et al. 2013. A neural network learns word embeddings by predicting <b>context words</b>.','Example sentences: "a glass of <b>apple</b> juice / <b>orange</b> juice", "an apple/orange tree" → apple and orange share contexts → similar vectors.','Two weight matrices to learn: <b>W</b> (V×d, input/target embeddings) and <b>W′</b> (d×V, output/context embeddings) → <b>2·V·d parameters</b> (V = 10 000, d = 300 → 6 million).')
 +flow(['one-hot target word','× W (lookup row)','d-dim embedding','× W′ + softmax / sigmoid','context word prediction']))

g(32,35,'Skip-gram and negative sampling','r',
 pre('Sentence: "Let\'s go see a movie at the cinema."   window = 2 around target "movie"\n(movie, see, 1)  positive      (movie, glass, 0)  negative\n(movie, a,   1)  positive      (movie, dear,  0)  negative')
 +ul('<b>Skip-gram</b>: given the target word, predict context words (CBOW does the opposite).','<b>Negative sampling</b>: turn the V-way softmax into several cheap <b>binary classifications</b>: real context pair → 1, k random words → 0. Negatives are sampled ∝ f(w)^(3/4).','Training: logistic regression on σ(u_c · v_t); gradient pulls true pairs together, pushes random pairs apart.')
 +why('A full softmax over V = 100 000 words per training pair is far too expensive; negative sampling needs only 1 + k dot products.')
 +'<p class="hint">Chapter 8 → Word2Vec lab.</p>')

g(36,37,'Where do we get the embeddings from?','r',
 ul('The embeddings are the <b>weights of the hidden (projection) layer</b>: row i of W = embedding of word i. The output layer is thrown away after training.','Independent of vocabulary size per word (d dims); much smaller than the one-hot input (V dims); encode contextual relations.')
 +trap('Not the output probabilities, not the final prediction — the <b>lookup table of the first layer</b>.'))

g(38,41,'Word2Vec formalism: softmax, hierarchical softmax, NCE, sub-sampling','o',
 pre('J = (1/T) Σₜ Σ_{−c≤j≤c, j≠0} log p(w_{t+j} | w_t)\np(o|c) = exp(u_oᵀ v_c) / Σ_{w=1..V} exp(u_wᵀ v_c)     ← cost O(V)\nnegative sampling: log σ(u_oᵀ v_c) + Σ_{i=1..k} E_{w~P_n} log σ(−u_wᵀ v_c)')
 +tbl(['Trick','Effect'],[['Hierarchical softmax','binary tree over the vocabulary → cost O(log V) per word'],['Negative sampling (simplified NCE)','k = 5–20 negatives for small data, 2–5 for large data'],['Sub-sampling of frequent words','discard word with probability 1 − √(t/f(w)), t ≈ 10⁻⁵ → balances rare and frequent words']])
 +ex('A word with frequency f = 0.01 (1 % of the corpus) and t = 10⁻⁵ is discarded with probability 1 − √(10⁻⁵/10⁻²) = 1 − 0.0316 = <b>0.968</b>; "the" disappears most of the time.')
 +trap('Larger window c → higher accuracy but longer training. The full softmax is "impractical" because the gradient costs O(V).'))

g(42,45,'Using and visualising embeddings; timeline','o',
 ul('Embeddings of the sentence words are fed into the sentiment classifier → generalises to unseen but <b>similar</b> words.','Visualisation by PCA / t-SNE: semantic clusters; analogies as vector offsets: <b>king − man + woman ≈ queen</b>, Paris − France + Italy ≈ Rome.','Timeline: Word2Vec → GloVe → fastText → ELMo (contextual) → BERT, ELECTRA, RoBERTa, DistilBERT, XLNet, T5, GPT-2/3/4.')
 +trap('Word2Vec vectors are <b>static</b>: "bank" has one vector for river bank and money bank. Contextual embeddings (BERT) fix this (Chapter 9).')
 +'<p class="hint">Chapter 8 → embedding map and analogy cards.</p>')

g(46,50,'Attention: motivation and components','r',
 lay('When you read a long sentence you do not give every word the same attention: for "it" in "The animal didn\'t cross the street because <b>it</b> was tired" you look back at "animal". Attention computes, for each position, <b>how much to look at every other position</b> and takes a weighted mixture.')
 +ul('<b>Query</b>: what am I looking for? <b>Keys</b>: what does each item offer? <b>Values</b>: the content to retrieve.','Weights = softmax(alignment(query, keys)); output = Σ weight · value. Generalised to a set of key-value pairs.','Alignment function: dot product, cosine similarity, or a small network.')
 +mem('Attention = <b>soft dictionary lookup</b>: the query is compared to all keys, and the answer is a weighted sum of values.'))

g(51,52,'Types of attention mechanism','o',
 tbl(['Category','Type','Meaning'],[['Sequences','distinctive','keys & queries from two different sequences (cross-attention, e.g. decoder → encoder)'],['Sequences','co-attention','several input sequences (multi-modal)'],['Sequences','<b>self</b>','keys & queries from the same sequence — most popular today (Transformer)'],['Positions','soft / global','weights over all positions; differentiable, costly'],['Positions','hard','sample some positions; cheaper, not differentiable'],['Positions','local','soft attention in a window; compromise']]))

g(53,58,'Attention for machine translation: the bottleneck','r',
 ul('MT = find the most likely target sentence given the source: ŷ = argmax P(y|x). Old phrase-based systems combined translation, language and reordering models, each trained separately.','~2015 <b>encoder–decoder</b> (Sutskever 2014): encoder compresses the source into one <b>fixed-length vector</b>; decoder generates the translation.','<b>Problem</b>: the single vector must hold the whole sentence → performance <b>deteriorates with sentence length</b>.')
 +say('"Attention removes the fixed-length bottleneck: at every output step the decoder looks back at <b>all encoder states</b> and builds its own context vector as a weighted sum."'))

g(59,64,'Additive attention (Bahdanau, 2015) step by step','r',
 steps('Project decoder state: W₁·sᵢ₋₁.','Project each encoder state: W₂·hⱼ (same matrices for every j).','<b>Add</b> them and apply <b>tanh</b> (that is why "additive").','Project to a scalar score: eᵢⱼ = vᵀ·tanh(W₁sᵢ₋₁ + W₂hⱼ).','Softmax over all j → weights αᵢⱼ.','Context cᵢ = Σⱼ αᵢⱼ·hⱼ (weighted sum of encoder states).')
 +ul('The alignment model is a small feed-forward network <b>trained jointly</b> with the translation model — learned soft alignment between source and target words.','One context vector per decoder step; the loop over target positions is <b>sequential</b> (RNN).')
 +ex('2 source words, scores e = (2, 0): weights = softmax = (0.881, 0.119); with h₁ = (1,0), h₂ = (0,1) → c = (0.881, 0.119).')
 +'<p class="hint">Chapter 8 → attention idea / Bahdanau card.</p>')

g(65,68,'Scaled dot-product attention and comparison with additive','r',
 pre('Attention(Q,K,V) = softmax( Q Kᵀ / √d_k ) · V        Q = X W_Q,  K = X W_K,  V = X W_V')
 +tbl(['','Additive (Bahdanau 2015)','Scaled dot-product (Vaswani 2017)'],[['Alignment','feed-forward net + tanh','dot product'],['Extra parameters','W₁, W₂, v','none (only projections)'],['Cost','—','O(n²·d), all pairs'],['Parallelisable','❌ RNN dependency','✅ one matrix multiplication'],['Used in','seq2seq RNN, early ASR','Transformers, LLMs']])
 +why('Why <b>divide by √d_k</b>? For random q,k with unit variance, q·k has variance d_k → large magnitudes push softmax into saturation (one weight ≈ 1, gradients ≈ 0). Dividing restores variance 1 (p.65: "just the scaling was new").')
 +ex('q = (1,0), keys k₁ = (1,0), k₂ = (0,1), values v₁ = (1,2), v₂ = (3,4), d_k = 2: scores = (1, 0)/√2 = (0.707, 0) → weights (0.670, 0.330) → output = 0.670·(1,2) + 0.330·(3,4) = <b>(1.66, 2.66)</b>.')
 +trap('Attention itself has <b>no notion of order</b> (a set operation) → positional encodings (p.90–92). Quadratic cost in sequence length is the main drawback.')
 +'<p class="hint">Chapter 8 → scaled dot-product attention lab.</p>')

g(69,76,'The Transformer visually explained (overview, encoder and decoder blocks)','r',
 flow(['input tokens','embedding + positional encoding','N × encoder block','→ encoder output','N × decoder block (masked self-attn, cross-attn, FFN)','linear + softmax → next token'])
 +tbl(['Block','Sub-layers'],[['Encoder','multi-head self-attention → add &amp; norm → feed-forward (2 layers) → add &amp; norm'],['Decoder','<b>masked</b> multi-head self-attention → add &amp; norm → <b>cross-attention to encoder output</b> → add &amp; norm → FFN → add &amp; norm']])
 +ul('<b>Residual connections</b> around every sub-layer: output = LayerNorm(x + Sublayer(x)) → deep stacks train.','No recurrence → every token attends to every other in parallel → fast training on GPUs.','Original paper: N = 6 layers, d_model = 512, 8 heads, d_ff = 2048.')
 +trap('Masking in the decoder: position i must not see positions &gt; i (causal mask), otherwise training would peek at the answer.'))

g(77,84,'Self-attention in six steps','r',
 steps('Create <b>query, key, value</b> vectors for every token: q = xW_Q, k = xW_K, v = xW_V.','Score each pair: sᵢⱼ = qᵢ·kⱼ.','Scale: divide by √d_k (paper: d_k = 64 → divide by 8).','<b>Softmax</b> over j → attention weights.','Multiply each value vector by its weight.','<b>Sum</b> the weighted values → output zᵢ for token i.')
 +ex('Sentence "Thinking Machines": scores for "Thinking" with itself 112 and with "Machines" 96 → /8 → 14, 12 → softmax (0.88, 0.12) → output = 0.88·v₁ + 0.12·v₂ (Alammar example).')
 +mem('Q, K, V are three <b>learned linear views</b> of the same input; the matrix form does all tokens at once.'))

g(85,88,'Multi-head attention','r',
 pre('headᵢ = Attention(X W_Qᵢ, X W_Kᵢ, X W_Vᵢ)      MultiHead = Concat(head₁…head_h)·W_O')
 +ul('h heads, each with <b>its own projection matrices</b>, d_k = d_model / h (512/8 = 64).','Different heads specialise (syntax, coreference, positional…); outputs are concatenated and mixed by W_O.','Same total cost as one big head, but richer: one head can only produce one weighted average per token.')
 +trap('More heads ≠ more parameters in the projections (d_k shrinks); the extra parameters come from W_O only if sizes change.'))

g(89,92,'Positional encoding (what is missing?)','r',
 pre('PE(pos, 2i)   = sin( pos / 10000^(2i/d) )\nPE(pos, 2i+1) = cos( pos / 10000^(2i/d) )')
 +ul('Self-attention is permutation-invariant → add a position vector to each token embedding.','Sinusoids of different wavelengths (2π … 10000·2π): low dimensions change fast (fine position), high dimensions slowly (coarse). Relative offsets are linear functions of PE.','Paper: almost no difference to <b>learned</b> positional embeddings, but sinusoids <b>extrapolate</b> better to longer sequences.')
 +ex('d = 4, pos = 1: PE = [sin 1, cos 1, sin 0.01, cos 0.01] = <b>[0.841, 0.540, 0.010, 1.000]</b>; pos = 0 gives [0, 1, 0, 1].')
 +'<p class="hint">Chapter 8 → positional-encoding heat-map.</p>')

g(93,93,'Sources','y',ul('IBM self-supervised learning overview; Grill et al. 2020 BYOL; Mikolov 2013; Bahdanau 2015; Vaswani 2017; Jurafsky &amp; Martin; Alammar "The Illustrated Transformer".'))
