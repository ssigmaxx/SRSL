import html,json
G=lambda s,l=None:(l or '§'+s,'SRSL_STUDY_GUIDE_INTERACTIVE.html#sec-'+s)
V2=('Slide 2 visual','SLIDE02_VISUAL.html');V3=('Slide 3 visual','SLIDE03_VISUAL.html');HUB=('Resource hub','SRSL_RESOURCE_HUB.html');PR=('Practice tab','SRSL_STUDY_GUIDE_INTERACTIVE.html#practice')
LAB=('Labs','SRSL_STUDY_GUIDE_INTERACTIVE.html#labs')
BLK=[('08:00–10:30',),('10:45–13:15',),('14:15–16:45',),('17:00–19:30',)]
DAYS=[
 ('Day 1','Sequence algorithms: dynamic programming → edit distance → DTW (+ start of n-grams)',[
  ('08:00–10:30',[
   (0.5,'Ch 1 – Regex & ELIZA. Read §1.1–1.5, answer the 🎤 questions. Know "regex vs LLM" and precision vs recall.',[G('1.1'),G('1.3')],'You can name 3 regex symbols and explain false positives vs false negatives.'),
   (2.0,'Ch 2 – DP, edit distance, Needleman–Wunsch. Click through the slide-2 visual, read §2.1–2.8. By hand: Saturday→Sunday (=3), kitten→sitting (=3), AATGC/ATGC (=2).',[V2,G('2.1'),G('2.4'),G('2.7'),LAB],'You can write the Levenshtein recurrence from memory and fill a 5×5 table in under 3 min.')]),
  ('10:45–13:15',[
   (2.5,'Ch 3 – DTW. Slide-3 visual cards 1–11, read §3.1–3.6. By hand: 3,2,4,2,2 vs 2,3,4,3 (=4) and the slide example (=3). Know path rules, Sakoe–Chiba band, 1-NN DTW. Watch one Kamper video from the hub.',[V3,G('3.3'),G('3.5'),HUB],'"Time-series picture → which method?" answered aloud in 60 s.')]),
  ('14:15–16:45',[
   (1.0,'DTMF + ggwave. Slide-3 cards on DTMF, read §3.7: frequency table, why two tones, STFT decoding, DP over states.',[V3,G('3.7')],'You can answer "what / how / why of DTMF" and "what can be used to decode it".'),
   (1.5,'Ch 4.1–4.2 – Markov chains, n-grams, MLE. Weather chain (cloudy→rain in 2 days = 0.34), bigram MLE from the lecture corpus, add-1 smoothing.',[G('4.1'),G('4.2')],'Chain-rule + Markov assumption explained in 3 sentences.')]),
  ('17:00–19:30',[
   (0.5,'Finish n-gram numerics: perplexity of the red/blue/green example (3 vs ≈1.9), interpolation, the UNK token.',[G('4.2')],'Perplexity = inverse probability per word = branching factor.'),
   (1.0,'Practice drill: filter chapters 1–4, run a smart drill of 20 questions, rate yourself honestly.',[PR],'Every "Missed" question has been re-read.'),
   (1.0,'Oral drill (record yourself): 90 seconds each on DP, edit distance, DTW, DTMF, perplexity.',[],'You stayed under 90 s and named the concept first.')])],
  'Evening check: can you fill an edit-distance table and a DTW table on paper without looking? If not, redo one of each before bed.'),
 ('Day 2','Probabilistic models → classical NLP → neural basics → embeddings',[
  ('08:00–10:30',[
   (2.5,'Ch 4.3–4.5 – HMM and Viterbi. By hand: umbrella example (observations no-umb, umb, umb → Sunny, Rainy, Rainy; P=0.062). Forward vs Viterbi, Baum–Welch, complexity O(T·S²).',[G('4.3'),G('4.4'),LAB],'You can run Viterbi on 2 states × 3 observations in 5 min and draw the backpointers.')]),
  ('10:45–13:15',[
   (1.5,'Ch 5 – classical NLP. Autocorrect, TF-IDF numerics (red/car example), stemming vs lemmatisation, NER, MMR.',[G('5.3'),G('5.4'),G('5.5')],'Two examples each of stemming and lemmatisation; IDF formula.'),
   (1.0,'Ch 7 – feed-forward nets, sequence patterns (many-to-one etc.), RNN basics.',[G('7.2'),G('7.3'),G('7.5')],'Name the pattern for sentiment, translation and captioning.')]),
  ('14:15–16:45',[
   (0.5,'Ch 7 – LSTM gates, vanishing gradients, why Transformers replaced RNNs.',[G('7.5')],'One-breath answer: parallelism, path length, no bottleneck.'),
   (2.0,'Ch 8.1–8.4 – pre-training, one-hot vs embeddings, Word2Vec skip-gram + negative sampling, static vs contextual embeddings.',[G('8.1'),G('8.3'),G('8.4')],'You can explain skip-gram with negative sampling to a friend.')]),
  ('17:00–19:30',[
   (0.5,'Ch 8.5 – attention in seq2seq (Bahdanau additive vs scaled dot-product).',[G('8.5')],'Why was attention invented?'),
   (1.0,'Practice drill on chapters 4–8.5.',[PR],'No question left on "Missed".'),
   (1.0,'Oral drill: HMM/Viterbi, TF-IDF, LSTM, Word2Vec, attention motivation.',[],'Each answer ≤ 90 s.')])],
  'Evening check: do the Viterbi example again from a blank page.'),
 ('Day 3','Transformer, BERT vs GPT, BPE, LLaMA and the Llama 2 paper',[
  ('08:00–10:30',[
   (2.5,'Ch 8.6–8.10 – Transformer. By hand three times: Q=K=I example (output [1.66, 2.66]) and the 3-key example ([0.716, 0.860]). Draw encoder + decoder, explain multi-head, positional encoding and masks.',[G('8.6'),G('8.9'),LAB],'You can draw the Transformer in 3 minutes and explain every box.')]),
  ('10:45–13:15',[
   (2.5,'Ch 9.1–9.6 – causal vs masked LMs, BERT (15 %: 80/10/10, [CLS], NSP), GPT-1→4, BERT vs GPT table, BPE by hand: (4 ah),(10 ha),(3 aha) and hug/pug/pun/bun/hugs, WordPiece.',[G('9.1'),G('9.3'),G('9.5'),G('9.6')],'BPE merges done with counts out loud; BERT vs GPT in 5 rows.')]),
  ('14:15–16:45',[
   (1.0,'Ch 9.7 – LLaMA changes: RMSNorm pre-norm, SwiGLU, RoPE, GQA, BPE.',[G('9.7')],'You can explain each of the 5 changes in one sentence + why.'),
   (1.5,'Llama 2 paper, part 1 (read the real paper, arXiv 2307.09288): abstract, introduction, pre-training (data, architecture, GQA, tokenizer, training setup) and the SFT section. Use the "Llama 2 cheat sheet" below as a checklist.',[HUB],'Each design choice has a "why" in your notes.')]),
  ('17:00–19:30',[
   (0.5,'Llama 2 paper, part 2: RLHF (two reward models, rejection sampling, PPO, Ghost Attention) and the safety overview.',[HUB],'You can explain why helpfulness and safety get separate reward models.'),
   (1.0,'Practice drill on chapters 8.6–9.7.',[PR],'Numericals redone without notes.'),
   (1.0,'Oral drill: Transformer on a whiteboard (3 min), BERT vs GPT, BPE example, "what did Llama 2 change and why?".',[],'You can give the "why" for every design choice.')])],
  'Evening check: scaled dot-product + BPE numerics from a blank page.'),
 ('Day 4','Adapting and deploying LLMs: RLHF, LoRA, MoE, quantization, memory, RAG, agents',[
  ('08:00–10:30',[
   (1.0,'Ch 9.8 – SFT, RLHF, DeepSeek-R1 (4 ways to build reasoning models), what is RL.',[G('9.8')],'Base model → assistant pipeline in 3 steps.'),
   (1.0,'Ch 9.9 – LoRA: ΔW = (α/r)·B·A, B starts at 0, 65,536 vs 16.8 M parameters, where to place it, QLoRA.',[G('9.9')],'You can answer "what is LoRA and where do you put it".'),
   (0.5,'Ch 9.10 – MoE: router, top-k, load balancing, total vs active parameters.',[G('9.10')],'Mixtral 8×7B: ≈47 B in memory, ≈13 B active.')]),
  ('10:45–13:15',[
   (0.5,'Finish MoE and scaling laws (Kaplan / Chinchilla).',[G('9.10')],'Two scaling levers named.'),
   (0.5,'Ch 9.11 – quantization.',[G('9.11')],'absmax example (1.27 → 64).'),
   (1.0,'Ch 9.12 – memory numericals with the Labs calculator: 7 B FP16 = 14 GB, 4 B FP32 does not fit 16 GB, 7 B full fine-tune 112–140 GB, KV cache ≈17 GB.',[G('9.12'),LAB],'Three memory questions solved on paper.'),
   (0.5,'Ch 9.13 – prompting: zero-shot, few-shot, chain-of-thought.',[G('9.13')],'')]),
  ('14:15–16:45',[
   (1.0,'Ch 9.14 – RAG. Draw the pipeline and give the "LLM with a Dec-2023 cutoff" answer aloud.',[G('9.14')],'Knowledge-cutoff answer in 90 s.'),
   (0.5,'Ch 9.15–9.16 – VLMs and misc.',[G('9.15')],''),
   (1.0,'Ch 10 – agents: PEAS, messages/chat templates, ReAct, stop-and-parse.',[G('10.1'),G('10.3')],'')]),
  ('17:00–19:30',[
   (0.5,'Ch 10.4 – MCP (brief: host/client/server, tools/resources/prompts).',[G('10.4')],''),
   (1.0,'Practice drill on chapters 9.8–10.',[PR],'No "Missed" left.'),
   (1.0,'Oral drill: LoRA, RAG situation, memory calculation, agent loop.',[],'')])],
  'Evening check: do the three memory questions again from a blank page.'),
 ('Day 5','Speech and ASR',[
  ('08:00–10:30',[
   (1.5,'Ch 11.2–11.8 – sound, Nyquist, source-filter model, ear/cochlea, phonetics, formants, coarticulation, prosody (prof-flagged pages).',[G('11.2'),G('11.4'),G('11.6'),G('11.8')],'"What is sound?" answered with vibrations/waves and one extra sentence.'),
   (0.5,'Ch 11.9 – short-time analysis and the Fourier transform.',[G('11.9')],''),
   (0.5,'Ch 11.10 – spectrogram, wide vs narrow band.',[G('11.10')],'')]),
  ('10:45–13:15',[
   (0.5,'Spectrogram lab + Appendix A.2 reading recipe: describe 5 different signals aloud (vowel, /s/, DTMF, SpecAugment, sweep).',[LAB,G('A.2')],'You describe each spectrogram in 30 s.'),
   (0.5,'Ch 11.11 – mel scale, MFCC steps, deltas.',[G('11.11')],''),
   (1.0,'Ch 12.1–12.6 – fundamental equation, HMM-GMM, lexical tree, WFST.',[G('12.3'),G('12.4'),G('12.5')],'P(W|X) ∝ P(X|W)P(W) explained.'),
   (0.5,'Ch 12.7–12.8 – beam search and forced alignment (why used in training, why not now).',[G('12.7'),G('12.8')],'')]),
  ('14:15–16:45',[
   (1.0,'Ch 12.9 – CTC: blank, collapse, forward algorithm, "the value in CTC". Use the CTC playground.',[G('12.9'),LAB],'You can explain why the blank is needed for "hello".'),
   (1.0,'Ch 12.10–12.14 – CTC vs AED vs RNN-T table, SpecAugment (≈10 %), WER by hand (3/6 = 50 %), Deep Speech, LAS, Conformer.',[G('12.10'),G('12.11'),G('12.12')],'Three-paradigm table from memory.'),
   (0.5,'Ch 12.15 – wav2vec 2.0: masking 49 % vs BERT 15 %, contrastive + diversity loss, CTC fine-tuning.',[G('12.15')],'')]),
  ('17:00–19:30',[
   (0.5,'Ch 12.16–12.18 – HuBERT/WavLM, Whisper, Speech-LLMs.',[G('12.17'),G('12.18')],''),
   (1.0,'Two full 20-minute mock oral exams (Practice → Mock). Write down every miss.',[PR],'Both finished inside 20 min.'),
   (1.0,'Oral drill on speech: spectrogram reading, CTC, forced alignment story, "build an ASR system".',[],'')])],
  'Evening check: list your 5 weakest topics for the buffer days.'),
]
BUF=[('Buffer day A','Weak spots + mocks (up to 5 h)',[
  ('09:00–11:00',[(2.0,'Practice → status "missed / shaky / due". Redo every numerical from a blank page: edit distance, DTW, Viterbi, attention, BPE, memory, WER.',[PR],'')]),
  ('11:15–12:45',[(1.5,'Three mock oral exams of 20 min each (timer on). Self-score using the three buckets: knowledge / applying / deeper understanding.',[PR],'')]),
  ('14:00–16:00',[(2.0,'Llama 2 recap (design choices and their reasons) + Appendix A.4 formula sheet + the 12 "why" questions below.',[G('A.4'),G('9.7')],'')])]),
 ('Buffer day B (day before the exam)','Light review, max 3 h, early night',[
  ('09:00–12:00',[(1.0,'Flash cards (Cards tab).',[('Cards','SRSL_STUDY_GUIDE_INTERACTIVE.html#cards')],''),(1.0,'Read the recap pages of the visual walkthroughs and the quick-revision sheets.',[V2,V3],''),(1.0,'One last mock oral exam, then stop. Prepare ID/pen, sleep early.',[PR],'')])])]
open('plan.json','w').write(json.dumps({'days':DAYS,'buf':BUF}))
print('days',len(DAYS))
