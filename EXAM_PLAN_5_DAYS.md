# 5-day exam plan (10 h/day) — oral exam 18 December

> Built from your professor's email, the repo's slides/exercises, and the guide/trainer files. Default dates: **Fri 11 – Tue 15 Dec**, buffer **Wed 16 – Thu 17 Dec**, exam **Fri 18 Dec**. Shift the dates freely — the order matters, not the weekday.

## 1. Your professor's message, cleaned up

- 📅 When: Exam on **18 December** (Friday).
- 🎯 Scope: **No single focus chapter.** The exam covers the broad course material, so do not narrow in on one topic.
- 📚 What to study: Work through **last semester's lecture slides** and **complete the exercises**.
- 📄 Recommended reading: The **Llama 2 paper / technical report** — it is very open about what was done and **why** each design choice was made.
- 🗣️ Format: **Oral, about 20 minutes, in the style of a technical interview.**
- ⚖️ Question mix: Roughly **50 % knowledge** questions; the other half is split between **applying** that knowledge and showing **deeper understanding** of the concepts behind it.
- 🤝 Tip: Ask **classmates who already took it** how the exam works in practice.

### What this means for your preparation

1. Breadth beats depth: every chapter needs at least a solid "what / how / why". That is why the plan covers all 11 decks and keeps 2 h per day for mixed practice.
2. 20 minutes is short: about 6–8 questions, so aim for **60–90 second answers** — name the concept first, define it, then one "how" and one "why". The trainer's mock exam is now set to 20 minutes.
3. **Knowledge (≈50 %)** = definitions, formulas, algorithms ("what is LoRA?", "write the Viterbi recurrence").  **Applying (≈25 %)** = situations and numericals ("which method for this time series?", "does 4 B at 32-bit fit in 16 GB?").  **Deeper understanding (≈25 %)** = "why" and trade-offs ("why divide by √d_k?", "why a blank token in CTC?").
4. The slides and exercise notebooks in this repo are the primary source. Everything in the guide, labs and visuals is built from them.
5. The Llama 2 paper is the one explicit reading tip: know its design choices **and the reasons** (checklist below).
6. Ask classmates (tonight, 10 minutes): which topics came up, how deep the follow-ups went, whether numericals were asked.

## 2. The 5-day plan

Hours per day: 4 blocks × 2.5 h = **10 h** (08:00–10:30, 10:45–13:15, 14:15–16:45, 17:00–19:30). Every day ends with **2 h of mixed practice + oral drill**, because the exam is oral.

### Day 1 – Sequence algorithms: dynamic programming → edit distance → DTW (+ start of n-grams)

**08:00–10:30** (2.5 h)

- [ ] **0.5 h** – Ch 1 – Regex & ELIZA. Read §1.1–1.5, answer the 🎤 questions. Know "regex vs LLM" and precision vs recall. _Done when:_ You can name 3 regex symbols and explain false positives vs false negatives.
- [ ] **2.0 h** – Ch 2 – DP, edit distance, Needleman–Wunsch. Click through the slide-2 visual, read §2.1–2.8. By hand: Saturday→Sunday (=3), kitten→sitting (=3), AATGC/ATGC (=2). _Done when:_ You can write the Levenshtein recurrence from memory and fill a 5×5 table in under 3 min.

**10:45–13:15** (2.5 h)

- [ ] **2.5 h** – Ch 3 – DTW. Slide-3 visual cards 1–11, read §3.1–3.6. By hand: 3,2,4,2,2 vs 2,3,4,3 (=4) and the slide example (=3). Know path rules, Sakoe–Chiba band, 1-NN DTW. Watch one Kamper video from the hub. _Done when:_ "Time-series picture → which method?" answered aloud in 60 s.

**14:15–16:45** (2.5 h)

