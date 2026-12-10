from lib import *
TITLE='Slide 12 – Automatic speech recognition: page-by-page visual walkthrough'
SHORT='Slide 12 · ASR: HMM, CTC, AED, RNN-T, wav2vec, Whisper'
BANNER='🎙️ Slide 12 — Automatic Speech Recognition (164 pages)'
INTRO='Page-by-page walkthrough of SRSL_12: ASR landscape and bias → why it improved after 2012 → fundamental equation → HMM-GMM, lexical tree, WFST → beam search → forced alignment → CTC → WER → Deep Speech → augmentation and SpecAugment → LAS, RNN-T, Conformer → wav2vec 2.0 → Whisper → Speech-LLMs.'
OUT='SLIDE12_VISUAL.html'
CHFILES=['ch12.js']
PRE=['helpers_dsp.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,4,'Title, agenda, related problems','y',
 tiles([('Core','speech recognition: history, classical, CTC, end-to-end, SSL, Whisper'),('Other topics','speaker diarisation, speaker ID, TTS, speech translation'),('Related','ASR (what was said) · speaker ID (who) · diarisation (who spoke when) · emotion/paralinguistics (how)')])
 +mem('ASR = map a sequence of <b>T audio frames</b> to a sequence of <b>N words/tokens</b>, with T ≫ N and <b>no given alignment</b>. Every method in this deck is a different answer to that alignment problem.'))

g(5,10,'History, performance, "is ASR solved?", bias','r',
 ul('History: Audrey (1952, digits), HMM/DTW in the 70s–80s, HMM-GMM + n-grams 80s–2011, DNN hybrids 2012, end-to-end after 2014.','WER dropped massively in 20 years; human-parity claims exist for narrow benchmarks (Switchboard).','<b>Partially solved, not there yet</b>: high recognition rates on read speech, but conversational, overlapping, accented, noisy, spontaneous, atypical (children, elderly, impaired) speech still hard.','<b>Bias</b> (Koenecke et al., PNAS 2020): commercial ASR had roughly <b>2× higher error rates for Black speakers</b> than white speakers — an ethical, not only technical, problem; training data under-represents groups.')
 +say('"ASR is solved for clean, standard-accent read speech but not in general; error rates are measurably higher for under-represented groups, so evaluation must be broken down by speaker group."'))

g(11,19,'Why has ASR got so much better since 2012?','r',
 cmp_('Pre-2012 "alphabet soup"','<ul><li>many hand-engineered components (features, GMM, lexicon, LM, decoder)</li><li>small data: few speakers, few situations</li><li>different data for different components</li><li><b>cascading errors</b>: modules only combined at inference</li><li>complex, hard to debug and research</li></ul>','Post-2012','<ul><li><b>deep learning</b> replaces components; end-to-end joint training</li><li><b>massively more data</b> (10⁴–10⁶ h, web, self-supervised)</li><li><b>GPU compute</b></li><li>better architectures (LSTM, Transformer, Conformer)</li><li>augmentation, pre-training</li></ul>')
 +mem('Three things together: <b>(1) end-to-end deep learning, (2) much more data, (3) GPUs</b>. One jointly-trained network avoids cascading errors and module separation.')
 +trap('Do not answer "because of neural networks" alone — the exam answer is the <b>combination</b> of model, data and compute.'))

g(20,25,'Modern ASR features, speech representation, training data','r',
 ul('Human speech ≈ 85 Hz–8 kHz; telephone 8 kHz (300 Hz–4 kHz); ASR works on <b>16 kHz, 16-bit PCM</b>.','Features: spectrogram (high-dimensional) → mel spectrogram → <b>log-mel</b> (80 bins, <b>25 ms frame width, 10 ms step</b>); MFCCs for classical systems.','Datasets: TIMIT ("toy", phonetically labelled), <b>LibriSpeech</b> (960 h audiobooks), Common Voice, WSJ, <b>Switchboard</b> (telephone conversations). Traditional training needs transcripts + a <b>pronunciation lexicon</b> (40–60 phonemes/language).','The ASR problem: continuous speech, no boundaries; audio files + transcripts are what we have, but <b>frame-level alignment</b> is what a frame classifier needs → forced alignment or CTC.')
 +ex('1 s of audio at 16 kHz = 16 000 samples → ≈ 100 log-mel frames of 80 values; the sentence has ≈ 3 words ≈ 12 characters → T/N ≈ 8–30.'))

