# SRSL (Speech Recognition & Sequence Learning) — Oral Exam Master Guide
**Goal: grade 1.0.** Built from (a) all 12 lecture decks + 13 exercise notebooks in this repo, (b) your handwritten notes, (c) the WhatsApp reports from students who already took the exam, (d) your own topic list.

> **Not covered:** the `.opus` voice note could not be transcribed here (no speech model reachable from this sandbox). If it contains extra tips, add them to §0.3.

---

## How to read this guide

| Marker | Meaning |
|---|---|
| 🔴 **MUST** | Flagged by the prof in your notes **and/or** reported asked in past exams. Know cold, incl. by-hand numerics. |
| 🟠 **LIKELY** | Core lecture content; very plausible follow-up. |
| 🟡 **KNOW BRIEFLY** | Be able to explain in 2–3 sentences. |
| ⚪ **SKIP / BONUS** | Prof said "not important" / "bonus". Only if you have spare time. |
| `[P]` | Prof-flagged in **your handwritten notes** |
| `[F]` | **Friend** reports it was asked |
| `[H]` | On **your own** topic list |
| 🧮 | By-hand numerical — practise with pen and paper |
| 🗣️ | Say-it-out-loud model answer (≈ what you'd say in the exam) |
| ⚠️ | Common trap / mistake |
| ➕ | Goes slightly beyond the slides — expected from a "domain expert" examiner, helps for 1.0 |

Chapter numbering = the lecture-deck numbers (`SRSL_01 … SRSL_12`). There is no deck 06 (only the classical-sentiment *exercise*). Chapters build on each other (DP → DTW → HMM/Viterbi → CTC/forced alignment; attention → Transformer → BERT/GPT → LLM tricks → RAG/agents; sound → spectrogram → MFCC → ASR).

---

# 0. EXAM INTEL (read this first)

## 0.1 Format (prof email, your notes + friends)

* **Oral, ~20 min** (prof email, Dec 2026: "approximately 20 minutes … in the style of a technical interview"; roughly **50 % knowledge questions**, the rest split between **applying** knowledge and showing **deeper understanding**; **no single focus chapter** — the exam covers the broad course material; he recommends the **Llama 2 paper** and asking classmates). Your older notes say it can end early (10/12/15 min) if your answers are "up to point" — so do **not** panic if it is short.
* **Situation-based, not definitions.** He gives a real task ("you have a parking-lot sensor…", "your LLM knowledge ends in Dec 2023…") → you must **name the right concept yourself** → he **deep-dives** into that concept → then **pivots** to a neighbouring topic.
* He is a domain expert (speech / paralinguistics researcher) → wants **what / how / why** of every concept: *what is it, how does the algorithm work (steps, formulas, complexity), why is it used / why was it replaced.*
* **Numericals happen** (scaled dot-product, DTW, BPE, memory calculation, Viterbi, edit distance). Do them **out loud on paper**, small numbers.
* **"If you don't know, say it straight away and he will change the topic."** (friend) — don't bluff; ask to switch (also in your notes: *"Don't know anything → ask prof to switch"*).
* Exam is "easy but broad": friends said it's easier than IT-Security *if you understood the lectures*.
* Course admin: exam planned for **07.07.26** (per orga slides).

## 0.2 What was actually asked (all past-exam reports, merged)

| Topic | What was asked | Tag |
|---|---|---|
| **Spectrogram** | Shown 1 spectrogram (once "one out of four"), "explain what you see / what is it"; one student got a spectrogram **with SpecAugment masks** | 🔴[F][H] |
| **DTW** | Compute DTW by hand on `3,2,4,2,2` vs `2,3,4,3` (**answer: 4**, full table in §3.3.2); shown a **time-series picture** → "which method?" | 🔴[F] |
| **Dynamic programming** | Real-world task "solve it with DP" (not textbook) | 🔴[F][H] |
| **BPE** | "byte-pair encoding: (4 ah), (10 ha), (3 aha)" → do the merges (**§9.6**) ; "asked BPE etc." after a spectrogram | 🔴[F] |
| **Scaled dot-product** | "Showed the calculation for the scaled dot product" (do it numerically) | 🔴[F] |
| **Transformer** | "He will really ask a lot from the Transformer part" (but one student got *none*) | 🔴[F] |
| **LLM families** | encoder-only (BERT) → decoder-only (LLaMA, ChatGPT); GPT vs BERT | 🔴[F][H] |
| **LoRA** | what is it, **where do you put it** | 🔴[F][H] |
| **Quantization** | what/why; "does 4 B params @ 32-bit fit in 16 GB? calculate, explain why not" | 🔴[F] |
| **RAG** | "build a practical RAG using all components"; knowledge-cut-off questions (§9.14) | 🔴[F] |
| **Knowledge cut-off** | "LLM with cutoff Dec 2023 — how do you keep it up to date?" / "new model, need info on <person> — your steps?" | 🔴[F] |
| **DTMF** | what/how/why; "what can be used for DTMF?" | 🔴[F][P] |
| **N-grams** | what, smoothing, perplexity | 🟠[F][P] |
| **Agents** | "also agents" | 🟠[F] |
| **Embeddings / Word2Vec** | "know the algorithms by heart: DTW, edit distance, Word2Vec" | 🔴[F] |
| **Sound** | "What is sound?" → *"vibrations and waves"* was enough (one student) | 🟡[F] |
| **CTC / forced alignment / "the value in CTC"** | CTC loss overview, forced alignment, "what is the value that appears in CTC called?" (§12.9) | 🔴[H] |
| **Speech/ASR** | Sometimes **no time left** for speech at all — so don't count on it, but don't skip it | 🟠 |

## 0.3 Your own list (the 8 you wrote) → where it is in this guide

| Your item | Section |
|---|---|
| LoRA | §9.9 |
| "LoRA kidhar rakhna hai" (where to place LoRA) | §9.9.3 |
| Transformers | §8.6–8.10 |
| Spectrogram (+ SpecAugment spectrogram) | §11.9–11.10, §12.11, **§A.2 how to read one** |
| DTW | §3 |
| Dynamic programming "solve karna pada" | §2 + §A.3 (DP-situation playbook) |
| GPT / BERT | §9.3–9.5 |
| CTC loss overview / forced alignment / the "value" in CTC | §12.8–12.9 |

## 0.4 Your handwritten notes, decoded (prof's emphasis, per lecture)

(Page numbers in your notes refer to an **older** copy of the decks; current PDF page numbers are given where I could match them by title.)

| Deck | Prof said (your notes) | Current slide/§ |
|---|---|---|
| 01–03 | Regex vs **LLM extraction** ("think before prompting"); **DTW** — "which algorithm; what can be used for DTMF; how can I submit…" ; DP: **Needleman-Wunsch, Levenshtein** | §1, §2, §3 |
| 04 | "LLM/dynamic programming important — asking about **algorithm/logic, not a coding interview**". **Markov chains, n-gram, probabilistic LM** are important; slide ~67 *not* important (brief); **MLE**, **add-k smoothing**, **Viterbi algorithm + Viterbi example** | §4 |
| 05 | **Autocorrect**, **stemming / TF-IDF**, **concept of NER** | §5 |
| 07 | **Feed-forward network**, **modelling sequential data** (how to model a problem), p. 14 | §7 |
| 08 | **Pre-training, word embeddings** ("what can I do with it"), one-hot, **Word2Vec**, visualising embeddings | §8 |
| 09 | "LLMs → **Transformer**; **what kind of LLM** do we have?" Talks about the **reason on the GPT-4 'uniform bar exam' graph — why does it perform badly? → needs external knowledge** (→ RAG); **LLaMA changes** (p.48); **BPE** (p.49); **MoE – what & why**; **LLM fine-tuning, supervised fine-tune**; quantization/hardware (older p.110/116); training **VLMs**; **addendum (p.133) zero-shot learning** | §9 |
| 10 | **Agents, "navigate & reveal guts (where & how)"; messages & special tokens**; chat-template p.14 *not important* — just know templates; **MCP important but only briefly (not asked in detail)** | §10 |
| 11 | What is sound / how we measure / how we treat it; sound production; **neutral position (p.18)**; **articulation (p.32)**; noise/frequencies (p.36); **cochlea important**; **spectrograms (p.39) important**; sound-based writing (p.44); syllable (p.50); **p.53–56 NOT important**; IPA nomenclature (p.61) **not important**; p.69/70 important (non-stationary sounds / coarticulation); **prosody (p.72)**; p.75 be aware (speech is continuous); **p.76 important (speech is adaptive)**; p.79/80 (short-time analysis); **spectral analysis / feature extraction p.89-91 (spectrogram, log, mel)**; **MFCC = bonus** | §11 |
| 12 | p.5/6/13 (history, why ASR got better); "**ASR are different**"; **p.26 fundamental equation**; **WFST**; **graph search problem, beam-search decoding**; "**why is it used for training & why we don't use it now**" (forced alignment/HMM-GMM); **CTC low importance**; **phone error rate, WER (p.94-95, old numbering)**; p.96 not imp; **TDNN**, **DeepSpeech: just know**; **Data augmentation** | §12 |

## 0.5 Your handwritten "question list" (page "Understanding question" etc.) — answered in this guide

* *Regex*, *dynamic programming*, *saving memory — linearisation* (my reading of the handwriting: DP **space reduction to O(min(n,m))** by keeping only the last row) → §2.6
* **Parking lot**: *"determine what time of day … people park & go … cars [1 2 3 … 9], 60 s / 24 …  → solution: sequence classifier; baseline system [DTW]"* → worked answer **§A.3 (S4)**
* *What is a language model — works with words — types of LM — LLM vs N-gram — deep learning* → §4.2, §9.1
* *Text lemmatisation — different stemming — issue with stemming* → §5.4
* *NLP: static model & LLM* (static = Word2Vec; contextual = BERT/LLM) → §8.4, §9.4
* *What kind of LLM? → in detail 2 families: masked & causal LM* → §9.1
* *What is RAG ← hallucination ← semantic search works → vector database; NoSQL support?* → §9.14
* *Limited resources: GPU 96 GB — can I fine-tune 7 B params? Yes? How?* Formula **1.2 × (7 B × 4 Byte / 1024³)** → §9.12, §A.5
* *Quantization? → is it downscale (int ↔ float)? quantization over/down/about battery* → §9.11
* *What is spectrogram, mel-spectrogram → use cases → draft info* → §11
* *Whisper, "old and new paper", "everyday-life: he will ask what we use at work": e.g. Qwen-3-coder vs …; training data; "what is RL"* → §12.17, §9.8 (RL / RLHF), §A.6
* Page "Q-list": CTC and why CTC does not use alignment in training; what is alignment; 2 scale options for LLMs & laws governing them; data augmentation; clipping; waveform & its data structure; podcast app / normalisation / "Mickey Mouse"; time & frequency masking; how much augmentation (10 %); LAS (listen-attend-spell); masked LM and its 2 tasks; Fourier transform; BERT masks 15 % vs wav2vec 2.0 ~49 %; different wav2vec2 versions & training data (English) → all in §11–§12 & §A.6

## 0.6 How to answer in an oral exam (framework that gets 1.0)

1. **Restate the situation in one sentence** and say the *type of problem* ("this is a sequence-classification problem with variable speed → alignment-based → DTW as baseline").
2. **Name the concept → define it in ≤2 sentences** (what).
3. **How it works** (steps/formula, a tiny example, complexity).
4. **Why this and not that** (trade-offs, assumptions, failure modes).
5. **Offer the bridge** ("this is the same DP idea as edit distance… and it comes back in Viterbi/CTC") — this steers him to topics you know and shows depth.
6. **Numbers:** do the arithmetic on paper aloud; state units (GB vs GiB, Hz, ms).
7. If stuck: *"I'm not sure about the exact formula, but the idea is…"* — then say the idea. If completely lost: ask to move on.

**Hierarchy of concepts to keep in your head (the "spine" of the course):**

```
Sequences ──▶ alignment by DP:  edit distance → Needleman-Wunsch → DTW → Viterbi (HMM) → forced alignment → CTC forward algorithm
Language ───▶ Markov chain → n-gram LM → (HMM) → embeddings → RNN/LSTM → attention → Transformer → BERT / GPT / LLaMA → fine-tune (SFT, LoRA, RLHF) → RAG / agents
Speech ─────▶ sound → source-filter → spectrogram → mel/MFCC → ASR: p(W|X)=p(X|W)p(W) → HMM-GMM → hybrid DNN-HMM → CTC / LAS / RNN-T → wav2vec2 (SSL) → Whisper → Speech-LLMs
```

## 0.7 Master priority list (study in THIS order if time is short)

| # | Topic | Why | Time |
|---|---|---|---|
| 1 | **DTW + DP (edit distance)** by hand | asked every time, numeric | 2 h |
| 2 | **Spectrogram reading + SpecAugment + sound basics** | asked every time | 2 h |
| 3 | **Attention / Transformer / scaled dot-product numeric** | prof's favourite | 2.5 h |
| 4 | **LLMs: BERT vs GPT, LLaMA changes, BPE numeric, LoRA, quantization + memory calc, RAG, MoE** | asked | 3 h |
| 5 | **Viterbi / HMM / n-gram / perplexity / smoothing** | prof-flagged | 2 h |
| 6 | **DTMF** | asked + flagged | 45 min |
| 7 | **ASR: fundamental equation, CTC, forced alignment, WER, 3 paradigms, wav2vec2, Whisper** | flagged + your list | 3 h |
| 8 | **Agents / MCP / chat templates / ReAct** | asked briefly | 1 h |
| 9 | **Embeddings (Word2Vec), TF-IDF, stemming vs lemma, NER, autocorrect** | flagged | 1.5 h |
| 10 | Regex, RNN/LSTM, prosody, MFCC, VLMs | gap-fillers | 1.5 h |

---

# CHAPTER 1 — Basic Text Processing: Regular Expressions  *(SRSL_01)*  🟡 (slide 1 "not important" `[P]`, but regex-vs-LLM question is possible)

## 1.1 What & why
* **Regular expression** = formal language to specify text patterns (Kleene, 1950s; `*` = *Kleene star*, `+` = *Kleene plus*). Simple, fast, cheap, deterministic.
* Part of almost every pipeline: **pre-processing, pattern matching/pre-selection, dataset creation, ETL, LLM pipelines (extracting structured answers from LLM output)**.
* 🔴 Prof's point `[P]`: **"Think before prompting!"** — "extract all links from this text": use a **regex** (nearly zero compute, exact, reproducible) instead of an LLM (expensive, can hallucinate). Use an LLM when the pattern is *semantic* (fuzzy), regex when it is *syntactic*.

## 1.2 Syntax cheat-sheet
| Syntax | Meaning | Example |
|---|---|---|
| `[abc]`, `[A-Z]`, `[0-9]` | disjunction / range | `[wW]oodchuck` |
| `[^A-Z]` | negation (only when `^` is first inside `[]`) | `[^Ss]` |
| `\|` | alternation | `groundhog\|woodchuck` |
| `.` `?` `*` `+` | any char; 0/1; 0+; 1+ | `colou?r`, `to*`, `to+` |
| `^`  `$`  `\b`  `\B` | line start/end; word boundary | `^[A-Z]`, `\.$` |
| `\d \D \w \W \s \S` | digit / non-digit / alphanumeric+_ / … / whitespace | `\d+` |
| `( )` | **capture group** (numbered register `\1`) | `s/([0-9]+)/<\1>/` |
| `(?: )` | **non-capturing** group (grouping only) | `(?:some\|a few) (people\|cats)` |
| `(?= )` / `(?! )` | **lookahead** (positive/negative, zero-width) | `^(?!The)[A-Za-z]+` |

⚠️ In Python use **raw strings** `r"\d+"` (backslash is also Python's escape char). Special chars `. * + ?` lose meaning inside `[]`.

## 1.3 Iterative development: false positives / false negatives
Find "the": `the` (misses *The*) → `[tT]he` (matches *other, Theology*) → `\b[tT]he\b`.
* **False negative** = should match but didn't → fix by increasing **recall (coverage)**.
* **False positive** = matched but shouldn't → fix by increasing **precision (accuracy)**.
* Typical ML trade-off; precision = TP/(TP+FP), recall = TP/(TP+FN).

## 1.4 Capture groups & substitution
* `s/colour/color/`; `s/([0-9]+)/<\1>/` : "the 42 spaceships" → "the <42> spaceships".
* Back-reference to enforce repetition: `/the (.*)er they (.*), the \1er we \2/` matches "the faster they ran, the faster we ran", **not** "…the faster we ate".

## 1.5 ELIZA (Weizenbaum, MIT, 1966) `[P]`-adjacent 🟡
Rogerian psychotherapist chatbot built from **regex rules**: `s/.* I'M (depressed|sad) .*/I AM SORRY TO HEAR YOU ARE \1/`, `s/.* all .*/IN WHAT WAY?/`. Keyword/lexicon (mother→family), **fallback "tell me more"** when OOV. No understanding — pure pattern matching ("symbolic NLP", 1950s–90s). Contrast with LLMs.

---

# CHAPTER 2 — Dynamic Programming & Edit Distance  *(SRSL_02)*  🔴 `[P][F][H]`

> The prof stressed: **DP = algorithm / logic, not a coding interview.** You must be able to *state the principle, set up the table, give the recurrence, fill a small example, trace back, and give complexity.* A "real-world situation → solve with DP" question is **confirmed** (friend).

## 2.1 Dynamic programming — the idea 🔴
* **Optimisation problem that decomposes into overlapping subproblems with optimal substructure.**
* **Bellman's principle of optimality:** *an optimal overall solution is made up of optimal partial solutions.*
* **Recipe:** (1) solve the smallest sub-problems directly; (2) store results in a **table**; (3) combine stored results to get the next bigger sub-problem; (4) **backtrack** (keep "where did I come from" pointers) to recover the solution itself.
* **Name trivia:** Richard Bellman chose "dynamic programming" because the Secretary of Defense hated the word *research* — "something not even a Congressman could object to".
* **Two implementation styles:** *top-down + memoization* (recursion + cache) or *bottom-up tabulation* (fill table in order).
* **When does DP apply?** (a) *overlapping* sub-problems (same sub-problem reappears) **and** (b) *recursive/optimal* structure. If sub-problems don't overlap → plain divide & conquer.

## 2.2 Fibonacci — the canonical example
Naive `fib(n)=fib(n-1)+fib(n-2)` → **O(2ⁿ)** because sub-problems are recomputed. **Memoization:** cache results → **O(n) time, O(n) space**.

## 2.3 Hamming vs. edit (Levenshtein) distance 🔴
| | Hamming | Levenshtein |
|---|---|---|
| Operations | substitution only | insertion, deletion, substitution (cost 1 each) |
| Lengths | must be **equal** | any |
| Cost | O(n) | O(n·m) DP |
| Relation | **edit(x,y) ≤ hamming(x,y)** for equal-length strings (Hamming is an upper bound) | |

Example from slide: two 17-char DNA strings: Hamming = **10**, edit distance = **2–3** (shift, with one delete + one insert) because indels re-align the strings.

## 2.4 Levenshtein algorithm 🔴🧮
Let D(i,j) = edit distance between first i chars of X and first j chars of Y.

```
Init:      D(i,0) = i          (delete i chars)
           D(0,j) = j          (insert j chars)
Recursion: D(i,j) = min( D(i-1,j)   + 1,                       # deletion
                         D(i,j-1)   + 1,                       # insertion
                         D(i-1,j-1) + (0 if X[i]==Y[j] else 1) # match / substitution )
Answer:    D(n,m)
```
* **Time O(n·m); space O(n·m)** (→ O(min(n,m)) if you only need the distance, §2.6).
* **Backtrace:** from (n,m) follow the cell that produced the min: diagonal = match/substitute, up = delete, left = insert. Store pointers or re-derive.
* Note: Levenshtein exercise variant (the one in the notebook) uses cost 1 for sub; some textbooks use 2 (then "intention"→"execution" = 8). **State your cost convention.**

🧮 **Worked example — Saturday → Sunday** (slide): table (rows S,u,n,d,a,y; columns S,a,t,u,r,d,a,y) final **3**:

```
        ε  S  a  t  u  r  d  a  y
   ε    0  1  2  3  4  5  6  7  8
   S    1  0  1  2  3  4  5  6  7
   u    2  1  1  2  2  3  4  5  6
   n    3  2  2  2  3  3  4  5  6
   d    4  3  3  3  3  4  3  4  5
   a    5  4  3  4  4  4  4  3  4
   y    6  5  4  4  5  5  5  4  3
```
Alignment: S=S, delete `a`,`t`, u=u, **sub** r→n, d=d, a=a, y=y → 2 deletions + 1 substitution = 3.

Verified quick ones: `kitten→sitting` = **3**, `intention→execution` = **5** (cost-1 subs).

## 2.5 Applications of edit distance 🟠
* **Autocorrect / spell-check** `[P]`: candidates = lexicon words within edit distance ≤ k → rank by **word probability / language model** (Markov/n-gram, character-level LM); improvements: weight by **keyboard proximity**, context (bigram of previous/next word), typing speed.
* **WER** in ASR is *literally* Levenshtein on words (§12.12).
* Bioinformatics (DNA alignment), plagiarism / fuzzy matching, OCR post-correction.

## 2.6 Saving memory ("linearisation") 🟠
Row *i* of the table only depends on row *i−1* → keep **two rows** (or one row + one temp variable): **O(min(n,m)) space**. ⚠️ You then lose the full table, so no backtrace (Hirschberg's algorithm recovers the alignment in linear space — ➕ mention only if asked).

## 2.7 Needleman–Wunsch (1970) 🟠 `[P]`
DP for **global sequence alignment** (proteins/nucleotides). Same table but **maximises a similarity score** instead of minimising a distance:

```
Init:  F(i,0) = i·d ,  F(0,j) = j·d          (d = gap penalty, negative)
Rec:   F(i,j) = max( F(i-1,j-1) + s(x_i,y_j),   # match (+) / mismatch (−)
                     F(i-1,j)   + d,            # gap in Y
                     F(i,j-1)   + d )           # gap in X
```
* Differences to Levenshtein: scores (match **+1**, mismatch **−1**, gap **−2**), **max** not min, biology wants *gaps weighted separately* (affine gap penalties as generalisation).
* 🧮 Slide example: AATGC vs ATGC, match +1, mismatch −1, gap −2 → best alignment `AATGC / A_TGC`: 4 matches (+4) and 1 gap (−2) = **+2**. (The slide matrix shows 3 because it is padded with an extra boundary symbol that adds +1.)
* *Smith–Waterman* = local-alignment variant ➕.

## 2.8 Exam-style "why DP?" answer 🗣️
> "Brute force would enumerate all alignments — exponential. But the cost of aligning prefixes x₁..ᵢ and y₁..ⱼ only depends on three smaller prefix pairs, and those sub-problems overlap massively. So I store them in an (n+1)×(m+1) table and fill it in O(nm). Backpointers give me the alignment. The same table-with-three-neighbours idea carries over to DTW (continuous costs), Viterbi (probabilities, max instead of min) and the CTC forward algorithm (sum instead of max)."

---

# CHAPTER 3 — Dynamic Time Warping (DTW) + DTMF  *(SRSL_03)*  🔴🔴 `[P][F][H]`

## 3.1 What DTW tells you 🔴
Compare two sequences that **differ in length and/or speed** (local timing differences):
1. **How similar** are they? → the DTW **distance** (minimum cumulative cost of an alignment).
2. **Which points correspond** to which? → the **warping path** (point-to-point correspondences).

Idea: **warp the time axis non-linearly** so that similar shapes line up before measuring distance. Example: the word "one" spoken by two speakers, or the same gesture performed at different speeds.

**Why Euclidean fails:** it compares element *i* with element *i* (needs equal length, lock-step); a small phase shift/stretch makes similar shapes look very different. DTW's path can stretch/compress (exercise answer).

## 3.2 Warping path (formal) 🔴
Sequences X=(x₁..x_N), Y=(y₁..y_M). A warping path p=(p₁..p_L), p_ℓ=(n_ℓ,m_ℓ) must satisfy:
1. **Boundary:** p₁=(1,1), p_L=(N,M) (whole sequences aligned).
2. **Monotonicity:** n_{ℓ+1} ≥ n_ℓ and m_{ℓ+1} ≥ m_ℓ (no going back in time).
3. **Step-size / continuity:** (n_{ℓ+1}−n_ℓ, m_{ℓ+1}−m_ℓ) ∈ {(1,0),(0,1),(1,1)} (no skipping elements).

Local cost c(x,y) e.g. |x−y| (1-D) or Euclidean (multivariate, e.g. MFCC vectors). Path cost = Σ c along path. **DTW(X,Y) = min over all valid paths.** Brute force over all paths is exponential → DP.

## 3.3 DTW algorithm 🔴🧮
```
D(0,0) = 0 ;  D(i,0) = D(0,j) = ∞  (i,j ≥ 1)          # "sentinel" row/col
D(i,j) = c(x_i, y_j) + min( D(i-1,j),  D(i,j-1),  D(i-1,j-1) )
DTW(X,Y) = D(N,M)
```
* **O(N·M) time & space** (same as Levenshtein; O(min) space without path).
* **Backtrack** from (N,M): repeatedly step to the predecessor with minimum D until (1,1).
* Relationship to edit distance: same 3-neighbour recurrence; Levenshtein uses *discrete symbol equality*, DTW uses a *continuous cost*; DTW has **no insert/delete cost per se — repeating an element is "free" apart from its local cost**. Both backtrack the same way.
* ⚠️ Lecture recurrence includes the **local cost c(i,j) of the current cell**; edit distance adds +1 for the operation. Don't mix them up.

### 3.3.1 Lecture example (answer = 3)
X=`[0,1,1,1,0,0,−1,2]`, Y=`[0,0,1,1,1,0,−1]`, c=|x−y|. Final cell D=**3**; lots of zero-cost cells → **non-unique optimal path** (slide: "there is no single best alignment in many cases").

### 3.3.2 🧮 The friend's exam example — `3,2,4,2,2` vs `2,3,4,3`  → **DTW = 4**
Rows = sequence 1 (3,2,4,2,2), columns = sequence 2 (2,3,4,3), c=|a−b|:

```
          ε    2    3    4    3
   ε      0    ∞    ∞    ∞    ∞
   3      ∞    1    1    2    2
   2      ∞    1    2    3    3
   4      ∞    3    2    2    3
   2      ∞    3    3    4    3
   2      ∞    3    4    5    4      ← DTW = 4
```
How to fill: "local cost + min(left, up, diagonal)", row by row. Example: row `4`, column `4` (3rd row, 3rd column): c=|4−4|=0; up = 3, left = 2, diagonal = 2 → 0 + min(3,2,2) = **2** ✓. Another: row `2` (4th row), column `4`: c=2; up = 2, left = 3, diagonal = 2 → 2+2 = **4** ✓.
Optimal path as index pairs (i in seq 1, j in seq 2): (1,1) 3↔2 =1 → (2,2) 2↔3 =1 → (3,3) 4↔4 =0 → (4,4) 2↔3 =1 → (5,4) 2↔3 =1 → total **4**. Other paths also cost 4 (ties are normal). With squared cost the result is also 4 (all differences are 0 or 1).
**Tip:** compute row 1 and column 1 by cumulative sums first, then fill; sanity-check by finding any monotone path by eye whose cost equals D(N,M).

## 3.4 Variants & speed-ups 🟠
* **Modified step sizes** (e.g. (2,1),(1,2),(1,1)): prevents path getting "stuck" in long horizontal/vertical runs (extreme warping) at the price that not every element gets assigned.
* **Weighted operations** (penalise horizontal/vertical steps, "prefer insertions over deletions").
* **Sakoe–Chiba band** (exercise): constrain |i−j| ≤ w → O(N·w), prevents pathological alignments (beginning of one to the end of other), often *improves* accuracy. **Itakura parallelogram** ➕ is the other classic global constraint.
* Libraries: `librosa`, `dtaidistance`, `tslearn`.

## 3.5 DTW for classification: **1-NN DTW** 🔴
* Keep ≥1 reference (template) per class. Compute DTW(test, each reference). **Predict the class of the nearest.**
* "**Almost impossible to overstate the ubiquity of DTW**"; **1-NN DTW is a very hard baseline to beat** for time-series classification (*Great Time Series Classification Bake-Off*, Bagnall et al. 2016); parameter-free, simple, robust to local timing shifts, works on multivariate data (e.g. MFCC vectors → **isolated word recognition**).
* Applications: speech, gestures, biometrics, robotics, bioinformatics (skull morphology), music (audio–score alignment), anthropology.
* **UCR archive** = standard benchmark; exercise used **FordA** (engine noise).
* **Why it was largely replaced in speech:** doesn't scale to large vocabularies / continuous speech, no probabilistic modelling of variability, templates per speaker → replaced by HMMs → DNNs. Still a perfect **baseline** ("prefer easy methods first").

🗣️ **"Which method do you use if you have time series and need a baseline?"** → "1-NN with DTW distance: one template per class, pick the class whose template has smallest DTW distance. Parameter-free, copes with speed differences, and any more complex model (LSTM, transformer) has to beat it to be worth the effort."

## 3.6 Complexity cheat-sheet
| Algorithm | Time | Space | Note |
|---|---|---|---|
| Levenshtein | O(nm) | O(nm) / O(min) | |
| DTW | O(nm) | O(nm) / O(min) | band → O(n·w) |
| Viterbi | O(T·S²) | O(T·S) | S=#states |
| CTC forward | O(T·U) | O(T·U) | U=target length |
| Naive path enumeration | exponential | | |

## 3.7 DTMF — Dual-Tone Multi-Frequency 🔴 `[P][F]` (own question: "what/how/why of DTMF")

**What:** Telephone touch-tone signalling (Bell Systems; replaced rotary dials). Each key = **sum of exactly two sinusoids**, one from a **low (row) group** and one from a **high (column) group**, sent **simultaneously** in the voice band.

```
            1209   1336   1477   1633 Hz
  697 Hz      1      2      3      A
  770 Hz      4      5      6      B
  852 Hz      7      8      9      C
  941 Hz      *      0      #      D
```
(12 keys + 4 extra control keys A–D; slide: "12+1 classes" incl. pause.)

**Why two tones?** One tone can easily occur naturally in speech/noise (cf. Radio Rex reacting to 500 Hz!); the **pair** is a unique, unlikely combination → low false-alarm rate. All 8 frequencies lie below 4 kHz → fits in the 8 kHz-sampled telephone band (Nyquist 4 kHz).

**How to decode (pipeline):**
1. Sample at 8 kHz; **STFT** (windowed FFT) → spectrogram. Resolution Δf = fs/N: to separate 697 and 770 Hz (73 Hz apart) you need window ≳ 1/73 s ≈ 14 ms.
2. In each frame measure energy at the 8 DTMF frequencies (FFT bins, or **Goertzel algorithm** ➕ — cheap single-frequency DFT).
3. Pick the strongest row tone and strongest column tone above a threshold → key; otherwise "pause/no tone".
4. **Sequence decoding:** frames → symbols; collapse repeats; pauses separate repeated digits.

**"Decode with DP / states" (slides):** model each key + pause as a **state** (12+1), a DTMF number = **path through the state graph**; prototypes per state (data-driven or explicitly modelled spectra); time-synchronous left-to-right; at each frame choose the **min of the previous column** (+ local cost) → it is exactly **Viterbi/DTW**-style DP. DTW could also match against prototype templates for isolated digits. Noise-robust because the DP smooths over frame-level errors.

**Rhetorical answer 🗣️ "what can be used for DTMF?"** → "Fourier analysis / spectrogram to find the two dominant frequencies per frame, map them to a key through the frequency table; for noisy audio treat keys + pause as HMM states and decode the sequence with dynamic programming (Viterbi), or compare to templates with DTW."

**Related — ggwave / "Gibberlink":** data over sound using **multi-frequency FSK**: data split into 4-bit chunks; per time slot 3 bytes sent as **6 simultaneous tones**, one per 4-bit chunk, from **96 equally spaced frequencies within 4.5 kHz**; **Reed–Solomon error correction**; start/end **sound markers**; receiver records between markers, **FFT**, decodes frequencies → bits. Same principle as DTMF with higher data rate.

**Radio Rex (1920):** toy dog that popped out of its house when it "heard" ~500 Hz (the vowel in "Rex") — first "speech recognition", pure signal processing.


---

# CHAPTER 4 — Language Basics: Markov Chains, N-grams, HMMs, Viterbi  *(SRSL_04)*  🔴 `[P][F]`

> Prof's note: **Markov chains, n-gram / probabilistic LM, MLE, add-k smoothing, Viterbi + Viterbi example** are important. Slide ~67 (Google web-scale n-gram statistics) only briefly.

## 4.1 Markov chains 🔴
* **Stochastic model of a sequence of states** where the probability of the next state depends **only on the current state** (**Markov property / memorylessness**). **Stationarity:** transition probabilities don't change with time. State space is discrete.
* Defined by **states, transition probabilities (matrix; each row sums to 1)**, (initial distribution). States are **directly observable** (contrast: HMM).
* **Discrete-time** vs **continuous-time** (transition *rates*).
* **Order-k chain:** next state depends on the last k states (more memory, exponentially more parameters).
* **Chain rule of probability:** P(w₁…wₙ) = Π P(wᵢ | w₁…wᵢ₋₁) — the Markov assumption truncates the history.
* **Limitations:** assumes dependence only on the recent past; can't capture long-range dependencies.
* Applications: weather, finance, queueing, population dynamics, handwriting/speech recognition, **language modelling**, games.

🧮 **Lecture weather chain** (rows = from, columns = to: Sunny, Cloudy, Rainy):

```
          Sunny  Cloudy  Rainy
Sunny      0.8    0.15   0.05
Cloudy     0.2    0.5    0.3
Rainy      0.2    0.2    0.6
```
1. *"Rained yesterday, cloudy today → P(sunny tomorrow)?"* First-order ⇒ yesterday is irrelevant ⇒ P(Sunny|Cloudy) = **0.2**.
2. *"Sunny today → P(sunny tomorrow AND rainy the day after)?"* 0.8 × 0.05 = **0.04**.
3. *"Cloudy today → P(rain in two days)?"* sum over the 3 paths: C→S→R (0.2·0.05=0.01) + C→C→R (0.5·0.3=0.15) + C→R→R (0.3·0.6=0.18) = **0.34** (= entry [C,R] of P²).
**Questions to ask yourself:** what order? what are the transition probabilities? what is the current state? which sequences are in question?

## 4.2 Probabilistic language models / n-grams 🔴 `[P][F]`
* **Goal:** assign a probability to a word sequence P(W) or to the next word P(wₙ|w₁…wₙ₋₁). A model that computes either = **language model (LM)** (a.k.a. "the grammar").
* **Uses:** machine translation ("high winds tonight" > "large winds tonight"), spell correction, **speech recognition** ("how to recognize speech" ≫ "how to wreck a nice beach"), summarisation, QA, autocomplete.
* **Why not count full histories?** Never enough data (sparsity) → apply the **Markov assumption**: P(wᵢ | w₁…wᵢ₋₁) ≈ P(wᵢ | wᵢ₋ₙ₊₁…wᵢ₋₁).
  * **Unigram** (no context), **bigram** (1 previous word), **trigram**, 4-gram …
* n-grams are insufficient in principle (language has **long-distance dependencies**), but they are **efficient, easy to estimate, work well in practice**.
* Samples (Shakespeare/WSJ): unigram = word salad; bigram = locally plausible; 4/5-gram ≈ copies training text. Shakespeare: 300 k bigram types out of ~844 M possible → **99.96 % of bigrams never seen** → **sparsity** worsens with n.

### 4.2.1 Estimating probabilities: MLE 🔴 `[P]`
**Maximum Likelihood Estimation** = choose parameters that make the observed training data most probable → **relative frequency**:

P(wᵢ | wᵢ₋₁) = count(wᵢ₋₁, wᵢ) / count(wᵢ₋₁)

Use sentence boundary tokens `<s>` and `</s>` (so the model learns how sentences start/end and sentence probabilities sum properly).

🧮 Lecture corpus: `<s> I am Sebastian </s>` / `<s> Sebastian I am </s>` / `<s> I do not like cauliflower </s>`
* P(I|`<s>`) = 2/3; P(am|I) = 2/3 (I occurs 3×: "I am"×2, "I do"×1); P(Sebastian|am) = 1/2.
* P("`<s>` I am Sebastian `</s>`") = 2/3 · 2/3 · 1/2 · P(`</s>`|Sebastian)=1/2 → 1/9 ≈ 0.111.
* **Do everything in log space** (underflow: products of many small probabilities → add log-probs).
* Tools: SRILM, KenLM (fast, memory efficient), Google N-grams (1 trillion tokens; 1.3 B 4-grams).

### 4.2.2 Evaluation: perplexity 🔴 `[P]`
* **Extrinsic (in-vivo):** plug LM into a real task (MT, ASR) and compare task accuracy (best but expensive).
* **Intrinsic (in-vitro): perplexity** — how well the LM predicts a **held-out test set**. Never train on the test set (optimistic, leaks); use **dev set** for tuning, test set once.
* **Perplexity = inverse probability of the test set, normalised per word:**

PP(W) = P(w₁…w_N)^(−1/N) = ( Π 1/P(wᵢ|context) )^(1/N) = exp( −(1/N) Σ ln P(wᵢ|context) )

* **Lower is better** (= higher probability of test data). Range [1, ∞).
* Interpretation: **weighted average branching factor** — "the model is as confused as if choosing uniformly among PP words". Uniform model over V words: PP = V.
* WSJ (lecture): unigram **962**, bigram **170**, trigram **109**.
* Compare LMs only on the **same test set & vocabulary**.
* 🧮 Example: language {red, blue, green}, test "red red red red blue". LM A uniform (1/3 each): P=(1/3)⁵ → **PP = 3**. LM B with P(red)=0.8, P(blue)=P(green)=0.1: P=0.8⁴·0.1=0.04096 → PP = 0.04096^(−1/5) ≈ **1.9** (better).
* ⚠️ Perplexity = 0 probability problem: an unseen n-gram gives P=0 → PP = ∞ → need **smoothing**.
* Perplexity is also used for LLMs; it doesn't always correlate with downstream performance.

### 4.2.3 Zeros, smoothing 🔴 `[P]`
**Problem:** n-grams unseen in training but present in test (e.g. "ate lunch" seen, "ate breakfast" not) → probability 0 → can't compute perplexity; models overfit to the training corpus ("only work if test corpus looks like training corpus"). **Smoothing = shave probability mass from seen events to give to unseen ones.**

| Method | Formula / idea | Comment |
|---|---|---|
| **Add-1 (Laplace)** | P = (c(wᵢ₋₁wᵢ)+1) / (c(wᵢ₋₁)+V) | "pretend every n-gram was seen once more"; V = vocabulary size; **blunt instrument**, not used for n-gram LMs (too much mass to unseen), fine for text classification |
| **Add-k** `[P]` | P = (c+k)/(c(wᵢ₋₁)+kV), k<1 e.g. 0.05 | k is a hyper-parameter chosen on the **dev set** |
| **Backoff** | use trigram if evidence, else bigram, else unigram | |
| **Interpolation** | P̂ = λ₁P(w\|w₋₂w₋₁)+λ₂P(w\|w₋₁)+λ₃P(w), Σλ=1 | usually better than backoff; λ's (can be context-dependent) set to **maximise held-out likelihood** |
| **Stupid backoff** | no discounting, relative frequencies × 0.4 per back-off | web-scale (Brants 2007); not a true probability |
| **(Extended interpolated) Kneser–Ney** | discounting + continuation counts | **best standard method** for LMs |

🧮 Add-1 on lecture corpus: V = 9 types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower). P_add1(am|I) = (2+1)/(3+9) = **0.25** (vs MLE 0.667) — shows how much mass moves to unseen bigrams.

**Unknown words (OOV):** *closed vocabulary* (all words known) vs *open vocabulary*. Create a **`<UNK>`** token: replace rare training words by `<UNK>`, train its probability like any word; at test time map unknown words to `<UNK>`.

**Web-scale tricks:** pruning (count thresholds), **tries**, **Bloom filters**, word indices not strings, quantising probabilities (4–8 bit).

### 4.2.4 Sampling / generation (Shannon method) 🟠
Sample the next word from P(w|context) (Shannon 1948: "open a book at random…"). Sampling strategies: **greedy** (argmax), **temperature** (T→0 ⇒ greedy; T→∞ ⇒ uniform), **top-k**, **top-p (nucleus)**. Same knobs used for LLMs.

### 4.2.5 Other uses 🟡
* **N-grams for classification:** train **one n-gram LM per class** and compare log-likelihoods (log-ratio): authorship, spam, sentiment, **Alzheimer's detection** (Cookie-Theft picture test).
* Advanced: discriminative LMs, parsing-based, **cache models** (recently used words more likely; perform badly in ASR — misrecognised words reinforce themselves).
* Exercise answers: higher n lowers train perplexity but **test perplexity eventually rises** (sparsity); `<s>`/`</s>` model sentence boundaries; Laplace removes P=0 at the cost of moving mass from seen n-grams.

🗣️ **"What is a language model and what types exist?"** → "A language model assigns probabilities to word sequences / predicts the next word. Statistical ones: n-gram LMs (Markov assumption, counts, smoothing). Neural ones: RNN/LSTM LMs and today's Transformer LLMs — either *causal* (predict next token, GPT/LLaMA) or *masked* (fill the blank, BERT). The difference n-gram ↔ LLM: n-grams have a fixed short window, no generalisation across similar words (sparse counts), whereas neural LMs use dense embeddings and attention to model long context and generalise."

## 4.3 Hidden Markov Models (HMM) 🔴 `[F-adjacent][P]`
**Motivation (lecture):** you sit in a windowless office; you can't see the weather (**hidden state**) but you see whether the pizza guy carries an **umbrella** (**observation**). HMM = Markov chain over *hidden* states + each state **emits** observations stochastically.

**Parameters (λ = (A, B, π)):**
* **A** — state **transition** matrix a_ij = P(sⱼ at t | sᵢ at t−1) (fixed number of states S)
* **B** — **emission probabilities** b_j(o) = P(o | state j): discrete (counts) or continuous (**Gaussian / mixture of Gaussians**, later neural nets)
* **π** — **initial state** distribution

**Two assumptions:** (1) **Markov** (state depends on previous state only), (2) **output independence** (observation depends only on the current state).

**Bayes decomposition:** P(S|O) = P(O|S)P(S)/P(O). The denominator is the same for all state sequences → maximise P(O|S)·P(S) = π_{s₁}b_{s₁}(o₁) Π a_{sₜ₋₁sₜ} b_{sₜ}(oₜ).

**Three classic problems:**
1. **Likelihood** P(O|λ) → **Forward algorithm** (DP, *sum* over paths), O(T·S²).
2. **Decoding** best state sequence → **Viterbi** (DP, *max* over paths).
3. **Learning** parameters from data → **Baum–Welch** (EM, forward–backward).

**Uses:** POS tagging (~95 % accuracy), speech recognition (states = sub-phones), handwriting, gesture, bioinformatics.

## 4.4 Viterbi algorithm 🔴🧮 `[P]` (**"Viterbi example" explicitly flagged**)

**Goal:** most likely hidden-state sequence given observations; also its probability. **Brute force = Sᵀ paths; Viterbi = DP with Bellman's principle:** for each state at time t, keep only the **best path** into it and its score.

```
Init:       φ₁(j) = π_j · b_j(o₁)                 ψ₁(j) = 0
Iteration:  φ_t(j) = max_i [ φ_{t−1}(i) · a_ij ] · b_j(o_t)     (t=2..T)
            ψ_t(j) = argmax_i [ φ_{t−1}(i) · a_ij ]             (backpointer: "where do I come from")
Terminate:  P* = max_j φ_T(j)           q*_T = argmax_j φ_T(j)
Backtrack:  q*_t = ψ_{t+1}( q*_{t+1} )   for t = T−1 … 1
```
* **Memory:** probabilities T×S + backpointers T×S. **Time O(T·S²)** (for each of S states look at S predecessors, over T steps). Use **log probabilities** (sum instead of product) in practice.
* Forward algorithm = same recursion with **Σ instead of max**.
* **Exercise note:** in the notebook the first row is initialised with emission probabilities only (π folded in).
* Used in: **ASR decoding**, **forced alignment**, POS tagging, DTMF state decoding, lexical-tree token passing.

🧮 **Worked example I prepared (verify the arithmetic, then you can reproduce it in the exam).** States {Sunny, Rainy}; π=(0.6, 0.4); A = [[0.7,0.3],[0.4,0.6]]; emissions P(no-umbrella|S)=0.9, P(umbrella|S)=0.1; P(no-umb|R)=0.2, P(umb|R)=0.8. Observations: **no-umb, umb, umb**.

```
t=1:  φ(S) = 0.6·0.9            = 0.54       φ(R) = 0.4·0.2            = 0.08
t=2:  φ(S) = max(0.54·0.7, 0.08·0.4)·0.1 = 0.378·0.1 = 0.0378   (from S)
      φ(R) = max(0.54·0.3, 0.08·0.6)·0.8 = 0.162·0.8 = 0.1296   (from S)
t=3:  φ(S) = max(0.0378·0.7, 0.1296·0.4)·0.1 = 0.05184·0.1 = 0.005184 (from R)
      φ(R) = max(0.0378·0.3, 0.1296·0.6)·0.8 = 0.07776·0.8 = 0.062208 (from R)
End:  best final = R (0.062208) → backtrack R ← R ← S   ⇒  Sunny, Rainy, Rainy
```
**Lecture HMM** (weather transition matrix above; observations ☂🚫🚫🚫☂☂☂🚫): same procedure with 3 states.

🗣️ **Explain Viterbi vs DTW vs edit distance:** all fill a table column by column choosing the best predecessor; edit distance & DTW *minimise a cost* between two sequences; Viterbi *maximises a probability* of a state path given a sequence and an HMM (max-product); CTC's forward algorithm *sums* over all alignments (sum-product). Backpointers → path.

## 4.5 Why HMMs and n-grams matter for the rest of the course
* HMM + GMM = classic **ASR acoustic model**; n-gram = classic **language model**; combined by the **fundamental equation** (§12.3); decoded with **Viterbi/beam search**; **forced alignment** = Viterbi with fixed transcript; HMM gives the **frame-level labels** that hybrid DNN–HMM systems needed → **CTC removes this need**.

---

# CHAPTER 5 — Language Processing Basics & Overview  *(SRSL_05; exercise 06)*  🟠 `[P]` ("autocorrect, stemming/TF-IDF, concept of NER")

## 5.1 Applications overview 🟡
Text input (**autocomplete, spell/grammar checking**), **summarisation** (extractive vs abstractive; query-based), **dialogue systems**, **parsing**, **NER**, sentiment analysis, topic discovery, **question answering / IR**, machine translation, NLG/NLU, information extraction.

## 5.2 History 🟡
**Symbolic NLP** (1950s–1990: rules/lexicon, ELIZA, Georgetown experiment "solved in 3–5 years") → **Statistical NLP** (1990–2010: IBM, large corpora like EU/Canadian parliament, n-gram, HMM; compute limited) → **Neural NLP** (2010s: RNN/LSTM/GRU, representation learning, MT "solved") → **Age of Transformers** (2018–: BERT, GPT, LLaMA…).

## 5.3 Autocorrect `[P]` 🟠
Simplest NLP: **edit distance + lexicon**, word by word after a space. Improvements: **word probabilities** (Markov/n-gram), character-level Markov models, surrounding characters (**Needleman–Wunsch**-style alignment), **typing speed** (precision indicator), keyboard layout. Models: Markov, HMM, RNN. (Autocomplete = next-word prediction with an LM.)

## 5.4 Features for text 🔴-ish `[P]`
**Spam or ham?** hand-picked keywords/black-lists (brittle) → ML: need a **numeric vector**. Problems: variable length, HTML vs text, metadata (SMTP AUTH, sender).
* **Tokenisation:** split into words or sub-word tokens; scope = sentence/paragraph/document.
* **Bag-of-words / word-count vector:** vocabulary size = dimensionality; entry = count; **sparse**, order lost.
* **Document comparison:** Euclidean/Manhattan distance, **cosine similarity**.

### Stemming vs. lemmatisation 🔴 `[P]` ("text lemmatisation, different stemming, issue with stemming")
| | **Stemming** | **Lemmatisation** |
|---|---|---|
| What | chop prefixes/suffixes by **rules** (e.g. Porter) → *stem* | map to **dictionary base form (lemma)** using POS, morphology, lexicon |
| Examples | running→run, cats→cat, **flies→fli** (non-word!) | went→go, better→good, geese→goose, houses→house |
| Speed / quality | fast, crude, may produce non-words, **over-stemming** (universe/university→univers) & **under-stemming** (data/datum) | slower (needs lexicon + context), linguistically correct |
| Use | search/IR, indexing, when speed matters | sentiment, semantic analysis, MT |
* **Issue with stemming:** ignores context/meaning, non-words, language-specific rules, conflates unrelated words, misses irregular forms.

### Zipf's law `[P-adjacent]` 🟠
Frequency of a word ∝ 1/rank^α (α≈1): a few words are extremely frequent, the vast majority are rare → motivates **stop-word removal, TF-IDF down-weighting, smoothing, sub-word tokenisation**.

### TF-IDF 🔴🧮 `[P]`
* **TF(t,d):** how often t occurs in d, **normalised** (÷ total terms, or ÷ max count in the doc) so long documents aren't favoured.
* **IDF(t) = log(N / df(t))**; N = #documents, df = #docs containing t. Terms in almost all docs → IDF≈0 (stop-words, "wine" in wine reviews); rare terms → high IDF (distinctive). Log base is a convention — state it. (Smoothed versions add 1.)
* **TF-IDF = TF × IDF** → weight of term in document = frequent here **and** rare elsewhere.
* **Retrieval:** query score(d) = Σ_{t∈q} tfidf(t,d); rank documents. Bag-of-words ⇒ **term order doesn't matter**. To get "a wine **NOT** cherry": subtract (or zero out documents containing cherry).
* **Document similarity:** cosine(d₁,d₂) = d₁·d₂ / (‖d₁‖‖d₂‖) — compares **direction** (content), ignores length; range [−1,1] (0..1 for non-negative TF-IDF). **Why not Euclidean?** vectors are very high-dimensional & sparse → "curse of dimensionality" (all distances become similar), length-dependent.
* Domain dependence: DF statistics are corpus-specific (a change of domain changes the weights).

🧮 Slide example: D1 "the red car stops at the red traffic light", D2 "the red bus stops at the yellow traffic light", D3 "the blue bus stops at the yellow traffic light" (N=3).
* TF(red,D1) = 2/2 = 1 (normalised by max count 2); TF(car,D1) = 1/2.
* df(red)=2 → IDF=ln(3/2)=**0.405**; df(car)=1 → ln 3 = **1.099**; df(the)=3 → **0**.
* TF-IDF(red,D1)=1·0.405=0.405; TF-IDF(car,D1)=0.5·1.099=0.549; TF-IDF(the,D1)=**0** → "car" is the most characteristic word of D1.

**Dimensionality reduction:** PCA / SVD (LSA) / LDA to make dense low-dim vectors.

## 5.5 Semantic information 🟠
* **POS tagging:** label each word with its grammatical category; ambiguity ("The **can** is full" – noun vs verb) resolved by context; rule-based → **HMM (~95 %)** → RNN/Transformers.
* **Parsing:** *constituency* (phrase tree) vs *dependency* (directed head–dependent links, subject–verb–object); applications IE, QA, MT. "Buffalo buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo" is grammatical.
* **Named Entity Recognition (NER)** 🔴 `[P]`: identify and classify **named entities** (person, organisation, location, date, …) in text → needed for IE, QA, sentiment. Typically a **sequence labelling** task: **CRF** or **BiLSTM** (today Transformers/BERT with token-level outputs, BIO tags). Needs labelled data. Example: *"Vancouver (LOC) … British Columbia (LOC) … Gregor Robertson (PER)"*.
* **WordNet:** lexical DB of synsets (cognitive synonyms) with semantic relations (hypernym, antonym, entailment); graph distance as similarity measure; ontologies were 1980s world knowledge.
* **Summarisation:** extractive vs abstractive; query-based: embed query, iteratively pick the most relevant sentence; **MMR (Maximal Marginal Relevance)** = λ·sim(d,query) − (1−λ)·max sim(d, already selected) → relevance **with** diversity (reduces redundancy). (Also used in RAG re-ranking ➕.)

## 5.6 Classical sentiment (exercise 06) 🟡
TF-IDF (+bigrams to catch "not good") + linear SVM/logistic ≈ 88–90 % on IMDB, competitive with an LSTM (86–88 %); fails on sarcasm, complex negation, domain terms, long-range context. A bigram model has ~V² parameters vs. V for the linear SVM.

---

# CHAPTER 7 — Neural Networks for Sequences  *(SRSL_07; exercises 07b, 08)*  🟠 `[P]` ("feed-forward network, modelling sequential data")

## 7.1 ML recap 🟡
Supervised (classification/regression) vs unsupervised (clustering, dimensionality reduction, representation learning) vs semi-/self-supervised. **Pipeline:** raw data → features → model → loss → optimisation. **Representation learning** = learn features instead of hand-crafting.

## 7.2 Feed-forward network 🟠
* Layer: **h = σ(W x + b)**; W weight matrix, b bias, σ non-linear **activation**. Stack layers = **MLP**. Each output is a weighted sum of the inputs + non-linearity; parameters θ = all W, b.
* **Loss** (MSE, cross-entropy) measures performance; **gradient descent** moves weights against the gradient; **backpropagation** = efficient gradient computation via the **chain rule**.
* **Activations:** sigmoid (0..1; smooth; **vanishing gradient** for large |x|; not zero-centred); **tanh** (−1..1, zero-centred); **ReLU** max(0,x) (cheap, no vanishing for x>0, fast convergence; **"dying ReLU"**); **Leaky ReLU** (small slope for x<0 fixes dying); later **GELU/SwiGLU** in transformers.
* PyTorch: `nn.Linear`, `loss.backward()`, `optimizer.step()`.

## 7.3 The problem with sequences & modelling patterns 🔴 `[P]` ("how to model a problem")
Inputs of **variable length**, order matters. Patterns (Karpathy): 

| Pattern | Example |
|---|---|
| one→one (vanilla NN) | image classification |
| **one→many** | image captioning |
| **many→one** | **sentiment analysis**, sequence classification (e.g. DTW-classifier problem) |
| **many→many (async)** | machine translation, ASR (**seq2seq / encoder–decoder**) |
| **many→many (synced)** | frame-wise labelling, video classification, POS/NER tagging |

Practical: **padding/masking** for variable length; char- vs word-level encodings; **teacher forcing** (feed ground-truth previous token during training) in seq2seq.

## 7.4 CNNs for sequences 🟡
1-D convolution over time = local patterns (formants, n-gram detectors); **TDNN** (Time-Delay NN) is exactly this — stacked dilated/delayed convolutions widen temporal context (used in hybrid ASR §12.13). Pooling for fixed-size outputs. Limited receptive field.

## 7.5 Recurrent Neural Networks 🔴
* **Vanilla RNN:** hₜ = tanh(W_hh hₜ₋₁ + W_xh xₜ + b); output yₜ = W_hy hₜ. The **hidden state** is the model's memory; **same weights at every step** (weight sharing, any length). **Unrolling** through time → deep network.
* **BPTT** (backprop through time). **Vanishing/exploding gradients** over long sequences → can't learn long-term dependencies (also sequential ⇒ **not parallelisable**).
* **LSTM** (Long Short-Term Memory): separate **cell state cₜ** ("long-term memory highway") + **gates** (forget, input, output; sigmoids) that decide what to erase/write/read. With forget gate ≈1 the gradient flows through cₜ unchanged → mitigates vanishing gradients. hₜ = "working memory" feeding the output.
* **GRU:** merged gates (update/reset), fewer parameters, faster, similar quality; good for small data/embedded.
* Bidirectional RNN: read both directions (not usable for streaming).
* **Bottleneck of seq2seq with RNNs:** encoder must squeeze the whole input into one fixed vector (h_T); long sentences degrade → **attention** (§8.5) removes it.
* Exercise facts: last-timestep pooling vs mean/max/attention pooling; truncation to 256 tokens loses the ending; LSTM ≈ TF-IDF+SVM on IMDB.

🗣️ **"Why did Transformers replace RNNs?"** → "RNNs process tokens sequentially (no parallelism, O(n) sequential steps), gradients vanish over long ranges even with LSTMs, and the fixed-size state is a bottleneck. Self-attention connects any two positions in O(1) path length and is fully parallelisable, at the cost of O(n²) memory/compute in the sequence length."

---

# CHAPTER 8 — Neural NLP: Pre-training, Word Embeddings, Attention, Transformer  *(SRSL_08; exercise 07)*  🔴🔴 `[P][F]`

## 8.1 Pre-training & terminology 🟠 `[P]`
**Idea:** problems share structure → learn general representations once on huge (often unlabeled) data, **transfer** to the task.

| Term | Meaning |
|---|---|
| **Supervised** | all data labelled; loss vs labels |
| **Unsupervised** | no labels (clustering, dim. reduction) |
| **Semi-supervised** | few labels + many unlabelled |
| **Self-supervised (SSL)** | labels are *created from the data itself* via a **pretext task** (mask a word, predict next token, predict masked audio) → then supervised fine-tuning. **Contrastive SSL** (positive vs negative pairs, contrastive/triplet loss) vs **non-contrastive** (only positives, e.g. BYOL: online/target network, stop-gradient, extra predictor) |
| **Self-training** | train a supervised model → **pseudo-label** unlabelled data → train a bigger model on labelled + pseudo-labelled |
| **Pre-training → fine-tuning** | train on a general task, continue on a specific task |
| **Transfer learning / representation learning** | reuse learned features / learn good features |

**Pre-trained models by modality:** images — VGG16, ResNet50, **ViT** (patch + position embeddings); audio — **x-vectors** (TDNN + pooling, speaker/age/sex/disease), **wav2vec 2.0** (§12.15); text — there's no "ImageNet for text", but there is lots of raw text → word embeddings → BERT/GPT.

## 8.2 Why word embeddings? 🔴 `[P]` ("what can I do with it")
* **One-hot** vectors: dimension = vocabulary size (explodes), **no relation** between words (film ≈ movie are orthogonal), no context.
* **Distributed representation:** dense, fixed-size (e.g. 300-d) vectors where **meaning is encoded in the dimensions**, similar words are close. **Distributional hypothesis (Firth 1957): "You shall know a word by the company it keeps."** (A hairy, small ___ hid behind the tree.)
* Uses: input features for any NLP model, similarity/analogy, clustering, search, initialisation of neural nets, visualisation.
* For audio: waveform → spectral features; for text: tokens → embeddings (same principle: a good numeric representation).

## 8.3 Word2Vec (Mikolov 2013) 🔴🧮 `[F]` ("know Word2Vec by heart")
**Learn embeddings with a shallow neural net** that predicts context words.
* **Skip-gram:** given the **target** word, predict **context** words in a window (positive samples). "Let's go see a movie at the cinema": target *movie*, context *see* → label **1**. (CBOW = the reverse, predict target from the context ➕.)
* **Negative sampling:** also pick k random words (not in the context) as **negatives (label 0)** — *movie–glass, movie–dear, movie–autonomy*. Sampled by (smoothed) corpus frequency. k = **5–20 for small, 2–5 for large datasets**. Turns the expensive V-way softmax into **k+1 binary classifications**.
* **Architecture (slides):** target one-hot (dim V ≈ 10 k) → embedding **matrix E (V×d, d≈300)** → target vector; context one-hot → second embedding matrix → context vector; **score = dot product**; sigmoid → p(context | target); **binary cross-entropy** against label (1/0); **backprop** updates both matrices.
* **Where do we take the embeddings from?** From the **hidden/projection layer (rows of E)** — independent of vocabulary size, lower-dimensional than the input, encodes contextual relations.
* **Objective (skip-gram):** maximise (1/T) Σₜ Σ_{−c≤j≤c, j≠0} log p(w_{t+j}|w_t) with p(w_O|w_I)=exp(v′_O·v_I)/Σ_w exp(v′_w·v_I) — "impractical because the gradient costs O(V)" → **hierarchical softmax** (binary tree over vocabulary; O(log V)) or **negative sampling** (simplified NCE):  log σ(v′_O·v_I) + Σ_{i=1..k} E_{w_i~P_n}[log σ(−v′_{w_i}·v_I)].
* **Sub-sampling frequent words:** discard word w with prob 1 − √(t/f(w)) (t≈10⁻⁵) — frequent words (the, a, in) carry little information; balances rare vs frequent.
* **Visualise embeddings** with **PCA / t-SNE / UMAP** (2-D/3-D): good embeddings form semantic **clusters** and show **linear relations** (king − man + woman ≈ queen; Paris − France + Italy ≈ Rome) ➕.
* Related: GloVe (co-occurrence matrix factorisation), fastText (sub-word n-grams, handles OOV) ➕. **Limitation:** **static** – one vector per word type (see 8.4).

## 8.4 Static vs. contextual embeddings 🔴 `[P-note: "NLP static model & LLM"]`
* **Static** (Word2Vec, GloVe): same vector for "bank" (river) and "bank" (money) → cannot handle **polysemy**; trained once; lookup table.
* **Contextual** (ELMo → BERT/GPT): the vector of a token depends on the **whole sentence**. ELMo = forward + backward **LSTM** LMs (shallow concatenation); **BERT** = Transformer encoder, deeply bidirectional via masked LM; GPT = causal decoder. LLM embeddings are produced by running the model.

## 8.5 Attention 🔴 `[F]`
**Intuition:** selective concentration on relevant parts, ignoring the rest (human selective auditory attention).
* **General form:** a **query** is compared with a set of **key–value pairs**: an **alignment/score function** scores query↔key → a **distribution function (softmax)** turns scores into weights → output = **weighted sum of the values**.
* **Types:** *distinctive* (keys & queries from two sequences — cross-attention), *co-attention* (multimodal), **self-attention** (same sequence — most popular), *soft/global* (all positions, differentiable), *hard* (sample positions, not differentiable), *local* (window).

### 8.5.1 Why attention was invented — seq2seq machine translation
* Encoder–decoder RNNs (Sutskever 2014): encoder squeezes the sentence into **one fixed-length vector**; decoder generates translation. **Problem:** bottleneck; long sentences degrade; worse than training length.
* **Bahdanau (additive) attention, 2015 — "jointly learning to align and translate":** at each decoder step t, build a **context vector** cₜ = Σᵢ αₜᵢ hᵢ (weighted sum of **all encoder hidden states**), with weights αₜᵢ = softmax over i of eₜᵢ and **eₜᵢ = vᵀ tanh(W_s sₜ₋₁ + W_h hᵢ)** (small feed-forward "alignment model"; add → tanh → collapse to scalar). The decoder can **look back selectively** → no bottleneck; also gives interpretable **alignment** (translation: "le chat bleu → the blue cat").
* Used in seq2seq RNNs and **Listen-Attend-Spell** ASR (§12.14).

### 8.5.2 Additive vs scaled dot-product 🟠
| | Additive (Bahdanau 2015) | Scaled dot-product (Vaswani 2017) |
|---|---|---|
| score | feed-forward + tanh with learned W,v | dot product qᵀk / √d_k |
| extra params | W_s, W_h, v | none (only the Q,K,V projections) |
| parallel | ✗ (RNN dependency; one context vector per decoder step) | ✓ fully vectorised (matrix multiply) |
| complexity | | O(n²·d) all pairs |
| used in | RNN seq2seq, LAS | Transformer, LLMs |

## 8.6 Scaled dot-product attention 🔴🧮 `[F: "showed the calculation"]`
**Attention(Q,K,V) = softmax( Q Kᵀ / √d_k ) · V**

* Input X (n×d_model). **Learned projections:** Q = X W_Q, K = X W_K, V = X W_V (n×d_k, n×d_k, n×d_v).
  * **Query** = "what am I looking for?", **Key** = "what do I offer / how can I be found?", **Value** = "the content I contribute if selected".
* **Steps (Alammar):** (1) create q,k,v for each token; (2) **score** = qᵢ·kⱼ for all j; (3) **scale** ÷ √d_k (=8 in the paper since d_k=64); (4) **softmax** → weights sum to 1 per query; (5) multiply each value by its weight; (6) **sum** → output zᵢ.
* **Why divide by √d_k?** If q,k components have unit variance, q·k has variance **d_k** (std √d_k) → for large d_k scores get huge → softmax saturates (one-hot) → **gradients ≈ 0 (vanishing)**. Dividing restores variance 1. *(Check: simulated std of q·k: d=4 → 2.0, d=64 → 8.1, d=512 → 22.6; after ÷√d ≈ 1.0.)* "The scaling was the only new thing compared to dot-product attention."
* **Shapes:** Q (n_q×d_k) · Kᵀ (d_k×n_k) → scores (n_q×n_k) → softmax row-wise → × V (n_k×d_v) → (n_q×d_v). **Complexity O(n²·d)** time and **O(n²)** memory for the score matrix (the long-context bottleneck → window attention, FlashAttention ➕, GQA).
* **Masking:** set scores of forbidden positions to **−∞** before softmax → weight 0. **Causal mask** = upper triangle (decoder self-attention: token i sees only ≤ i). Padding mask for pad tokens. **Not** used in encoder self-attention or in cross-attention.
* **Self vs cross:** self-attention: Q,K,V from same sequence; **cross-attention (encoder–decoder attention):** Q from the decoder, **K,V from the encoder output** — "what does the decoder want to know now?".

🧮 **Numerical example A** (2 tokens, d_k=2, Q=K=I, V=[[1,2],[3,4]]):
scores = QKᵀ/√2 = [[0.707, 0],[0, 0.707]]; row softmax: e^0.707=2.028, e^0=1 → weights **[0.670, 0.330]** and [0.330, 0.670]; output row 1 = 0.670·[1,2] + 0.330·[3,4] = **[1.66, 2.66]**, row 2 = **[2.34, 3.34]**.

🧮 **Numerical example B** (one query q=[1,2]; three keys k₁=[1,0], k₂=[0,1], k₃=[1,1]; values v₁=[1,0], v₂=[0,1], v₃=[1,1]; d_k=2):
raw scores q·k = **1, 2, 3** → ÷√2 → **0.707, 1.414, 2.121** → exp = 2.028, 4.113, 8.340 (sum 14.481) → weights **0.140, 0.284, 0.576** → output = 0.140·[1,0]+0.284·[0,1]+0.576·[1,1] = **[0.716, 0.860]**. (Without scaling the weights would be 0.090, 0.245, 0.665 — sharper.)
**Exam routine:** compute QKᵀ → divide by √d_k → softmax each **row** (state e^x values) → multiply by V. Say the shape at every step.

## 8.7 Multi-head attention 🔴
* Run **h attention heads in parallel**, each with its **own** W_Q^i, W_K^i, W_V^i (d_k = d_model/h): headᵢ = Attention(XW_Qⁱ, XW_Kⁱ, XW_Vⁱ). **Concatenate** heads and project with **W_O**: MultiHead = Concat(head₁…head_h) W_O.
* **Why?** Different heads specialise (syntax, coreference, positional proximity, semantic similarity); a single large head must do everything in one subspace; same total compute as one full-dimension head (d_k smaller). Original: **h=8, d_model=512, d_k=d_v=64**.

## 8.8 Positional encoding 🔴
Self-attention is **permutation-invariant** (set operation) — unlike an RNN it has **no notion of order** → **add** a position vector to each token embedding.
* **Sinusoidal (original):** PE(pos,2i)=sin(pos/10000^{2i/d_model}), PE(pos,2i+1)=cos(pos/10000^{2i/d_model}) — each dimension a sinusoid of different wavelength; unique pattern per position; relative offsets are linear functions; **extrapolates to longer sequences**; in the paper ≈ **learned** positional embeddings.
* **Alternatives:** learned absolute embeddings (BERT, GPT-2), **relative** positions, **RoPE** (rotary; used in LLaMA, §9.7), ALiBi ➕.

## 8.9 The Transformer ("Attention Is All You Need", Vaswani et al., 2017) 🔴🔴
Encoder–decoder, **no recurrence, no convolution** — attention + feed-forward only (**fully parallel training**).

**Encoder block (×N, original N=6):** input embedding **+ positional encoding** → **multi-head self-attention** → **Add & LayerNorm** → **position-wise feed-forward network** → **Add & LayerNorm**.
**Decoder block (×N):** **masked (causal) multi-head self-attention** → Add&Norm → **multi-head cross-attention** (Q from decoder, K,V from encoder output) → Add&Norm → FFN → Add&Norm. Final **linear + softmax** over the vocabulary.

* **Feed-forward network (FFN):** two linear layers applied **to each position independently**: FFN(x)=max(0,xW₁+b₁)W₂+b₂; inner dim **d_ff=2048** = 4×d_model (expand, non-linearity, project back); where much of the model's "knowledge" parameters live.
* **Residual connections:** x + Sublayer(x) → direct path for information & gradients from lower to higher layers (enables deep stacks).
* **Layer normalisation:** z-score normalisation across the feature dimension **per token vector** (stabilises training). Original = post-norm; modern LLMs use **pre-norm (RMSNorm)** (§9.7).
* **Original sizes ("base"):** d_model=512, 8 heads, d_ff=2048, 6+6 layers ≈ **65 M parameters** (incl. embeddings).
* **Training:** teacher forcing, cross-entropy, Adam with warm-up, dropout, label smoothing; **inference** autoregressive token by token (decoder), with **KV-cache** ➕.

**Complexity comparison (Vaswani Table 1) 🟠**
| Layer type | Per-layer complexity | Sequential ops | Max path length |
|---|---|---|---|
| Self-attention | O(n²·d) | O(1) | **O(1)** |
| Recurrent | O(n·d²) | **O(n)** | O(n) |
| Convolution (k) | O(k·n·d²) | O(1) | O(log_k n) |

**Three uses of the architecture (→ §9.1):** encoder-only (understanding: BERT), decoder-only (generation: GPT, LLaMA), encoder–decoder (seq2seq: translation, T5, **Whisper**, LAS-like ASR).

## 8.10 Rapid-fire Transformer Q&A 🗣️
* *What is attention in one sentence?* A differentiable lookup: each token's query retrieves a weighted mix of all tokens' values, weights from query–key similarity.
* *Why Q, K, V instead of the embedding itself?* Separate learned roles/subspaces: matching (Q·K) is decoupled from content (V); more expressive.
* *Is attention order-aware?* No → positional encoding.
* *What does the causal mask do and where?* Prevents looking at future tokens in decoder self-attention (training in parallel but autoregressive semantics).
* *Why layer-norm & residual?* Stable gradients/activations; trainability of deep nets.
* *Why multi-head?* Several relation types at once; different subspaces.
* *Cost of long context?* O(n²) compute/memory in attention + **KV-cache** grows linearly with n (§9.12).
* *Difference encoder vs decoder block?* Decoder has **masked** self-attn + **cross-attention**; encoder bidirectional.

---

# CHAPTER 9 — Large Language Models  *(SRSL_09; exercise 09)*  🔴🔴🔴 `[P][F][H]`
> Prof (friend): *"Really get to know LLMs, from the architecture and its derivatives (encoder-only such as BERT, to decoder-only such as LLaMA, ChatGPT)"*. Your notes: "LLMs → Transformer, what kind of LLM do we have?".

## 9.1 Types of language models 🔴 `[P-note: "2 families: masked & causal"]`
| | **Causal LM** (autoregressive) | **Masked LM** (bidirectional) | **Encoder–decoder** |
|---|---|---|---|
| Objective | predict next token given previous | predict **masked** tokens from left+right context ("blank filling") | seq2seq (e.g. denoising/translation) |
| Context | **unidirectional** (past only, causal mask) | bidirectional | enc: bidirectional; dec: causal + cross |
| Architecture | **decoder-only** Transformer | **encoder-only** Transformer | both |
| Loss | cross-entropy on next token (→ perplexity) | cross-entropy on masked positions | cross-entropy |
| Strength | **generation**, in-context learning | **understanding**: classification, NER, QA, embeddings, search | translation, summarisation, **Whisper** |
| Examples | **GPT-1/2/3/4, LLaMA, DeepSeek, Qwen, Mixtral** | **BERT, RoBERTa**, DistilBERT, ELECTRA | T5, BART, original Transformer, Whisper |

## 9.2 Foundation models 🟠
Trained on broad data at scale (usually **self-supervised**), **not task-specific**, adaptable to many downstream tasks (GPT, BERT, LLaMA, wav2vec 2.0, ViT). A **base model** without adaptation is "a statistical parrot / document completer" — it continues text rather than following instructions → needs **SFT + preference tuning** (§9.8) to become ChatGPT/LLaMA-2-Chat.

## 9.3 BERT (Devlin et al., 2018/19) 🔴🔴 `[H]`
**B**idirectional **E**ncoder **R**epresentations from **T**ransformers = **a stack of Transformer *encoders*** trained as a **masked language model**, then **fine-tuned**.
* **Sizes:** Base **12 layers, 768-d, 12 heads (~110 M)**; Large **24 layers, 1024-d, 16 heads (~340 M)**.
* **Input:** `[CLS] sentence A [SEP] sentence B [SEP]`. Each token's input vector = **token embedding + segment (A/B) embedding + position embedding** (summed). **WordPiece** tokenisation, 30 000-token vocabulary (§9.6). Output: one **contextual vector per token** (768/1024-d). The final `[CLS]` vector = sequence representation for classification.
* **Pre-training tasks (the "2 tasks solved in training" in your notes):**
  1. **Masked Language Modelling (MLM):** select **15 %** of tokens; of those 80 % → `[MASK]`, 10 % → random token, 10 % → unchanged (so the model can't rely on seeing `[MASK]`; at fine-tuning there is no `[MASK]`). Predict original token with a softmax over the vocabulary; **loss only on masked positions**. **Why mask?** bidirectional context would otherwise let each word **"indirectly see itself"** — trivial prediction.
  2. **Next Sentence Prediction (NSP):** given A and B, predict whether B truly follows A (50/50) using `[CLS]` — for sentence-pair tasks (later work, RoBERTa, found NSP unnecessary ➕).
* **Data:** BooksCorpus (800 M words) + English Wikipedia (2.5 B words), **document-level** (long contiguous passages, not shuffled sentences).
* **Fine-tuning (cheap vs pre-training; ~1 h on a Cloud TPU):** add a small task head; train end-to-end. Sentence pairs: paraphrase, entailment (hypothesis–premise), QA (question–passage); single text = degenerate pair; **classification → [CLS]**; **token-level tasks (NER, tagging) → token vectors**. **Feature extraction** alternative: freeze BERT, use vectors as features for a classifier (spam, sentiment).
* **Impact:** ELMo → BERT: contextual embeddings; powers Google Search; breakthrough for NLU. **Not a generator** (can't naturally produce long text).
* **Exam bridge:** same masking idea in **wav2vec 2.0** (mask 15 % tokens in BERT vs ~49 % of audio frames, §12.15).

## 9.4 GPT — Generative Pre-trained Transformer 🔴🔴 `[H]`
* **Decoder-only** Transformer (no cross-attention, no encoder), **causal mask**, trained to **predict the next token** on huge text (**generative pre-training**, self-supervised, cross-entropy/perplexity). Generation = repeat: predict distribution → sample → append (**autoregressive**).
* **Series:**

| Model | Year | Params | Data | Notes |
|---|---|---|---|---|
| GPT-1 | 2018 | 117 M | BookCorpus (4.5 GB) | 12-layer, 12-head decoder; pre-train + fine-tune |
| GPT-2 | 2019 | 1.5 B | WebText 40 GB (Reddit-upvoted links) | zero-shot ability; staged release |
| GPT-3 | 2020 | **175 B** | 499 B tokens (CommonCrawl, WebText, Wikipedia, Books) | **in-context / few-shot learning** emerges |
| GPT-3.5 / ChatGPT | 2022 | 175 B | | **SFT + RLHF** (instruction following, chat) |
| GPT-4 | 2023 | undisclosed (est. ~1.7 T MoE) | undisclosed | multimodal (image+text→text), RLHF; details secret ("competitive environment") |

* **GPT-4 technical report facts (lectured) 🔴 `[P]`:** exam-level capabilities **stem mainly from pre-training**, not RLHF. Limitations: **hallucinations**, **limited context window**, **does not learn from experience**, generates harmful advice/buggy code → care in high-reliability contexts; safety pipeline: **rule-based reward models (RBRMs)** as extra reward in RLHF to refuse harmful requests.
* **Why does it perform badly on some exams (the "uniform bar exam / exam-results graph" in your notes)?** Because parametric knowledge is **frozen, incomplete, outdated, non-verifiable**; some tasks need **external / specialised / up-to-date knowledge** or exact reasoning/calculation → **hallucination** → remedies: **RAG, tool use, chain-of-thought**. (And contamination caveat: GSM-8K training data partly in the mix.)
* **TruthfulQA paradox (Lin et al.):** 817 questions in 38 categories; humans 94 %, best model (GPT-3-175B) 58 % → **larger models were *less* truthful** (they imitate human misconceptions better).

## 9.5 BERT vs GPT — the comparison table you asked for 🔴 `[H]`
| | **BERT** | **GPT / LLaMA** |
|---|---|---|
| Block type | Transformer **encoder** | Transformer **decoder** (no cross-attn) |
| Attention | **bidirectional** (all tokens see all) | **causal** (past only) |
| Pre-training | **MLM** (15 % masking) + NSP | **next-token prediction** |
| Output | contextual embedding per token | next-token distribution |
| Best at | classification, NER, QA (span), retrieval embeddings, sentence similarity | text generation, chat, code, in-context learning |
| Adaptation | fine-tune with task head | prompting / few-shot / SFT / RLHF / LoRA |
| Special tokens | `[CLS]`, `[SEP]`, `[MASK]` | `<bos>`, `<eos>`, chat-template tokens |
| Tokenizer | WordPiece (30 k) | (byte-level) BPE |
| Typical size | 110 M – 340 M | 117 M → hundreds of B |
| Positional | learned absolute | learned (GPT-2) / **RoPE** (LLaMA) |

## 9.6 Tokenisation: BPE, WordPiece, SentencePiece 🔴🧮 `[F: "(4 ah), (10 ha), (3 aha)"]`
**Why sub-words?** Words → huge/open vocabulary + OOV; characters → very long sequences. **Sub-word units**: frequent words stay whole, rare words split into pieces; **no `<UNK>`** (with byte-level BPE, any text is representable); fixed vocabulary.

**BPE training (Sennrich; GPT, GPT-2, LLaMA, RoBERTa…):**
1. Normalise + **pre-tokenise** into words (with frequencies).
2. **Base vocabulary** = all characters (or the 256 **bytes** → *byte-level BPE*, no unknown token).
3. Count all adjacent **symbol pairs** (weighted by word frequency); **merge the most frequent pair** into a new symbol; record the **merge rule**; update corpus.
4. Repeat until the **target vocabulary size** is reached (vocab size = base symbols + #merges — *a hyper-parameter*).
**Encoding new text:** split into characters, then apply the learned merge rules **in the order learned**.

🧮 **Lecture example:** corpus hug×10, pug×5, pun×12, bun×4, hugs×5; base {b,g,h,n,p,s,u}. Pair counts: (u,g)=10+5+5=**20**, (u,n)=12+4=16, (h,u)=15 … → merge **ug** (20); then (u,n)=**16** → **un**; then (h,ug)=**15** → **hug**. Vocab: b,g,h,n,p,s,u,ug,un,hug. Tokenise "bug" → [b, ug]; "mug" → [UNK, ug] (m unseen — impossible with byte-level BPE); "thug" → [UNK, hug].

🧮 **Friend's exam example: (4 ah), (10 ha), (3 aha)** (word frequencies: "ah"×4, "ha"×10, "aha"×3):
* Pair counts: (h,a): in "ha" 10 + in "aha" 3 = **13**; (a,h): in "ah" 4 + in "aha" 3 = **7**.
* **Merge 1: h+a → "ha"** (13). Corpus: ah×4 → (a,h); ha×10 → (ha); aha×3 → (a,ha).
* Counts now: (a,h)=**4**, (a,ha)=3. **Merge 2: a+h → "ah"** (4). Corpus: (ah)×4, (ha)×10, (a,ha)×3.
* **Merge 3: a+ha → "aha"** (3). Vocabulary: {a, h, ha, ah, aha}. Final corpus: ah×4, ha×10, aha×3 (each a single token).
* Encoding "haha" → h a h a → rule1 → ha ha → **[ha, ha]**. "aha" → a h a → rule 1 (h,a) → a ha → rule 2 (a,h) not applicable → rule 3 (a,ha) → **[aha]**.
* ⚠️ Ties: if two pairs have the same count, the implementation's tie-break decides (state it).

**WordPiece (BERT, Google):** like BPE but merges the pair maximising **likelihood / score = count(pair)/(count(a)·count(b))** rather than raw frequency; continuation pieces marked `##`; exact implementation not disclosed. **SentencePiece:** language-agnostic, works on raw text (spaces as symbols), BPE or unigram LM. **Unigram LM** tokeniser prunes a large vocabulary ➕.
**Consequences:** token counts ≠ words (~0.75 words/token English); non-English text costs more tokens; digits/rare words fragment → affects arithmetic, spelling.

## 9.7 LLaMA family & its changes vs the original Transformer 🔴 `[P: slide 48, 49]`
* **LLaMA-1 (2023):** 7/13/33/65 B, **trained only on public data** (~1.4 T tokens; each token ~once, Wikipedia/Books ~2 epochs), context 2 k; 65B trained on 2048 A100-80GB for ~21 days (≈380 tokens/s/GPU). **LLaMA-2:** 7/13/70 B, 2 T tokens, context **4 k**; **LLaMA-2-Chat** = SFT + RLHF for dialogue.
* **Changes over the vanilla Transformer (know all five 🔴):**

| Change | What / why |
|---|---|
| **Pre-normalisation + RMSNorm** (from GPT-3) | normalise the *input* of each sub-layer (pre-norm) for **training stability**; **RMSNorm** = scale by root-mean-square only (no mean-centering) → cheaper |
| **SwiGLU** activation (from PaLM) | replaces ReLU in the FFN: **gated linear unit** — component-wise product of two linear projections, one passed through Swish/sigmoid-gate → better quality (Shazeer: "we attribute their success to divine benevolence") |
| **RoPE** rotary position embeddings (GPTNeo, Su 2021) | instead of absolute position embeddings: **rotate queries and keys** by an angle ∝ position → encodes absolute position while the **dot product depends on relative distance**; attention decays with distance; better length behaviour |
| **Grouped-Query Attention (GQA)** (large LLaMA-2 only) | share **K,V heads across groups of query heads**: MHA (G=H) ← GQA (1<G<H) → MQA (G=1). Shrinks the **KV-cache** and memory bandwidth → **faster inference**, small quality loss (uptraining converts checkpoints) |
| **BPE tokenisation** (32 k vocab) | sub-words, byte fallback |
| Longer context | 2 k → 4 k tokens |
* **Using it:** `AutoTokenizer`, `AutoModelForCausalLM` from 🤗 `transformers`; **Ollama** locally (default **4-bit** quantisation).

## 9.8 Adapting foundation models — SFT, RLHF, reasoning models 🔴 `[P: "LLM fine-tuning, supervised fine-tune"]`
**"How did GPT-3.5 become ChatGPT?"** pre-training (base) → **SFT** → **preference optimisation (RLHF/DPO)**.

### 9.8.1 General fine-tuning recipe
1) choose a base model (what pre-training exists?) 2) get **clean, high-quality data** ("quality is king") 3) **matching tokenizer** 4) adapt the model (e.g. **classification head**, output format/loss) 5) choose evaluation metric 6) **evaluate regularly**.
**Pitfalls:** **overfitting** (small data, too many epochs), **catastrophic forgetting** (loses general abilities), **underfitting** (LR too low), **data leakage** (train/validation overlap).