- [ ] **1.0 h** – DTMF + ggwave. Slide-3 cards on DTMF, read §3.7: frequency table, why two tones, STFT decoding, DP over states. _Done when:_ You can answer "what / how / why of DTMF" and "what can be used to decode it".
- [ ] **1.5 h** – Ch 4.1–4.2 – Markov chains, n-grams, MLE. Weather chain (cloudy→rain in 2 days = 0.34), bigram MLE from the lecture corpus, add-1 smoothing. _Done when:_ Chain-rule + Markov assumption explained in 3 sentences.

**17:00–19:30** (2.5 h)

- [ ] **0.5 h** – Finish n-gram numerics: perplexity of the red/blue/green example (3 vs ≈1.9), interpolation, the UNK token. _Done when:_ Perplexity = inverse probability per word = branching factor.
- [ ] **1.0 h** – Practice drill: filter chapters 1–4, run a smart drill of 20 questions, rate yourself honestly. _Done when:_ Every "Missed" question has been re-read.
- [ ] **1.0 h** – Oral drill (record yourself): 90 seconds each on DP, edit distance, DTW, DTMF, perplexity. _Done when:_ You stayed under 90 s and named the concept first.

> Evening check: can you fill an edit-distance table and a DTW table on paper without looking? If not, redo one of each before bed.

_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._

### Day 2 – Probabilistic models → classical NLP → neural basics → embeddings

**08:00–10:30** (2.5 h)

- [ ] **2.5 h** – Ch 4.3–4.5 – HMM and Viterbi. By hand: umbrella example (observations no-umb, umb, umb → Sunny, Rainy, Rainy; P=0.062). Forward vs Viterbi, Baum–Welch, complexity O(T·S²). _Done when:_ You can run Viterbi on 2 states × 3 observations in 5 min and draw the backpointers.

**10:45–13:15** (2.5 h)

- [ ] **1.5 h** – Ch 5 – classical NLP. Autocorrect, TF-IDF numerics (red/car example), stemming vs lemmatisation, NER, MMR. _Done when:_ Two examples each of stemming and lemmatisation; IDF formula.
- [ ] **1.0 h** – Ch 7 – feed-forward nets, sequence patterns (many-to-one etc.), RNN basics. _Done when:_ Name the pattern for sentiment, translation and captioning.

**14:15–16:45** (2.5 h)

- [ ] **0.5 h** – Ch 7 – LSTM gates, vanishing gradients, why Transformers replaced RNNs. _Done when:_ One-breath answer: parallelism, path length, no bottleneck.
- [ ] **2.0 h** – Ch 8.1–8.4 – pre-training, one-hot vs embeddings, Word2Vec skip-gram + negative sampling, static vs contextual embeddings. _Done when:_ You can explain skip-gram with negative sampling to a friend.

**17:00–19:30** (2.5 h)

- [ ] **0.5 h** – Ch 8.5 – attention in seq2seq (Bahdanau additive vs scaled dot-product). _Done when:_ Why was attention invented?
- [ ] **1.0 h** – Practice drill on chapters 4–8.5. _Done when:_ No question left on "Missed".
- [ ] **1.0 h** – Oral drill: HMM/Viterbi, TF-IDF, LSTM, Word2Vec, attention motivation. _Done when:_ Each answer ≤ 90 s.

> Evening check: do the Viterbi example again from a blank page.

_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._

### Day 3 – Transformer, BERT vs GPT, BPE, LLaMA and the Llama 2 paper

**08:00–10:30** (2.5 h)

- [ ] **2.5 h** – Ch 8.6–8.10 – Transformer. By hand three times: Q=K=I example (output [1.66, 2.66]) and the 3-key example ([0.716, 0.860]). Draw encoder + decoder, explain multi-head, positional encoding and masks. _Done when:_ You can draw the Transformer in 3 minutes and explain every box.

**10:45–13:15** (2.5 h)