g(26,27,'The fundamental equation of speech recognition','r',
 pre('Ŵ = argmax_W P(W|X) = argmax_W P(X|W)·P(W) / P(X) = argmax_W P(X|W)·P(W)')
 +tbl(['Term','Name','Provided by'],[['P(X|W)','acoustic model (likelihood of the audio given the words) = Σ over phoneme sequences Σ over HMM state sequences','HMM-GMM / DNN'],['P(W)','language model (prior of the word sequence)','n-gram / neural LM'],['P(X)','constant over W → dropped','—']])
 +ul('With the lexicon: W → phoneme sequence Q → context-dependent states S → acoustics: P(X|W) ≈ max over (Q,S) of P(X|S)P(S|Q)P(Q|W).','In practice: score = log P(X|W) + <b>λ</b>·log P(W) + <b>β</b>·|W| — LM weight λ (≈ 10–20 in classic systems) and word-insertion penalty β, tuned on a development set.','Neural view: ASR as a <b>transduction</b> problem — translate the audio sequence into the text sequence.')
 +ex('Two hypotheses: "recognise speech" log P(X|W) = −120, log P(W) = −8; "wreck a nice beach" −118, −20. With λ = 0: second wins (−118 &gt; −120). With λ = 1: −128 vs −138 → first wins. The LM resolves acoustic near-ties.')
 +'<p class="hint">Chapter 12 → fundamental-equation λ lab.</p>')

g(28,32,'Classical ASR: HMM refresher, isolated words, phone models','r',
 ul('HMM refresher (Slide 04): hidden states, transitions, emissions, Viterbi.','<b>Isolated word recognition</b>: one HMM per word; number of states ∝ word length; emission by GMMs or counting; training with Viterbi; evaluation: run every word HMM on the recording, <b>highest probability wins</b>.','Problem: a quasi-endless number of words (compounds) — but <b>phonemes are constant</b> → model <b>phones</b> as HMMs (onset – central sound – release: typically 3 states), build every word as a <b>concatenation of phone models</b> via the lexicon (mono-phone). Context-dependent <b>triphones</b> capture coarticulation; state tying shares parameters.')
 +tbl(['Level','Unit'],[['word HMM','small vocabulary only'],['mono-phone','~40 models'],['tri-phone','left-phone–phone–right-phone, thousands of tied states']])
 +'<p class="hint">Chapter 12 → classical HMM ASR card.</p>')

g(33,37,'Lexical tree, token passing and the language model','r',
 steps('<b>Lexical tree</b>: store the lexicon as a prefix tree so common word beginnings share HMM states (compact, efficient search).','<b>Token passing</b>: each state holds a token (score + history/word sequence); at each frame every token moves along transitions and is multiplied by the emission probability; tokens reaching a word end record the word.','<b>Pruning</b> (beam): remove tokens whose score is worse than the best by more than the beam width — necessary because large vocabularies expand into many tokens and acoustic scores are unreliable.','<b>LM</b>: multiply the LM probability at the <b>end of each word</b> (one token per LM context). Tools: SRILM, IRSTLM, MITLM, KenLM.')
 +cmp_('Pros (lexical tree + explicit LM)','<ul><li>new words trivial to add</li><li>efficient LM (look-ahead)</li><li>LM intervenes at a defined point → weighting</li><li>compact (KB–MB)</li></ul>','Cons','<ul><li>tricky to implement (hacks)</li><li>LM only at word boundaries</li><li>large vocabularies → many tokens; pruning errors</li></ul>')
 +say('"Token passing is Viterbi on a big dynamic graph: tokens carry the best score and word history; pruning keeps the number of active hypotheses manageable."'))