### 9.8.2 Supervised Fine-Tuning (SFT) / instruction tuning
Train on **(query, response)** pairs (often multi-stage; chat-template formatted) → teaches the model to follow instructions, formats, niche domains/styles. Predecessor of preference methods (**PPO, DPO, CPO**). Loss typically on the response tokens only.

### 9.8.3 RLHF (Christiano 2017; InstructGPT/ChatGPT/LLaMA-2-Chat)
For goals that are hard to specify (style, helpfulness, harmlessness) use **human preferences**: humans rank pairs of outputs → train a **reward model** → optimise the LM (the **policy**) with RL (**PPO**) to maximise predicted reward (+ KL penalty to stay near the SFT model). "Only as good as the human feedback." **DPO** ➕ optimises preferences directly without an explicit reward model/RL loop. **RL in one line (your question "what is RL"):** an **agent** takes **actions** in an **environment**, receives **rewards**, and learns a **policy** that maximises expected cumulative reward.

### 9.8.4 Reasoning models — DeepSeek-R1 🟠
Reasoning models excel at puzzles/maths/code and use an explicit or hidden **"thinking"** (chain-of-thought) phase. Four ways to build them: **(1) inference-time scaling** (CoT prompting, majority-vote/best-of-n, search; more tokens = more cost), **(2) pure RL** — *R1-Zero*: RL **without SFT/"cold start"**, with **rule-based rewards: accuracy reward** (verifiable maths/code via checker/compiler) + **format reward** (reasoning inside tags) — reasoning *emerges*; **(3) SFT + RL** (R1: cold-start SFT, RL, ~600 k CoT samples + 200 k knowledge samples, again RL); **(4) distillation** = SFT of small models (Llama 8B/70B, Qwen) on outputs of the big one (671 B MoE) — *not* classical logit distillation.