- [ ] **2.5 h** – Ch 9.1–9.6 – causal vs masked LMs, BERT (15 %: 80/10/10, [CLS], NSP), GPT-1→4, BERT vs GPT table, BPE by hand: (4 ah),(10 ha),(3 aha) and hug/pug/pun/bun/hugs, WordPiece. _Done when:_ BPE merges done with counts out loud; BERT vs GPT in 5 rows.

**14:15–16:45** (2.5 h)

- [ ] **1.0 h** – Ch 9.7 – LLaMA changes: RMSNorm pre-norm, SwiGLU, RoPE, GQA, BPE. _Done when:_ You can explain each of the 5 changes in one sentence + why.
- [ ] **1.5 h** – Llama 2 paper, part 1 (read the real paper, arXiv 2307.09288): abstract, introduction, pre-training (data, architecture, GQA, tokenizer, training setup) and the SFT section. Use the "Llama 2 cheat sheet" below as a checklist. _Done when:_ Each design choice has a "why" in your notes.

**17:00–19:30** (2.5 h)

- [ ] **0.5 h** – Llama 2 paper, part 2: RLHF (two reward models, rejection sampling, PPO, Ghost Attention) and the safety overview. _Done when:_ You can explain why helpfulness and safety get separate reward models.
- [ ] **1.0 h** – Practice drill on chapters 8.6–9.7. _Done when:_ Numericals redone without notes.
- [ ] **1.0 h** – Oral drill: Transformer on a whiteboard (3 min), BERT vs GPT, BPE example, "what did Llama 2 change and why?". _Done when:_ You can give the "why" for every design choice.

> Evening check: scaled dot-product + BPE numerics from a blank page.

_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._

### Day 4 – Adapting and deploying LLMs: RLHF, LoRA, MoE, quantization, memory, RAG, agents

**08:00–10:30** (2.5 h)

- [ ] **1.0 h** – Ch 9.8 – SFT, RLHF, DeepSeek-R1 (4 ways to build reasoning models), what is RL. _Done when:_ Base model → assistant pipeline in 3 steps.
- [ ] **1.0 h** – Ch 9.9 – LoRA: ΔW = (α/r)·B·A, B starts at 0, 65,536 vs 16.8 M parameters, where to place it, QLoRA. _Done when:_ You can answer "what is LoRA and where do you put it".
- [ ] **0.5 h** – Ch 9.10 – MoE: router, top-k, load balancing, total vs active parameters. _Done when:_ Mixtral 8×7B: ≈47 B in memory, ≈13 B active.

**10:45–13:15** (2.5 h)

- [ ] **0.5 h** – Finish MoE and scaling laws (Kaplan / Chinchilla). _Done when:_ Two scaling levers named.
- [ ] **0.5 h** – Ch 9.11 – quantization. _Done when:_ absmax example (1.27 → 64).
- [ ] **1.0 h** – Ch 9.12 – memory numericals with the Labs calculator: 7 B FP16 = 14 GB, 4 B FP32 does not fit 16 GB, 7 B full fine-tune 112–140 GB, KV cache ≈17 GB. _Done when:_ Three memory questions solved on paper.
- [ ] **0.5 h** – Ch 9.13 – prompting: zero-shot, few-shot, chain-of-thought.

**14:15–16:45** (2.5 h)

- [ ] **1.0 h** – Ch 9.14 – RAG. Draw the pipeline and give the "LLM with a Dec-2023 cutoff" answer aloud. _Done when:_ Knowledge-cutoff answer in 90 s.
- [ ] **0.5 h** – Ch 9.15–9.16 – VLMs and misc.
- [ ] **1.0 h** – Ch 10 – agents: PEAS, messages/chat templates, ReAct, stop-and-parse.

**17:00–19:30** (2.5 h)

- [ ] **0.5 h** – Ch 10.4 – MCP (brief: host/client/server, tools/resources/prompts).
- [ ] **1.0 h** – Practice drill on chapters 9.8–10. _Done when:_ No "Missed" left.
- [ ] **1.0 h** – Oral drill: LoRA, RAG situation, memory calculation, agent loop.