g(38,40,'Weighted finite-state transducers (WFST)','r',
 flow(['H: HMM states → context-dependent phones','C: context','L: lexicon phones → words','G: grammar / n-gram LM','H∘C∘L∘G'])
 +ul('An HMM is a special automaton; every knowledge source can be written as a <b>WFST</b>, composed into <b>one search graph</b>, then optimised (determinised, minimised, weight-pushed) offline and decoded with Viterbi beam search.','H: fixed topology (3 states per phone, 5 for noise) with emission scores; L: manual lexicon "Haus → h a u s"; G: trained from large text corpora, conversion to WFST trivial.','Used by <b>Kaldi</b>.')
 +trap('Composition is done <b>offline</b>; the decoder only searches the final graph.'))

g(41,42,'HMM-GMM and why it was replaced','r',
 ul('HMM models the temporal/linguistic structure (states = sub-phones); a <b>GMM</b> models the emission density p(x|state); trained with <b>Baum–Welch (EM)</b> and decoded with Viterbi.','GMMs flexibly model acoustic variability, but: <b>frame independence</b> assumption, diagonal covariance (needs decorrelated features = MFCC/DCT), poor at non-linear structure, short context, pipeline components.','p.42: "good for <b>aligning</b> data, but not for recognition" — HMM-GMMs are still used to create the alignments that train DNN-HMMs.')
 +say('"HMM-GMM was the workhorse until 2012. The hybrid DNN-HMM replaced the GMM by a neural network predicting state posteriors; end-to-end models then removed the HMM and the lexicon too."'))

g(43,51,'Inference: greedy decoding vs beam search','r',
 pre('Ŵ = argmax_W P(X|W)·P(W)    LM: word n-gram (3–5), trained on much larger text, adapted to the application or user')
 +steps('<b>Greedy</b>: at each step keep only the single best extension — fast, may miss the global optimum.','<b>Beam search</b> (width B): repeat — extend every candidate by all possibilities; sort by score; keep the best B.')
 +ex('Step 1 probabilities a 0.5, b 0.4, c 0.1; next-step: after a → a .4, b .3, c .3; after b → a <b>.9</b>. Greedy: a, a → 0.5·0.4 = <b>0.20</b>. Beam B = 2 keeps a and b → b, a = 0.4·0.9 = <b>0.36</b> → wins. Beam size trades accuracy vs time (O(T·B·V)); returns an <b>N-best list</b> for rescoring with a stronger LM.')
 +trap('Beam search is <b>not</b> exact; a larger beam can only help the model score, not necessarily the WER. Log-probabilities are summed to avoid underflow.')
 +'<p class="hint">Chapter 12 → greedy vs beam lab.</p>')

g(52,58,'Forced alignment (example: aligning the word "CAT")','r',
 pre('Given: audio + known transcript (+ acoustic model).  Find: which frames belong to which phoneme/word.\nIt is "forced" because the word sequence is fixed — only alignment, no recognition.')
 +steps('Expand the transcript into a state sequence (C A T → tokens/states).','<b>Naive</b>: enumerate all alignments (a tree) and multiply per-frame probabilities, pick the best.','<b>Improvement</b>: two paths that arrive at the same (token s, time t) have identical futures → keep only the more probable one → <b>Viterbi matrix</b> (tokens × time).','Fill column by column: all alignments start with the first token at t = 1; score(s,t) = p_t(token s) · max(score(s,t−1), score(s−1,t−1)).','<b>Backtrace</b> from the last token at the last frame → frame-to-token labels.')
 +tbl(['Quantity','Formula / example'],[['number of alignments (each token ≥ 1 frame)','C(T−1, U−1): T = 5 frames, U = 3 tokens → C(4,2) = <b>6</b>'],['time of a boundary','frame index × hop: frame 37 × 10 ms = 0.37 s'],['complexity','O(T·U) instead of O(C(T−1,U−1))']])
 +ul('Uses: training targets for frame-level acoustic models (HMM-GMM → DNN), subtitles/karaoke timing, dataset segmentation and cleaning, phonetic research, TTS duration.')
 +trap('Forced alignment needs an acoustic model that already works; it also assumes the transcript is correct (errors give garbage alignments).')
 +'<p class="hint">Chapter 12 → forced-alignment trellis lab.</p>')