## 9.9 LoRA — Low-Rank Adaptation 🔴🔴 `[F][H]` ("LoRA kidhar rakhna hai")
### 9.9.1 What & why
Full fine-tuning updates all weights (7 B params ⇒ ≈112–140 GB training memory, a full model copy per task). **LoRA (Hu et al., 2021):** **freeze** the pretrained weights W₀ and learn the **update ΔW as a low-rank product**:

**W = W₀ + ΔW = W₀ + (α/r)·B·A**,  with **B ∈ ℝ^{d×r}, A ∈ ℝ^{r×k}, rank r ≪ min(d,k)**

* Forward: **h = W₀x + (α/r)·B(Ax)**. Only **A and B are trained**; **B initialised to 0** (so ΔW=0 at start → start exactly from the pretrained model), A random Gaussian; **α** (scaling constant) / r keeps the update magnitude stable when r changes.
* **Parameters:** r·(d+k) instead of d·k. 🧮 d=k=4096, r=8: 2·4096·8 = **65 536** vs 16 777 216 → **256× fewer** per matrix (≈ 0.4 %; whole models typically 0.1–1 % trainable).
* **Why it works:** the weight *change* needed for adaptation has **low intrinsic rank**.
* **Advantages:** far less memory (no gradients/optimizer states for W₀), faster, tiny checkpoints (MBs) — **swap adapters per task/language/accent** (slides: *LoRA language experts*, *Mixture of LoRA experts for multi-accent ASR*), **no inference latency** if you **merge** BA into W₀ (W₀+ΔW), less catastrophic forgetting, combinable with quantisation (**QLoRA** ➕ = 4-bit frozen base + LoRA).
* **Hyper-parameters:** rank r (1–64, task dependent), α, which modules, dropout, LR.