> Evening check: do the three memory questions again from a blank page.

_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._

### Day 5 – Speech and ASR

**08:00–10:30** (2.5 h)

- [ ] **1.5 h** – Ch 11.2–11.8 – sound, Nyquist, source-filter model, ear/cochlea, phonetics, formants, coarticulation, prosody (prof-flagged pages). _Done when:_ "What is sound?" answered with vibrations/waves and one extra sentence.
- [ ] **0.5 h** – Ch 11.9 – short-time analysis and the Fourier transform.
- [ ] **0.5 h** – Ch 11.10 – spectrogram, wide vs narrow band.

**10:45–13:15** (2.5 h)

- [ ] **0.5 h** – Spectrogram lab + Appendix A.2 reading recipe: describe 5 different signals aloud (vowel, /s/, DTMF, SpecAugment, sweep). _Done when:_ You describe each spectrogram in 30 s.
- [ ] **0.5 h** – Ch 11.11 – mel scale, MFCC steps, deltas.
- [ ] **1.0 h** – Ch 12.1–12.6 – fundamental equation, HMM-GMM, lexical tree, WFST. _Done when:_ P(W|X) ∝ P(X|W)P(W) explained.
- [ ] **0.5 h** – Ch 12.7–12.8 – beam search and forced alignment (why used in training, why not now).

**14:15–16:45** (2.5 h)

- [ ] **1.0 h** – Ch 12.9 – CTC: blank, collapse, forward algorithm, "the value in CTC". Use the CTC playground. _Done when:_ You can explain why the blank is needed for "hello".
- [ ] **1.0 h** – Ch 12.10–12.14 – CTC vs AED vs RNN-T table, SpecAugment (≈10 %), WER by hand (3/6 = 50 %), Deep Speech, LAS, Conformer. _Done when:_ Three-paradigm table from memory.
- [ ] **0.5 h** – Ch 12.15 – wav2vec 2.0: masking 49 % vs BERT 15 %, contrastive + diversity loss, CTC fine-tuning.

**17:00–19:30** (2.5 h)

- [ ] **0.5 h** – Ch 12.16–12.18 – HuBERT/WavLM, Whisper, Speech-LLMs.
- [ ] **1.0 h** – Two full 20-minute mock oral exams (Practice → Mock). Write down every miss. _Done when:_ Both finished inside 20 min.
- [ ] **1.0 h** – Oral drill on speech: spectrogram reading, CTC, forced alignment story, "build an ASR system".

> Evening check: list your 5 weakest topics for the buffer days.

_Lunch 13:15–14:15; 15-minute breaks between blocks; 10 h of study in total._


## 3. Buffer days

### Buffer day A – Weak spots + mocks (up to 5 h)

**09:00–11:00**

- [ ] **2.0 h** – Practice → status "missed / shaky / due". Redo every numerical from a blank page: edit distance, DTW, Viterbi, attention, BPE, memory, WER.

**11:15–12:45**

- [ ] **1.5 h** – Three mock oral exams of 20 min each (timer on). Self-score using the three buckets: knowledge / applying / deeper understanding.

**14:00–16:00**

- [ ] **2.0 h** – Llama 2 recap (design choices and their reasons) + Appendix A.4 formula sheet + the 12 "why" questions below.
### Buffer day B (day before the exam) – Light review, max 3 h, early night

**09:00–12:00**

- [ ] **1.0 h** – Flash cards (Cards tab).
- [ ] **1.0 h** – Read the recap pages of the visual walkthroughs and the quick-revision sheets.
- [ ] **1.0 h** – One last mock oral exam, then stop. Prepare ID/pen, sleep early.

## 4. Llama 2 paper checklist (design choices and the reasons)

_Written from memory of the paper (arXiv 2307.09288, linked in the Resource Hub) because I could not open the PDF from my sandbox. Verify each item while you read the real paper._