g(59,68,'CTC loss: goal, alignments and combinatorics','r',
 lay('The audio is long (many frames); the text is short. We do not know which frame belongs to which letter. CTC says: <b>don\'t pick one alignment — add up the probability of all alignments that spell the right word</b>.')
 +ul('Goal: compute P(Y|X) for input speech X and target transcription Y so that the loss −log P(Y|X) is <b>differentiable</b> w.r.t. the network parameters.','The network outputs a distribution over characters <b>per frame</b>. An <b>alignment</b> assigns one label to every frame; several frames may map to the same character ("one or more of each input maps to an output").','Which alignment to use to score? <b>All of them</b>: P(Y|X) = Σ over all valid alignments π of Π_t p_t(π_t).','Problem: with T frames and U characters there are <b>C(T−1, U−1)</b> alignments ("stars and bars") — far too many to enumerate → dynamic programming.')
 +ex('T = 10 frames, U = 4 characters → C(9,3) = <b>84</b> alignments; T = 100, U = 30 → C(99,29) ≈ 10²⁶.'))

g(69,79,'CTC forward algorithm (no blanks) with worked example','r',
 ul('<b>Forward variable α_t(s)</b> = total score of all alignments of length t that end in token s of the target.','Recursion (no blank): α_t(s) = ( α_{t−1}(s) + α_{t−1}(s−1) ) · p_t(token s). In log domain the sum becomes logsumexp ("smooth max") — p.74.','Initialisation: α₁(1) = p₁(token 1), α₁(s &gt; 1) = 0. Final score = α_T(U).')
 +'<p>Example: target "ab", T = 3 frames. Per-frame probabilities: p₁(a) = .6, p₁(b) = .4; p₂(a) = .3, p₂(b) = .7; p₃(a) = .2, p₃(b) = .8.</p>'
 +tbl(['t','α_t(a)','α_t(b)'],[['1','.6','0'],['2','.6·.3 = .18','(.6 + 0)·.7 = .42'],['3','—','(.18 + .42)·.8 = <b>.48</b>']])
 +ex('Check by listing the C(2,1) = 2 alignments: aab = .6·.3·.8 = .144, abb = .6·.7·.8 = .336 → sum <b>0.48</b> ✓ (same as α₃(b)).')
 +why('The DP shares the work between alignments that meet in the same (token, time) node → cost O(T·U) instead of exponential; the same trick as forward algorithm of HMMs, and gradients come from backward variables β.'))

g(80,87,'CTC with the blank token','r',
 ul('Problem: not every frame corresponds to "speech" (silence, noise, transitions) and repeated letters ("ll" in hello) would collapse.','Solution: add an optional <b>blank</b> token ∅ ("garbage", not a space). The <b>collapse function B</b>: <b>merge consecutive repeats, then remove blanks</b>. Is "c c a a t t" allowed → "cat" ✓; "c a t t" → "cat"; an alignment that would decode to "catt" is <b>not allowed</b> for target "cat" (p.83).','Expanded target Z = ∅ y₁ ∅ y₂ … y_U ∅ (length 2U+1). Recursion has <b>three cases</b> (p.85): blank is optional, a label is not optional, and for <b>repeated labels</b> the blank between them is mandatory.')
 +pre('α_t(s) = ( α_{t−1}(s) + α_{t−1}(s−1) [+ α_{t−1}(s−2) only if z_s ≠ ∅ and z_s ≠ z_{s−2}] ) · p_t(z_s)\nP(Y|X) = α_T(2U+1) + α_T(2U)')
 +ex('Target "ab", T = 2: allowed frame sequences that collapse to "ab": (a,b), only. T = 3: (a,a,b), (a,b,b), (∅,a,b), (a,∅,b), (a,b,∅) = 5 paths. With 3 frames of p = (∅ .1, a .6, b .3), (∅ .3, a .3, b .4), (∅ .2, a .2, b .6): the Chapter-12 lab computes it and confirms the brute-force sum.')
 +trap('Which "value" does the forward algorithm compute (asked in exams)? The <b>forward variables α_t(s)</b>; the final sum α_T(Z_end) + α_T(Z_end−1) is the <b>CTC probability / loss (−log)</b>. The blank is a <b>symbol</b>, not silence.')
 +'<p class="hint">Chapter 12 → CTC collapse lab and α-table lab (presets).</p>')