### 9.9.2 Rank trade-off
Too small r → under-fits complex shifts; larger r → more capacity & memory; r=8–16 is a common default.

### 9.9.3 "Where do you put LoRA?" 🔴 `[H]`
* **Inside the Transformer, as a parallel low-rank branch next to selected frozen weight matrices:** originally the **attention projections W_Q and W_V** (best accuracy under a fixed parameter budget in the paper); commonly **all attention projections (W_Q, W_K, W_V, W_O)** and optionally the **FFN linear layers** (up/down/gate projections) for more capacity. Embeddings and layer-norms usually stay frozen. In the architecture picture: *each* chosen `Linear` gets a bypass: x → A (down-project to r) → B (up-project to d) → added to the original output.
* ⚠️ Not on the "output" only, not a new layer in series (that would be an *adapter*, adds latency).
* **Speech:** also used in **Whisper / wav2vec2 / Speech-LLMs** (the LLM is frozen or LoRA-tuned, §12.18).

🗣️ **Model answer:** "LoRA freezes the pretrained weights and trains a rank-r update ΔW = (α/r)·B·A for selected weight matrices — typically the attention projections Q and V, often all attention and feed-forward projections. That reduces trainable parameters by two to three orders of magnitude, so a 7 B model can be fine-tuned on one GPU, adapters are a few MB, and after training I can merge them into the base weights so inference is as fast as the base model."

