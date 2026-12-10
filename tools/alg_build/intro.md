---
title: "SRSL – All Exam Algorithms: What / How / Why + 5 solved examples each"
---

# How to use this book

Every algorithm that can be asked in the oral exam has the same layout:

1. **🧠 What** is it? (plain-language idea)
2. **⚙️ How** does it work? (numbered steps)
3. **❓ Why** do we use it / why does it work?
4. **📐 Key formula** and cost
5. **⚠️ Exam traps** (typical mistakes)
6. **Solved examples** — at least **5 per algorithm**, every number computed by a program and cross-checked (✅ Answer line at the end of each example).

**Method for the oral exam:** say the *what* in one sentence, state the *formula*, then solve a small example on paper while talking out loud. Always state units, the base case and the tie-break rule.

## Which algorithm for which exam question?

| If the examiner says… | Use algorithm |
|---|---|
| "Distance between two words / how many edits" | 1 Hamming, 3 Levenshtein, 33 WER |
| "Align two DNA / text sequences" | 4 Needleman–Wunsch |
| "Compare two signals of different speed / length", "3,2,4,2,2 vs 2,3,4,3" | 5 DTW |
| "Solve it with dynamic programming" | 2 DP recipe (+3, 4, 5, 9) |
| "Probability of a sentence / next word" | 6 Markov, 7 n-gram |
| "Most likely hidden states" | 9 Viterbi (forward = total probability) |
| "How does the LLM pick the next token / temperature" | 8 sampling |
| "How does retrieval (RAG) work / rank documents" | 10 TF-IDF, 11 cosine/MMR, 12 chunking, 13 P/R/F1 |
| "Calculate attention", "why √d_k" | 16 attention, 17 positional encoding |
| "Tokenise / BPE (4 ah, 10 ha, 3 aha)" | 18 BPE |
| "Embeddings / how is Word2Vec trained" | 15 Word2Vec, 14 feed-forward |
| "MoE / experts" | 19 |
| "LoRA / how many parameters" | 20 |
| "Quantization / does a 4 B model fit into 16 GB?" | 21, 22 |
| "Sampling rate / Nyquist / spectrogram / formants" | 23, 24, 25 |
| "MFCC / delta features" | 26, 27 |
| "DTMF" | 28 |
| "How does ASR decide / beam search" | 29, 30 |
| "Forced alignment / CTC / blank symbol" | 31, 32 |
| "Word error rate" | 33 |

## Contents

- **Part I – Sequences and dynamic programming:** 1 Hamming · 2 DP recipe · 3 Levenshtein · 4 Needleman–Wunsch · 5 DTW
- **Part II – Probability, language models, retrieval:** 6 Markov · 7 n-grams · 8 sampling · 9 Viterbi/forward · 10 TF-IDF · 11 cosine/MMR · 12 chunking · 13 precision/recall/F1
- **Part III – Neural nets and LLMs:** 14 feed-forward · 15 Word2Vec · 16 attention · 17 positional encoding · 18 BPE · 19 MoE · 20 LoRA · 21 quantization · 22 memory and KV cache
- **Part IV – Speech and ASR:** 23 Nyquist · 24 STFT · 25 tube resonance · 26 mel/MFCC · 27 deltas · 28 DTMF · 29 AM+LM decoding · 30 beam search · 31 forced alignment · 32 CTC · 33 WER

> Verification: all numbers in this book are produced by Python code (`tools/alg_build/`), not by hand. Where the slides use a slightly different convention (e.g. the Needleman–Wunsch slide matrix with boundary symbols, or log base 2 vs. natural logs), the text says so. Always state your convention in the exam.