g(88,91,'Evaluation: WER, PER and classical-ASR takeaways','r',
 pre('WER = (S + D + I) / N × 100 %       N = words in the reference\nPER = (S + D + I) / N_phones')
 +ul('WER is the <b>word-level Levenshtein distance</b> (Slide 02) between hypothesis and reference; 0 = perfect; can exceed 100 %.','PER: same on phoneme sequences — useful for phonetic studies and low-resource languages.','Takeaways: P(W|X) ∝ P(X|W)P(W); HMM-GMM + lexicon + n-gram LM as WFST; decoding = beam search; alignments via Viterbi.')
 +ex('Ref "the cat sat on the mat" (6 words), Hyp "the cat sit on mat now": 3 edits → WER = 3/6 = <b>50 %</b>.')
 +trap('WER weights all words equally, ignores meaning and punctuation; normalise text (case, numbers) before scoring.')
 +'<p class="hint">Chapter 12 → WER lab.</p>')

g(92,96,'Deep learning for ASR: three paradigms and output units','r',
 tbl(['','CTC','AED (attention enc–dec)','RNN-T'],[['Idea','one label per frame + blank, collapse','encoder reads all audio; decoder attends and emits tokens autoregressively','encoder + prediction network (internal LM) + joint network over (t,u) grid'],['Streaming?','yes','no','yes'],['Internal LM?','no','yes','yes'],['Autoregressive?','no (conditionally independent)','yes','yes (over tokens)']])
 +ul('Core difficulty always the same: the audio has T frames, the text U tokens, no alignment given.','<b>Output units</b>: characters (Deep Speech: tiny vocabulary, long targets), whole words (huge open vocabulary, OOV problem), <b>subwords</b> — BPE/WordPiece/SentencePiece (modern default: open vocabulary, shorter targets, no hand-built lexicon; used by Whisper, modern RNN-T).','Encoder vs paradigm are independent choices: the encoder evolved TDNN → RNN → Conformer.')
 +'<p class="hint">Chapter 12 → CTC vs AED vs RNN-T table.</p>')

g(97,103,'Deep Speech 1 and 2 (Baidu)','r',
 tbl(['','Deep Speech (2014)','Deep Speech 2 (2016)'],[['Loss','CTC','CTC'],['Input','spectrogram: 80 linear bins, 20 ms frame, 10 ms shift','spectrogram, 2D/1D convolutions'],['Network','feed-forward layers with ±C frames context → bidirectional RNN → softmax over characters','GRU vs vanilla RNN, bidirectional vs unidirectional explored'],['Tricks','huge data + augmentation (noise, speed), multi-GPU','<b>BatchNorm</b>, <b>SortaGrad</b> (short utterances first in epoch 1), batched GPU decoding, <b>look-ahead convolution</b> for deployable unidirectional model'],['Languages','English','English and Mandarin']])
 +say('"Deep Speech showed that with CTC, enough data and compute an end-to-end RNN beats the hand-built HMM-GMM pipeline: no lexicon, no forced alignments. DS2 pointed at the streaming problem — bidirectional RNNs cannot run live — which RNN-T later solved."'))