## 9.10 Mixture of Experts (MoE) & scaling 🔴 `[P: "MoE – what & why"]`
* **Idea (Jacobs/Jordan/Hinton 1991; Shazeer; Switch Transformers):** replace the dense **FFN** in a Transformer block with **many "expert" FFNs** (e.g. 8) and a **gating/router network** (small FFN + softmax) that sends **each token to the top-k experts** (k=1 in *Switch*, 2 in Mixtral). Output = Σ gᵢ(x)·Eᵢ(x). Attention layers etc. stay **shared**.
* **Why:** **conditional computation / sparsity** — parameter count (capacity) grows without growing per-token compute (FLOPs). "Given a fixed compute budget, a larger model trained for fewer steps beats a smaller model trained for more steps" (Kaplan scaling laws) → MoE is pre-trained with **far less compute** for equal quality, **faster inference per token**.
* 🧮 **Mixtral 8×7B:** only FFNs are experts, rest shared → ≈ **47 B** total parameters (not 56 B), top-2 routing ⇒ ≈ **12–13 B active** per token → speed/FLOPs like a ~13 B dense model **but all 47 B must sit in (V)RAM**.
* **Challenges:** **load balancing** — router tends to collapse onto a few experts (self-reinforcing) → **auxiliary load-balancing loss** for equal expert usage; training/fine-tuning **instability, overfitting**; reduced effective batch per expert; communication (expert parallelism); high memory.
* **Sparse vs dense:** MoE good for **high-throughput** serving & fixed pre-training compute; dense better for **low-throughput / little VRAM**. Parameter counts of MoE and dense are not directly comparable (total vs active).
* **Examples:** Mixtral, DeepSeek-V3/R1 (671 B), GPT-4 (rumoured), Qwen-MoE variants (e.g. coder models report total vs active params ➕).
* **Parallelism tangent:** **data parallelism** (replicate model, split batch, sync gradients; simple, model must fit one device) vs **model parallelism** (split model across devices: pipeline/tensor; for very large models; communication overhead) → LLM training uses **hybrid**.
* **Scaling laws ➕ (your question "2 scale options for LLMs & the laws governing them"):** performance (loss) follows **power laws in model size N, data size D, and compute C** (**Kaplan et al. 2020**); **Chinchilla (Hoffmann 2022)**: for a compute budget scale **N and D together** (~20 tokens per parameter) — many early LLMs were under-trained. So the two scaling levers are **more parameters** and **more training data (tokens)** (compute = both; plus *inference-time compute*, §9.8.4).

## 9.11 Quantization 🔴🧮 `[F][P-note]`
* **Definition:** reduce the **numeric precision** of weights (and sometimes activations/KV-cache) — e.g. FP32 → FP16/BF16 → **INT8 → 4-bit** — i.e. map floats onto a small integer grid ("downscaling" float→int).
* **Why:** (1) **memory** (model fits on your hardware), (2) **memory bandwidth** → **faster inference** (decoding is memory-bound), (3) lower cost/energy, deploy on phone/edge. **Cost:** some **accuracy loss** (more aggressive = worse), reduced robustness/flexibility.
* **How (affine/absmax):** scale s = max|x|/(2^{b−1}−1); **q = round(x/s)**; dequantise x̂ = q·s. 🧮 b=8: x=[0.1,−0.5,1.27,−2.54,0.02] → s=2.54/127=0.02 → q=[5,−25,64,−127,1] → x̂=[0.10,−0.50,1.28,−2.54,0.02] (max error 0.01). Zero-point for asymmetric ranges; per-channel/group-wise scales for 4-bit.
* **PTQ** (post-training quantization; no retraining; GPTQ, AWQ, GGUF/llama.cpp k-quants) vs **QAT** (quantization-aware training) ➕. **Mixed precision training** = BF16/FP16 compute + FP32 master weights (a different thing).
* **What precision is used in practice:** released weights BF16/FP16; production serving (vLLM, TGI) BF16/FP8/INT8; **local/edge: 4-bit GGUF**; Ollama default 4-bit.
* **Quantizing weights isn't enough at long context:** the **KV-cache** dominates (§9.12).

## 9.12 Hardware / memory estimation 🔴🧮 `[F][P-note: "GPU 96 GB, can I fine-tune 7 B? → how?"]`
**Weights (slide formula):**  **M (GB) ≈ [ P × 4 B / (32/Q) ] × 1.2**  — P = #parameters, Q = bits per parameter, 4 B = bytes in FP32, 1.2 = ~20 % overhead (tokenizer, framework, CUDA kernels). Equivalent: **bytes = P × Q/8**. (Your handwritten version: **1.2 · (7·10⁹ · 4 Byte / 1024³) GB** — note **1024³** ⇒ GiB; slides use 10⁹ ⇒ GB. State which.)

| 7 B model | bytes/param | weights | ×1.2 |
|---|---|---|---|
| FP32 | 4 | 28 GB (26.1 GiB) | 33.6 GB (31.3 GiB) |
| FP16/BF16 | 2 | 14 GB (13.0 GiB) | 16.8 GB (15.6 GiB) |
| INT8/FP8 | 1 | 7 GB | 8.4 GB |
| 4-bit | 0.5 | 3.5 GB | 4.2 GB |