| Topic | What was done | Why |
|---|---|---|
| Models and scale | 7B, 13B and 70B models (a 34B was trained too but not released); pre-trained on **2 trillion tokens**, 40 % more than Llama 1; **context length 4k** (double Llama 1). | More data and longer context improve quality; compute budget is spent on tokens. |
| Architecture | Same family as Llama 1: **pre-norm RMSNorm, SwiGLU, rotary position embeddings (RoPE)**; **grouped-query attention (GQA)** in the larger models; BPE tokenizer with 32k vocabulary. | GQA shrinks the key/value cache so big models are cheaper and faster to serve; pre-norm stabilises training; RoPE encodes relative position. |
| Pre-training data | Only publicly available data, with sites known to contain lots of personal information removed. | Openness, privacy, reproducibility. |
| Supervised fine-tuning (SFT) | Only about **27,500 high-quality** human-written examples; many millions of lower-quality third-party examples were set aside. | Quality matters more than quantity for SFT. |
| RLHF | Humans compare two answers; **two separate reward models (helpfulness and safety)**; improved over several iterations with **rejection sampling** (sample several answers, keep the best by reward, fine-tune) and **PPO**. | Helpfulness and safety can conflict, so one reward model is not enough; rejection sampling is simple and effective. |
| Ghost Attention (GAtt) | A method to keep an instruction from the first turn (e.g. "answer as a pirate") respected over a whole multi-turn dialogue. | Systems prompts otherwise get "forgotten" in long conversations. |
| Safety | Safety-focused data/SFT, safety RLHF, **context distillation** (prepend a safety prompt, then train the model to behave that way without it) and red teaming; separate helpfulness and safety evaluations. | Reduce harmful outputs without making the model refuse everything. |
| Openness | Released with a detailed report and a responsible-use guide. | Lets others reproduce and build on it. |

## 5. The "deeper understanding" questions to rehearse

1. Why divide dot products by √d_k?
2. Why does BERT mask tokens instead of just using bidirectional attention?
3. Why use subword tokens (BPE) instead of words or characters?
4. Why does LoRA work (low intrinsic rank) and why is B initialised to zero?
5. Why is Viterbi allowed to throw away all but the best path into a state?
6. Why does DTW use a band, and what does it cost?
7. Why is edit distance never larger than Hamming distance?
8. Why does CTC need a blank symbol?
9. Why was forced alignment needed in classical ASR and not in CTC systems?
10. Why does wav2vec 2.0 mask ~49 % of frames when BERT masks 15 %?
11. Why can RAG fix the knowledge cutoff when fine-tuning is a poor fix?
12. Why does GQA help inference (KV cache) and what does it cost?

## 6. Technical-interview tips for the 20 minutes

- Technical-interview style: **think aloud**, state assumptions, give the formula, then a tiny numeric example.
- If you do not know something say so immediately — the prof moves on (friend reports).
- For every topic prepare three layers: **what** (1 sentence), **how** (steps/formula), **why / trade-off**.
- Do numericals on paper with units (GB vs GiB, Hz, ms) and say each step aloud.
- Bridge between topics: "this is the same DP table as in edit distance" — it shows depth and steers him to what you know.

## 7. Original email (for reference)

> Regarding the exam on 18 December, I would not advise focusing too narrowly on one particular chapter or topic. There is no single specific focus, but rather the exam will cover the broader material from the course. If I were preparing, I would work through last semester's lecture slides and complete the exercises. One resource worth looking at is the paper/technical report on the creation of Llama 2, as it is very open about what was done and why certain design choices were made.
> >
> > The oral exam will take approximately 20 minutes and will be conducted in the style of a technical interview. Roughly 50% of the questions will be knowledge-based, while the remaining questions will be divided between applying that knowledge and demonstrating a deeper understanding of the underlying concepts.
> >
> > I would also recommend asking classmates who have already taken the exam for their impressions of how it works in practice.