g(104,113,'Data augmentation: reverberation, noise, speed perturbation, SpecAugment','r',
 tbl(['Method','What it does','Effect'],[['Reverberation','<b>convolve</b> speech with a <b>room impulse response (RIR)</b> (direct sound + early reflections + late tail); RIRs from OpenAIR, OpenSLR 28','robust to rooms / far-field'],['Noise corruption','mix with noise (MUSAN, Urban Sound, Freesound, AudioSet) at random SNR','robust to background noise'],['Speed perturbation','resample ×0.9 / 1.0 / 1.1 (or other factors): <b>pitch and duration change together</b>','speaker/rate variation, ×3 data'],['<b>SpecAugment</b>','acts on the log-mel spectrogram: time warping, frequency masking, time masking','robust to time deformation and partial frequency loss; very effective, cheap']])
 +ex('Speed ×1.2: 440 Hz → 528 Hz, duration ÷ 1.2 (p.108: +20 %). ×1.5: 440 Hz → <b>660 Hz</b>. ×0.9: 440 → 396 Hz.')
 +ul('SpecAugment details: <b>time warping</b> (sparse image warp: choose a point on the centre line and shift it by w ~ U(0,W)); <b>frequency masking</b>: mask f consecutive mel channels, f ~ U(0,F), f₀ random; <b>time masking</b>: mask t consecutive frames, t ~ U(0,T) (with an upper bound relative to the length).','Mental model: "don\'t just collect clean data — simulate the messy conditions the model will face."')
 +trap('Speed perturbation changes pitch (unlike time-stretching/pitch-shifting, which change only one factor). Reverberation = <b>convolution</b>, noise = <b>addition</b>.')
 +'<p class="hint">Chapter 12 → SpecAugment lab.</p>')

g(114,120,'Listen, Attend and Spell (LAS)','r',
 flow(['40-dim log-mel features','Listener: pyramidal BLSTM (shortens sequence)','Attention (context vector)','Speller: LSTM decoder emits characters','"hello world"'])
 +ul('<b>Listener</b>: pBLSTM — after every layer concatenate two consecutive hidden states → higher dimension, <b>half the time resolution</b> (3 layers → 8× shorter) — necessary because attention over thousands of frames is hard.','<b>Speller</b> models P(yᵢ | x, y&lt;ᵢ) autoregressively; training maximises log P(y|x) with teacher forcing.','Decoding: beam search (greedy in training); best beam size ≈ <b>30</b>; <b>LM rescoring</b> with a pre-trained LM and weight λ; normalise log-probability by length to avoid favouring short outputs.')
 +trap('AED/LAS must see the <b>whole utterance</b> before decoding → useless for live captioning; also prone to looping/skipping on long inputs.'))

g(121,124,'RNN-T and the streaming constraint','r',
 ul('RNN-Transducer (Graves 2012): keeps CTC\'s monotonic streaming alignment and adds the <b>prediction network</b> (label-history LM) + <b>joint network</b> combining encoder frame t and prediction state u.','Decoding = monotonic walk on a (time × tokens) lattice with two moves: <b>blank → move right</b> (advance time, nothing emitted), <b>token → move up</b> (emit a symbol, stay on the frame; several tokens per frame possible).','Why it won production: <b>streaming by design</b>, low latency, on-device (Google/Apple/Samsung dictation).','Production metrics: <b>latency</b> and <b>real-time factor RTF</b> = processing time / audio duration (RTF &lt; 1 faster than real time); streaming = limited look-ahead, offline = full context. Full-attention encoders need chunking/limited context to stream.')
 +tbl(['Property','CTC','RNN-T'],[['output dependence','independent frames','conditioned on previous tokens'],['memory','T×V','T×U×V (large joint tensor)']]))

g(125,126,'Conformer and takeaways','r',
 ul('<b>Conformer</b> (Gulati 2020) = Transformer self-attention (global context) + <b>convolution module</b> (local patterns: formant transitions, onsets) + macaron-style feed-forward; the combination — not a new loss — drove much of the post-2020 WER drop; the same encoder can be trained with CTC, AED or RNN-T.','Takeaway: one network audio → text replaced the HMM-GMM pipeline; know to contrast CTC / AED / RNN-T; modern systems decode subwords.'))