🧮 **"Does a 4 B-parameter FP32 model fit into a 16 GB GPU?"** (friend's question) 4×10⁹ × 4 B = **16 GB** = **14.9 GiB** for the *weights alone*; with the 1.2 overhead ≈ **19.2 GB (17.9 GiB)** > 16 GB; plus **KV-cache, activations**, CUDA context → **does not fit** (and training is out of the question: 16–20 B/param ⇒ 64–80 GB). **Fixes:** FP16 → 8 GB (9.6 GB with overhead) ✓; INT8 → 4 GB; 4-bit → 2 GB; or smaller batch/shorter context, CPU offload, model parallelism.
**Always say:** weights ≠ total; add KV-cache + activations + overhead.

**KV-cache** 🔴 (often forgotten): per token and layer store K and V →
**KV bytes = 2 × L × n_kv_heads × d_head × seq_len × batch × bytes_per_element**
🧮 LLaMA-2-7B (L=32, 32 heads×128), FP16, 32 k context, batch 1: 2·32·4096·32768·2 B ≈ 17.2 GB ≈ **16 GiB — more than the INT8 weights!** GQA/MQA shrink it (fewer KV heads). At short context weights dominate; at ≥32 k the KV-cache does.

**Inference vs training (Adam, mixed precision) — rule of thumb: 16–20 bytes/parameter:**
| Component | Bytes/param |
|---|---|
| weights (BF16) | 2 (or FP32 4) |
| gradients | 2 (or 4) |
| **optimizer states (Adam FP32 copy of params + momentum + variance)** | **12** |
| activations / buffers | extra (batch/sequence dependent) |
→ **7 B full fine-tuning ≈ 112–140 GB** (> one 96 GB GPU, and > H200 141 GB barely).
**Your note: "limited resources, GPU 96 GB, can I fine-tune 7 B? Yes? How?"** → **Not with full fine-tuning** (112 GB+), **but yes with parameter-efficient fine-tuning:** **LoRA** (base 14 GB in BF16, only small A,B get gradients/Adam states → typically 20–30 GB total incl. activations) or **QLoRA** (4-bit base ≈ 3.5–4 GB + LoRA) — plus tricks: gradient checkpointing, small batch/gradient accumulation, mixed precision, 8-bit optimizers, DeepSpeed ZeRO/FSDP sharding or CPU offload.
**Perspective:** NVIDIA H200 141 GB ≈ €30 k.
**Deployment:** 🤗 transformers, cloud providers, **Ollama** locally (4-bit default), vLLM/TGI for serving.

## 9.13 Prompting, zero-/few-shot, in-context learning 🟠 `[P: p.133 "addendum — zero-shot learning"]`
* **Prompt engineering:** design inputs to steer outputs: **clarity, specificity, adaptability**. Weak "Explain this." → strong "Summarise the reasons for climate change in five bullet points."
* **Patterns:** **instruction** prompts; **zero-shot** (no examples; relies on pretraining; no set-up cost; weaker on niche tasks); **few-shot** (1–5 labelled examples in the prompt; calibrates format & label semantics; diverse, logically ordered examples); **chain-of-thought** ("let's think step by step"); **role-play/system persona**; multi-turn; conditional prompts.
* **In-context learning:** the model "learns" the task from examples in the prompt **without weight updates**; static vs **dynamic few-shot** (retrieve the most similar examples per input); limited by context length.
* **Challenges:** ambiguity, prompt overloading (one task per prompt), model biases, length limits. **Prompt engineering alone isn't enough** for production (need statistics, evaluation, data curation, engineering — Huyen).
* Exercise facts: persona belongs in the **system** message (persists, more weight in RLHF models); parse JSON robustly (strip fences/`json_repair`); stronger refusal instruction reduces hallucination.

## 9.14 Retrieval-Augmented Generation (RAG) 🔴🔴 `[F][P-note]`
**Problem:** LLMs **hallucinate**, have **outdated knowledge (training cut-off)**, **no private/domain knowledge**, **non-transparent reasoning/no sources** (e.g. "How many moons does Neptune have?" — an older model says 14/16, the news says 16 + 2 new = 18).
**Idea:** *retrieve* relevant documents at query time and put them into the **prompt** so the LLM answers **grounded** in them → combines parametric knowledge with external, updatable knowledge; enables **citations**.

### 9.14.1 Components of a practical (naive) RAG — "retrieve–read" 🔴 (draw this)
```
OFFLINE / INDEXING                                         ONLINE
raw docs (PDF, HTML, Word, DB) → clean/extract → uniform text        user question
   → CHUNK (size, overlap, metadata)                                   → (query rewriting/expansion)
   → EMBEDDING MODEL (encode chunk → vector)                           → embed query (same model!)
   → VECTOR DATABASE / index (FAISS, Chroma, Milvus, pgvector…)        → similarity search (cosine, top-k, ANN: HNSW/IVF)
                                                                       → (re-rank, hybrid BM25+dense, filters)
                                                                       → PROMPT = system + retrieved chunks + question (+ history)
                                                                       → LLM generates answer (cite sources; "if not in context say I don't know")
```
1. **Indexing:** extract & clean → **chunk** (too long dilutes the signal; too short loses context; **overlap** prevents splitting relevant content) → **embed** (sentence-embedding model/BERT-style encoder) → **store vectors + metadata** in a **vector DB** (specialised nearest-neighbour index; "semantic search" works on meaning, unlike keyword/TF-IDF/SQL `LIKE`; vector stores are typically NoSQL-style or extensions like pgvector in SQL).
2. **Retrieval:** embed query → **cosine similarity** → **top-K chunks** (**semantic search**, handles synonyms).
3. **Generation:** synthesise query + chunks into a prompt; the LLM answers from context (or parametric knowledge), possibly with history; instruct to **refuse when the answer isn't in the context**.
* **Problems of naive RAG:** retrieval (semantic gap, wrong chunks), generation (still hallucinates, ignores context, "lost in the middle"), augmentation (redundancy, context limit).
* **Advanced RAG:** pre-retrieval (richer metadata, finer granularity, **query rewriting / expansion / multi-query**), post-retrieval (**re-ranking**, compress, put relevant content at the **edges** of the prompt, MMR for diversity), **hybrid retrieval** (keyword + semantic + vector). **Modular RAG:** pluggable modules (search engines/DB/API/knowledge-graph connectors, memory module, routing, iterative/agentic RAG that *decides* what to retrieve).
* **Evaluate:** retrieval recall@k/MRR; answer **faithfulness/groundedness**, relevance; end-to-end QA accuracy.

### 9.14.2 RAG vs fine-tuning 🔴
| | **Fine-tuning** | **RAG** |
|---|---|---|
| Knowledge | baked into weights (static; learning *new facts* is weak) | external, **real-time updatable**, citable |
| Best for | style, format, behaviour, domain reasoning patterns, low latency | factual, frequently-changing / private knowledge, reducing hallucination |
| Cost | training data + compute | indexing + retrieval latency at query time |
| Risks | catastrophic forgetting, stale | retrieval errors, longer prompts |
| Combine? | **Yes — complementary** (fine-tune the generator/embedder, use RAG for facts) |

### 9.14.3 "Knowledge cut-off" situation questions 🔴 `[F]` (asked twice in different wording)
> *"Imagine you have an LLM with knowledge cutoff Dec 2023 — how do you keep it up to date?"* / *"New model, need info on <person/event> — your steps?"*

🗣️ **Structured answer:** (1) **Check what the model knows** (it may be stale or hallucinate); don't trust parametric memory for recent facts. (2) **Best first choice = RAG:** continuously ingest fresh sources (news, APIs, documents) → chunk → embed → vector DB; at question time retrieve top-k, put them in the prompt, instruct to answer only from sources and cite them. (3) **Give the model tools** (agent with a **web-search / API tool**, MCP server) so it can fetch live information and decide *when* to search; include today's **date** in the system prompt. (4) **Fine-tune/continual-pretrain** only for style/domain adaptation or if you need the knowledge internalised — expensive, slow to update, **catastrophic forgetting**, no sources. (5) Long-context stuffing for small corpora. (6) **Verify**: source quality, conflicting evidence, evaluation. → "RAG + tools for facts, fine-tuning for behaviour."

## 9.15 Vision-Language Models (VLMs) 🟡 `[P: "training VLM"]`
VLMs combine a **vision encoder** (ViT/CLIP) and a **language model**; input text + image/video, output text. **Training:** (a) **contrastive** (CLIP: 400 M image–caption pairs, shared embedding space, strong zero-shot classification); (b) **masking** (FLAVA, masked LM with unmasked image / masked image modelling); (c) **pre-trained building blocks** + a **projection/mapping layer** (LLaVA = Vicuna LLM + CLIP ViT + linear projector); (d) **generative** (text→image diffusion: DALL-E/Stable Diffusion; image→text captioning). Datasets: ImageNet, COCO, LAION. Use cases: captioning, VQA, document/chart parsing, retrieval, agents (UI control). **Challenges:** bias, cost/complexity, generalisation, **hallucination** (human-in-the-loop). Example: **Qwen2.5-VL** (ViT with window attention at native resolution, MLP merger, Qwen2.5 LLM; dynamic FPS, MRoPE aligned to absolute time; 3 pre-training stages ~4.1 T tokens; SFT + DPO). GPT-4o/Gemini = natively multimodal.

## 9.16 Misc. LLM facts 🟡
* **LLM OS** (Karpathy): LLM as the kernel orchestrating tools/memory (context window = RAM), browsing, code interpreter.
* **ARC-AGI / o3:** o3 reached 88 % on ARC-AGI at huge test-time compute (~$1k/task high-compute vs ~$20 low) — shows **inference-time scaling** and search over chains of thought.
* **Hallucination causes:** next-token objective rewards plausible text, knowledge gaps, no grounding → mitigations: RAG, CoT, tools, verification, constrained decoding, RLHF for refusal.

---

# CHAPTER 10 — Agents, Chat Templates, MCP  *(SRSL_10; exercise 10)*  🟠 `[F: "also agents"] [P]`
> Notes: *"Agents; navigate & reveal guts (where & how); messages & special tokens; page 14 (chat template) not important — just know templates; MCP important but briefly (not asked in too much detail)."*

## 10.1 What is an agent? 🔴
* **Agent** (Latin *agere*, to do) = something that **acts**; computer agents additionally **operate autonomously, perceive their environment, persist over time, adapt, create and pursue goals**.
* **Rational agent** (Russell & Norvig "standard model"): acts to achieve the **best (expected) outcome** under uncertainty; limited by computational intractability.
* **PEAS** description of a task/agent: **P**erformance measure, **E**nvironment, **A**ctuators, **S**ensors → then define the **agent function** (percepts → actions). Example (parking-lot monitor agent): P = correct occupancy forecast; E = lot; S = counters/camera; A = display/alerts.
* **LLM as agent:** LLM is the **controller/reasoner**; give it **sensors (tools to read: search, DB, files)** and **actuators (tools to act: APIs, code execution)**. Replaces hard-coded heuristics of "compound systems".
* **Horizontal agents** (generalists, broad, versatile) vs **vertical agents** (industry-specific, deep domain knowledge & tool/DB integration, higher accuracy but costly). Hybrid approach; need data management, continuous learning, human expertise in the loop. Trend: agents as autonomous "SaaS".

## 10.2 Messages, roles, special tokens, chat templates 🔴 `[P: "messages & special tokens", "just know templates"]`
* A chat UI is an abstraction — the model only sees **one token sequence**. The app keeps a **list of messages** with roles: **system** (persistent instructions/persona/behaviour, context), **user**, **assistant** (+ **tool** messages).
* A **chat template** (e.g. Jinja in 🤗 tokenizer, `apply_chat_template`) converts the message list into the exact **prompt string** the model was trained on, using **special tokens** as delimiters:
  * ChatML/SmolLM2: `<|im_start|>system … <|im_end|> <|im_start|>user … <|im_end|> <|im_start|>assistant`
  * Llama-3: `<|begin_of_text|><|start_header_id|>system<|end_header_id|> … <|eot_id|>`
* `add_generation_prompt=True` appends the opening of the assistant turn so the model continues from there.
* **Base vs instruct models:** base = next-token predictor on raw text; **instruct = SFT'd to follow instructions using a chat template** → **use the model's own template**, otherwise quality drops.
* Conversation history preserved → coherent multi-turn context (but bounded by context window).

## 10.3 Thought → Action → Observation (ReAct) 🔴
* **Thought** = the agent's internal reasoning/planning (planning, analysis, decision making, problem solving, memory integration, self-reflection, goal setting, prioritisation).
* **ReAct = Reason + Act:** loop of **Thought → Action (tool call) → Observation (tool result appended to context) → Thought …** until a final answer. Related to "Let's think step by step" prompting. (Models fine-tuned for function calling don't need explicit "Thought".)
* **Action types:** **JSON agent** (action as JSON `{"action": "get_weather", "action_input": {"location": "New York"}}`), **code agent** (LLM writes executable Python), **function-calling agent** (fine-tuned subtype of JSON agent, new message per action).
* **Stop-and-parse** 🔴: the LLM only produces text, so after emitting a complete action it must **stop generating** (stop token) → an **external parser** reads the structured text, determines the **tool**, extracts parameters, executes it → result returned as an observation message → control back to LLM.
* **Code agents:** + expressive (loops, conditionals, composition), modular/reusable, debuggable, direct library/API access; − **security risks (code injection; sandbox!)**, dependency/execution-environment needs, error handling, resource use.
* **Framework** (smolagents, LangChain, LlamaIndex, CrewAI…) typically provides: LLM interface, tool list, **parser** for tool calls, system prompt synced with the parser, **memory**, **error logging/retry**. Not needed for simple apps.

## 10.4 MCP — Model Context Protocol 🟠 `[P: important but brief]`
* **Problem:** every tool/API integration is bespoke, client-side, static — doesn't scale. **MCP** (Anthropic) = **open standard** for connecting LLM applications to tools and data — "USB-C for AI": **model-independent**, **dynamic discovery** of tools/resources, uniform structure, reusable.
* **Architecture:** **MCP Host** (the AI app, e.g. Claude Code/Desktop) creates **MCP Clients**, each keeps a dedicated connection to an **MCP Server** (program that provides context).
* **Servers expose:** **Tools** (functions the model can call), **Resources** (data the model can read), **Prompt templates**.
* **Under the hood:** **data layer = JSON-RPC 2.0** (stateful, optional sessions); **transport layer = stdio** (local process) or **Streamable HTTP** (remote).
* **Advantages:** reusable tool definitions, less boilerplate, centralised interfaces, provider-independent, unified ecosystem. **Limitations:** need clean tool documentation, security/access concepts, versioning, extra abstraction overhead.
* **Key sentence:** *MCP is an integration layer, not an agent type* — function calling/agent architectures remain; MCP gives them clean tool infrastructure (valuable with many tools).
* **Exercise lessons (reflection answers):** vague tool descriptions → random tool choice (describe *when not* to use it); **agent vs direct RAG** — RAG always retrieves; an agent *decides* whether/how often to retrieve (flexible but less predictable); return tool **errors** to the model so it can retry; **least privilege**, validation, sandboxing, rate limits, **human-in-the-loop for destructive actions**, audit logs.

🗣️ **"Build a practical system that answers questions about up-to-date facts" (agent answer):** agent loop with system prompt + tools (search/RAG retriever, calculator, DB) exposed via MCP; ReAct loop with stop-and-parse; memory; guardrails; evaluation.

---

# CHAPTER 11 — Speech: Sound, Production, Perception, Spectral Analysis  *(SRSL_11; exercise 11)*  🔴🔴 `[P][F][H]`
> Prof flagged: *what is sound, how we measure it, sound production, neutral position (p.18), articulation (p.32), cochlea (important), **spectrograms (p.39, important)**, syllable (p.50), non-stationary sounds & coarticulation (p.69-70, important), prosody (p.72), speech is continuous/adaptive (p.75-76), short-time analysis (p.79-80), spectral analysis/feature extraction (p.89-91), MFCC = bonus; p.53–56 & IPA table p.61 NOT important.*

## 11.1 Speech is spoken language — not just audible text 🟡
Speech is: ambiguous, effortful, contrastive, **prosodic**, adaptive, context-dependent, meaningful, referential, **indexical** (tells who), rhetorical, personalised, **affective**, **multimodal**, "contaminated" (noise/disfluency). **Variability:** accents/dialects, ~3 000–8 000 languages (52 % spoken by <10 000 people), everyone speaks differently.

## 11.2 What is sound? How do we measure & record it? 🔴 `[F: "vibrations and waves" was enough]`
* **Sound = acoustic energy: mechanical (longitudinal) pressure waves** — vibrations propagating through air as alternating **compressions and rarefactions** (variations in air pressure/density). Speed of sound ≈ **343 m/s** in air.
* **Microphone:** diaphragm vibrates with air pressure → **electrical signal**; **pre-amplifier** → **ADC** samples at a fixed rate (+ quantises amplitude) → digital signal. Min/max amplitude range limits quality. **Clipping:** signal too loud → exceeds range → **top and bottom of the waveform are cut flat** → distortion (info lost permanently; "clipping in a 6 ms cut").
* **Measuring:** **amplitude → loudness (dB, logarithmic)**, **frequency → pitch (Hz)**. **Waveform** = amplitude vs time; **spectrum** = amplitude vs frequency; **spectrogram** = both over time.
* **Waveform as a data structure 🔴 (your Q "how is it stored"):** a **1-D array of samples** (ints, e.g. 16-bit PCM, or floats in [−1,1]) of the **membrane/pressure amplitude at equally spaced instants**, plus metadata **sampling rate** (and channels, bit depth) — e.g. WAV header + PCM. 🧮 16 kHz · 16 bit · mono = 32 kB/s ≈ **1.92 MB/min**; CD 44.1 kHz stereo 16-bit ≈ 10.6 MB/min.
* **Sound types:** **impulsive** (energy across all frequencies for a short time: clap, click, plosive burst), **noisy** (random, broad spectrum: waterfall, wind, /s/ /sh/), **repetitive/periodic** (energy at few frequencies + harmonics: whistle, siren, vowels).
* **Mickey-Mouse effect / podcast normalisation 🟠 (your note):** if audio recorded at one sampling rate is **played/interpreted at another** (or sped up), every frequency scales by the same factor → **pitch and speed change together** (chipmunk). Always **resample to the model's rate** (16 kHz) and keep metadata; also why *speed perturbation* changes pitch (§12.11).

## 11.3 Sampling, Nyquist, aliasing 🔴🧮
* **Nyquist–Shannon:** a signal can be reconstructed iff **sampling rate f_s > 2·f_max** (**Nyquist rate = 2 f_max**). Below that → **aliasing**: high frequencies masquerade as lower ones (indistinguishable); alias ≈ |f − k·f_s| (k = nearest integer to f/f_s). Prevent with an **anti-aliasing low-pass filter** before sampling.
* **Standards:** CD **44.1 kHz** (covers hearing to 20 kHz); **telephone 8 kHz** (⇒ ≤4 kHz bandwidth, 300–3400 Hz; "no beautiful singing over the phone"; fricatives lose energy); **ASR typical 16 kHz, 16-bit PCM** (speech content up to 8 kHz).
* 🧮 A 6 kHz tone sampled at 8 kHz: f_s/2 = 4 kHz < 6 kHz → alias at |6 − 8| = **2 kHz**.
* Human **F0** ≈ 85–255 Hz (male lower, female higher); **harmonics** (multiples of F0) can reach > 5 kHz.

## 11.4 Source–filter model of speech production 🔴 `[P: "sound production works"]`
* **Speech = excitation (source) filtered by the vocal tract (resonator).**
  * **Source:** **vocal-fold vibration (phonation)** for voiced sounds → quasi-periodic glottal pulses (F0 + harmonics, spectrum decays); **turbulent noise** at a constriction (fricatives) or **impulse** from a release (plosives) for unvoiced sounds; also repetitive (trill) and pure tone (whistle) sources.
  * **Filter:** the **vocal tract** (pharynx, oral, nasal cavities) = tube whose **shape (set by the articulators)** determines which harmonics are **amplified (resonances = formants)** or **damped (anti-resonances)**.
* **Linear-prediction view:** time-varying **all-pole (AR) filter** excited by quasi-periodic pulses (voiced) or noise (unvoiced); refinements: multipulse, **CELP**, sinusoidal models.
* **Resonance of a tube closed at one end (larynx), open at the other (lips):** **F_n = (2n−1)·c / (4L)**. 🧮 Neutral position ("uh", **schwa**, slide p.18): L = 17.5 cm, c = 343 m/s → **490, 1470, 2450, 3430 Hz** (≈ F1,F2,F3,F4 ≈ 500/1500/2500 Hz).
* ⚠️ **Warning (slide):** don't confuse the **fundamental frequency of the source (F0 = vocal-fold rate = pitch)** with **resonances of the tract (formants = vowel quality)**. F0 changes pitch/intonation; formants change **which vowel**.

## 11.5 Human vocal organs 🟠
* Apparatus evolved for breathing/eating; **lungs** = energy source; **vocal folds (larynx)** = sound source; **tongue (+ jaw, lips, soft palate, teeth)** = main articulators. **Muscle tension of the folds sets F0**; vibration isn't a pure tone → harmonics.
* **Resonant cavities:** laryngeal, pharyngeal, oral, nasal. **Articulators/places:** lips, teeth, alveolar ridge, hard palate, soft palate (velum), uvula, tongue (tip, blade, front, back, root), vocal cords.

## 11.6 Hearing 🔴 `[P: cochlea important]`
* **Outer ear:** pinna/canal — directional sensitivity. **Middle ear:** eardrum + ossicles (malleus, incus, stapes) — **air-to-fluid transduction, mechanical amplification (impedance matching), overload protection.** **Inner ear / cochlea:** fluid-filled; **basilar membrane is place-dependent: different positions resonate at different frequencies** → **frequency analysis = a bank of band-pass filters** → hair cells → neural signals (auditory nerve).
* **Percepts:** **pitch** (repetitive sounds; F0), **loudness** (≈ log of sound pressure level), **timbre** (energy distribution across frequency).
* **Why mel scale:** cochlear frequency resolution is ~linear below 1 kHz and ~logarithmic above (§11.11).

## 11.7 Phonetics: articulation, IPA, syllable 🟠 `[P: articulation p.32, syllable p.50; p.53–56 & IPA table NOT important]`
* **Phone** (physical sound) vs **phoneme** (smallest sound unit that distinguishes meaning, /b/ vs /p/ in *bat*/*pat*); languages use **~200–300 phones**, **40–60 phonemes** (language-dependent).
* **Writing systems:** alphabets/syllabaries are "phonetic"; not all languages have writing; **Visible Speech** (A. M. Bell, 1867: symbols depict vocal-organ positions, language independent); **IPA** (1886) standard symbols in [brackets], e.g. "hello" [hələʊ].
* **Consonants** classified by **Voice** (voiced/voiceless; voice quality modal/creaky/breathy), **Place** (bilabial [p b m], labiodental [f v], dental [θ ð], alveolar [t d n l s z], postalveolar [ʃ], palatal [j], velar [k g ŋ], uvular, pharyngeal, glottal [h ʔ]), **Manner** (stops/plosives [p t k b d g], affricates [tʃ], nasals, **fricatives** [f s ʃ] (narrow gap → turbulent noise), approximants [l w j], taps/trills).
* **Vowels:** unobstructed tract; quality = **height** (high/low), **backness** (front/back), **lip rounding**; **schwa [ə]** = mid-central neutral vowel. Vowel identity ↔ **F1 (height: low F1 = high vowel) and F2 (backness: high F2 = front vowel)**.
* **Syllable** (shortest stretch of speech): **onset – nucleus (most sonorous, usually a vowel) – coda**; CVC = consonant-vowel-consonant ≈ mouth opening/closing; mono- vs polysyllabic.
* **Stationary sounds** (continuants: monophthongs, fricatives, nasals, some approximants — can be sustained) vs **non-stationary** (diphthongs, plosives, affricates, glides — defined by **change over time**) `[P: p.69-70 important]`.

## 11.8 Formants, coarticulation, prosody 🔴 `[P]`
* **Formant** = broad spectral peak from a **vocal-tract resonance** (≠ F0). **F1, F2 define vowel quality** (≥4 formants visible, up to 6). Example **/i/ ("ee")**: **low F1 (~200–300 Hz), high F2 (~2100 Hz)**; /a/: high F1, mid F2; /u/: low F1, low F2.
* **Coarticulation** `[P]`: the articulation of one sound **influences neighbouring sounds** (lip rounding/nasalisation can span syllables) — to an engineer: **context dependence** (why we need **context-dependent phones/triphones**, long context models); to a phonetician: motor planning. "Why are you early you owl?".
* **Prosody** `[P]`: **suprasegmental** features — **pitch (F0 contour), duration/rhythm, loudness** — conveying emphasis, contrast, intent, emotion; "like punctuation but richer". **Lexical stress** (longer/louder/higher), **lexical tone** (Mandarin 4 tones; half the world's languages), **intonation** ("It's cold!" vs "It's cold?"), intonational accent.
* **Speech properties `[P: p.75-76]`:** **continuous** (no clear boundaries between sounds/words), **variable** (speaker, dialect, language), **adaptive** (to listener, task, cognitive load, environment — **Lombard effect**: louder + hyper-articulation in noise; efficiency/reduction: "fish'n'chips"), **ambiguous** (homophones to/too/two; "recognise speech" vs "wreck a nice beach"), **multimodal** (lips; **McGurk effect**), **disfluent** (filled pauses, disorders), **noisy**, rich in **extra-linguistic** (breathing, lip-smacks) and **paralinguistic** information (individuality, personality, attitude, emotion).

## 11.9 Short-time analysis & Fourier transform 🔴 `[P: p.79–88]`
* Speech is **non-stationary** but **quasi-stationary over ~20–30 ms** → cut the signal into short **overlapping frames** (**window length ~25 ms, step/hop ~10 ms**), multiply with a **window function** (Hann/Hamming, avoids edge discontinuities/leakage), analyse each frame → **short-time analysis**.
* **Fourier series / transform:** any signal = **sum of sinusoids**; the FT measures **similarity (correlation) of the signal with sines/cosines at each frequency** → **amplitude and phase per frequency**.
* **DFT (finite, sampled):** X[k] = Σ_{n=0}^{N−1} x[n]·e^{−j2πkn/N} (Euler: e^{−jθ}=cosθ − j sinθ); complex number → **magnitude √(Re²+Im²)** and **phase atan2(Im,Re)**. Bin k ↔ frequency k·f_s/N → **frequency resolution Δf = f_s/N** (longer window = finer resolution). **FFT** computes DFT in O(N log N).
* 🧮 f_s=16 kHz, 25 ms window → N=400 samples → Δf = 40 Hz; N_FFT=512 → bins up to f_s/2 = 8 kHz (257 bins).

## 11.10 Spectrograms 🔴🔴 `[P: p.39 important][F][H]`
**Definition:** STFT magnitude shown as an image — **x-axis = time, y-axis = frequency, colour/intensity = amplitude (energy, usually in dB).** A 3-D representation (amplitude over frequency over time) made by **FFTs of overlapping windowed frames**. Defined by: **window length, overlap/hop, window function, number of FFT points.** ⚠️ A spectrogram is **underspecified unless the window length is stated.**

* **Time–frequency trade-off (uncertainty principle):**
  * **Wideband spectrogram** — **short window** (~3–10 ms): **good time resolution, poor frequency resolution** → harmonics blur together; **formants appear as broad dark horizontal bands**, **individual glottal pulses as vertical striations**; sharp transitions between phonemes.
  * **Narrowband spectrogram** — **long window** (≥ ~25–40 ms): **poor time, good frequency resolution** → **harmonics resolved as horizontal lines** (pitch/intonation visible as the slope/spacing of the lines).
* **Variants:** **log (dB) spectrogram** (compresses dynamic range, shows weak energy); **mel spectrogram** (frequency axis warped to the mel scale, §11.11); linear vs mel vs log axis; **power spectrogram, deltas**.
* **Use cases:** visualisation/analysis, **input features for ASR/speaker/emotion models (log-mel is the standard)**, augmentation (SpecAugment), forensic/phonetic analysis, audio classification (treat as image for CNN/AST).
* **How to read one in the exam → see Appendix A.2 (step-by-step recipe + atlas of patterns).**

## 11.11 Mel scale, MFCC, deltas 🟠 `[P: spectral analysis/feature extraction p.89–91; MFCC = bonus]`
* **Mel scale:** perceptual frequency scale, **~linear below 1 kHz, ~logarithmic above** (m = 2595·log₁₀(1+f/700) ➕). **Mel filterbank** (26–40 triangular filters) applied to the power spectrum → mel spectrogram → **log** → **log-mel features** (ASR default: 80 bins, 25 ms/10 ms; Whisper: 80-channel log-mel). **Why mel:** mimics the cochlea, concentrates resolution at 200–4000 Hz where speech information lies; reduces dimensionality.
* **MFCC (bonus):** spectrogram → mel filterbank → **log** → **DCT** → keep ~13 coefficients. **c₀** ≈ overall energy; **c₁** ≈ spectral tilt; low coefficients = **spectral envelope (vocal-tract shape → phoneme identity)**; high coefficients = fine detail (pitch, speaker) discarded. **DCT decorrelates** features (needed for **diagonal-covariance GMMs**); **not needed for deep nets** (they learn their own decorrelation) → modern systems use log-mel directly (exercise answer).
* **Deltas & delta-deltas:** Δ_t = Σ_{n=1}^{N} n·(c_{t+n} − c_{t−n}) / (2 Σ n²) — first/second derivative → **dynamics** (phone transitions, coarticulation, stop vs continuant, speaking style).
* **MFCC vs spectrogram:** spectrogram = detailed, interpretable, high-dim; MFCC = compact, perceptually motivated, for classical ML.
* **Learned features (outlook):** i-vectors (GMM), **x-vectors / ECAPA-TDNN** (speaker embeddings), **wav2vec 2.0** (waveform → contextual representations) — often **outperform hand-crafted** features. Libraries: librosa, scipy, torchaudio, soundfile.

## 11.12 Summary (11) 🗣️
"Speech is a complex, continuous, variable signal shaped by speaker, listener, environment and task. We analyse it with short-time Fourier analysis (25 ms frames, 10 ms hop) to get interpretable spectrograms, usually in log-mel form, which feed ASR and other models."

---

# CHAPTER 12 — Automatic Speech Recognition  *(SRSL_12; exercise 12)*  🔴🔴 `[P][F][H]`

## 12.1 The landscape 🟠 `[P: p.5, 6, 13 — history, performance, why better]`
* **Related problems:** ASR (read vs spontaneous, small vs large vocabulary, speaker-dependent vs -independent, noise/accent/low-resource robustness), speaker ID/**diarization** ("who spoke when"), speech separation/enhancement, **TTS**, paralinguistics.
* **Massive improvement in 20 years; "partially solved"** — still struggles with **conversation, overlapping speakers (cocktail party), spontaneous speech, backchannels, non-standard speakers, noise/room, and has bias**: higher error for under-represented groups (Koenecke 2020 racial disparities; gender, age, impairment, accent).
* **Why much better since 2012?** Pre-2012: "**alphabet soup**" of hand-engineered components trained on small data, **separately** (different data per component), **cascading errors**, hard to debug. Post-2012: (1) **end-to-end deep learning** replacing the pipeline (jointly trained), (2) **massively more data**, (3) **GPU compute** (+ better architectures, augmentation, SSL).

## 12.2 Representation, data, problem 🟠
* Features: human speech ~85 Hz–8 kHz; telephone 8 kHz; ASR at **16 kHz 16-bit PCM**; **log-mel, frame 25 ms, step 10 ms** (+ MFCC/deltas in classical systems).
* **Data:** audio + **transcripts** (utterance-level) + **pronunciation lexicon** (word → phoneme sequence; phoneme set 40–60, IPA/X-SAMPA). Corpora: **TIMIT** (toy, phone labels), **LibriSpeech**, Common Voice, WSJ, Switchboard.
* **The ASR problem:** continuous speech, **no clear boundaries** (words/phones/sentences/speakers), large vocabulary (300 k–2 M words), domain-specific language; want the **word sequence** (+ time alignment).

## 12.3 Fundamental equation of speech recognition 🔴 `[P: p.26]`
Given acoustic observations **X = x₁…x_T**, find the most likely word sequence:

**Ŵ = argmax_W P(W | X) = argmax_W P(X | W) · P(W) / P(X) = argmax_W P(X | W) · P(W)**

* **P(X|W)** = **acoustic model** (how likely is this audio given the words; HMM-GMM → DNN-HMM → end-to-end), **P(W)** = **language model** (how likely is the word sequence; n-gram/neural), P(X) constant → dropped (**Bayes' rule**). Includes the **lexicon**: P(X|W) = Σ over phoneme sequence Q, states S: P(X|S)P(S|Q)P(Q|W).
* View: **transduction** — translate a sequence of audio frames into a sequence of words.
* In practice: log-scores with an **LM weight λ**: log P_AM + λ log P_LM (+ word-insertion penalty). *(Shallow fusion in end-to-end systems.)*
* 🗣️ "The language model resolves acoustic ambiguity: 'recognise speech' vs 'wreck a nice beach' sound alike; the LM knows the first is far more probable."

## 12.4 Classical modelling: isolated words → phones → lexical tree 🟠
* **Refresher HMM** (§4.3): hidden states, transition + emission probabilities.
* **Isolated word recognition:** **one HMM per word**, #states ∝ word length, **emissions = GMMs (or counting)**, **trained with Viterbi / Baum-Welch**; **recognise** by evaluating every word HMM on the audio (Viterbi) — the **model with the highest probability wins**. (Cf. DTW templates: HMMs model variability statistically.)
* **Continuous speech:** words are endless (compounds) but **phonemes are finite** → **one HMM per phone (monophone)** (typically 3 states: onset – steady – offset; context-dependent **triphones** for coarticulation), words = concatenations of phone HMMs from the **lexicon**.
* **Lexical (prefix) tree:** share common word beginnings → compact storage and efficient search.
* **Decoding = time-synchronous Viterbi with token passing:** a **token** = (current state + traceback/history); every time step, tokens move to reachable successor states (with accumulated score); at word ends the **LM score is multiplied in** and a word marker is stored, restart at the root. **Pruning:** **max-active** (keep N tokens) and **beam** (keep tokens within a threshold of the best).
* **Pros:** new words easy to add, LM intervenes at defined points, compact (KB–MB). **Cons:** tricky implementation/hacks; LM only at word boundaries; pronunciation variants are separate words; **large vocab ⇒ many tokens; unreliable acoustic scores ⇒ pruning errors.**

## 12.5 Weighted Finite-State Transducers (WFST) 🟠 `[P]`
* An **HMM is a special automaton (weighted acceptor)**; formulate every knowledge source as a **WFST** and use generic automata algorithms: **composition, determinisation, minimisation**, **best-path search (least weight)**.
* **H** (HMM: features/states → phones), **L** (lexicon: phones → words), **G** (language model/grammar: word → word with weights; n-gram → WFST is trivial). **Composition H∘L∘G** (+ context-dependency C in Kaldi ➕) → one **optimised static search graph** (minimised/determinised) → decode with Viterbi/beam search on the graph. **Modular**: swap L or G without retraining the acoustic model.

## 12.6 HMM-GMM 🔴 `[P: "why used for training & why not now"]`
* **HMM models temporal/linguistic structure** (states = sub-phones, transitions = how sounds follow), **GMM models the emission density p(x|state)** (variability of the sound). **Training: Baum–Welch (EM)** on text-labelled utterances; **decoding: Viterbi**. Roots in **Bayes decision theory**; mixture densities enabled speaker independence & large vocabulary → major advance.
* **Limitations → replaced:** independence assumptions, GMM weak at modelling correlated/high-dim features, needs **hand-crafted features (MFCC)**, separate components, needs **alignments**. Today: "good for **aligning** data, not for recognition."

## 12.7 Search: greedy vs beam search 🔴 `[P: graph search problem, beam search]`
* **Decoding is a shortest/best-path problem** in a graph (lattice of hypotheses with scores = log-probs): find best word sequence under AM+LM.
* **Greedy:** pick the best candidate at every step — fast but locally optimal, can miss the global best (a slightly worse early choice may lead to a much better sequence).
* **Beam search:** keep the **top-B partial hypotheses (beam width B)** at each step: (i) extend every hypothesis by all possible next symbols, (ii) sort by score, **keep the best B**; at the end return the best (or **N-best list**: e.g. [c,c,b] 6; [a,b,b] 7; [a,b,c] 9). **Cost O(B·T·V).** B=1 ⇒ greedy; B=∞ ⇒ exhaustive. Used in HMM/WFST decoding (pruning), LAS (best beam size ~30), CTC prefix beam search with LM, Whisper, MT.
* LM **rescoring** of N-best lists with a stronger LM; length normalisation (else prefers short hypotheses).

## 12.8 Forced alignment 🔴🔴 `[P: slide 52 "using forced alignments in training"][H]`
* **Definition:** given **audio and its known transcript**, find **which audio frames correspond to which phones/words** (time boundaries). "Forced" because the **word/phone sequence is fixed — we solve only alignment, not recognition.** Output: per-frame state labels / word timestamps.
* **How:** the transcript → expands to a state sequence via the lexicon (e.g. "CAT" → C A T, each possibly several frames); build a **Viterbi matrix (tokens/states × time frames)**: cell (s,t) = best cumulative probability of being in token s at time t (frame emission probability from the acoustic model × transition from s or s−1, i.e. stay/advance); fill column by column; **keep only the most probable path into each cell** (discard the rest — same optimality principle as Viterbi/DTW); **backtrace** from the last token at the last frame → alignment. Naive = enumerate all alignments (exponential); DP = O(T·S).
* **In essence = forced decoding** (decoding with the LM replaced by the known transcript; AM scores + Viterbi). Note: it is the *reverse* of "recognise the most likely words" — here we find the most likely **state/frame assignment** given the fixed words.
* **Why was it used in training (classical ASR)?** HMM-GMM training via **EM bootstraps iteratively**: start with a simple/flat model and little data → align → re-estimate models from the aligned frames → better model → re-align → … ("gets better iteratively"). **Hybrid DNN-HMM / TDNN** need **frame-level state labels** from a forced alignment (produced by an HMM-GMM) as **training targets**.
* **Why don't we use it much now?** End-to-end models (**CTC, AED, RNN-T**) **learn the alignment implicitly** (CTC *sums over all alignments*) → no pre-computed alignments/GMM bootstrap needed. **Still used for:** timestamps/subtitles, segmenting/cleaning data, phonetic research, TTS dataset preparation (e.g. MFA, `torchaudio.functional.forced_align` with CTC models), speaker/word-level analytics.

## 12.9 The CTC loss 🔴🔴 `[P: low importance, but H: "CTC loss overview"]`
### 12.9.1 The problem CTC solves
Audio has **T frames**, the transcript has **U ≪ T tokens**, and **we don't know which frames belong to which token** (no alignment) — and manual/forced alignment is expensive. **Connectionist Temporal Classification (Graves et al., 2006)** trains a network **without a fixed alignment** by **summing the probability of ALL valid alignments**.

* **Alignment (your question "what is alignment?")** = an assignment of each input frame to an output symbol (or blank); a mapping many-frames → one token, monotonic. "Each input maps to an output; one or more inputs per output."
* **Network output:** at every frame t a **softmax distribution over the vocabulary + a special blank "ε"/⟨b⟩** token (per-frame label).
* **Collapse function B:** **merge consecutive repeats, then remove blanks**: `h h ε e l l ε l o o` → `h e l l o` ("hello"). ⚠️ The **blank is essential for double letters** ("ll" needs `l ε l`, else `l l` collapses to a single `l`) and for **silence/"garbage"** frames that carry no token.
* **Probability of a label sequence Y:** **P(Y|X) = Σ_{π ∈ B⁻¹(Y)} Π_{t=1}^{T} p_t(π_t | X)** — sum over all frame-level paths π that collapse to Y; **assumes conditional independence** of frame outputs given the audio.
* **CTC loss = −log P(Y|X)** (negative log-likelihood; differentiable w.r.t. network parameters → standard backprop).

### 12.9.2 Why you can't enumerate — the forward algorithm (DP) 🧮
Number of alignments: without blanks, T frames, U tokens (each ≥1 frame) = C(T−1,U−1) ("stars and bars") — e.g. T=5,U=3 → C(4,2)=**6**; with blanks far more (exponential). → **Dynamic programming (forward algorithm)**:
* **Simplified (no blank):** α_t(s) = score of all alignments of length t ending in token s; **α_t(s) = (α_{t−1}(s) + α_{t−1}(s−1)) · p_t(y_s)** (stay or advance), α₁(1)=p₁(y₁); P = α_T(U). (Slides use **log-space with log-sum-exp**, "smooth max".)
* **Full version with blanks:** extended target **Y′ = (ε, y₁, ε, y₂, …, y_U, ε)**, length S=2U+1. Init: α₁(1)=p₁(ε), α₁(2)=p₁(y₁). Recursion over t:
  * **Case 1 (blank optional):** α_t(s) = (α_{t−1}(s) + α_{t−1}(s−1)) · p_t(Y′_s)
  * **Case 2 (skip over a blank allowed):** + α_{t−1}(s−2) **iff Y′_s ≠ ε and Y′_s ≠ Y′_{s−2}**
  * **Case 3 (repeated letters):** if Y′_s = Y′_{s−2} (same letter twice, e.g. "ll") the **blank between is mandatory** — no skip transition.
  * **P(Y|X) = α_T(S) + α_T(S−1)** (end in last token or last blank). **Time O(T·U)**, gradients by **forward–backward**.
* ⚠️ Constraint **T ≥ U (+ #repeats)**; frame rate is usually reduced (subsampling) so that T is small enough but ≥ U.

### 12.9.3 "CTC me kuch value aati hai — us value ko kya kehte hai?" 🔴 `[H]`
The question is ambiguous, so be ready with **all three** (say which you interpret):
1. **The special symbol that appears in CTC outputs = the "blank" token (ε / ⟨b⟩ / "garbage")**.
2. **The number CTC computes = the CTC *loss*, i.e. the negative log-likelihood −log P(Y|X)** — also called the **alignment-marginalised sequence probability / "CTC score"**.
3. **The intermediate values in the DP table = the *forward variables α_t(s)* (forward probabilities)**; the backward variables β give gradients.
Plus: **the per-frame outputs are posteriors ("posteriorgram")**.

### 12.9.4 CTC decoding, properties, pros/cons
* **Greedy (best-path) decoding:** argmax per frame → collapse → remove blanks (not exactly the most probable *sequence*). **Prefix beam search** with an external **n-gram/neural LM** (shallow fusion: score = acoustic + λ·LM) is better. Exercise: greedy misses globally better sequences; beam search costs O(K·T·V).
* **Properties:** **non-autoregressive, fast, simple, streamable (frame-synchronous)**; **conditional independence assumption ⇒ no internal language model** (needs external LM for good WER, produces misspellings/"phonetic" errors); **monotonic alignment**; peaky outputs (mostly blank, spikes for tokens).
* **Why "CTC does not use alignment in training":** it doesn't need **one** alignment; it **marginalises over all** possible alignments with DP.
* Used by **Deep Speech 1/2**, **wav2vec 2.0 fine-tuning head**, and as auxiliary loss in hybrid CTC/attention systems.

## 12.10 Three end-to-end paradigms 🔴 `[F-adjacent]` (table to memorise)
| | **CTC** | **AED (attention encoder–decoder), e.g. LAS, Whisper** | **RNN-T (transducer)** |
|---|---|---|---|
| Alignment | marginalise all monotonic alignments with blank | soft **attention** (learned, implicit) | lattice over (frame × token), blank advances time |
| Output dependence | **conditionally independent** | **autoregressive** | autoregressive (prediction net) |
| Internal LM | ❌ | ✅ (decoder) | ✅ (prediction network) |
| Streaming | ✅ (frame-synchronous) | ❌ natively (needs the whole utterance) | ✅ **production default** (phones, dictation) |
| Speed | fastest | slower (autoregressive decode) | medium |
| Exemplar | Deep Speech, wav2vec2-CTC | LAS, Whisper | Google streaming RNN-T, NVIDIA Parakeet/Canary |
**Encoder vs paradigm are independent choices:** encoders evolved **TDNN → BLSTM/RNN → Conformer**; paradigm = how you align (CTC/AED/RNN-T).
**Output units:** **characters** (Deep Speech; tiny vocab, long targets), **words** (OOV problem), **sub-words (BPE/WordPiece/SentencePiece)** = modern default (Whisper, transducers) — open vocabulary, shorter targets.

## 12.11 Data augmentation 🔴🔴 `[P][F: SpecAugment spectrogram shown]` (your Q-list: "what is data augmentation? how much? time & freq masking?")
**Why:** deep models are data-hungry; augmentation **multiplies effective data** and forces **robustness** to real-world variation ("don't just collect clean data — simulate the messy conditions the model will face"). **How much?** Your notes: **≈ 10 % of the data augmented — not more than that** (don't swamp clean data/distort distribution).
* **Waveform-level:**
  * **Reverberation:** convolve with a **Room Impulse Response (RIR)** (direct sound + early + late reflections). RIR sources: OpenAIR, SLR28.
  * **Noise corruption:** mix in noise (MUSAN, Urban Sound, Freesound, AudioSet) at random SNR.
  * **Speed perturbation:** play at 0.8–1.2× → changes **duration and pitch together** (f' = s·f; 🧮 440 Hz A4 × 1.5 = **660 Hz = E5**; 1.2× → +20 %).
  * (Others ➕: pitch shift, codec/telephone simulation, volume, time-shift.)
* **Feature-level — SpecAugment (Park et al., 2019) 🔴:** acts **directly on the log-mel spectrogram**; makes the network robust to **time-direction deformations, partial loss of frequency information, partial loss of short segments of speech**. Three operations:
  1. **Time warping:** pick a random point on the central horizontal line and warp it left/right by a distance ~U(0,W) (sparse image warp with anchor points at corners & edge mid-points).
  2. **Frequency masking:** mask **f consecutive mel channels** [f₀, f₀+f), f ~ U(0,F) → appears as a **horizontal band** (constant value/zero).
  3. **Time masking:** mask **t consecutive time steps** [t₀, t₀+t), t ~ U(0,T) (bounded, e.g. ≤ a fraction of utterance) → a **vertical band**.
  * *Picture:* in a SpecAugment'ed spectrogram you see **solid horizontal and/or vertical rectangles of blank/mean value** across the whole width/height; speech structure around is intact; time warp slightly stretches/compresses regions. In wav2vec2 fine-tuning a **modified SpecAugment is applied in latent space** to prevent early overfitting.
* **Key sentence:** "Cheap, remarkably effective, no extra data; like dropout for spectrograms."

## 12.12 Evaluation: WER, PER 🔴🧮 `[P: p.94–95 (old numbering)]`
* **Word Error Rate:** **WER = (S + D + I) / N** — substitutions + deletions + insertions (from the **word-level Levenshtein alignment** between hypothesis and reference) ÷ **number of reference words**. **Lower is better; can exceed 100 %** (many insertions). It *is* the edit distance of Ch. 2 on words. **PER (phone error rate):** same on **phoneme** sequences (phonetic studies, low-resource languages).
* 🧮 ref "the cat sat on the mat" (N=6), hyp "the cat sit on mat today": sit (S=1), "the" deleted (D=1), "today" inserted (I=1) → WER = 3/6 = **50 %**.
* **Limitations (exercise):** all errors weigh equally — "cancel" vs "continue" is 1/4 WER but opposite meaning; insensitive to semantics → use BLEU, embedding-based similarity, task-specific metrics. Other metrics: **RTF** (real-time factor = processing time / audio time), latency.
* Normalise text (case, punctuation, numbers) before scoring — large effect (Whisper).

## 12.13 Deep learning enters ASR: hybrid DNN-HMM, TDNN, Deep Speech 🟠 `[P: TDNN, DeepSpeech "just know"]`
* **Hybrid DNN-HMM (2012→):** replace the **GMM** (emission model) by a **neural network** predicting HMM-state posteriors; still needs **forced alignments, HMM, lexicon, LM** scaffolding. Dominant AM: **TDNN** (Time-Delay NN, Peddinti 2015): feed-forward net with **time-delayed connections ≈ 1-D convolution over time**, layers widen context (e.g. {−2…+2}, then {−3,+3}…) → effective, fast, parallelisable.
* **Deep Speech (Baidu, Hannun 2014) — CTC exemplar:** input **spectrogram (80 linearly spaced bins, 20 ms frame, 10 ms shift)** → **3 non-recurrent feed-forward layers** with context frames → **one bidirectional RNN layer** → feed-forward → **softmax over characters (+blank)** → **CTC loss**; trained on lots of data **with heavy augmentation (noise, Lombard effect)**; **no phonemes, no lexicon, no forced alignment**; decoded with an external **n-gram LM**.
* **Deep Speech 2 (2016):** same recipe **scaled**: English **and Mandarin**, stacked **2-D convolutions + GRU/bidirectional RNN layers**, **BatchNorm**, **SortaGrad** (curriculum: shortest utterances first in the first epoch), batched GPU decoding; **look-ahead convolution** to make a uni-directional (streamable) model — shows the **future-context vs latency tension** solved later by RNN-T. Lesson: **CTC + enough data + compute beats the hand-built HMM-GMM pipeline.**

## 12.14 Listen-Attend-Spell (LAS), RNN-T, Conformer, streaming 🔴
### LAS (Chan et al., 2016) — AED exemplar `[F-adjacent: "Listen → Attend → Spell → 'hello world'"]`
* **Listener (encoder):** **pyramidal bidirectional LSTM (pBLSTM)** over **40-d log-mel** features; each layer **concatenates the outputs of two consecutive time steps** → **time resolution ÷2 per layer, ÷8 with 3 layers** (shortens the long audio sequence so attention works).
* **Attend:** **additive (Bahdanau) attention** between decoder state and encoder outputs → context vector.
* **Speller (decoder):** **2-layer LSTM**, outputs **characters** autoregressively: **P(y_i | x, y_<i)**; training: maximise **Σ log P(y_i | x, y*_<i)** (teacher forcing).
* **Decoding:** **beam search** (greedy during training; beam size is a hyper-parameter, best ≈ 30), **LM rescoring** with weight λ and **length normalisation**.
* **Property:** no conditional-independence assumption, **strong implicit LM**, but **needs the whole utterance ⇒ not natively streaming**.
### RNN-T (Graves 2012) 🟠
**Encoder** (audio → acoustic states) + **prediction network** (previous non-blank tokens → LM state) + **joint network** (fuses both → distribution over tokens + blank). **Decoding = monotonic walk on a (time × tokens) lattice:** **blank → move right (advance one frame)**; **token → move up (emit a symbol, stay on the frame)** → **several tokens per frame possible** (unlike CTC). Training sums all paths (forward–backward as CTC). **Streaming by design, low latency, on-device** (Google first all-neural on-device ASR 2019; NVIDIA Parakeet/Canary).
### Conformer (Gulati 2020) — the modern encoder 🟠
**Conv-augmented Transformer:** block = **½ FFN → multi-head self-attention (global context) → convolution module (local detail: formant transitions, onsets) → ½ FFN ("macaron")** + LayerNorm. Can be trained with CTC, AED or RNN-T.
### Streaming & latency 🟠
Offline = after the full utterance (max context/accuracy); **streaming = emit incrementally** (low latency, slightly lower accuracy). AED can't stream (attention over all frames); CTC & RNN-T are **frame-synchronous**. Full-attention encoders become streamable via **chunked/look-ahead attention**. Engineers tune **RTF and latency**, not just WER. Trade-off: more future context ⇒ better accuracy, worse latency.

## 12.15 wav2vec 2.0 🔴 `[P-note: wav2vec2 important; H]` (Baevski et al., 2020)
**Self-supervised representation learning for speech.** Pretext task = BERT-like **masked prediction with a contrastive loss**; then **fine-tune with a tiny labelled set + CTC**.
* **Pipeline:** **raw waveform → multi-layer 1-D CNN feature encoder** (7 blocks, 512 channels, strides (5,2,2,2,2,2,2), kernels (10,3,3,3,3,2,2) → **49 Hz output = 20 ms stride, 25 ms receptive field**) → latent vectors **z_t** →
  (a) **quantisation module** (product quantisation with Gumbel-softmax over **codebooks**: G groups × V entries) → discrete targets **q_t**; (b) **masking** of the (un-quantised) latent sequence → **Transformer** (Base 12 layers/768-d; Large 24 layers/1024-d) → **contextualised representations c_t**.
* **Masking:** sample start positions with **p ≈ 0.065** and mask **M = 10 consecutive frames** (spans may overlap) → **≈ 49 % of time steps masked, avg span ≈ 300 ms**. 🔴 **Compare BERT: 15 % of tokens.** **Why far more in audio?** **Neighbouring frames overlap and share information (25 ms windows at 20 ms stride, smooth signals) — a single masked frame is trivially predicted by interpolation, so you must mask long spans** (your note: *"hard to predict (as overlapping) sharing information — 49 %"*).
* **Loss = contrastive + diversity:**
  * **Contrastive:** at masked step t, identify the true quantised target **q_t among K distractors (negatives from other masked positions of the same utterance)**: L_m = −log [ exp(sim(c_t,q_t)/κ) / Σ_{q̃∈Q_t} exp(sim(c_t,q̃)/κ) ], sim = **cosine similarity**, κ temperature.
  * **Diversity loss** (weight α ≈ 0.1): encourages **uniform use of all codebook entries** (maximise entropy of the averaged softmax over entries) → avoids **codebook collapse**.
  * **L = L_contrastive + α·L_diversity.** Masked prediction ≈ BERT for audio.
* **Fine-tuning for ASR:** add a **single linear projection** onto the character/vocab and train with **CTC** at a **low learning rate**, **freeze the CNN encoder**, use a latent-space SpecAugment; decode with a wav2letter beam-search decoder + 4-gram/Transformer LM (any decoder can be plugged in).
* **Data:** unlabeled **LibriSpeech 960 h (LS-960)** or **LibriVox (LV-60k, 53.2 k h)**; labelled subsets (10 min, 1 h, 10 h, 100 h, 960 h); **TIMIT** for phone recognition; **English** models; **cross-lingual XLSR/XLS-R** (53+ languages) as multilingual versions; Base vs Large. *(Your note: "what was it trained on? mostly English".)*
* **Results (abstract):** with **only 10 minutes of labelled data** + 53 k h unlabelled → **4.8/8.2 WER** (test-clean/other; the arXiv v1 abstract reported 5.2/8.6 — numbers differ by paper version); with all 960 h labelled → **1.8/3.3** (SOTA at the time) — i.e. **a fraction of the labelled data** needed.
* **Beyond ASR:** speaker recognition/verification, language ID, **emotion recognition**, **stuttering/dysfluency detection**, **Alzheimer's/cognitive impairment** detection (the prof's own research).
* **Predecessors:** wav2vec (CNN, contrastive future prediction), vq-wav2vec (discretise → BERT on tokens).

### 12.16 The SSL family 🟡
* **wav2vec 2.0** = contrastive task on quantised latents. **HuBERT (2021):** **masked prediction of k-means cluster IDs** (offline pseudo-labels, **iteratively re-clustered** with better features) — "BERT for audio". **WavLM (2022):** HuBERT-style masked prediction + **denoising** (mixed overlapping speech/noise) + speaker-aware objectives → great for **diarization, speaker ID, separation** (full-stack). **Key insight:** the encoder is general-purpose; the **pretext task** biases what is learned; all fine-tune with a thin CTC/RNN-T head.
* **Self-supervised vs self-training:** SSL learns representations from a pretext task; self-training pseudo-labels with a supervised model and retrains.

## 12.17 Whisper 🔴 `[P-notes: "Whisper"; asked in everyday-use context]` (Radford et al., 2022)
* **"Robust Speech Recognition via Large-Scale Weak Supervision":** **680 000 hours** of **weakly supervised** (web audio + existing, noisy transcripts, filtered with heuristics) **multilingual & multitask** data.
* **Architecture:** a plain **encoder–decoder Transformer** (AED): input **16 kHz → 80-channel log-mel spectrogram (25 ms window, 10 ms hop), 30-second chunks**, normalised to [−1,1] ~zero-mean → small **conv stem** → Transformer **encoder**; **decoder = audio-conditional language model** predicting text tokens (**GPT-2 byte-level BPE** tokenizer). **Sizes:** tiny (4 layers/384, 39 M), base (6/512, 74 M), small (12/768, 244 M), medium (24/1024, 769 M), large (32/1280, 1550 M).
* **Multitask format as a token sequence to the decoder** (one model, many tasks): `<|startoftranscript|>` → **language token** (language ID) → `<|transcribe|>` or `<|translate|>` (to English) → `<|notimestamps|>` or timestamp tokens (**phrase-level timestamps**) → text tokens → `<|endoftext|>`; `<|nospeech|>` for silence (VAD-like); optionally previous-segment text as context. Replaces separate VAD / diarization / inverse-text-normalisation components. Loss masked on the previous-context text only.
* **Lesson:** **scale + weak supervision beats clever pipelines**; strong **zero-shot robustness** to accents, noise, technical language **without fine-tuning on the benchmark** (generalises better than LibriSpeech-trained models, which beat it on LibriSpeech itself).
* **Weaknesses:** **hallucination** (decoder invents text, esp. in silence/noise), **not streaming** natively (30 s chunks; streaming variants exist), no diarization, long-form via sliding windows, error rate varies by language/data amount.
* **vs wav2vec 2.0:** wav2vec2 = self-supervised on *unlabeled* audio + small labelled set + CTC head (needs fine-tuning); Whisper = fully **supervised** on huge weak labels, AED, ready to use, multilingual/multitask.

## 12.18 Speech meets LLMs 🟠
**Speech-LLM:** **speech encoder** (often frozen Whisper/Conformer/HuBERT) → small trainable **adapter/projector** (maps audio embeddings into the LLM's token-embedding space = "soft prompt") → **pretrained LLM** (frozen or **LoRA-tuned**) → text. Train on (audio, instruction, text) triples. **Unlocks:** instruction-following ASR ("transcribe and fix grammar", "translate to German"), spoken QA/summarisation, **in-context biasing** (paste a glossary of names), one model for many tasks. **Systems:** Qwen-Audio/Qwen2-Audio, SALMONN (open); GPT-4o/Gemini (native audio). **Challenges:** streaming/latency (big models), **hallucination** (plausible-but-wrong words), **evaluation beyond WER**.

## 12.19 Other topics & research directions (2025+) 🟡
Speaker diarization/recognition (x-vectors, ECAPA-TDNN), TTS, paralinguistics, AST (Audio Spectrogram Transformer), foundation models (SeamlessM4T, USM). Research slides: **Speech-LLMs, massively multilingual ASR (1 600+ languages), streaming/low-latency ASR (unified streaming & non-streaming Zipformer; CarelessWhisper), inclusive/robust ASR (dysarthric speech, accents), efficient adaptation (LoRA experts, mixture of LoRA experts, multi-accent)**. NLP: agentic NLP, RAG/grounding, long-context models, multilingual/global NLP, trustworthy NLP (hallucination, bias, evaluation). Toolkits: **Kaldi, Hugging Face, ESPnet, SpeechBrain**. Projects from the prof: ENOM, Emotion Carriers, DIAS dialect recognition, Verbmobil/IARPA Babel history.

*Exercise facts (12):* blank separates doubled letters; greedy vs beam; **shallow fusion** score = AM + λ·LM; WER ignores meaning; CTC vs autoregressive (Whisper conditions on previous tokens, can output punctuation/timestamps/language ID); **end-to-end vs classical:** classical = interpretable, modular, works with small data, needs hand-engineered features; end-to-end = simple, exploits massive (even unlabeled) data, SOTA, but data-hungry and harder to debug.

---

# APPENDIX

## A.1 Situation → concept map (the way the prof asks) 🔴
| Situation he may give you | Concept to name first | Then be ready to deep-dive |
|---|---|---|
| Compare two signals/recordings that differ in speed or length | **DTW** | recurrence, cost matrix, path constraints, 1-NN, Sakoe-Chiba, complexity |
| Classify time series (sensor, gesture, word) with a baseline | **1-NN DTW** | vs LSTM/Transformer, why parameter-free baseline |
| Correct typos / find nearest dictionary word | **Edit distance + LM** | Levenshtein table, weighted/keyboard, bigram context |
| Which key was pressed on a phone from audio | **DTMF: STFT + 2 frequencies**, DP/Viterbi for noise | frequency table, Nyquist, window resolution |
| Align a transcript with audio / get word timestamps | **Forced alignment (Viterbi)** / CTC alignment | Viterbi matrix, why used for HMM training |
| Hidden state sequence from noisy observations | **HMM + Viterbi** | transition/emission, forward vs Viterbi, Baum-Welch |
| Predict next word / score a sentence | **n-gram LM → neural LM** | MLE, smoothing, perplexity, why LLMs |
| Compare language models | **Perplexity** | definition, branching factor, same test set |
| Find similar documents / search | **TF-IDF + cosine** (→ embeddings + vector DB) | IDF intuition, cosine vs Euclid |
| Extract emails/links/IDs from text | **Regex (not an LLM)** | precision/recall, groups, lookahead |
| Words with different forms (run/running/ran) | **Stemming vs lemmatisation** | examples, issues |
| Represent words so similar words are close | **Word2Vec / embeddings** | skip-gram, negative sampling, static vs contextual |
| Tokenise text for an LLM / rare words | **BPE / WordPiece** | do merges by hand, vocab size |
| Translate / long inputs lose information | **Attention (seq2seq)** → **Transformer** | Q,K,V numeric, multi-head, positional enc. |
| Classify text / NER / sentence embeddings | **BERT (encoder-only)** | MLM 15 %, [CLS], fine-tuning |
| Generate text/chat/code | **GPT/LLaMA (decoder-only)** | causal mask, SFT, RLHF, sampling |
| LLM lacks recent/private knowledge, hallucinates | **RAG (+tools/agents)** | pipeline components, chunking, vector DB, vs fine-tuning |
| Adapt a big LLM cheaply on one GPU | **LoRA / QLoRA** | ΔW=BA, where to put it, params count, merge |
| Model doesn't fit in GPU memory | **Quantization** (+ smaller model, GQA, offload) | bytes/param calc, KV-cache, accuracy trade-off |
| Large capacity at modest per-token compute | **MoE** | router, load balancing, total vs active params |
| LLM must call APIs / multi-step tasks | **Agent (ReAct, tool calling) + MCP** | stop-and-parse, chat templates, security |
| Show me what this sound looks like | **Spectrogram** | axes, wide/narrow band, formants, harmonics (A.2) |
| Turn audio into features for ML | **log-mel / MFCC** | frames, mel scale, DCT, deltas |
| Transcribe speech | **ASR: P(W|X)∝P(X|W)P(W)** | HMM-GMM → CTC/AED/RNN-T, WER |
| Train ASR without frame alignments | **CTC** | blank, collapse, forward algorithm |
| Real-time captions on a phone | **RNN-T / CTC streaming (Conformer)** | latency/RTF, why AED can't |
| Little labelled speech data / new language | **wav2vec 2.0 SSL + CTC fine-tune** (or Whisper) | masking, contrastive loss, quantisation |
| ASR fails in noise/accents/reverb | **Data augmentation (SpecAugment, noise, RIR, speed)** | 10 %, time/freq masks |
| Multilingual robust transcription out-of-the-box | **Whisper** | 680 k h, multitask tokens, hallucination |
| Measure ASR quality | **WER** | formula, example, limits |

## A.2 How to read a spectrogram (oral-exam recipe) 🔴🔴 `[F][H]`
**Step 0 — Orientation (say it first):** "x = time (s), y = frequency (Hz, 0–8 kHz for 16 kHz audio), colour = energy in dB (darker/brighter = louder). I look at (1) the time structure, (2) horizontal structure (frequency), (3) whether it's wide- or narrow-band, (4) whether it's speech/music/tone/noise, (5) any artefacts."

**Step 1 — Is there signal? Segment by time:** vertical gaps with low energy = **silence/pauses/stop closures**; dense blocks = voiced segments; short vertical lines = **bursts (plosives) / clicks (impulsive)**.
**Step 2 — Pattern atlas:**
| What you see | Interpretation |
|---|---|
| **Horizontal dark bands (broad)**, moving slowly | **formants** of vowels/voiced sounds (F1~300–800 Hz, F2~800–2500 Hz…) — **moving formants = diphthongs/glides/coarticulation** |
| **Evenly spaced horizontal fine lines** (narrowband) | **harmonics** of F0; spacing = F0 (85–255 Hz); **rising/falling slope = intonation/pitch contour** |
| **Vertical striations** (wideband) | **glottal pulses** (pitch periods) |
| **High-frequency noise blob (4–8 kHz), no harmonics** | **/s/** (strong, high); **/ʃ/ "sh"** lower (~2–3 kHz+); **/f, θ/** weak, spread |
| **Silence gap → vertical burst → noise** | **plosive** (closure, release burst, aspiration) |
| **Low-frequency energy only, weak above** | **nasals** (murmur ~250 Hz, antiformants) or low-pass (telephone) |
| **Sharp cut-off at 4 kHz / banded** | **telephone-bandwidth (8 kHz) or low sampling rate / aliasing / MP3** |
| **Two stable horizontal lines at once, in short bursts with gaps** | **DTMF** (697–941 Hz + 1209–1633 Hz) |
| **Single horizontal line + harmonics, constant** | **whistle / pure tone / sine sweep (chirp = diagonal)** |
| **Full-height vertical line** | **click / clap (impulsive)** |
| **Uniform smear across all frequencies** | **white/broadband noise** (wind, waterfall) |
| **Solid horizontal and/or vertical rectangles of constant colour** | **SpecAugment**: **frequency masks (horizontal)** and **time masks (vertical)**; slight local stretch = **time warping** |
| **Evenly repeated vertical lines** | rhythmic percussion, clapping, a ticking clock |
| **Echo-like smear after each event** | **reverberation** |
| **y-axis non-linear (more resolution at bottom)** | **mel (or log) spectrogram** — check axis labels |
| **Very blocky/low-res along time** | long window = narrowband (good frequency, poor time) |

**Step 3 — Quantify (impress):** estimate F0 from harmonic spacing; read F1/F2 → guess vowel (low F1+high F2 = /i/, high F1 = /a/, low F1+low F2 = /u/); count syllables/words by energy blobs; estimate duration; state sampling-rate limit (top of axis = f_s/2).
**Step 4 — Follow-ups to be ready for:** wide vs narrow band & window lengths (short ~5 ms vs ≥25 ms; uncertainty principle) → how it's computed (frames, window function, overlap, FFT, dB) → mel scale & why → MFCC steps → SpecAugment (time/frequency masking: what & why & how much) → use in ASR (log-mel 80 bins, 25/10 ms) → "if you had four spectrograms, which is speech/noise/…?".
🗣️ **Template:** *"This is a (narrow/wide)-band spectrogram of … The harmonics are visible as horizontal lines spaced ~120 Hz apart → male voice, F0 ≈ 120 Hz, and the lines rise at the end → rising intonation (a question). Dark bands around 300 Hz and 2 kHz are F1/F2 → vowel /i/. The broad noise above 4 kHz at 1.2 s is a fricative /s/. The silence followed by a vertical burst at 0.8 s is a plosive. I also see two horizontal rectangles of uniform colour — that's frequency masking from SpecAugment."*

## A.3 DP / algorithmic situation playbook ("solve karna pada") 🔴 `[P][F][H]`
**Framework for any DP question:** (1) define the **sub-problem** (what does cell (i,j) mean?) → (2) **base cases** → (3) **recurrence** (look at the 2–3 predecessors; choose min/max/sum) → (4) **fill order** → (5) **answer cell** → (6) **backtrace** → (7) **complexity** (time/space; linear-space trick). Then say *why* DP applies (overlapping sub-problems + optimal substructure).

* **S1 — Autocorrect/spell-check:** sub-problem D(i,j)=edit distance of prefixes; recurrence (§2.4); candidates within distance ≤2, rank by LM probability; weight substitutions by keyboard distance.
* **S2 — Compare two utterances of the same word spoken at different speeds:** DTW (§3).
* **S3 — Decode a noisy DTMF/key sequence:** states = {12 keys + pause}; per-frame emission cost = distance of the frame's spectrum to the key prototype; transition: stay or move to another state (maybe constrained); Viterbi/DTW-style DP over frames; answer = min-cost path, collapse repeats, drop pauses.
* **S4 — Parking lot 🔴 (your handwritten question):** *"Determine what time of day … people park & go … cars [1 2 3 4 5 6 7 8 9] … 60 s / 24 …→ sequence classifier; baseline system [DTW]"* (my reading: you get a **time series of car counts** (e.g. sampled every minute or hourly for 24 h); the task is to **classify the day type/time-of-day pattern**).
  * 🗣️ **Answer:** "This is **sequence classification** on a time series that has the same *shape* on different days but shifted/stretched (rush hour starts earlier/later). **Baseline: 1-NN DTW** — keep one or a few reference profiles per class (weekday, weekend, event day…) — z-normalise — compute DTW distance of the unknown day to each template — choose the nearest class. DTW tolerates timing shifts, needs no training and is hard to beat as a baseline. **Use a Sakoe-Chiba band** so that a morning peak can't be matched to an evening peak (keeps time-of-day meaning). If the question is *'what time of day is this snippet?'* use **subsequence DTW** (free start/end) against the daily template and read off the position. If there's lots of labelled data: 1-D CNN/LSTM/Transformer or an **HMM with states {empty, filling, full, emptying}** and Viterbi; compare against the DTW baseline."*
* **S5 — Align a transcript to audio:** forced alignment: tokens × frames Viterbi matrix (§12.8).
* **S6 — POS-tag a sentence:** HMM (tags = states, words = observations) + Viterbi (§4.4).
* **S7 — Generic DP warm-ups (in case of a "textbook-style" twist):** *Coin change* (min coins: D(v)=1+min D(v−c)); *longest common subsequence* (same table as edit distance with match/skip); *knapsack*; *shortest path in a DAG*; *grid paths*. Same recipe.

## A.4 Formula sheet (write these 5 times) 🔴
```
Levenshtein   D(i,j)=min(D(i-1,j)+1, D(i,j-1)+1, D(i-1,j-1)+[x_i≠y_j])
DTW           D(i,j)=c(x_i,y_j)+min(D(i-1,j), D(i,j-1), D(i-1,j-1)),  D(0,0)=0, borders ∞
Viterbi       φ_t(j)=max_i[φ_{t-1}(i)·a_ij]·b_j(o_t) ;  ψ = argmax ;  O(T·S²)
Forward(HMM)  α_t(j)=Σ_i α_{t-1}(i)·a_ij·b_j(o_t)
Bigram MLE    P(w_i|w_{i-1}) = c(w_{i-1}w_i)/c(w_{i-1})
Add-k         P = (c(w_{i-1}w_i)+k)/(c(w_{i-1})+k·V)
Interpolation P̂ = λ1 P(w|w-2 w-1)+λ2 P(w|w-1)+λ3 P(w), Σλ=1
Perplexity    PP = P(w1..wN)^(-1/N) = exp(−(1/N) Σ ln P(w_i|ctx))
TF-IDF        tf-idf(t,d)=tf(t,d)·log(N/df(t)) ;  cos(a,b)=a·b/(|a||b|)
Word2Vec NS   log σ(v'_O·v_I) + Σ_{k} log σ(−v'_{w_k}·v_I)
Attention     softmax(QKᵀ/√d_k)·V ;  MultiHead = Concat(head_i)·W_O
Pos. enc.     PE(pos,2i)=sin(pos/10000^{2i/d}), PE(pos,2i+1)=cos(·)
LoRA          W = W0 + (α/r)·B·A ,  B∈R^{d×r}, A∈R^{r×k},  params r(d+k)
Memory        GB ≈ P·(Q/8 bytes)·1.2 ;  KV = 2·L·n_kv·d_head·seq·batch·bytes
Training mem  ≈ 16–20 bytes/param (BF16 w + grad + 12 B Adam fp32 states)
Nyquist       f_s ≥ 2·f_max ;  Δf = f_s/N ;  tube: F_n=(2n−1)c/(4L)
ASR           Ŵ = argmax P(X|W)P(W) ;  WER=(S+D+I)/N
CTC           P(Y|X)=Σ_{π∈B⁻¹(Y)} Π_t p_t(π_t) ; loss=−log P ; α recursion (3 cases) ; P=α_T(S)+α_T(S−1)
w2v2 loss     L = L_contrastive(cos-sim/κ, K distractors) + α·L_diversity
```

## A.5 Memory drills 🧮 (do these until automatic)
1. **7 B @ FP16:** 7e9·2 B = **14 GB** (13.0 GiB); ×1.2 = 16.8 GB (15.6 GiB). Fits a 24 GB GPU, not 16 GB with overhead. **@ INT4:** 3.5 GB (4.2 with overhead).
2. **4 B @ FP32 on 16 GB:** 16 GB weights alone (14.9 GiB); ×1.2 = 19.2 GB → **no**. FP16 → 8 GB(9.6) **yes**.
3. **70 B @ FP16:** 140 GB (≥ 2 × 80 GB GPUs); @ INT4: 35 GB (fits one 48 GB card).
4. **Training 7 B full FT with Adam (mixed prec.):** 16–20 B/param = **112–140 GB** → not on a single 96 GB GPU; **LoRA/QLoRA yes**.
5. **LoRA on 7 B** (r=8 on Q,V in 32 layers, d=4096): per matrix 2·4096·8=65 536 → 64 matrices ≈ 4.2 M params ≈ **0.06 %** of 7 B.
6. **KV-cache** LLaMA-2-7B FP16, 4 k ctx, batch 1: 2·32·4096·4096·2 B ≈ **2.1 GB**; 32 k ctx ≈ **17 GB**.
7. **Mixtral 8×7B:** 47 B in VRAM (INT4 ≈ 23.5 GB; FP16 ≈ 94 GB), compute like ~13 B.
8. **GB vs GiB:** 1 GB = 10⁹ B; 1 GiB = 1024³ B = 1.074·10⁹ B → state which (the prof's note uses 1024³).

## A.6 "Everyday life / work" practical questions (your notes: "he will ask what we use at work") 🟠
* **Which LLM would you use for coding?** Compare **open-weights vs API**, **size vs hardware** (memory calc!), **license/privacy** (on-prem), **context length**, **quantised local runs (Ollama, 4-bit)**, **MoE** models (total vs active params, e.g. coder models in the Qwen family), RAG over your codebase, agents with tools (run tests), cost/latency. Evaluate on *your* tasks (benchmarks ≠ your data).
* **What training data / how was X trained?** pre-training on web-scale text (GPT-3 CommonCrawl/WebText/Wikipedia/Books; LLaMA only public data 1.4–2 T tokens) → SFT → RLHF; Whisper 680 k h weak labels; wav2vec2 LibriSpeech/LibriVox unlabeled.
* **What is RL?** agent–environment–reward–policy; RLHF (reward model from human preferences + PPO); R1-Zero: RL with verifiable rewards (accuracy + format).
* **Important papers (one-liners):** *Attention Is All You Need* (2017, Transformer); *BERT* (2018, MLM); *GPT-1…4*; *Word2Vec* (2013); *Bahdanau* (2015, additive attention); *CTC* (Graves 2006); *Deep Speech 1/2* (2014/16); *LAS* (2016); *SpecAugment* (2019); *wav2vec 2.0* (2020); *Conformer* (2020); *LoRA* (2021); *Whisper* (2022); *LLaMA* (2023); *Mixtral/Switch* (MoE); *DeepSeek-R1* (2025); *Scaling laws* (Kaplan 2020; Chinchilla 2022).
* **Hallucination in ASR?** Whisper decoder hallucinates in silence/noise; Speech-LLMs too; mitigation: VAD, constrained decoding, confidence thresholds, human-in-the-loop.
* **ASR for a call centre (8 kHz)?** fine-tune/augment with telephone-band simulation; resample correctly; domain LM/biasing; streaming RNN-T/CTC; WER + task metrics.

## A.7 Mock oral exam (practise out loud, 30 min) 🔴
**Mock 1 (sequences):** "I have recordings of the same spoken digits by different speakers, some slow, some fast — compare them." → DTW → *derive recurrence, fill table for `3,2,4,2,2` vs `2,3,4,3` (4)*, why not Euclidean, Sakoe-Chiba, 1-NN, complexity → *"How does this relate to edit distance? To Viterbi?"* → HMM, Viterbi example → *"How is this used in ASR?"* → forced alignment, CTC.
**Mock 2 (LLM):** "Your company wants a chatbot over internal PDFs, GPU has 24 GB." → RAG components → embeddings/vector DB → chunking → *"which model fits?"* → memory calc 7 B @ FP16/INT4 → quantization → *"fine-tune on your style?"* → LoRA (ΔW=BA, where) → *"how does the underlying architecture work?"* → Transformer, scaled dot-product numeric, causal mask → decoder-only vs BERT → BPE merges `(4 ah),(10 ha),(3 aha)`.
**Mock 3 (speech):** shows a spectrogram → read it (A.2) → wide vs narrow band → how computed → mel/MFCC → "build an ASR" → P(W|X)=P(X|W)P(W) → HMM-GMM vs CTC vs AED vs RNN-T → CTC loss, blank, forward algorithm → data augmentation (SpecAugment, 10 %) → wav2vec 2.0 (mask 49 % vs BERT 15 %) → Whisper.
**Mock 4 (language):** "What is a language model?" → n-gram → MLE, smoothing, perplexity → Markov example (0.34) → static vs contextual embeddings → Word2Vec skip-gram + negative sampling → attention.

### 60-second flash cards (cover the right side)
| Q | A |
|---|---|
| Hamming vs Levenshtein? | Hamming = substitutions only, equal length; Levenshtein = ins/del/sub, DP O(nm); edit ≤ Hamming |
| DTW constraints? | boundary, monotonicity, step size (1,0),(0,1),(1,1) |
| DTW(3,2,4,2,2 ; 2,3,4,3)? | **4** |
| Why is DTW a good baseline? | parameter-free, speed-invariant, 1-NN, hard to beat |
| Viterbi complexity? | O(T·S²) time, O(T·S) memory |
| Forward vs Viterbi? | sum vs max |
| MLE of bigram? | count(w₁w₂)/count(w₁) |
| What does perplexity measure? | inverse test-set probability per word = avg branching factor; lower better |
| Why smoothing? | unseen n-grams → P=0 → PP=∞ |
| Add-k vs interpolation? | add-k shifts mass uniformly; interpolation mixes orders with λ (dev-set) |
| IDF intuition? | rare terms are more discriminative; log(N/df) |
| Stem vs lemma? | rules → crude stem (fli); dictionary+POS → correct lemma |
| What is NER? | label spans as PER/ORG/LOC/DATE; sequence labelling (CRF/BiLSTM/BERT) |
| One-hot problem? | high-dim, no similarity, no context |
| Skip-gram + NS? | predict context from target; k random negatives; binary logistic; dot product |
| Why √d_k? | variance of q·k = d_k → softmax saturation → vanishing gradients |
| Why positional encoding? | attention is order-agnostic |
| Why multi-head? | multiple subspaces/relations |
| Causal mask where? | decoder self-attention only |
| BERT vs GPT? | encoder/MLM/bidirectional vs decoder/next-token/causal |
| BERT masking? | 15 % of tokens (80/10/10) |
| LLaMA changes? | RMSNorm pre-norm, SwiGLU, RoPE, GQA, BPE |
| GQA purpose? | smaller KV-cache, faster inference |
| MoE idea? | sparse FFN experts + router; capacity ↑ with FLOPs ≈ const; all params in VRAM |
| LoRA formula? | W₀ + (α/r)BA, B zero-init, only A,B trained |
| QLoRA? | 4-bit frozen base + LoRA |
| RAG components? | loader, chunker, embedder, vector DB, retriever (+reranker), prompt, LLM |
| RAG vs FT? | facts/updates/citations vs style/behaviour/latency |
| Quantization? | lower-precision weights (fp32→int8/4): memory & speed ↓, accuracy ↓ |
| 7 B FP16 memory? | 14 GB (+20 %) |
| KV-cache formula? | 2·L·n_kv·d_head·seq·batch·bytes |
| ReAct? | thought–action–observation loop |
| Stop and parse? | LLM stops after emitting action; parser executes tool |
| MCP? | open protocol: host–client–server; tools/resources/prompts; JSON-RPC over stdio/HTTP |
| What is sound? | longitudinal pressure waves (vibrations) |
| Nyquist? | f_s ≥ 2 f_max, else aliasing |
| Formant vs F0? | tract resonance (vowel) vs vocal-fold rate (pitch) |
| Wideband vs narrowband? | short window: time res, formants/pulses; long window: freq res, harmonics |
| Mel scale? | linear <1 kHz, log above; ear-like |
| MFCC steps? | frames→FFT→mel→log→DCT→13 coeffs (+Δ,ΔΔ) |
| Fundamental ASR equation? | argmax P(X\|W)P(W) |
| Forced alignment? | align known transcript to audio with Viterbi |
| CTC? | blank + collapse; loss = −log Σ over alignments; forward algorithm DP |
| CTC limitation? | conditional independence → no internal LM |
| AED vs RNN-T? | attention, offline, autoregressive vs lattice+blank, streaming |
| WER? | (S+D+I)/N, word-level Levenshtein |
| SpecAugment? | time warp + freq mask + time mask on log-mel |
| Augmentation amount? | ≈10 % |
| wav2vec 2.0 masking? | 49 % frames (spans of 10) vs BERT 15 % |
| wav2vec2 loss? | contrastive + diversity |
| Whisper? | enc-dec Transformer, 680 k h weak supervision, multitask tokens |
| Speech-LLM? | encoder + adapter + LLM |

## A.8 Study plan 🔴
**If you have 5 days:** D1 Ch2–3 (DP/DTW/DTMF by hand ×3) + Ch4 (Viterbi, n-gram numerics) · D2 Ch8 (attention numerics, Transformer, embeddings) + Ch9.1–9.7 (BERT/GPT/BPE/LLaMA) · D3 Ch9.8–9.16 (LoRA, MoE, quantization & memory drills, RAG, knowledge-cutoff answers) + Ch10 · D4 Ch11 + A.2 (read 10 spectrograms from exercise 11) + Ch12.1–12.12 (equation, forced alignment, CTC, WER, augmentation) · D5 Ch12.13–12.19 (paradigms, wav2vec2, Whisper) + Ch1/5/7 gap-fillers + **two full out-loud mocks (A.7)**.
**If you have 1 day:** DTW+Levenshtein numerics → Viterbi → scaled dot-product numerics → BERT vs GPT table → BPE example → LoRA/quantization/memory/RAG → spectrogram atlas (A.2) → ASR equation + CTC + SpecAugment + wav2vec2/Whisper one-liners → flash cards.
**Hands-on refresh (repo):** open `exercises/03_dtw_solution.ipynb`, `02_edit_distance_solution.ipynb`, `07_attention_solution.ipynb`, `11_speech_basics_solution.ipynb` (spectrogram plots!), `12_asr_solution.ipynb` (CTC greedy vs beam), `09_llm_prompting_rag_solution.ipynb`, `04_dtmf_exercise.ipynb`, `12_viterbi_algorithm.ipynb` — their **"Reflection answers"** are the instructor's model answers (many folded into this guide).

## A.9 Last-minute checklist ✅
- [ ] I can fill a DTW table and a Levenshtein table **on paper in <3 min** and state complexity.
- [ ] I can do **Viterbi** on a 2-state, 3-observation HMM.
- [ ] I can compute **scaled dot-product attention** for 2–3 tokens and explain √d_k, masks, multi-head, positional encoding.
- [ ] I can explain **BERT vs GPT vs encoder–decoder** and give examples; I know the **5 LLaMA changes**.
- [ ] I can run **BPE merges** (incl. `(4 ah),(10 ha),(3 aha)`).
- [ ] I can explain **LoRA** (formula, where, why) and **quantization**, and **do the memory calculation** (7 B / 4 B / 70 B; weights vs training vs KV-cache).
- [ ] I can draw a **RAG** pipeline and answer the **knowledge-cutoff** question.
- [ ] I can **read a spectrogram** (wide/narrow, formants, harmonics, SpecAugment masks) and explain **mel/MFCC**.
- [ ] I can state **P(W|X)∝P(X|W)P(W)**, explain **forced alignment**, **CTC (blank, collapse, forward algorithm, "value")**, **WER**, **SpecAugment**, **wav2vec 2.0 (49 % vs 15 %)**, **Whisper**.
- [ ] I can explain **DTMF** (two tones, table, STFT, Nyquist, DP for noise).
- [ ] If I don't know something: **say so immediately** and let the prof move on.

*Good luck — go for the 1.0!*
