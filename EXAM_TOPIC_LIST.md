# SRSL oral exam (18 Dec 2026) — topics you must know, chapter by chapter

**Sources used:** the professor's e-mail (broad scope, no single focus chapter, ≈ 20 min technical interview, ≈ 50 % knowledge / rest applying + deeper understanding, read the Llama 2 paper, last semester's slides + exercises), the 12 lecture decks, the 13 notebooks, your handwritten notes (prof's emphasis) and the WhatsApp exam reports.

**Legend:** 🔴 MUST (asked in past exams or flagged by the prof) · 🟠 LIKELY · 🟡 BRIEFLY (2–3 sentences) · 🧮 be able to calculate it by hand · 🏷 evidence (📧 e-mail, 📝 your notes, 💬 exam reports)

**Format reminder:** for every topic be ready for **What is it? → How does it work (steps / formula / complexity)? → Why is it used / why was it replaced? → one example.** Situations are given ("parking-lot sensor", "knowledge cut-off Dec 2023") — you must *name the concept yourself*. If you don't know something, say so and ask to switch topic.

---

## Ch 1 — Regular expressions (deck 01) 🟡
- What a regex is; when to use regex instead of an LLM (extract e-mails / IDs / dates)
- Core syntax: `. * + ? [] ^ $ | () \d \w \s`, anchors, greedy vs lazy, lookahead
- Iterative development: **false positives vs false negatives → precision vs recall** 🔴
- Capture groups and substitution
- ELIZA (Weizenbaum, 1966): keyword patterns + templates, no understanding

## Ch 2 — Dynamic programming and edit distance (deck 02) 🔴🔴 💬📝
- **What DP is:** overlapping subproblems + optimal substructure; memoization (top-down) vs tabulation (bottom-up); Fibonacci example
- **Hamming vs Levenshtein distance** (ins/del/sub = 1) 🧮
- **Levenshtein recurrence**, base cases, table filling, **backtrace**, complexity O(n·m) time/space, memory saving with two rows 🧮
  - by hand: Saturday→Sunday = 3, kitten→sitting = 3
- **Needleman–Wunsch** (global alignment, gap and mismatch scores) — what differs from Levenshtein
- Applications: spell-check, DNA alignment, WER, plagiarism, diff
- **5-step DP recipe** (state, recurrence, base, order, answer + backtrace) — "solve a real-world task with DP" was asked 💬

## Ch 3 — Dynamic Time Warping and DTMF (deck 03) 🔴🔴 💬📝
- What DTW tells you: distance of two time series with different speed/length; why Euclidean fails
- **Warping path rules:** boundary, monotonicity, continuity (steps diag/up/left); cost = sum of |a−b|
- **DTW algorithm** D(i,j) = d(i,j) + min(D(i−1,j), D(i,j−1), D(i−1,j−1)) 🧮
  - by hand: `3,2,4,2,2` vs `2,3,4,3` = **4**
- Variants/speed-ups: **Sakoe–Chiba band**, Itakura parallelogram, modified step patterns, lower bounds, FastDTW; complexity O(n·m)
- **1-NN DTW classification**; "time-series picture → which method?" 💬
- **DTMF:** what (two simultaneous tones per key), how (row 697/770/852/941 Hz + column 1209/1336/1477/1633 Hz, STFT/Goertzel detection), why (two tones avoid false triggering by speech); "what can be used to decode it?" 💬 (ggwave)

## Ch 4 — Markov chains, n-grams, HMM, Viterbi (deck 04) 🔴 📝💬
- **Markov chain:** states, transition matrix (rows sum to 1), Markov property, order k 🧮 (weather: cloudy→rain in 2 days = 0.34)
- **Language model:** chain rule, Markov assumption → unigram / bigram / trigram
- **MLE estimate** P(w|prev) = count ratio, `<s>` and `</s>` markers 🧮 (P(I am Sebastian) = 1/9), log space/underflow
- **Evaluation:** extrinsic vs intrinsic, train/dev/test, **perplexity** (= inverse probability per word, branching factor) 🧮
- **Sampling / generation:** Shannon method, temperature, top-k, top-p
- **Problems:** zeros, overfitting → **add-1 / add-k smoothing** 🧮, **interpolation**, **backoff**, stupid backoff, `<UNK>`, Kneser–Ney (idea)
- n-grams for classification (Cookie-Theft)
- **HMM:** hidden vs observed, A / B / π, Bayes rule, two assumptions (Markov + output independence)
- **Viterbi** (init, recursion with max + backpointers, termination, backtrace; O(T·S²)) 🧮 umbrella example; **forward algorithm** (sum instead of max), Baum–Welch (EM) idea

## Ch 5 — Language processing basics and overview (deck 05, exercise 06) 🟠 📝
- Applications and the three eras: symbolic (ELIZA, Georgetown) → statistical → neural
- **Autocorrect** (lexicon + edit distance + n-gram probability)
- Spam/ham classification, **bag of words**, tokenisation, document vectors
- **Stemming vs lemmatisation** (rules vs dictionary; "flies→fli", "went→go")
- **Zipf's law**, **TF, DF, IDF, TF-IDF** 🧮, document retrieval/ranking
- **Cosine similarity** vs Euclidean distance 🧮, curse of dimensionality, dimensionality reduction (PCA/SVD)
- POS tagging, parsing (constituency/dependency), **NER**, WordNet, summarisation (extractive/abstractive, **MMR**)
- Classical sentiment analysis (exercise 06)

## Ch 7 — Neural networks for sequences (deck 07) 🟠 📝
- Supervised pipeline, feed-forward layer y = σ(Wx+b), loss, gradient descent, backpropagation (chain rule)
- **Activations:** sigmoid, tanh, ReLU, leaky ReLU; vanishing gradient, dying ReLU
- **Sequence patterns:** one-to-many, many-to-one, many-to-many (synced / async) — "how to model a problem" 🔴
- CNN / TDNN for sequences (local window, weight sharing)
- **RNN:** hidden state, unrolling, parameter sharing, BPTT, **vanishing/exploding gradients** 🔴
- **LSTM / GRU:** gates, cell state, when to prefer which; PyTorch shapes (`batch_first`)

## Ch 8 — Pre-training, embeddings, attention, Transformer (deck 08, exercise 07) 🔴🔴 💬📝
- **Terminology:** supervised, unsupervised, semi-/self-supervised, self-training, pre-training, fine-tuning, transfer learning; contrastive vs non-contrastive SSL
- **Why embeddings:** one-hot problems (sparse, orthogonal) → distributed representations
- **Word2Vec** (skip-gram + negative sampling, loss, where the embedding is taken from, 2·V·d parameters, sub-sampling) 🔴 "know by heart"
- Static vs contextual embeddings
- **Attention:** query/key/value, encoder–decoder bottleneck, **additive (Bahdanau) vs scaled dot-product**
- **Scaled dot-product attention** softmax(QKᵀ/√d_k)V 🧮 and **why √d_k** 🔴 (asked: "showed the calculation")
- **Multi-head attention**, **positional encoding** (sinusoidal vs learned), masking
- **The Transformer** (encoder/decoder block, residual + LayerNorm, FFN, cross-attention) 🔴 "he will ask a lot"; RNN vs Transformer

## Ch 9 — Large language models (deck 09, exercise 09) 🔴🔴🔴 💬📝📧
- **Two families:** causal (GPT, LLaMA) vs masked (BERT); encoder-only / decoder-only / encoder–decoder 🔴
- **BERT:** architecture (12/24 layers), MLM (15 %, 80/10/10), NSP, [CLS]/[SEP], WordPiece, fine-tuning tasks, feature extraction
- **GPT:** decoder-only, next-token, GPT-1→3 scaling, few-shot; GPT-4 (what is known/unknown), hallucination, TruthfulQA paradox
- **BERT vs GPT** comparison table 🔴
- **Tokenisation: BPE** (merge procedure 🧮 asked: "(4 ah), (10 ha), (3 aha)"), WordPiece, SentencePiece, byte-level BPE
- **LLaMA / Llama 2 (the prof's recommended paper) — know the design choices and the reasons** 📧🔴
  - pre-norm + **RMSNorm**, **SwiGLU**, **RoPE**, **GQA**, context 2k→4k, 1.4 T→2 T tokens, public data only, 7B/13B/70B, Chat versions (SFT → RLHF with reward models, safety), training cost/tokens-per-second
- **Adapting models:** fine-tuning pitfalls (overfitting, catastrophic forgetting), **SFT**, **RLHF** (reward model, PPO), **DeepSeek-R1** routes (inference-time scaling, pure RL, SFT+RL, distillation)
- **LoRA** 🔴🔴 — W+BA, rank r, α/r, B=0 init, where to place it (attention q/v projections), parameter count 🧮, QLoRA; "LoRA kidhar rakhna hai"
- **Mixture of Experts:** router/gate, top-k, sparse vs dense, load-balancing loss
- **Quantization** 🔴🧮 (fp32/fp16/int8/int4) and **memory estimation** 🧮: weights bytes, KV cache, training ≈ 16–20 B/param — "does 4 B params @ 32-bit fit in 16 GB?"
- **Prompting:** zero-/few-shot, in-context learning, chain-of-thought
- **RAG** 🔴🔴 (index → retrieve → augment → generate; chunking, embeddings, vector DB; naive/advanced/modular; **RAG vs fine-tuning**; **knowledge-cut-off scenarios**)
- VLMs (CLIP, LLaVA, Qwen2.5-VL idea), foundation models, parallelism (data vs model), LLM-OS

## Ch 10 — Agents, chat templates, MCP (deck 10, exercise 10) 🟠 💬
- Rational agent, **PEAS**, horizontal vs vertical agents
- **Messages and roles** (system/user/assistant), special tokens, **chat templates** (ChatML, Llama), base vs instruct models, `apply_chat_template`
- **ReAct:** Thought → Action → Observation loop; **stop-and-parse**; JSON agents vs code agents vs function calling
- Frameworks (smolagents etc.), memory, retry
- **MCP:** host / client / server, tools vs resources, JSON-RPC over stdio / HTTP, MCP vs classic API, "integration layer, not an agent type"

## Ch 11 — Speech: sound, production, perception, spectrograms (deck 11, exercise 11) 🔴🔴 💬📝
- **What is sound** ("vibrations and waves"), microphone → ADC → sample array + rate; amplitude (dB) vs frequency (Hz)
- **Sampling and Nyquist** fs > 2·f_max, **aliasing** |f − k·fs| 🧮; telephone 8 kHz, CD 44.1 kHz, ASR 16 kHz
- **Source–filter model**; F0 vs formants; tube resonance F_n=(2n−1)c/4L → 490/1470/2450 Hz 🧮
- Vocal organs; **hearing and the cochlea** (basilar membrane = filterbank) 🔴
- Phonetics: phone vs phoneme, IPA, consonants (voice/place/manner), vowels (F1/F2), syllable, stationary vs non-stationary sounds
- **Formants, coarticulation, prosody**, properties of speech (continuous, adaptive, multimodal, disfluent)
- **Short-time analysis** (25 ms window, 10 ms hop, window function), **DFT**, Δf = fs/N 🧮
- **Spectrograms** 🔴🔴 wideband vs narrowband, **how to read an unknown spectrogram** (incl. SpecAugment masks); log and mel spectrograms
- **Mel scale, MFCC (mel → log → DCT), deltas** (MFCC = bonus; log-mel is the ASR standard)

## Ch 12 — Automatic speech recognition (deck 12, exercise 12) 🔴🔴 💬📝
- Landscape, history, **why ASR got better after 2012**, bias/fairness, is ASR solved?
- **Fundamental equation** Ŵ = argmax P(X|W)·P(W); LM weight λ
- **Classical ASR:** isolated words → phones/triphones → **lexical tree, token passing, pruning**; **WFST** H∘C∘L∘G; **HMM-GMM** (why used for alignment/training, why replaced)
- **Greedy vs beam search**, N-best lists
- **Forced alignment** 🔴🔴 (Viterbi trellis, C(T−1,U−1) alignments, use in training)
- **CTC loss** 🔴🔴 (blank, collapse rule, α forward variables, "what is the value in CTC called?", decoding, conditional independence)
- **CTC vs AED (LAS) vs RNN-T** comparison table 🔴; Conformer; streaming and latency; subword output units
- **Data augmentation** 🔴🔴 (reverberation/RIR, noise, speed perturbation, **SpecAugment**: time warp, frequency mask, time mask)
- **WER / PER** 🧮 = (S+D+I)/N
- Deep Speech 1/2, hybrid DNN-HMM, TDNN
- **wav2vec 2.0** 🔴 (CNN encoder, masking ≈ 49 %, quantiser, contrastive + diversity loss, CTC fine-tuning), HuBERT/WavLM
- **Whisper** 🔴 (680 k h, 30 s chunks, 80-channel log-mel, task tokens, sizes), Speech-LLMs

---

## Cross-chapter "pivot" links the prof likes
DP → edit distance → WER → DTW → Viterbi → forced alignment → CTC · Markov → n-gram → HMM → HMM-GMM ASR · attention → Transformer → BERT/GPT → LLaMA → LoRA/quantization → RAG → agents/MCP · sound → Nyquist → spectrogram → mel/MFCC → SpecAugment → wav2vec/Whisper.

## Calculations to be able to do on paper (5 minutes each)
Levenshtein table · DTW table (answer 4) · Viterbi 2×3 · bigram MLE + add-1 + perplexity · TF-IDF + cosine · scaled dot-product attention · BPE merges · LoRA parameter count · memory of a model (weights, KV cache) · Nyquist/alias · frames/Δf of an STFT · WER · CTC/forced-alignment path count.

## Where to study each item
`SRSL_VISUAL_GUIDE.html` (all chapters) · `SLIDE0X_VISUAL.html` (page-by-page per deck) · `EXAM_ALGORITHMS.html` (solved examples) · `SRSL_STUDY_GUIDE_INTERACTIVE.html` (339 Q&As) · `EXAM_PLAN_5_DAYS.html`.

*Honesty note: the exact wording of the professor's e-mail was read from the image you sent (summarised in `EXAM_PLAN_5_DAYS.md`); the voice note in the WhatsApp reports could not be transcribed. Llama 2 paper details beyond the lecture slides are from memory — verify against the paper.*