g(127,137,'wav2vec 2.0: architecture and loss','r',
 flow(['raw waveform','CNN feature encoder (7 blocks, 512 ch.)','latent z_t','mask spans','Transformer → contextual c_t','contrastive loss vs quantised q_t'])
 +ul('Self-supervision for audio developed gradually (CPC, wav2vec, vq-wav2vec → wav2vec 2.0): learn <b>joint quantisation and context representations</b>.','<b>Product quantiser</b> (G codebooks × V entries, Gumbel-softmax) turns latent features into discrete targets q_t.','Pre-training task (BERT-like): mask latent frames, the Transformer must <b>identify the true quantised vector among distractors</b> (contrastive).')
 +pre('L = L_contrastive + α·L_diversity (+ feature penalty)        α ≈ 0.1–0.2\nL_c = −log  exp(sim(c_t,q_t)/κ) / Σ_{q̃ ∈ {q_t} ∪ negatives} exp(sim(c_t,q̃)/κ)       sim = cosine, κ = temperature\nL_d encourages uniform usage of all codebook entries (maximise entropy of the averaged softmax)')
 +tbl(['Component','Purpose'],[['Contrastive loss','predict the correct masked quantised token'],['Diversity loss','use all codebook entries (avoid collapse to a few codes)'],['Masked prediction','like BERT: fill in masked audio segments']])
 +trap('The negatives are other masked time steps from the <b>same utterance</b>; the quantiser makes the targets discrete and learnable jointly (not a fixed k-means like HuBERT).'))

g(138,141,'wav2vec 2.0: masking, model sizes, data, fine-tuning','r',
 tbl(['Item','Value'],[['Masking','sample start frames <b>p = 0.065</b> without replacement, mask <b>M = 10</b> consecutive frames (spans may overlap) → ≈ <b>49 %</b> of frames masked, average span ≈ <b>300 ms</b> (BERT: 15 % of tokens)'],['CNN encoder','7 blocks, 512 channels, <b>strides (5,2,2,2,2,2,2)</b>, kernels (10,3,3,3,3,2,2) → total stride 320 → <b>49 Hz</b> frame rate: 25 ms context, 20 ms stride'],['Transformer','Base: 12 layers, 768 dim · Large: 24 layers, 1024 dim'],['Unlabelled data','LibriSpeech 960 h (LS-960), LibriVox LV-60k (53.2 k h)'],['Labelled data','settings from 10 min up to 960 h; TIMIT for phone recognition'],['Fine-tuning','add <b>one linear layer</b> → vocabulary, train with <b>CTC</b>, low learning rate; CNN usually <b>frozen</b>; modified SpecAugment in latent space; decode with wav2letter, 4-gram or Transformer LM']])
 +ex('Check: 15 s of audio = 240 000 samples / 320 = 750 frames; start probability 0.065 → ≈ 49 starting points, each masking 10 frames with overlaps → ≈ 49 % of frames (1 − (1 − 0.065)¹⁰ ≈ 0.49).')
 +say('"wav2vec 2.0 masks about half of the latent frames, quantises the CNN outputs and trains the Transformer with a contrastive loss to identify the true quantised vector; fine-tuning with a linear CTC head works with minutes of labelled speech."'))

g(142,147,'wav2vec 2.0: results, layer analysis, other uses, SSL family','r',
 ul('Table 10 (all 960 h labelled): <b>LARGE LV-60k with Transformer LM → test clean 1.8 % / other 3.3 %</b>; BASE LS-960 + Transformer LM → 2.1 / 4.8; LARGE from scratch (no pre-training) 2.1 / 4.6 — pre-training helps most on the "other" (hard) data.','Table 2: wav2vec 2.0 beats supervised (Conformer 1.9/3.9, ContextNet 1.9/4.1), and semi-supervised (Noisy student 1.7/3.4) systems.','Layer analysis (p.144): phoneme classification from individual transformer blocks of a pre-trained model — low and high blocks are bad, <b>blocks ≈ 14–19 are best, block 15 peaks</b> → the middle layers hold the most phonetic information; the last layers specialise to the pre-training task.','Paper (not on the slides; verify): with only <b>10 minutes</b> of labelled data the Large model reaches ≈ 4.8 / 8.2 WER (test clean/other) using an LM; with 1 h and 10 h even lower.','Used far beyond ASR: speaker verification, language ID, emotion, <b>stuttering detection</b> and <b>Alzheimer\'s classification</b> (this lecturer\'s own papers).')
 +tbl(['Model','Pre-text task'],[['wav2vec 2.0 (2020)','contrastive: pick the true quantised latent vs distractors'],['HuBERT (2021)','masked prediction of k-means cluster IDs (BERT style)'],['WavLM (2022)','HuBERT-style masked prediction + denoising with overlapped speech/noise + speaker-aware; strong for diarisation, speaker ID, separation']])
 +trap('Headline WER numbers differ between paper versions and LM settings — quote the pattern ("a few percent; strong with minutes of labels") and the key mechanics (49 % masking, strides 320, linear CTC head).'))

g(148,156,'Whisper','r',
 tbl(['Item','Fact'],[['Data','<b>680 000 h</b> multilingual and multitask <b>weakly supervised</b> web data (≈ 117 k h non-English in 96 languages; ≈ 125 k h X→English translation)'],['Model','"off-the-shelf" <b>encoder–decoder Transformer</b> (AED) with convolutional front-end (2 conv layers), GPT-2 byte-level BPE tokenizer'],['Input','audio split into <b>30-s chunks</b>, <b>80-channel log-mel</b> (25 ms window, 10 ms stride), 16 kHz'],['Sizes','Tiny 4 layers/384/6 heads 39 M · Base 6/512/8 74 M · Small 12/768/12 244 M · Medium 24/1024/16 769 M · Large 32/1280/20 1550 M'],['Tasks','multilingual transcription, X → English translation, language identification, phrase-level timestamps, voice activity detection (no speech token)'],['Why','replaces separate components: VAD, diarisation, inverse text normalisation, alignment']])
 +steps('<code>&lt;|startoftranscript|&gt;</code>','language token (or no-speech)','task token <code>&lt;|transcribe|&gt;</code> or <code>&lt;|translate|&gt;</code>','<code>&lt;|notimestamps|&gt;</code> or timestamp tokens','text tokens (interleaved with timestamps) → <code>&lt;|endoftext|&gt;</code>')
 +ul('The decoder is an <b>audio-conditional language model</b>; with some probability the preceding transcript text is added as context (to resolve ambiguous audio over longer range); the loss is masked over the previous-context text.','Results: not the best on LibriSpeech (no fine-tuning on it) but far more <b>robust</b> zero-shot than models trained on LibriSpeech only.','Weak spots: hallucination on silence/noise, repetition loops, long-form drift, timestamp accuracy, low-resource languages.')
 +say('"Whisper shows scale and diversity of weakly-supervised data beat clever pipelines: a plain Transformer encoder–decoder trained on 680 000 hours handles many languages and tasks through task tokens."'))

g(157,160,'Speech meets LLMs (2023–today)','r',
 flow(['audio','speech encoder (Whisper / Conformer / HuBERT, often frozen)','small adapter / projector','pretrained LLM (Llama / Qwen)','text (or speech) output'])
 +ul('Whisper\'s lesson: scale + weak supervision; its decoder already is an LM → bolt the audio onto a full pre-trained LLM: treat audio as another "language" the LLM can read — reasoning, knowledge and instruction following come for free.','Unlocks: instruction-following ASR ("transcribe and fix grammar"), spoken QA, summarisation, speech translation, dialogue.','Representative systems: <b>Qwen-Audio, SALMONN, GPT-4o / Gemini native audio</b>.','Open challenges: <b>streaming &amp; latency</b> (big models), <b>hallucination</b> (plausible-but-wrong words), <b>evaluation beyond WER</b> (instruction-following has no single ground truth).'))

g(161,164,'Other topics, practical sessions and sources','y',
 ul('Not covered: unsupervised ASR, x-vectors/ECAPA-TDNN, audio-spectrogram Transformer, speaker diarisation, streaming tricks, TTS, speech foundation models (SeamlessM4T, USM), speech translation, emotion/paralinguistics.','Practice sessions (if time): SpeechBrain (TIMIT recipe) and Kaldi (TIMIT recipe).','Sources: Awni Hannun "Speech Recognition and Graph Transformer Networks", papers cited on the slides.'))
