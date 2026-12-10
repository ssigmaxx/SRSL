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



# PART I — Sequence algorithms (decks 02 and 03)

These algorithms all fill a table cell by cell. Master the first three and the rest follow.



---

## 1. Hamming distance

*Typical exam form: compute it for two strings; compare with edit distance*

**🧠 What is it?** The number of positions at which two strings of the **same length** have different symbols.

**⚙️ How does it work?**

1. Check that both strings have the same length. If not, the distance is **undefined**.
2. Place the strings above each other.
3. Compare position by position and count every mismatch.

**❓ Why do we use it / why does it work?** It is the simplest distance (used in error-detecting codes). It is an **upper bound** for edit distance: substituting every mismatching letter is one valid way to turn one string into the other, so the best way can never be worse.

**📐 Key formula / cost:** Hamming(x,y) = Σ [xᵢ ≠ yᵢ]; time O(n). Edit distance ≤ Hamming (equal lengths).

**⚠️ Exam traps:** Different lengths → undefined (the lecture code raises `ValueError`). Spaces are characters too. Insertions/deletions shift everything and make Hamming over-count.

### Solved examples

#### Example 1 — Classic textbook pair

**Problem.** Compute the Hamming distance of `karolin` and `kathrin`.

**Solution.**

```
karolin
kathrin
  ^^^  
```
Mismatching positions (1-based): 3, 4, 5 → **3** mismatches.

**✅ Answer: Hamming = 3**

#### Example 2 — Binary words

**Problem.** Compute the Hamming distance of `1011101` and `1001001`.

**Solution.**

```
1011101
1001001
  ^ ^  
```
Mismatching positions (1-based): 3, 5 → **2** mismatches.

**✅ Answer: Hamming = 2**

#### Example 3 — The DNA pair from slide 19

**Problem.** Compute the Hamming distance of `GCGTATGCGGCTAACGC` and `GCTATGCGGCTATACGC`.

**Solution.**

```
GCGTATGCGGCTAACGC
GCTATGCGGCTATACGC
  ^^^^^^ ^^^^    
```
Mismatching positions (1-based): 3, 4, 5, 6, 7, 8, 10, 11, 12, 13 → **10** mismatches.

Compare: the edit distance of the same pair is **2**, because one deletion and one insertion re-align the shifted middle part. This is the slide's point: edit ≤ Hamming.

**✅ Answer: Hamming = 10**

#### Example 4 — Pair from the exercise notebook (includes a space)

**Problem.** Compute the Hamming distance of `nicht ausgeloggt` and `licht ausgenockt`.

**Solution.**

```
nicht ausgeloggt
licht ausgenockt
^          ^ ^^ 
```
Mismatching positions (1-based): 1, 12, 14, 15 → **4** mismatches.

**✅ Answer: Hamming = 4**

#### Example 5 — Different lengths

**Problem.** Compute the Hamming distance of `cat` and `cats`.

**Solution.**

Lengths: |cat| = 3, |cats| = 4. They differ, so Hamming distance is **undefined**.

If you must compare them, use edit distance instead: 1 (insert one letter).

**✅ Answer: undefined (different lengths); edit distance would be 1**



---

## 2. Dynamic programming (recipe) – memoization and tabulation

*Typical exam form: "solve this real-world task with dynamic programming"*

**🧠 What is it?** A method for optimisation problems that can be split into **overlapping sub-problems** whose optimal solutions combine into the optimal solution of the whole problem (Bellman's principle). Each sub-problem is solved **once** and stored in a table.

**⚙️ How does it work?**

1. **Define the sub-problem**: what does one table cell mean? (e.g. dp[i] = fewest coins for amount i).
2. **Base cases**: the smallest sub-problems you can answer directly.
3. **Recurrence**: express a cell through smaller cells (look at the last decision).
4. **Fill order**: so that every cell you need is already filled (or use recursion + a cache = memoization).
5. **Answer cell**: usually the last one.
6. **Backtrace** (optional): remember which choice won to recover the actual solution.
7. **Complexity** = number of cells × work per cell.

**❓ Why do we use it / why does it work?** Brute force would try exponentially many combinations; DP reuses identical sub-problems, giving polynomial time. It works only if sub-problems **overlap** and the problem has **optimal substructure**.

**📐 Key formula / cost:** Time = (#cells) × (work per cell); space = #cells (often reducible to one row).

**⚠️ Exam traps:** Writing the recurrence without saying what a cell means; wrong fill order; forgetting base cases; greedy ≠ DP (see example 3).

### Solved examples

#### Example 1 — Fibonacci with memoization

**Problem.** Compute F(6) with memoization. How many calls compared with the naive recursion?

**Solution.**

Recurrence F(n)=F(n−1)+F(n−2), base F(0)=0, F(1)=1.

Trace (indentation = recursion depth):
```
fib(6) called
  fib(5) called
    fib(4) called
      fib(3) called
        fib(2) called
          fib(1) called
          fib(1) = 1 stored
          fib(0) called
          fib(0) = 0 stored
        fib(2) = 1 stored
        fib(1) → found in memo = 1
      fib(3) = 2 stored
      fib(2) → found in memo = 1
    fib(4) = 3 stored
    fib(3) → found in memo = 2
  fib(5) = 5 stored
  fib(4) → found in memo = 3
fib(6) = 8 stored
```
Memoized: **11** calls (and only 7 values 0..6 are really computed). Naive recursion: **25** calls.

**✅ Answer: F(6) = 8; 11 calls memoized vs 25 naive**

#### Example 2 — Climbing stairs

**Problem.** You can climb 1 or 2 steps at a time. In how many ways can you reach step 7?

**Solution.**

**Cell:** ways[n] = number of ways to reach step n. **Base:** ways[0]=1, ways[1]=1. **Recurrence:** the last move was 1 step (from n−1) or 2 steps (from n−2), so ways[n] = ways[n−1] + ways[n−2].

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| ways[n] | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 |

Each entry is the sum of the two before it (this is Fibonacci again).

**✅ Answer: ways[7] = 21**

#### Example 3 — Coin change (shows why greedy fails)

**Problem.** Coins 1, 5, 6. What is the fewest number of coins that make 10?

**Solution.**

**Cell:** dp[a] = fewest coins for amount a. **Base:** dp[0]=0. **Recurrence:** dp[a] = 1 + min over coins c ≤ a of dp[a−c].

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dp[a] | 0 | 1 | 2 | 3 | 4 | 1 | 1 | 2 | 3 | 4 | 2 |
| last coin | – | 1 | 1 | 1 | 1 | 5 | 6 | 1 | 1 | 1 | 5 |

Backtrace from a=10: coins 5 + 5.

The greedy strategy (always take the biggest coin) would give 6 + 1 + 1 + 1 + 1 = 5 coins. DP finds the better answer.

**✅ Answer: 2 coins (5 + 5)**

#### Example 4 — Cheapest path in a grid (right/down only)

**Problem.** Costs per cell:

|  | c0 | c1 | c2 |
|---|---|---|---|
| r0 | 1 | 3 | 1 |
| r1 | 1 | 5 | 1 |
| r2 | 4 | 2 | 1 |

Start top-left, end bottom-right, move only right or down. Minimum total cost?

**Solution.**

**Cell:** P[i][j] = cheapest cost to reach (i,j). **Recurrence:** P[i][j] = cost[i][j] + min(P[i−1][j], P[i][j−1]) (first row/column have only one predecessor).

|  | c0 | c1 | c2 |
|---|---|---|---|
| r0 | 1 | 4 | 5 |
| r1 | 2 | 7 | 6 |
| r2 | 6 | 8 | 7 |

Backtrace (always go to the cheaper predecessor): (0,0) → (0,1) → (0,2) → (1,2) → (2,2)

**✅ Answer: minimum cost = 7**

#### Example 5 — Longest common subsequence (same table idea as edit distance)

**Problem.** Find the length (and one example) of the longest common subsequence of `ABCBDAB` and `BDCABA`.

**Solution.**

**Cell:** L[i][j] = LCS length of the first i letters of X and first j letters of Y. **Recurrence:** if Xᵢ = Yⱼ then L[i][j] = L[i−1][j−1] + 1, else max(L[i−1][j], L[i][j−1]). Base: row/column 0 = 0.

|  | ε | B | D | C | A | B | A |
|---|---|---|---|---|---|---|---|
| ε | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| B | 0 | 1 | 1 | 1 | 1 | 2 | 2 |
| C | 0 | 1 | 1 | 2 | 2 | 2 | 2 |
| B | 0 | 1 | 1 | 2 | 2 | 3 | 3 |
| D | 0 | 1 | 2 | 2 | 2 | 3 | 3 |
| A | 0 | 1 | 2 | 2 | 3 | 3 | 4 |
| B | 0 | 1 | 2 | 2 | 3 | 4 | 4 |

Backtrace from the corner (take the diagonal on a match): one LCS is **BCBA**.

**✅ Answer: length 4 (e.g. BCBA)**

#### Example 6 — 0/1 knapsack

**Problem.** Items (weight, value): item1=(1,1), item2=(3,4), item3=(4,5), item4=(5,7). Capacity 7. Maximise the total value (each item at most once).

**Solution.**

**Cell:** K[i][c] = best value using the first i items with capacity c. **Recurrence:** K[i][c] = max( K[i−1][c] (skip item i), K[i−1][c−wᵢ] + vᵢ (take it, if wᵢ ≤ c) ).

| items \ capacity | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| none | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| item 1 (w=1,v=1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| item 2 (w=3,v=4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| item 3 (w=4,v=5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| item 4 (w=5,v=7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | 9 |

Backtrace: items taken = [2, 3] (weights [3, 4], values [4, 5]).

**✅ Answer: best value = 9**



---

## 3. Levenshtein (edit) distance with backtrace

*Typical exam form: fill the table; give the edit operations; compare with Hamming; complexity; autocorrect situation*

**🧠 What is it?** The minimum number of **insertions, deletions and substitutions** (each cost 1) needed to turn string x into string y.

**⚙️ How does it work?**

1. Let D[i][j] = edit distance between the first i letters of x and the first j letters of y.
2. **Base:** D[i][0] = i (delete i letters), D[0][j] = j (insert j letters).
3. **Recurrence:** D[i][j] = min( D[i−1][j] + 1 [delete xᵢ],  D[i][j−1] + 1 [insert yⱼ],  D[i−1][j−1] + (0 if xᵢ = yⱼ else 1) [match/substitute] ).
4. Fill row by row; the answer is the bottom-right cell D[n][m].
5. **Backtrace:** from (n,m) go back to the neighbour that produced the minimum: diagonal = match/substitution, up = delete, left = insert.

**❓ Why do we use it / why does it work?** The best way to transform the prefixes only depends on three smaller prefix pairs (optimal substructure), and those sub-problems overlap, so a table gives O(n·m) instead of exponential brute force.

**📐 Key formula / cost:** Time O(n·m), space O(n·m) (O(min(n,m)) if no backtrace is needed). edit(x,y) ≤ Hamming(x,y). Used for autocorrect and WER.

**⚠️ Exam traps:** State your cost convention (substitution = 1 here; some books use 2). Rows/columns can be swapped; the answer is the same. Ties in the backtrace give different but equally good edit scripts.

### Solved examples

#### Example 1 — kitten → sitting

**Problem.** Compute the edit distance from `kitten` to `sitting` and give an optimal edit script.

**Solution.**

Rows = `kitten` (start), columns = `sitting` (target). Path cells are **bold**.

|  | ε | s | i | t | t | i | n | g |
|---|---|---|---|---|---|---|---|---|
| ε | **0** | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| k | 1 | **1** | 2 | 3 | 4 | 5 | 6 | 7 |
| i | 2 | 2 | **1** | 2 | 3 | 4 | 5 | 6 |
| t | 3 | 3 | 2 | **1** | 2 | 3 | 4 | 5 |
| t | 4 | 4 | 3 | 2 | **1** | 2 | 3 | 4 |
| e | 5 | 5 | 4 | 3 | 2 | **2** | 3 | 4 |
| n | 6 | 6 | 5 | 4 | 3 | 3 | **2** | **3** |

Backtrace from the corner: substitute k→s, match i, match t, match t, substitute e→i, match n, insert g.

Cost: 3 non-match operations (substitute k→s, substitute e→i, insert g).

**✅ Answer: distance = 3**

#### Example 2 — Sunday → Saturday

**Problem.** Compute the edit distance from `Sunday` to `Saturday` and give an optimal edit script.

**Solution.**

Rows = `Sunday` (start), columns = `Saturday` (target). Path cells are **bold**.

|  | ε | S | a | t | u | r | d | a | y |
|---|---|---|---|---|---|---|---|---|---|
| ε | **0** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| S | 1 | **0** | **1** | **2** | 3 | 4 | 5 | 6 | 7 |
| u | 2 | 1 | 1 | 2 | **2** | 3 | 4 | 5 | 6 |
| n | 3 | 2 | 2 | 2 | 3 | **3** | 4 | 5 | 6 |
| d | 4 | 3 | 3 | 3 | 3 | 4 | **3** | 4 | 5 |
| a | 5 | 4 | 3 | 4 | 4 | 4 | 4 | **3** | 4 |
| y | 6 | 5 | 4 | 4 | 5 | 5 | 5 | 4 | **3** |

Backtrace from the corner: match S, insert a, insert t, match u, substitute n→r, match d, match a, match y.

Cost: 3 non-match operations (insert a, insert t, substitute n→r).

**✅ Answer: distance = 3**

#### Example 3 — flaw → lawn

**Problem.** Compute the edit distance from `flaw` to `lawn` and give an optimal edit script.

**Solution.**

Rows = `flaw` (start), columns = `lawn` (target). Path cells are **bold**.

|  | ε | l | a | w | n |
|---|---|---|---|---|---|
| ε | **0** | 1 | 2 | 3 | 4 |
| f | **1** | 1 | 2 | 3 | 4 |
| l | 2 | **1** | 2 | 3 | 4 |
| a | 3 | 2 | **1** | 2 | 3 |
| w | 4 | 3 | 2 | **1** | **2** |

Backtrace from the corner: delete f, match l, match a, match w, insert n.

Cost: 2 non-match operations (delete f, insert n).

**✅ Answer: distance = 2**

#### Example 4 — intention → execution

**Problem.** Compute the edit distance from `intention` to `execution` and give an optimal edit script.

**Solution.**

Rows = `intention` (start), columns = `execution` (target). Path cells are **bold**.

|  | ε | e | x | e | c | u | t | i | o | n |
|---|---|---|---|---|---|---|---|---|---|---|
| ε | **0** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| i | 1 | **1** | 2 | 3 | 4 | 5 | 6 | 6 | 7 | 8 |
| n | 2 | 2 | **2** | 3 | 4 | 5 | 6 | 7 | 7 | 7 |
| t | 3 | 3 | 3 | **3** | 4 | 5 | 5 | 6 | 7 | 8 |
| e | 4 | 3 | 4 | 3 | **4** | 5 | 6 | 6 | 7 | 8 |
| n | 5 | 4 | 4 | 4 | 4 | **5** | 6 | 7 | 7 | 7 |
| t | 6 | 5 | 5 | 5 | 5 | 5 | **5** | 6 | 7 | 8 |
| i | 7 | 6 | 6 | 6 | 6 | 6 | 6 | **5** | 6 | 7 |
| o | 8 | 7 | 7 | 7 | 7 | 7 | 7 | 6 | **5** | 6 |
| n | 9 | 8 | 8 | 8 | 8 | 8 | 8 | 7 | 6 | **5** |

Backtrace from the corner: substitute i→e, substitute n→x, substitute t→e, substitute e→c, substitute n→u, match t, match i, match o, match n.

Cost: 5 non-match operations (substitute i→e, substitute n→x, substitute t→e, substitute e→c, substitute n→u).

**✅ Answer: distance = 5**

#### Example 5 — sunny → snowy

**Problem.** Compute the edit distance from `sunny` to `snowy` and give an optimal edit script.

**Solution.**

Rows = `sunny` (start), columns = `snowy` (target). Path cells are **bold**.

|  | ε | s | n | o | w | y |
|---|---|---|---|---|---|---|
| ε | **0** | 1 | 2 | 3 | 4 | 5 |
| s | 1 | **0** | 1 | 2 | 3 | 4 |
| u | 2 | 1 | **1** | 2 | 3 | 4 |
| n | 3 | 2 | 1 | **2** | 3 | 4 |
| n | 4 | 3 | 2 | 2 | **3** | 4 |
| y | 5 | 4 | 3 | 3 | 3 | **3** |

Backtrace from the corner: match s, substitute u→n, substitute n→o, substitute n→w, match y.

Cost: 3 non-match operations (substitute u→n, substitute n→o, substitute n→w).

**✅ Answer: distance = 3**



---

## 4. Needleman–Wunsch (global alignment)

*Typical exam form: fill the matrix, give the score and the alignment; compare with Levenshtein*

**🧠 What is it?** A dynamic-programming algorithm that finds the **best global alignment** of two sequences by **maximising a similarity score** (match reward, mismatch penalty, gap penalty).

**⚙️ How does it work?**

1. Choose scores: match +1, mismatch −1, gap g = −2 (as in the lecture).
2. **Init:** M[0][0]=0, M[i][0]=i·g, M[0][j]=j·g.
3. **Recurrence:** M[i][j] = max( M[i−1][j−1] + s(aᵢ,bⱼ),  M[i−1][j] + g,  M[i][j−1] + g ).
4. Fill row by row; the **alignment score** is the bottom-right cell.
5. **Traceback:** from the corner: diagonal = pair the letters, up = gap in b, left = gap in a. Read off the two aligned strings.

**❓ Why do we use it / why does it work?** Biology treats gaps and mismatches differently, so every event gets its own score. The same table idea as edit distance, but **max** and **scores**.

**📐 Key formula / cost:** Time/space O(m·n). Global = both sequences aligned end to end (local alignment = Smith–Waterman).

**⚠️ Exam traps:** The slide matrix ends at 3 because of its extra "," boundary symbols; the pure alignment score of AATGC vs ATGC is 2. With ties several optimal alignments exist.

### Solved examples

#### Example 1 — The slide example (rows = ATGC)

**Problem.** Align `ATGC` with `AATGC` using Needleman–Wunsch (match +1, mismatch -1, gap -2).

**Solution.**

Scores: match +1, mismatch -1, gap -2. Rows = `ATGC`, columns = `AATGC`.

|  | ε | A | A | T | G | C |
|---|---|---|---|---|---|---|
| ε | **0** | **-2** | -4 | -6 | -8 | -10 |
| A | -2 | 1 | **-1** | -3 | -5 | -7 |
| T | -4 | -1 | 0 | **0** | -2 | -4 |
| G | -6 | -3 | -2 | -1 | **1** | -1 |
| C | -8 | -5 | -4 | -3 | -1 | **2** |

Traceback gives the alignment (underscore = gap):
```
_ATGC
AATGC
```

**✅ Answer: score = 2, alignment _ATGC / AATGC**

#### Example 2 — One missing letter

**Problem.** Align `ACGT` with `ACT` using Needleman–Wunsch (match +1, mismatch -1, gap -2).

**Solution.**

Scores: match +1, mismatch -1, gap -2. Rows = `ACGT`, columns = `ACT`.

|  | ε | A | C | T |
|---|---|---|---|---|
| ε | **0** | -2 | -4 | -6 |
| A | -2 | **1** | -1 | -3 |
| C | -4 | -1 | **2** | 0 |
| G | -6 | -3 | **0** | 1 |
| T | -8 | -5 | -2 | **1** |

Traceback gives the alignment (underscore = gap):
```
ACGT
AC_T
```

**✅ Answer: score = 1, alignment ACGT / AC_T**

#### Example 3 — The classic textbook pair

**Problem.** Align `GATTACA` with `GCATGCU` using Needleman–Wunsch (match +1, mismatch -1, gap -2).

**Solution.**

Scores: match +1, mismatch -1, gap -2. Rows = `GATTACA`, columns = `GCATGCU`.

|  | ε | G | C | A | T | G | C | U |
|---|---|---|---|---|---|---|---|---|
| ε | **0** | -2 | -4 | -6 | -8 | -10 | -12 | -14 |
| G | -2 | **1** | -1 | -3 | -5 | -7 | -9 | -11 |
| A | -4 | -1 | **0** | 0 | -2 | -4 | -6 | -8 |
| T | -6 | -3 | -2 | **-1** | 1 | -1 | -3 | -5 |
| T | -8 | -5 | -4 | -3 | **0** | 0 | -2 | -4 |
| A | -10 | -7 | -6 | -3 | -2 | **-1** | -1 | -3 |
| C | -12 | -9 | -6 | -5 | -4 | -3 | **0** | -2 |
| A | -14 | -11 | -8 | -5 | -6 | -5 | -2 | **-1** |

Traceback gives the alignment (underscore = gap):
```
GATTACA
GCATGCU
```

**✅ Answer: score = -1, alignment GATTACA / GCATGCU**

#### Example 4 — Identical sequences

**Problem.** Align `GATTACA` with `GATTACA` using Needleman–Wunsch (match +1, mismatch -1, gap -2).

**Solution.**

Scores: match +1, mismatch -1, gap -2. Rows = `GATTACA`, columns = `GATTACA`.

|  | ε | G | A | T | T | A | C | A |
|---|---|---|---|---|---|---|---|---|
| ε | **0** | -2 | -4 | -6 | -8 | -10 | -12 | -14 |
| G | -2 | **1** | -1 | -3 | -5 | -7 | -9 | -11 |
| A | -4 | -1 | **2** | 0 | -2 | -4 | -6 | -8 |
| T | -6 | -3 | 0 | **3** | 1 | -1 | -3 | -5 |
| T | -8 | -5 | -2 | 1 | **4** | 2 | 0 | -2 |
| A | -10 | -7 | -4 | -1 | 2 | **5** | 3 | 1 |
| C | -12 | -9 | -6 | -3 | 0 | 3 | **6** | 4 |
| A | -14 | -11 | -8 | -5 | -2 | 1 | 4 | **7** |

Traceback gives the alignment (underscore = gap):
```
GATTACA
GATTACA
```

**✅ Answer: score = 7, alignment GATTACA / GATTACA**

#### Example 5 — Slide pair with a cheaper gap (g = −1)

**Problem.** Align `ATGC` with `AATGC` using Needleman–Wunsch (match +1, mismatch -1, gap -1).

**Solution.**

Scores: match +1, mismatch -1, gap -1. Rows = `ATGC`, columns = `AATGC`.

|  | ε | A | A | T | G | C |
|---|---|---|---|---|---|---|
| ε | **0** | **-1** | -2 | -3 | -4 | -5 |
| A | -1 | 1 | **0** | -1 | -2 | -3 |
| T | -2 | 0 | 0 | **1** | 0 | -1 |
| G | -3 | -1 | -1 | 0 | **2** | 1 |
| C | -4 | -2 | -2 | -1 | 1 | **3** |

Traceback gives the alignment (underscore = gap):
```
_ATGC
AATGC
```

**✅ Answer: score = 3, alignment _ATGC / AATGC**



---

## 5. Dynamic Time Warping (DTW)

*Typical exam form: fill the cost matrix; give the distance and the warping path; use it for 1-NN classification; "which method for this time series?"*

**🧠 What is it?** A method to compare two sequences that differ in **speed or length** by finding the minimum-cost **monotone alignment** (warping path). It returns a distance and the point-to-point correspondence.

**⚙️ How does it work?**

1. Choose a local cost, e.g. c(x,y) = |x − y|.
2. **Init:** D[0][0] = 0, all other cells of row 0 and column 0 = ∞.
3. **Recurrence:** D[i][j] = c(xᵢ,yⱼ) + min( D[i−1][j−1], D[i−1][j], D[i][j−1] ).
4. The **DTW distance** is D[N][M].
5. **Backtrack** from (N,M) to (1,1), always to the predecessor with the smallest value; the visited cells are the warping path.
6. **Path rules:** starts (1,1), ends (N,M), monotone, steps (1,0), (0,1), (1,1).
7. **Classify (1-NN):** compute DTW to one template per class and pick the smallest distance.

**❓ Why do we use it / why does it work?** Euclidean distance compares point i with point i and fails when one signal is slower or shifted. DTW stretches/compresses time so similar shapes line up. DP makes it O(N·M) instead of enumerating exponentially many paths.

**📐 Key formula / cost:** D[i][j] = c + min(↖, ↑, ←). Time and space O(N·M); a Sakoe–Chiba band |i−j| ≤ w makes it O(N·w).

**⚠️ Exam traps:** Every cell **always** pays its local cost (unlike edit distance with +1 per step). Several optimal paths can exist. A band can make the distance ∞ if the corner is unreachable. DTW is not a metric.

### Solved examples

#### Example 1 — The slide example

**Problem.** Compute DTW for rows `[0, 0, 1, 1, 1, 0, -1]` and columns `[0, 1, 1, 1, 0, 0, -1, 2]`.

**Solution.**

|  | ε | 0 | 1 | 1 | 1 | 0 | 0 | -1 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| 0 | ∞ | **0** | 1 | 2 | 3 | 3 | 3 | 4 | 6 |
| 0 | ∞ | **0** | 1 | 2 | 3 | 3 | 3 | 4 | 6 |
| 1 | ∞ | 1 | **0** | 0 | 0 | 1 | 2 | 4 | 5 |
| 1 | ∞ | 2 | 0 | **0** | 0 | 1 | 2 | 4 | 5 |
| 1 | ∞ | 3 | 0 | 0 | **0** | 1 | 2 | 4 | 5 |
| 0 | ∞ | 3 | 1 | 1 | 1 | **0** | **0** | 1 | 3 |
| -1 | ∞ | 4 | 3 | 3 | 3 | 1 | 1 | **0** | **3** |

Path (i,j): (1,1) → (2,1) → (3,2) → (4,3) → (5,4) → (6,5) → (6,6) → (7,7) → (7,8).  Cost along the path: 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 3 = 3.

**✅ Answer: DTW = 3**

#### Example 2 — The exam example (3,2,4,2,2 vs 2,3,4,3)

**Problem.** Compute DTW with local cost |a−b|.

**Solution.**

|  | ε | 2 | 3 | 4 | 3 |
|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ |
| 3 | ∞ | **1** | 1 | 2 | 2 |
| 2 | ∞ | 1 | **2** | 3 | 3 |
| 4 | ∞ | 3 | 2 | **2** | 3 |
| 2 | ∞ | 3 | 3 | 4 | **3** |
| 2 | ∞ | 3 | 4 | 5 | **4** |

Path: (1,1) → (2,2) → (3,3) → (4,4) → (5,4).  Cost: 1 + 1 + 0 + 1 + 1 = 4.

**✅ Answer: DTW = 4**

#### Example 3 — Same shape, different speed

**Problem.** Sequence 1 = `[1, 2, 3, 3, 3, 2, 1]` (slow), sequence 2 = `[1, 2, 3, 2, 1]` (fast).

**Solution.**

|  | ε | 1 | 2 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | ∞ | **0** | 1 | 3 | 4 | 4 |
| 2 | ∞ | 1 | **0** | 1 | 1 | 2 |
| 3 | ∞ | 3 | 1 | **0** | 1 | 3 |
| 3 | ∞ | 5 | 2 | **0** | 1 | 3 |
| 3 | ∞ | 7 | 3 | **0** | 1 | 3 |
| 2 | ∞ | 8 | 3 | 1 | **0** | 1 |
| 1 | ∞ | 8 | 4 | 3 | 1 | **0** |

The path matches the three 3s of the slow signal to the single 3 of the fast one at cost 0. (different lengths, so Euclidean distance is not even defined).

**✅ Answer: DTW = 0 (the shapes are identical)**

#### Example 4 — Effect of a Sakoe–Chiba band

**Problem.** Recompute the slide example with a band |i−j| ≤ 1 (cells outside are forbidden).

**Solution.**

|  | ε | 0 | 1 | 1 | 1 | 0 | 0 | -1 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| 0 | ∞ | **0** | 1 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| 0 | ∞ | **0** | 1 | 2 | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | ∞ | ∞ | **0** | 0 | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | ∞ | ∞ | ∞ | **0** | 0 | 1 | ∞ | ∞ | ∞ |
| 1 | ∞ | ∞ | ∞ | ∞ | **0** | 1 | 2 | ∞ | ∞ |
| 0 | ∞ | ∞ | ∞ | ∞ | ∞ | **0** | **0** | 1 | ∞ |
| -1 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | 1 | **0** | **3** |

Cells with |i−j| > 1 stay ∞. Without the band the distance was 3. With the band it is **3**.

**✅ Answer: DTW with band w=1 = 3 (without band 3)**

#### Example 5 — 1-NN DTW classification

**Problem.** Classify the test series `[1, 2, 3, 3, 4, 5]` with 1-NN DTW using the templates rising / peak / flat.

**Solution.**

Test series `[1, 2, 3, 3, 4, 5]` (length 6). One template per class (length 5):

| class | template | DTW(test, template) |
|---|---|---|
| rising | [1, 2, 3, 4, 5] | 0 |
| peak | [1, 3, 5, 3, 1] | 7 |
| flat | [3, 3, 3, 3, 3] | 6 |

Pick the smallest distance → **rising**. (Each distance is a full DTW table; the first one is shown below.)

|  | ε | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | ∞ | **0** | 1 | 3 | 6 | 10 |
| 2 | ∞ | 1 | **0** | 1 | 3 | 6 |
| 3 | ∞ | 3 | 1 | **0** | 1 | 3 |
| 3 | ∞ | 5 | 2 | **0** | 1 | 3 |
| 4 | ∞ | 8 | 4 | 1 | **0** | 1 |
| 5 | ∞ | 12 | 7 | 3 | 1 | **0** |

**✅ Answer: class "rising" (distance 0)**

#### Example 6 — Variant: modified step sizes (2,1),(1,2),(1,1)

**Problem.** Compute DTW for `[1, 2, 3, 4, 5, 6]` and `[1, 3, 5, 6]` with the modified steps of slide 31.

**Solution.**

Recurrence: D[i][j] = c + min( D[i−1][j−1], D[i−2][j−1], D[i−1][j−2] ).

|  | ε | 1 | 3 | 5 | 6 |
|---|---|---|---|---|---|
| ε | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | ∞ | **0** | 2 | ∞ | ∞ |
| 2 | ∞ | 1 | 1 | 3 | 6 |
| 3 | ∞ | ∞ | **0** | 3 | 4 |
| 4 | ∞ | ∞ | 2 | 1 | 2 |
| 5 | ∞ | ∞ | ∞ | **0** | 2 |
| 6 | ∞ | ∞ | ∞ | 3 | **0** |

Path: (1,1) → (3,2) → (5,3) → (6,4). Note that not every element of sequence 1 is used (partial coverage, the trade-off mentioned on the slide).

**✅ Answer: DTW (modified steps) = 0**



# PART II — Probability, language models and decoding (decks 04, 05, 08, 09)

Counting, multiplying probabilities, and choosing the best path.



---

## 6. Markov chain probabilities

*Typical exam form: weather questions: probability of a sequence, of "rain in two days", long-run behaviour*

**🧠 What is it?** A model of a sequence of **observable states** where the next state depends **only on the current state** (Markov property). All probabilities are stored in a **transition matrix** whose rows sum to 1.

**⚙️ How does it work?**

1. Write the transition matrix P (row = from, column = to).
2. **One step:** read P[i][j].
3. **A given sequence** s₀→s₁→…→sₖ: multiply the transitions P[s₀][s₁]·P[s₁][s₂]·….
4. **"State j after n days"** (any path): sum over all paths = the entry [i][j] of **Pⁿ** (matrix power).
5. **Long-run behaviour:** the stationary distribution π solves π = πP with Σπ = 1.
6. Check the order: a first-order chain ignores everything before "today".

**❓ Why do we use it / why does it work?** The Markov assumption cuts the history to one step, so the whole model is just a small table. It is the basis of n-gram models (history of n−1 words) and HMMs (hidden states).

**📐 Key formula / cost:** P(s₀,…,sₖ) = Π P[sₜ][sₜ₊₁]; n-step probabilities = Pⁿ.

**⚠️ Exam traps:** Rows (from) sum to 1, columns do not. "Yesterday" does not matter for a first-order chain. Do not forget to sum over all intermediate states for n-step questions.

### Solved examples

#### Example 1 — Probability of a given weather sequence

**Problem.** Today is sunny. What is the probability that the next three days are Sunny, Cloudy, Rainy (in this order)?

**Solution.**

Transition matrix used in all examples (row = today, column = tomorrow):

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.80 | 0.15 | 0.05 |
| Cloudy | 0.20 | 0.50 | 0.30 |
| Rainy | 0.20 | 0.20 | 0.60 |

P = P[S][S]·P[S][C]·P[C][R] = 0.8 · 0.15 · 0.3 = **0.0360**.

**✅ Answer: 0.036**

#### Example 2 — Rain in two days (sum over paths)

**Problem.** Today is cloudy. What is the probability that it rains in two days?

**Solution.**

Transition matrix used in all examples (row = today, column = tomorrow):

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.80 | 0.15 | 0.05 |
| Cloudy | 0.20 | 0.50 | 0.30 |
| Rainy | 0.20 | 0.20 | 0.60 |

All paths of length 2 ending in Rainy:

- Cloudy → Sunny → Rainy: 0.20 · 0.05 = 0.0100
- Cloudy → Cloudy → Rainy: 0.50 · 0.30 = 0.1500
- Cloudy → Rainy → Rainy: 0.30 · 0.60 = 0.1800

Sum = **0.3400**. (This equals entry [Cloudy][Rainy] of P².)

**✅ Answer: 0.34**

#### Example 3 — Three days ahead with matrix powers

**Problem.** Today is sunny. What is the probability that it is sunny in three days?

**Solution.**

Transition matrix used in all examples (row = today, column = tomorrow):

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.80 | 0.15 | 0.05 |
| Cloudy | 0.20 | 0.50 | 0.30 |
| Rainy | 0.20 | 0.20 | 0.60 |

Compute P² and P³:

P²

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.6800 | 0.2050 | 0.1150 |
| Cloudy | 0.3200 | 0.3400 | 0.3400 |
| Rainy | 0.3200 | 0.2500 | 0.4300 |

P³

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.6080 | 0.2275 | 0.1645 |
| Cloudy | 0.3920 | 0.2860 | 0.3220 |
| Rainy | 0.3920 | 0.2590 | 0.3490 |

Entry [Sunny][Sunny] of P³ = **0.6080**.

**✅ Answer: 0.608**

#### Example 4 — "It rained yesterday and is cloudy today"

**Problem.** Given that it rained yesterday and is cloudy today, what is the probability of sun tomorrow (first-order chain)?

**Solution.**

Transition matrix used in all examples (row = today, column = tomorrow):

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.80 | 0.15 | 0.05 |
| Cloudy | 0.20 | 0.50 | 0.30 |
| Rainy | 0.20 | 0.20 | 0.60 |

A first-order chain only looks at **today**: P[Cloudy][Sunny] = 0.2. Yesterday (rainy) is ignored; that is exactly the Markov property. (A second-order chain would need a table indexed by two days.)

**✅ Answer: 0.2**

#### Example 5 — Long-run (stationary) distribution

**Problem.** What fraction of days is sunny / cloudy / rainy in the long run?

**Solution.**

Transition matrix used in all examples (row = today, column = tomorrow):

| from \ to | Sunny | Cloudy | Rainy |
|---|---|---|---|
| Sunny | 0.80 | 0.15 | 0.05 |
| Cloudy | 0.20 | 0.50 | 0.30 |
| Rainy | 0.20 | 0.20 | 0.60 |

Solve π = πP with π_S + π_C + π_R = 1:

- π_S = 0.8π_S + 0.2π_C + 0.2π_R
- π_C = 0.15π_S + 0.5π_C + 0.2π_R
- π_R = 0.05π_S + 0.3π_C + 0.6π_R

Solving (or multiplying a start vector by P many times) gives:

| Sunny | Cloudy | Rainy |
|---|---|---|
| 0.5000 | 0.2500 | 0.2500 |

Check: sum = 1.0000, and π·P = π.

**✅ Answer: about 50 % sunny, 25 % cloudy, 25 % rainy**



---

## 7. N-gram language model: MLE, smoothing, interpolation, perplexity

*Typical exam form: compute bigram probabilities; probability of a sentence; add-1 / add-k; perplexity of a test set*

**🧠 What is it?** A language model that estimates the probability of the next word from the previous n−1 words using **counts** from a training corpus.

**⚙️ How does it work?**

1. Add sentence markers `<s>` and `</s>` to every sentence.
2. **MLE:** P(w | prev) = count(prev w) / count(prev).
3. **Sentence probability:** chain rule + Markov assumption: multiply the bigram probabilities (use log-space in practice).
4. **Smoothing** (zero counts!): add-1: (c+1)/(count(prev)+V); add-k: (c+k)/(count(prev)+kV); or **interpolation** λ₁·P(w|prev)+λ₂·P(w).
5. **Perplexity** of a test set with N predicted words: PP = exp(−(1/N)·Σ ln P(wᵢ|prev)).

**❓ Why do we use it / why does it work?** Counting is the maximum-likelihood estimate; it overfits (unseen n-grams get probability 0 and make perplexity infinite), so smoothing moves a little probability mass to unseen events. Perplexity is the standard intrinsic metric (average branching factor).

**📐 Key formula / cost:** P(wᵢ|wᵢ₋₁)=c(wᵢ₋₁wᵢ)/c(wᵢ₋₁); PP = P(W)^(−1/N). Lower perplexity = better.

**⚠️ Exam traps:** V counts word types **including** `</s>` (and sometimes `<s>`; state what you use). Count N for perplexity = predicted tokens (`</s>` included, `<s>` not). Never train on the test set.

### Solved examples

#### Example 1 — Bigram MLE probabilities

**Problem.** Training corpus (3 sentences):

- `<s> I am Sebastian </s>`
- `<s> Sebastian I am </s>`
- `<s> I do not like cauliflower </s>`

Counts: c(</s>)=3, c(<s>)=3, c(I)=3, c(Sebastian)=2, c(am)=2, c(cauliflower)=1, c(do)=1, c(like)=1, c(not)=1.  V = 9 word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).

Compute P(I | `<s>`), P(am | I), P(do | I), P(Sebastian | am).

**Solution.**

| quantity | numerator | denominator | fraction | value |
|---|---|---|---|---|
| P(I | <s>) | c(<s> I)=2 | c(<s>)=3 | 2/3 | 0.6667 |
| P(am | I) | c(I am)=2 | c(I)=3 | 2/3 | 0.6667 |
| P(do | I) | c(I do)=1 | c(I)=3 | 1/3 | 0.3333 |
| P(Sebastian | am) | c(am Sebastian)=1 | c(am)=2 | 1/2 | 0.5000 |

**✅ Answer: 2/3, 2/3, 1/3, 1/2**

#### Example 2 — Probability of a sentence

**Problem.** Training corpus (3 sentences):

- `<s> I am Sebastian </s>`
- `<s> Sebastian I am </s>`
- `<s> I do not like cauliflower </s>`

Counts: c(</s>)=3, c(<s>)=3, c(I)=3, c(Sebastian)=2, c(am)=2, c(cauliflower)=1, c(do)=1, c(like)=1, c(not)=1.  V = 9 word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).

What is the probability of `<s> I am Sebastian </s>`?

**Solution.**

Chain rule with the bigram approximation:

P(I|<s>)=2/3 · P(am|I)=2/3 · P(Sebastian|am)=1/2 · P(</s>|Sebastian)=1/2 = **1/9** = 0.1111.

In log space: ln P = -2.1972 (add logs instead of multiplying to avoid underflow).

**✅ Answer: 1/9 ≈ 0.111**

#### Example 3 — Add-1 (Laplace) smoothing

**Problem.** Training corpus (3 sentences):

- `<s> I am Sebastian </s>`
- `<s> Sebastian I am </s>`
- `<s> I do not like cauliflower </s>`

Counts: c(</s>)=3, c(<s>)=3, c(I)=3, c(Sebastian)=2, c(am)=2, c(cauliflower)=1, c(do)=1, c(like)=1, c(not)=1.  V = 9 word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).

Without smoothing P(like | do) = 0 because "do like" never occurs. Compute add-1 estimates for P(am | I), P(like | do) and P(not | do).

**Solution.**

| quantity | MLE | add-1 formula | add-1 value |
|---|---|---|---|
| P(am|I) | 0.6667 | (2+1)/(3+9) | 0.2500 |
| P(like|do) | 0 | (0+1)/(1+9) | 0.1000 |
| P(not|do) | 1.0000 | (1+1)/(1+9) | 0.2000 |

Add-1 takes mass from seen bigrams (0.667 → 0.25 for "I am") and gives it to unseen ones — a very large shift, which is why it is not used for real n-gram LMs.

**✅ Answer: P(am|I)=0.25, P(like|do)=0.1, P(not|do)=0.2**

#### Example 4 — Linear interpolation

**Problem.** Training corpus (3 sentences):

- `<s> I am Sebastian </s>`
- `<s> Sebastian I am </s>`
- `<s> I do not like cauliflower </s>`

Counts: c(</s>)=3, c(<s>)=3, c(I)=3, c(Sebastian)=2, c(am)=2, c(cauliflower)=1, c(do)=1, c(like)=1, c(not)=1.  V = 9 word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).

Interpolate bigram and unigram with λ₁ = 0.7, λ₂ = 0.3 for P(am | I). The unigram probability is P(am) = c(am)/N with N = 14 tokens (all tokens except `<s>`).

**Solution.**

P(am) = 2/14 = 0.1429.

P̂(am | I) = 0.7·P(am|I) + 0.3·P(am) = 0.7·0.6667 + 0.3·0.1429 = **0.5095**.

Also for an unseen bigram, e.g. P̂(like | do) = 0.7·0 + 0.3·0.0714 = 0.0214 > 0.

**✅ Answer: 0.5095**

#### Example 5 — Perplexity of a test sentence

**Problem.** Training corpus (3 sentences):

- `<s> I am Sebastian </s>`
- `<s> Sebastian I am </s>`
- `<s> I do not like cauliflower </s>`

Counts: c(</s>)=3, c(<s>)=3, c(I)=3, c(Sebastian)=2, c(am)=2, c(cauliflower)=1, c(do)=1, c(like)=1, c(not)=1.  V = 9 word types (`<s>`, I, am, Sebastian, `</s>`, do, not, like, cauliflower).

Test sentence `<s> I do like </s>` (N = 4 predicted words: I, do, like, `</s>`). Compute the perplexity (a) with MLE and (b) with add-1 smoothing.

**Solution.**

| bigram | MLE | add-1 |
|---|---|---|
| P(I|<s>) | 0.6667 | 0.2500 |
| P(do|I) | 0.3333 | 0.1667 |
| P(like|do) | 0 | 0.1000 |
| P(</s>|like) | 0 | 0.1000 |

(a) MLE: P(like | do) = 0, so P(sentence) = 0 and PP = (0)^(−1/4) = **∞**.

(b) add-1: P(sentence) = 4.16667e-04, so PP = P^(−1/4) = **7.00**.

**✅ Answer: MLE → ∞ (smoothing needed), add-1 → 7.00**



---

## 8. Decoding by sampling: softmax, temperature, top-k, top-p

*Typical exam form: given logits compute probabilities, change the temperature, apply top-k/top-p*

**🧠 What is it?** How a language model turns **logits** (raw scores) into the **next token**: softmax gives probabilities; greedy picks the largest; sampling draws from the distribution, optionally reshaped by temperature, top-k or top-p.

**⚙️ How does it work?**

1. **Softmax:** pᵢ = exp(zᵢ/T) / Σ exp(zⱼ/T).
2. **Temperature T:** T<1 sharpens (more greedy), T>1 flattens (more random), T→0 = greedy, T→∞ = uniform.
3. **Top-k:** keep the k most probable tokens, set the rest to 0, renormalise.
4. **Top-p (nucleus):** keep the smallest set of tokens whose cumulative probability ≥ p, renormalise.
5. **Sample** by drawing u∈[0,1) and picking the first token whose cumulative probability exceeds u.

**❓ Why do we use it / why does it work?** Greedy is repetitive and dull; pure sampling can pick nonsense from the long tail. Temperature/top-k/top-p trade off coherence against diversity.

**📐 Key formula / cost:** softmax(z/T); top-k keeps k tokens; top-p keeps the smallest set with cumulative ≥ p.

**⚠️ Exam traps:** Dividing by T happens **before** softmax. Top-k/top-p renormalise afterwards. Greedy = argmax (no randomness).

### Solved examples

#### Example 1 — Softmax and greedy

**Problem.** Logits z = [2.0, 1.0, 0.1, -1.0] for tokens ['the', 'a', 'cat', 'xyz']. Give the probabilities and the greedy choice.

**Solution.**

exp(z−max) = ['1.0000', '0.3679', '0.1496', '0.0498'] → normalise.

| token | the | a | cat | xyz |
|---|---|---|---|---|
| logit | 2.0 | 1.0 | 0.1 | -1.0 |
| probability | 0.6381 | 0.2347 | 0.0954 | 0.0318 |

Greedy takes the largest probability: **the**.

**✅ Answer: p = ['0.638', '0.235', '0.095', '0.032']; greedy = "the"**

#### Example 2 — Temperature

**Problem.** Recompute the probabilities with T = 0.5, 1 and 2.

**Solution.**

|  | the | a | cat | xyz |
|---|---|---|---|---|
| T = 0.5 | 0.8619 | 0.1166 | 0.0193 | 0.0021 |
| T = 1 | 0.6381 | 0.2347 | 0.0954 | 0.0318 |
| T = 2 | 0.4512 | 0.2737 | 0.1745 | 0.1007 |

Low temperature concentrates probability on "the" (0.862 at T=0.5); high temperature spreads it (only 0.451 at T=2).

**✅ Answer: T=0.5 → 0.862, T=1 → 0.638, T=2 → 0.451 for the top token**

#### Example 3 — Top-k (k = 2)

**Problem.** Apply top-k = 2 to the T = 1 distribution from example 1.

**Solution.**

Keep the two largest: the, a (0.6381 and 0.2347). Their sum is 0.8728. Renormalise: the: 0.7311, a: 0.2689.

**✅ Answer: the 0.731, a 0.269**

#### Example 4 — Top-p / nucleus (p = 0.9)

**Problem.** Apply top-p = 0.9 to the same distribution.

**Solution.**

Sort descending and add up: the (cum 0.6381), a (cum 0.8728), cat (cum 0.9682), xyz (cum 1.0000).

The smallest set with cumulative ≥ 0.9 is {the, a, cat} (cum 0.9682). Renormalise: the: 0.6590, a: 0.2424, cat: 0.0986.

**✅ Answer: nucleus = {the, a, cat}**

#### Example 5 — Drawing a sample

**Problem.** Using the nucleus distribution from example 4, which token is chosen for the random numbers u = 0.30, 0.80, 0.95?

**Solution.**

Cumulative probabilities: the: 0.6590, a: 0.9014, cat: 1.0000.

Pick the first token whose cumulative value exceeds u:

| u | chosen token |
|---|---|
| 0.3 | the |
| 0.8 | a |
| 0.95 | cat |

**✅ Answer: u=0.3 → the, u=0.8 → a, u=0.95 → cat**



---

## 9. Viterbi algorithm (and the forward algorithm)

*Typical exam form: run Viterbi on a small HMM; give the best state sequence and its probability; compare with forward*

**🧠 What is it?** Dynamic programming for an **HMM**: finds the **most likely sequence of hidden states** for a sequence of observations. The **forward algorithm** is the same table with a sum instead of a max and gives the total likelihood of the observations.

**⚙️ How does it work?**

1. Given π (start), A (transitions), B (emissions) and observations o₁…o_T.
2. **Init:** φ₁(j) = πⱼ · bⱼ(o₁).
3. **Recursion:** φₜ(j) = maxᵢ [ φₜ₋₁(i)·aᵢⱼ ] · bⱼ(oₜ); store the argmax i as backpointer ψₜ(j).
4. **End:** P* = maxⱼ φ_T(j) and the last state qⱼ.
5. **Backtrack** through ψ to get the state sequence.
6. (Forward: replace max by Σ; the result P(O) = Σⱼ α_T(j).)

**❓ Why do we use it / why does it work?** The best path into a state at time t must extend the best path into some previous state (Bellman). So only one path per state has to be kept: T·S² work instead of Sᵀ paths.

**📐 Key formula / cost:** Time O(T·S²), memory O(T·S). In practice use log probabilities.

**⚠️ Exam traps:** Do not forget the emission factor at t=1. Break ties consistently. Viterbi gives the best **path**; forward gives the probability of the **observations** (sum over all paths), which is larger.

### Solved examples

#### Example 1 — Two states, three observations (the lecture style)

**Problem.** HMM: π = [0.6, 0.4], transitions A = [[0.7, 0.3], [0.4, 0.6]], emissions B (rows = state; columns = ['no-umbrella', 'umbrella']).

|  | no-umbrella | umbrella |
|---|---|---|
| Sunny | 0.9 | 0.1 |
| Rainy | 0.2 | 0.8 |

Observations: no-umbrella, umbrella, umbrella. Find the most likely weather sequence.

**Solution.**

**Init** φ₁(S)=0.6·0.9=0.54, φ₁(R)=0.4·0.2=0.08. **Recursion** φₜ(j)=max over i of φₜ₋₁(i)·aᵢⱼ times b. The table shows φ and the backpointer (arrow = best previous state):

|  | Sunny | Rainy |
|---|---|---|
| t=1 (no-umbrella) | 0.54000 | 0.08000 |
| t=2 (umbrella) | 0.03780 ← Sunny | 0.12960 ← Sunny |
| t=3 (umbrella) | 0.00518 ← Rainy | 0.06221 ← Rainy |

Best final value = 0.06221 in state Rainy. Backtracking through the arrows gives **Sunny → Rainy → Rainy**.

**✅ Answer: Sunny → Rainy → Rainy with probability 0.06221**

#### Example 2 — Same HMM, four different observations

**Problem.** HMM: π = [0.6, 0.4], transitions A = [[0.7, 0.3], [0.4, 0.6]], emissions B (rows = state; columns = ['no-umbrella', 'umbrella']).

|  | no-umbrella | umbrella |
|---|---|---|
| Sunny | 0.9 | 0.1 |
| Rainy | 0.2 | 0.8 |

Observations: umbrella, umbrella, no-umbrella, no-umbrella.

**Solution.**

|  | Sunny | Rainy |
|---|---|---|
| t=1 (umbrella) | 0.06000 | 0.32000 |
| t=2 (umbrella) | 0.01280 ← Rainy | 0.15360 ← Rainy |
| t=3 (no-umbrella) | 0.05530 ← Rainy | 0.01843 ← Rainy |
| t=4 (no-umbrella) | 0.03484 ← Sunny | 0.00332 ← Sunny |

Best final value = 0.03484 in state Sunny. Backtracking through the arrows gives **Rainy → Rainy → Sunny → Sunny**.

**✅ Answer: Rainy → Rainy → Sunny → Sunny**

#### Example 3 — Three hidden states (weather chain from lecture 04)

**Problem.** Transitions: the weather matrix of algorithm 6. Emissions P(umbrella): Sunny 0.1, Cloudy 0.4, Rainy 0.8. Uniform start. Observations: umbrella, umbrella, no-umbrella.

**Solution.**

|  | Sunny | Cloudy | Rainy |
|---|---|---|---|
| t=1 (umbrella) | 0.03333 | 0.13333 | 0.26667 |
| t=2 (umbrella) | 0.00533 ← Rainy | 0.02667 ← Cloudy | 0.12800 ← Rainy |
| t=3 (no-umbrella) | 0.02304 ← Rainy | 0.01536 ← Rainy | 0.01536 ← Rainy |

Best final value = 0.02304 in state Sunny. Backtracking through the arrows gives **Rainy → Rainy → Sunny**.

**✅ Answer: Rainy → Rainy → Sunny**

#### Example 4 — Log-space Viterbi on DNA (CpG islands)

**Problem.** Two hidden states: H (high GC content) and L (low). π = (0.5, 0.5); A: H→H 0.5, H→L 0.5, L→H 0.4, L→L 0.6. Emissions: H: A 0.2, C 0.3, G 0.3, T 0.2; L: A 0.3, C 0.2, G 0.2, T 0.3. Sequence `GGCACTGAA`. Use log₂ probabilities.

**Solution.**

In log space products become sums: φₜ(j) = max [ φₜ₋₁(i) + log₂ aᵢⱼ ] + log₂ bⱼ(oₜ).

| t, symbol | H | L |
|---|---|---|
| 1 G | -2.74 | -3.32 |
| 2 G | -5.47 ← H | -6.06 ← H |
| 3 C | -8.21 ← H | -8.80 ← H |
| 4 A | -11.53 ← H | -10.95 ← H |
| 5 C | -14.01 ← L | -14.01 ← L |
| 6 T | -17.33 ← H | -16.48 ← L |
| 7 G | -19.54 ← L | -19.54 ← L |
| 8 A | -22.86 ← H | -22.01 ← L |
| 9 A | -25.66 ← L | -24.49 ← L |

Best final log₂ probability: -24.49. Backtrack: **HHHLLLLLL** (probability 4.2515280e-08).

**✅ Answer: HHHLLLLLL, log₂P = -24.49**

#### Example 5 — Forward algorithm (likelihood of the observations)

**Problem.** HMM: π = [0.6, 0.4], transitions A = [[0.7, 0.3], [0.4, 0.6]], emissions B (rows = state; columns = ['no-umbrella', 'umbrella']).

|  | no-umbrella | umbrella |
|---|---|---|
| Sunny | 0.9 | 0.1 |
| Rainy | 0.2 | 0.8 |

What is the probability of observing no-umbrella, umbrella, umbrella (summing over all hidden weather sequences)? Compare with the Viterbi probability.

**Solution.**

|  | Sunny | Rainy |
|---|---|---|
| t=1 α | 0.540000 | 0.080000 |
| t=2 α | 0.041000 | 0.168000 |
| t=3 α | 0.009590 | 0.090480 |

α₁(j) = πⱼbⱼ(o₁); αₜ(j) = [ Σᵢ αₜ₋₁(i)aᵢⱼ ] · bⱼ(oₜ). Total P(O) = α₃(Sunny) + α₃(Rainy) = 0.100070.

Viterbi probability of the best path: 0.062208. The forward value is larger because it includes **all** paths.

**✅ Answer: P(O) = 0.10007 (best single path 0.06221)**



---

## 10. TF-IDF and document ranking

*Typical exam form: compute TF, IDF, TF-IDF; rank documents for a query; compare documents*

**🧠 What is it?** A weighting for words in documents: a word is important if it is **frequent in this document (TF)** but **rare across the collection (IDF)**.

**⚙️ How does it work?**

1. Tokenise (lower-case words).
2. **TF(t,d)** = count of t in d, normalised: here count / (max count in d) as on the slide (or count/length).
3. **IDF(t)** = ln(N / df(t)); N = #documents, df = #documents containing t.
4. **TF-IDF(t,d)** = TF · IDF.
5. **Query score** of a document = sum of TF-IDF of the query terms (bag of words: order irrelevant).
6. Compare documents with cosine similarity of their TF-IDF vectors.

**❓ Why do we use it / why does it work?** Words that appear everywhere (the, wine in wine reviews) do not distinguish documents; IDF → 0 for them. Rare, specific words get high weight.

**📐 Key formula / cost:** TF-IDF = (count/max count) · ln(N/df).

**⚠️ Exam traps:** State the log base and the TF normalisation. A term in all documents has IDF = 0. df counts documents, not occurrences.

### Solved examples

#### Example 1 — Term frequency (normalised by the maximum count)

**Problem.** Collection (N = 3):

- **D1**: the red car stops at the red traffic light
- **D2**: the red bus stops at the yellow traffic light
- **D3**: the blue bus stops at the yellow traffic light

Compute TF for every term of D1.

**Solution.**

| term | count in D1 | TF = count / max count (max = 2) |
|---|---|---|
| at | 1 | 0.500 |
| car | 1 | 0.500 |
| light | 1 | 0.500 |
| red | 2 | 1 |
| stops | 1 | 0.500 |
| the | 2 | 1 |
| traffic | 1 | 0.500 |

**✅ Answer: TF(red,D1)=1, TF(the,D1)=1, all others 0.5**

#### Example 2 — Inverse document frequency

**Problem.** Collection (N = 3):

- **D1**: the red car stops at the red traffic light
- **D2**: the red bus stops at the yellow traffic light
- **D3**: the blue bus stops at the yellow traffic light

Compute df and IDF = ln(3/df) for all terms.

**Solution.**

| term | df | IDF = ln(3/df) |
|---|---|---|
| at | 3 | 0 |
| blue | 1 | 1.099 |
| bus | 2 | 0.405 |
| car | 1 | 1.099 |
| light | 3 | 0 |
| red | 2 | 0.405 |
| stops | 3 | 0 |
| the | 3 | 0 |
| traffic | 3 | 0 |
| yellow | 2 | 0.405 |

"the", "stops", "at", "traffic", "light" appear in every document → IDF 0 (useless for ranking). "car" and "blue" appear in one document → IDF = ln 3 = 1.099 (most distinctive).

**✅ Answer: IDF(the)=0, IDF(red)=IDF(bus)=IDF(yellow)=0.405, IDF(car)=IDF(blue)=1.099**

#### Example 3 — TF-IDF vectors

**Problem.** Collection (N = 3):

- **D1**: the red car stops at the red traffic light
- **D2**: the red bus stops at the yellow traffic light
- **D3**: the blue bus stops at the yellow traffic light

Compute the TF-IDF vectors of all three documents.

**Solution.**

| term | D1 | D2 | D3 |
|---|---|---|---|
| at | 0 | 0 | 0 |
| blue | 0 | 0 | 0.549 |
| bus | 0 | 0.203 | 0.203 |
| car | 0.549 | 0 | 0 |
| light | 0 | 0 | 0 |
| red | 0.405 | 0.203 | 0 |
| stops | 0 | 0 | 0 |
| the | 0 | 0 | 0 |
| traffic | 0 | 0 | 0 |
| yellow | 0 | 0.203 | 0.203 |

**✅ Answer: e.g. TF-IDF(car,D1)=0.549, TF-IDF(red,D1)=0.405, TF-IDF(the,·)=0**

#### Example 4 — Ranking for a query

**Problem.** Collection (N = 3):

- **D1**: the red car stops at the red traffic light
- **D2**: the red bus stops at the yellow traffic light
- **D3**: the blue bus stops at the yellow traffic light

Rank the documents for the query "red car" (sum of TF-IDF of the query terms). Does the order of the query words matter?

**Solution.**

| document | TF-IDF(red) | TF-IDF(car) | score |
|---|---|---|---|
| D1 | 0.405 | 0.549 | 0.955 |
| D2 | 0.203 | 0 | 0.203 |
| D3 | 0 | 0 | 0 |

Ranking: D1 > D2 > D3. The order of query words does **not** matter (bag of words).

**✅ Answer: D1 (0.955) > D2 (0.203) > D3 (0)**

#### Example 5 — Document similarity with cosine

**Problem.** Collection (N = 3):

- **D1**: the red car stops at the red traffic light
- **D2**: the red bus stops at the yellow traffic light
- **D3**: the blue bus stops at the yellow traffic light

Compute the cosine similarity of the TF-IDF vectors for every pair.

**Solution.**

| pair | cosine |
|---|---|
| D1–D2 | 0.343 |
| D2–D3 | 0.378 |
| D1–D3 | 0 |

D2 and D3 share "bus", "yellow" (the distinctive words), so they are the most similar pair.

**✅ Answer: cos(D1,D2)=0.343, cos(D2,D3)=0.378, cos(D1,D3)=0**



---

## 11. Cosine similarity, top-k retrieval (RAG) and MMR

*Typical exam form: compute cosine; rank chunks for a query; choose diverse results with MMR*

**🧠 What is it?** **Cosine similarity** measures the **angle** between two vectors (direction = content). In RAG, the query and the document chunks are embedded as vectors and the **top-k most similar chunks** are retrieved. **MMR** re-ranks to avoid redundant results.

**⚙️ How does it work?**

1. **cos(a,b)** = (a·b) / (‖a‖·‖b‖).
2. Embed the query and all chunks; compute cos(query, chunk) for every chunk.
3. Sort descending and keep the top-k.
4. **MMR:** repeatedly select the chunk maximising λ·sim(q,d) − (1−λ)·max over already selected s of sim(d,s).

**❓ Why do we use it / why does it work?** Cosine ignores vector length (long documents are not favoured) and works well in high dimensions where Euclidean distances become similar. MMR trades relevance against redundancy.

**📐 Key formula / cost:** cos ∈ [−1,1]; 1 = same direction, 0 = orthogonal. MMR(d) = λ·sim(q,d) − (1−λ)·max_s sim(d,s).

**⚠️ Exam traps:** Do not confuse cosine **similarity** (large = similar) with a distance. Normalising vectors makes cosine equal to the dot product.

### Solved examples

#### Example 1 — Direction, not length

**Problem.** Compute cos((1,2),(2,4)), cos((1,2),(2,−1)) and cos((1,2),(−1,−2)).

**Solution.**

- (1,2)·(2,4) = 10; ‖(1,2)‖=√5, ‖(2,4)‖=√20 → 10/(√5·√20) = 1 (same direction, different length).
- (1,2)·(2,−1) = 0 → cos = 0 (orthogonal).
- (1,2)·(−1,−2) = −5 → cos = -1 (opposite).

**✅ Answer: 1, 0, −1**

#### Example 2 — Top-2 retrieval

**Problem.** Query vector q = [1, 1, 0]. Chunk embeddings: {'c1': [2, 2, 0], 'c2': [1, 0, 1], 'c3': [0, 1, 0], 'c4': [1, 1, 1], 'c5': [0, 0, 3]}. Which two chunks does a top-k = 2 retriever return?

**Solution.**

| chunk | vector | q·chunk | ‖chunk‖ | cosine |
|---|---|---|---|---|
| c1 | [2, 2, 0] | 4 | 2.828 | 1 |
| c2 | [1, 0, 1] | 1 | 1.414 | 0.500 |
| c3 | [0, 1, 0] | 1 | 1 | 0.707 |
| c4 | [1, 1, 1] | 2 | 1.732 | 0.816 |
| c5 | [0, 0, 3] | 0 | 3 | 0 |

‖q‖ = √2. Ranking: c1 (1), c4 (0.816), c3 (0.707), c2 (0.500), c5 (0). Top-2 = **c1, c4**. Note that c1 is just a longer copy of q (cosine 1) while its Euclidean distance would be larger.

**✅ Answer: c1 and c4**

#### Example 3 — Cosine vs Euclidean distance

**Problem.** Query (1,1). Document A = (10,10) (same topic, long), document B = (3,0) (different topic, short). Which is closer by cosine, which by Euclidean distance?

**Solution.**

| document | cosine with query | Euclidean distance |
|---|---|---|
| A (10,10) | 1 | 12.728 |
| B (3,0) | 0.707 | 2.236 |

Cosine says A is perfectly similar (same direction). Euclidean distance says B is closer because A is long. For topics/meaning, cosine is the right choice.

**✅ Answer: cosine → A, Euclidean → B**

#### Example 4 — Cosine = dot product after normalisation

**Problem.** Normalise (3,4) and (4,3) to unit length and compute their dot product.

**Solution.**

‖(3,4)‖ = 5 → (0.6, 0.8); ‖(4,3)‖ = 5 → (0.8, 0.6).

Dot product = 0.6·0.8 + 0.8·0.6 = **0.96**. Directly: (3·4+4·3)/(5·5) = 24/25 = 0.96, the same number.

**✅ Answer: 0.96**

#### Example 5 — MMR (λ = 0.7)

**Problem.** Use the chunks of example 2. First pick the most relevant chunk; then choose the second with MMR(d) = 0.7·sim(q,d) − 0.3·max sim(d, selected).

**Solution.**

First pick: **c1** (cos 1).

| candidate | sim(q,d) | max sim(d, c1) | MMR |
|---|---|---|---|
| c2 | 0.500 | 0.500 | 0.200 |
| c3 | 0.707 | 0.707 | 0.283 |
| c4 | 0.816 | 0.816 | 0.327 |
| c5 | 0 | 0 | 0 |

Highest MMR → **c4**. (With λ = 1 we would simply take the next most similar chunk; a smaller λ prefers chunks that differ from what is already selected.)

**✅ Answer: select c1 then c4**



---

## 12. Chunking with overlap and context budgeting (RAG)

*Typical exam form: how many chunks; how much context fits; effect of overlap*

**🧠 What is it?** Splitting documents into **chunks** of fixed size with **overlap** before embedding them, and checking that the retrieved chunks fit into the model's **context window**.

**⚙️ How does it work?**

1. Choose chunk size s and overlap o (in tokens).
2. The chunk stride is s − o.
3. Number of chunks for a document of N tokens (N > s): 1 + ⌈(N − s)/(s − o)⌉.
4. Context budget: system prompt + question + k·s (retrieved chunks) + answer ≤ context window.

**❓ Why do we use it / why does it work?** Too-large chunks dilute the relevant signal; too-small chunks lose context; overlap keeps a sentence from being cut off at a boundary. Retrieved text must fit in the context.

**📐 Key formula / cost:** chunks = 1 + ⌈(N−s)/(s−o)⌉; prompt tokens ≈ k·s + overhead.

**⚠️ Exam traps:** Overlap increases the number of chunks (more storage and cost). Count the question and the answer in the context budget.

### Solved examples

#### Example 1 — Chunks without overlap

**Problem.** A document has 1000 tokens. Chunk size 200, overlap 0. How many chunks?

**Solution.**

Stride = 200 − 0 = 200. 1 + ⌈(1000−200)/200⌉ = 1 + 4 = **5** chunks.

**✅ Answer: 5**

#### Example 2 — Adding overlap

**Problem.** Same document, chunk size 200 but overlap 50. How many chunks and what are the start positions?

**Solution.**

Stride = 150. Chunks = 1 + ⌈800/150⌉ = 1 + ⌈5.33⌉ = **7**.

Start positions: 0, 150, 300, 450, 600, 750, 900 (the last chunk is shorter).

**✅ Answer: 7**

#### Example 3 — Larger document

**Problem.** 5000 tokens, size 500, overlap 100: how many chunks, and how many extra tokens does overlap cost in storage?

**Solution.**

Stride 400 → 1 + ⌈4500/400⌉ = 1 + 12 = **13** chunks.

Tokens stored ≈ 13 chunks × 500 = 6500 vs the original 5000 (30 % more because of overlap).

**✅ Answer: 13**

#### Example 4 — Short document

**Problem.** A note of 300 tokens, chunk size 500: how many chunks?

**Solution.**

N ≤ s, so the whole document is **1** chunk (no splitting needed).

**✅ Answer: 1**

#### Example 5 — Context budget

**Problem.** Context window 4096 tokens, system prompt 200, question 50, answer reserved 500, chunk size 400. How many chunks (top-k) can you retrieve?

**Solution.**

Free space = 4096 − 200 − 50 − 500 = 3346 tokens. k = ⌊3346 / 400⌋ = **8** chunks.

**✅ Answer: 8**



---

## 13. Precision, recall, F1 (regex and classifiers)

*Typical exam form: compute them from counts; fix a regex; choose the metric*

**🧠 What is it?** Metrics for **retrieval/matching/classification**: **precision** = how many of my positives are correct; **recall** = how many of the real positives I found; **F1** = harmonic mean.

**⚙️ How does it work?**

1. Count TP (found and correct), FP (found but wrong = false positive), FN (missed = false negative).
2. Precision = TP/(TP+FP). Recall = TP/(TP+FN).
3. F1 = 2·P·R/(P+R).
4. Regex fixing: false negatives → loosen the pattern (raise recall); false positives → tighten it (raise precision).

**❓ Why do we use it / why does it work?** Accuracy hides problems on imbalanced data; precision and recall show the two kinds of errors separately. The lecture uses them to improve a regex iteratively.

**📐 Key formula / cost:** P = TP/(TP+FP), R = TP/(TP+FN), F1 = 2PR/(P+R).

**⚠️ Exam traps:** FP hurts precision, FN hurts recall. High accuracy can be meaningless when one class is rare. F1 uses the harmonic, not the arithmetic, mean.

### Solved examples

#### Example 1 — Regex iteration: "the" (lowercase, no boundaries)

**Problem.** Text: "The other theology teacher said the idea is there, but The end of the thing then came."

Goal: find every word "the"/"The" (there are 4). Pattern `the`. Compute TP, FP, FN, precision, recall, F1.

**Solution.**

Matches found: 6 (positions [5, 10, 32, 44, 66, 76]).

TP = 2, FP = 4 (e.g. "other", "theology", "there", "then", "thing"), FN = 2.

Precision = 2/6 = 0.333; recall = 2/4 = 0.500; F1 = 0.400.

**✅ Answer: P = 0.333, R = 0.500, F1 = 0.400**

#### Example 2 — Regex iteration: [tT]he (adds capital)

**Problem.** Text: "The other theology teacher said the idea is there, but The end of the thing then came."

Goal: find every word "the"/"The" (there are 4). Pattern `[tT]he`. Compute TP, FP, FN, precision, recall, F1.

**Solution.**

Matches found: 8 (positions [0, 5, 10, 32, 44, 55, 66, 76]).

TP = 4, FP = 4 (e.g. "other", "theology", "there", "then", "thing"), FN = 0.

Precision = 4/8 = 0.500; recall = 4/4 = 1; F1 = 0.667.

**✅ Answer: P = 0.500, R = 1, F1 = 0.667**

#### Example 3 — Regex iteration: \b[tT]he\b (word boundaries)

**Problem.** Text: "The other theology teacher said the idea is there, but The end of the thing then came."

Goal: find every word "the"/"The" (there are 4). Pattern `\b[tT]he\b`. Compute TP, FP, FN, precision, recall, F1.

**Solution.**

Matches found: 4 (positions [0, 32, 55, 66]).

TP = 4, FP = 0 (e.g. "other", "theology", "there", "then", "thing"), FN = 0.

Precision = 4/4 = 1; recall = 4/4 = 1; F1 = 1.

**✅ Answer: P = 1, R = 1, F1 = 1**

#### Example 4 — Spam filter on imbalanced data

**Problem.** 1000 emails: TP = 40, FP = 10, FN = 20, TN = 930. Compute accuracy, precision, recall, F1.

**Solution.**

Accuracy = (40+930)/1000 = 0.970.

Precision = 40/50 = 0.800. Recall = 40/60 = 0.667. F1 = 2·0.800·0.667/(0.800+0.667) = 0.727.

Accuracy looks great (97 %) although one third of the spam is missed (recall 0.667): accuracy is misleading when classes are imbalanced.

**✅ Answer: accuracy 0.970, precision 0.800, recall 0.667, F1 0.727**

#### Example 5 — Retrieval: top-5 results

**Problem.** A search returns 5 documents, 3 of them relevant. There are 6 relevant documents in total. Compute precision@5 and recall@5.

**Solution.**

Precision@5 = 3/5 = 0.6. Recall@5 = 3/6 = 0.5. F1 = 2·0.6·0.5/(0.6+0.5) = 0.545.

**✅ Answer: P@5 = 0.6, R@5 = 0.5, F1 = 0.545**



# PART III — Neural network and Transformer algorithms (decks 07, 08, 09)

Forward passes, attention, tokenisation and routing.



---

## 14. Feed-forward layer, activations, softmax and cross-entropy, one gradient step

*Typical exam form: compute a small forward pass; softmax + loss; one gradient-descent update*

**🧠 What is it?** A layer computes **h = σ(Wx + b)**: a weighted sum of the inputs plus bias, passed through a non-linearity. Training minimises a loss by **gradient descent**; gradients come from the **chain rule (backpropagation)**.

**⚙️ How does it work?**

1. **Linear part:** z = Wx + b.
2. **Activation:** sigmoid 1/(1+e^−z), tanh, ReLU max(0,z), softmax for class probabilities.
3. **Loss:** cross-entropy −ln p(correct class) or squared error.
4. **Gradient** of the loss w.r.t. each weight by the chain rule.
5. **Update:** w ← w − η·∂L/∂w (η = learning rate).

**❓ Why do we use it / why does it work?** Without a non-linearity, stacked layers collapse to one linear map. Gradient descent moves the weights in the direction that reduces the loss; backpropagation computes all gradients efficiently.

**📐 Key formula / cost:** h = σ(Wx+b); w ← w − η ∂L/∂w; softmax pᵢ = e^zᵢ/Σe^zⱼ.

**⚠️ Exam traps:** Apply the bias **before** the activation. Softmax outputs sum to 1. ReLU can "die" (always 0). Keep track of shapes (W is out×in).

### Solved examples

#### Example 1 — One sigmoid neuron

**Problem.** Input x = (1, 2), weights w = (0.5, −1), bias b = 0.5. Compute the output with a sigmoid.

**Solution.**

z = 0.5·1 + (−1)·2 + 0.5 = **-1**. Output = σ(z) = 1/(1+e^1) = **0.2689**.

**✅ Answer: 0.2689**

#### Example 2 — A 2→2 layer with ReLU

**Problem.** W = [[1, −1],[0.5, 2]], b = (0, −1), x = (2, 1).

**Solution.**

z₁ = 1·2 + (−1)·1 + 0 = 1; z₂ = 0.5·2 + 2·1 − 1 = 2. ReLU: max(0,z) → h = (1, 2).

**✅ Answer: h = (1, 2)**

#### Example 3 — Softmax and cross-entropy

**Problem.** Logits (2.0, 1.0, 0.1); the correct class is class 0. Compute the probabilities and the cross-entropy loss.

**Solution.**

e^2.0 = 7.389, e^1.0 = 2.718, e^0.1 = 1.105; sum = 11.213.

Probabilities: (0.6590, 0.2424, 0.0986). Loss = −ln p₀ = −ln 0.6590 = **0.4170**.

**✅ Answer: p = (0.659, 0.242, 0.099), loss = 0.417**

#### Example 4 — One gradient-descent step

**Problem.** Model ŷ = w·x with w = 0.5, input x = 2, target t = 3, loss L = (ŷ − t)², learning rate 0.1. Do one update.

**Solution.**

ŷ = 0.5·2 = 1; L = (1 − 3)² = 4.

Gradient (chain rule): ∂L/∂w = 2(ŷ − t)·x = 2·(-2)·2 = **-8**.

Update: w ← 0.5 − 0.1·(-8) = **1.300**. New prediction 1.300·2 = 2.600, new loss 0.160 (smaller).

**✅ Answer: w = 1.300**

#### Example 5 — Two layers with tanh then sigmoid

**Problem.** x = (1,2); layer 1: W₁ = [[0.5, −0.5],[1, 1]], b₁ = (0, 0.5) with tanh; layer 2: W₂ = [1, −1], b₂ = 0.2 with sigmoid. Compute the output.

**Solution.**

z₁ = (0.5·1 − 0.5·2, 1·1 + 1·2 + 0.5) = (-0.500, 3.500). tanh → h = (-0.4621, 0.9982).

z₂ = 1·-0.4621 − 1·0.9982 + 0.2 = -1.2603. Output σ(z₂) = **0.2209**.

**✅ Answer: 0.2209**



---

## 15. Word2Vec skip-gram with negative sampling

*Typical exam form: generate training pairs; compute the score, loss and one update; subsampling probability*

**🧠 What is it?** A shallow network that learns **word embeddings**: for a target word it should give a high score to words that really occur nearby (**positives**) and a low score to random words (**negatives**).

**⚙️ How does it work?**

1. Choose a window size c. For every target word, the words within ±c positions are **positive** context words (label 1).
2. Sample k random words as **negatives** (label 0), by frequency^(3/4).
3. **Score** = dot product of the target vector v and context vector u; probability σ(u·v).
4. **Loss** for one positive and k negatives: −ln σ(u₊·v) − Σ ln σ(−uₖ·v).
5. **Gradient step** updates v and the u vectors; after training the embedding matrix rows are the word vectors.
6. **Subsampling:** discard frequent word w with probability 1 − √(t/f(w)), t ≈ 10⁻⁵.

**❓ Why do we use it / why does it work?** The full softmax over a vocabulary of 10⁵ words is too expensive; k+1 binary decisions give almost the same embeddings at a fraction of the cost. Words that share contexts get similar vectors (distributional hypothesis).

**📐 Key formula / cost:** L = −ln σ(u₊·v) − Σₖ ln σ(−uₖ·v); ∂L/∂v = (σ(u₊·v) − 1)u₊ + Σ σ(uₖ·v)uₖ.

**⚠️ Exam traps:** Negatives must not be in the true context. Two embedding matrices (target and context) exist; the lecture takes the hidden-layer rows as embeddings. Typical k: 5–20 (small data), 2–5 (large data).

### Solved examples

#### Example 1 — Training pairs from a sentence

**Problem.** Sentence: "let's go see a movie at the cinema". Window c = 2, target "movie". List the positive pairs.

**Solution.**

Words: 0:let's, 1:go, 2:see, 3:a, 4:movie, 5:at, 6:the, 7:cinema. The target is at position 4; positions 2 to 6 (excluding itself) are the context.

Positive pairs (target, context, label 1): (movie, see), (movie, a), (movie, at), (movie, the).

Negative pairs (label 0) are random words that are **not** in this window, e.g. (movie, glass), (movie, autonomy).

**✅ Answer: 4 positive pairs: see, a, at, the**

#### Example 2 — Score of one pair

**Problem.** Target vector v = [0.2, 0.5, -0.1], context vector u = [0.4, 0.1, 0.3] (3-dimensional for simplicity). Compute the dot product and the probability that the pair is a real neighbour.

**Solution.**

u·v = 0.4·0.2 + 0.1·0.5 + 0.3·(−0.1) = 0.080 + 0.050 − 0.030 = **0.100**.

P(real) = σ(0.100) = **0.5250**.

**✅ Answer: dot = 0.100, probability = 0.5250**

#### Example 3 — Loss with two negatives

**Problem.** Use v and u from example 2. Negatives: n₁ = [-0.3, 0.2, 0.4], n₂ = [0.1, -0.6, 0.2]. Compute the loss L = −ln σ(u·v) − ln σ(−n₁·v) − ln σ(−n₂·v).

**Solution.**

- positive: u·v = 0.100 → −ln σ(0.100) = 0.6444
- negative 1: n₁·v = 0 → −ln σ(−0) = 0.6931
- negative 2: n₂·v = -0.300 → −ln σ(−-0.300) = 0.5544

Loss = 0.6444 + 0.6931 + 0.5544 = **1.8919**.

**✅ Answer: 1.8919**

#### Example 4 — One gradient step on the target vector

**Problem.** Continue with example 3 and update v with learning rate 0.1 using ∂L/∂v = (σ(u·v) − 1)u + σ(n₁·v)n₁ + σ(n₂·v)n₂.

**Solution.**

σ(u·v) = 0.5250; σ(n₁·v) = 0.5000; σ(n₂·v) = 0.4256.

Gradient = (-0.4750)·u + 0.5000·n₁ + 0.4256·n₂ = (-0.2975, -0.2028, 0.1426).

Update v ← v − 0.1·gradient = (0.2297, 0.5203, -0.1143). New loss = 1.8769 (was 1.8919).

**✅ Answer: v = (0.230, 0.520, -0.114); loss 1.892 → 1.877**

#### Example 5 — Subsampling and the negative-sampling distribution

**Problem.** Word frequencies f: the = 5 %, movie = 0.02 %, cinema = 0.001 %. With t = 10⁻⁵: discard probabilities and negative-sampling probabilities (∝ f^0.75).

**Solution.**

| word | f | P(discard) = 1 − √(t/f) | f^0.75 | P(negative) = f^0.75 / Σ |
|---|---|---|---|---|
| the | 0.05 | 0.9859 | 0.105737 | 0.9827 |
| movie | 0.0002 | 0.7764 | 0.001682 | 0.0156 |
| cinema | 1e-05 | 0 | 1.77828e-04 | 0.0017 |

"the" is thrown away 98.6 % of the time; "cinema" (f = t) is never discarded. The 3/4 power flattens the distribution so that rare words are sampled more often as negatives than their raw frequency suggests.

**✅ Answer: P(discard the) = 0.986, movie = 0.776, cinema = 0**



---

## 16. Scaled dot-product attention (single head, masks, multi-head)

*Typical exam form: compute the attention output for given Q, K, V; explain the √d_k scaling; causal mask; shapes and parameter counts*

**🧠 What is it?** A differentiable look-up: each **query** is compared with all **keys**; the softmax of the scores gives weights; the output is the weighted sum of the **values**.

**⚙️ How does it work?**

1. Compute scores S = Q·Kᵀ (queries × keys).
2. **Scale:** S ← S / √d_k.
3. **Mask** (decoder): set forbidden positions (future tokens) to −∞.
4. **Softmax** over the key dimension (each row sums to 1) → weights W.
5. **Output** = W·V.
6. **Multi-head:** do this h times with different projections (d_k = d_model/h), concatenate, multiply by W_O.

**❓ Why do we use it / why does it work?** Dot products of d_k-dimensional vectors have variance d_k, so large d_k pushes softmax into saturation with tiny gradients. Dividing by √d_k restores unit variance. The whole computation is matrix multiplication → fully parallel.

**📐 Key formula / cost:** Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V; time O(n²·d), memory O(n²) for the score matrix.

**⚠️ Exam traps:** Softmax is **row-wise over keys**. Mask **before** softmax (−∞). Scale by √d_k (not d_k). Causal mask only in decoder self-attention.

### Solved examples

#### Example 1 — Two tokens, identity queries and keys

**Problem.** Q = K = I (2×2), V = [[1,2],[3,4]], d_k = 2. Compute the output.

**Solution.**

QKᵀ = I; ÷√2 → [[0.707, 0],[0, 0.707]].

Row-wise softmax: e^0.707 = 2.028, e^0 = 1 → weights [0.670, 0.330] and [0.330, 0.670].

Output = W·V:

|  | c0 | c1 |
|---|---|---|
| r0 | 1.660 | 2.660 |
| r1 | 2.340 | 3.340 |

**✅ Answer: output rows (1.66, 2.66) and (2.34, 3.34)**

#### Example 2 — One query, three keys

**Problem.** q = (1, 2); keys (1,0), (0,1), (1,1); values (1,0), (0,1), (1,1); d_k = 2.

**Solution.**

Scores q·k = [1, 2, 3] → ÷√2 = (0.707, 1.414, 2.121). Softmax = (0.140, 0.284, 0.576). Output = Σ wᵢ·vᵢ = (0.716, 0.860).

**✅ Answer: (0.716, 0.860)**

#### Example 3 — Causal mask (decoder self-attention)

**Problem.** Three tokens with Q = K = V = X = [[1,0],[0,1],[1,1]], d_k = 2. Compute the masked attention weights and the output.

**Solution.**

Scores QKᵀ/√2:

|  | c0 | c1 | c2 |
|---|---|---|---|
| r0 | 0.707 | 0 | 0.707 |
| r1 | 0 | 0.707 | 0.707 |
| r2 | 0.707 | 0.707 | 1.414 |

Mask the upper triangle (future tokens) with −∞:

|  | c0 | c1 | c2 |
|---|---|---|---|
| r0 | 0.707 | −∞ | −∞ |
| r1 | 0 | 0.707 | −∞ |
| r2 | 0.707 | 0.707 | 1.414 |

Row-wise softmax (e^−∞ = 0):

|  | c0 | c1 | c2 |
|---|---|---|---|
| r0 | 1 | 0 | 0 |
| r1 | 0.330 | 0.670 | 0 |
| r2 | 0.248 | 0.248 | 0.503 |

Output = W·V:

|  | c0 | c1 |
|---|---|---|
| r0 | 1 | 0 |
| r1 | 0.330 | 0.670 |
| r2 | 0.752 | 0.752 |

Token 1 can only see itself, so its output equals its value (1, 0).

**✅ Answer: first row of the output = (1, 0); weights are lower-triangular**

#### Example 4 — Why divide by √d_k?

**Problem.** For d_k = 64 the raw dot products of random vectors have standard deviation √64 = 8. Suppose the raw scores of three keys are (16, 8, 0). Compare the softmax weights with and without scaling by √d_k = 8.

**Solution.**

|  | scores | softmax |
|---|---|---|
| without scaling | [16, 8, 0] | 0.9997, 3.354e-04, 1.125e-07 |
| with ÷8 | [2.0, 1.0, 0.0] | 0.6652, 0.2447, 0.0900 |

Without scaling the softmax is almost one-hot (0.9997), so the gradient (≈ p(1−p)) is almost 0 and learning stalls ("vanishing gradient"). With scaling the weights stay soft (0.665, 0.245, 0.090) and the gradient is healthy.

**✅ Answer: scaling keeps weights (0.665, 0.245, 0.090) instead of nearly one-hot (0.9997, 3.354e-04, 1.125e-07)**

#### Example 5 — Multi-head shapes and parameters

**Problem.** d_model = 512, h = 8 heads, sequence length n = 10. Give d_k, the shapes, and the number of attention parameters (ignoring biases). For cross-attention with an encoder of length 10 and a decoder of length 4, what is the score matrix shape?

**Solution.**

- d_k = d_v = 512/8 = **64**.
- Per head: Q, K, V are 10×64; scores QKᵀ are **10×10**; output is 10×64.
- Concatenating 8 heads gives 10×512; multiplied by W_O (512×512) → 10×512.
- Parameters: W_Q, W_K, W_V: 3 · 512 · 512 = 786432 (8 heads of 512×64 each); W_O: 512·512 = 262144. **Total = 4·512² = 1048576.**
- Cross-attention: queries come from the decoder (4×64), keys/values from the encoder (10×64) → scores **4×10**.

**✅ Answer: d_k = 64, scores 10×10, 1,048,576 parameters; cross-attention scores 4×10**



---

## 17. Sinusoidal positional encoding

*Typical exam form: compute the encoding vector for a position; explain why it is needed*

**🧠 What is it?** A vector added to each token embedding so that the order of tokens is known (attention itself is order-blind).

**⚙️ How does it work?**

1. For position pos and dimension pair i: PE(pos, 2i) = sin(pos / 10000^(2i/d)), PE(pos, 2i+1) = cos(pos / 10000^(2i/d)).
2. Compute the angle pos/10000^(2i/d) for every pair.
3. Fill even dimensions with sin, odd dimensions with cos.
4. Add the vector to the token embedding.

**❓ Why do we use it / why does it work?** Every position gets a unique pattern; different dimensions use different wavelengths (from 2π to 10000·2π), and the difference between positions can be learned as a simple function. It also extrapolates to longer sequences.

**📐 Key formula / cost:** PE(pos,2i)=sin(pos/10000^{2i/d}); PE(pos,2i+1)=cos(pos/10000^{2i/d}).

**⚠️ Exam traps:** Use d (the model dimension) in the exponent, not the number of pairs. Angles are in radians. Modern LLMs use RoPE instead.

### Solved examples

#### Example 1 — Position 0, d_model = 4

**Problem.** Compute PE(0) for d_model = 4.

**Solution.**

Pair i = 0: divisor 10000^0 = 1 → angle = 0 → sin = 0, cos = 1.

Pair i = 1: divisor 10000^(2/4) = 100 → angle = 0 → sin = 0, cos = 1.

PE(0) = (0, 1, 0, 1).

**✅ Answer: (0, 1, 0, 1)**

#### Example 2 — Position 1, d_model = 4

**Problem.** Compute PE(1) for d_model = 4.

**Solution.**

Pair i = 0: divisor 10000^0 = 1 → angle = 1 → sin = 0.8415, cos = 0.5403.

Pair i = 1: divisor 10000^(2/4) = 100 → angle = 0.0100 → sin = 0.0100, cos = 1.0000.

PE(1) = (0.8415, 0.5403, 0.0100, 1.0000).

**✅ Answer: (0.8415, 0.5403, 0.0100, 1.0000)**

#### Example 3 — Position 2, d_model = 4

**Problem.** Compute PE(2) for d_model = 4.

**Solution.**

Pair i = 0: divisor 10000^0 = 1 → angle = 2 → sin = 0.9093, cos = -0.4161.

Pair i = 1: divisor 10000^(2/4) = 100 → angle = 0.0200 → sin = 0.0200, cos = 0.9998.

PE(2) = (0.9093, -0.4161, 0.0200, 0.9998).

**✅ Answer: (0.9093, -0.4161, 0.0200, 0.9998)**

#### Example 4 — Positions differ

**Problem.** Compute the dot product PE(1)·PE(2) and PE(1)·PE(10) for d_model = 4 to show that nearby positions are more similar.

**Solution.**

PE(1) = (0.841, 0.540, 0.010, 1.000), PE(2) = (0.909, -0.416, 0.020, 1.000), PE(10) = (-0.544, -0.839, 0.100, 0.995).

PE(1)·PE(2) = 1.540;  PE(1)·PE(10) = 0.085.

**✅ Answer: the nearer positions have the larger dot product (1.540 vs 0.085)**

#### Example 5 — Wavelengths for d_model = 512

**Problem.** What are the wavelength of the fastest and the slowest dimension pair for d_model = 512?

**Solution.**

Wavelength of pair i = 2π · 10000^(2i/d). Fastest (i = 0): 2π ≈ **6.28** positions. Slowest (i = 255): 2π · 10000^(510/512) ≈ **60611** positions.

**✅ Answer: about 6.28 and about 61,000 positions**



---

## 18. Byte-Pair Encoding (BPE) tokenizer training and encoding

*Typical exam form: run the merges on a small word-frequency list; tokenise a new word*

**🧠 What is it?** A **subword tokenizer**: starts from characters and repeatedly **merges the most frequent adjacent pair** into a new symbol, recording the merge rules in order.

**⚙️ How does it work?**

1. Write each word as a sequence of characters with its frequency.
2. **Count all adjacent pairs**, weighted by word frequency.
3. **Merge** the most frequent pair everywhere; record the rule; update the words.
4. Repeat until the desired vocabulary size (number of merges).
5. **Encode a new word:** split into characters, then apply the learned rules **in the order they were learned**.

**❓ Why do we use it / why does it work?** Word vocabularies are huge and open-ended; character sequences are too long. BPE keeps frequent words whole and splits rare words into known pieces (no unknown-word problem with byte-level BPE).

**📐 Key formula / cost:** vocabulary size = base symbols + number of merges.

**⚠️ Exam traps:** Counts are weighted by word frequency. Rules are applied in learning order. State your tie-break rule (here: alphabetical). Unknown characters (e.g. "m" in "mug") give [UNK] unless bytes are the base alphabet.

### Solved examples

#### Example 1 — The exam example: (4 ah), (10 ha), (3 aha)

**Problem.** Run 3 BPE merges on the word frequencies {'ah': 4, 'ha': 10, 'aha': 3}.

**Solution.**

Start: a h×4, h a×10, a h a×3.

**Merge 1.** Pair counts (top): (h,a)=13, (a,h)=7 → merge **(h, a)** (count 13) → new symbol "ha".

**Merge 2.** Pair counts (top): (a,h)=4, (a,ha)=3 → merge **(a, h)** (count 4) → new symbol "ah".

**Merge 3.** Pair counts (top): (a,ha)=3 → merge **(a, ha)** (count 3) → new symbol "aha".

Final corpus: ah×4, ha×10, aha×3.

**✅ Answer: merges: h+a→ha, a+h→ah, a+ha→aha**

#### Example 2 — Lecture example: hug, pug, pun, bun, hugs

**Problem.** Run 3 BPE merges on the word frequencies {'hug': 10, 'pug': 5, 'pun': 12, 'bun': 4, 'hugs': 5}.

**Solution.**

Start: h u g×10, p u g×5, p u n×12, b u n×4, h u g s×5.

**Merge 1.** Pair counts (top): (u,g)=20, (p,u)=17, (u,n)=16, (h,u)=15 → merge **(u, g)** (count 20) → new symbol "ug".

**Merge 2.** Pair counts (top): (u,n)=16, (h,ug)=15, (p,u)=12, (p,ug)=5 → merge **(u, n)** (count 16) → new symbol "un".

**Merge 3.** Pair counts (top): (h,ug)=15, (p,un)=12, (p,ug)=5, (ug,s)=5 → merge **(h, ug)** (count 15) → new symbol "hug".

Final corpus: hug×10, p ug×5, p un×12, b un×4, hug s×5.

**✅ Answer: merges: u+g→ug, u+n→un, h+ug→hug**

#### Example 3 — Classic Sennrich corpus (low, lower, newest, widest)

**Problem.** Run 6 BPE merges on the word frequencies {'low': 5, 'lower': 2, 'newest': 6, 'widest': 3} (with end-of-word marker `</w>`).

**Solution.**

Start: l o w </w>×5, l o w e r </w>×2, n e w e s t </w>×6, w i d e s t </w>×3.

**Merge 1.** Pair counts (top): (e,s)=9, (s,t)=9, (t,</w>)=9, (w,e)=8 → merge **(e, s)** (count 9) [tie: alphabetical] → new symbol "es".

**Merge 2.** Pair counts (top): (es,t)=9, (t,</w>)=9, (l,o)=7, (o,w)=7 → merge **(es, t)** (count 9) [tie: alphabetical] → new symbol "est".

**Merge 3.** Pair counts (top): (est,</w>)=9, (l,o)=7, (o,w)=7, (e,w)=6 → merge **(est, </w>)** (count 9) → new symbol "est</w>".

**Merge 4.** Pair counts (top): (l,o)=7, (o,w)=7, (e,w)=6, (n,e)=6 → merge **(l, o)** (count 7) [tie: alphabetical] → new symbol "lo".

**Merge 5.** Pair counts (top): (lo,w)=7, (e,w)=6, (n,e)=6, (w,est</w>)=6 → merge **(lo, w)** (count 7) → new symbol "low".

**Merge 6.** Pair counts (top): (e,w)=6, (n,e)=6, (w,est</w>)=6, (low,</w>)=5 → merge **(e, w)** (count 6) [tie: alphabetical] → new symbol "ew".

Final corpus: low </w>×5, low e r </w>×2, n ew est</w>×6, w i d est</w>×3.

**✅ Answer: merges: e+s→es, es+t→est, est+</w>→est</w>, l+o→lo, lo+w→low, e+w→ew**

#### Example 4 — Encoding new words with the rules of example 2

**Problem.** Rules (in order): u+g, u+n, h+ug. Tokenise bug, mug, thug, hugs, pun.

**Solution.**

Start from characters and apply the rules in order:

| word | tokens |
|---|---|
| bug | b ug |
| mug | m ug |
| thug | t hug |
| hugs | hug s |
| pun | p un |

Tokens such as "m" or "t" that are not in the base alphabet are unknown ([UNK]) unless the base alphabet is all 256 bytes (byte-level BPE).

**✅ Answer: bug → [b, ug]; mug → [m(unknown), ug]; thug → [t(unknown), hug]; hugs → [hug, s]; pun → [p, un]**

#### Example 5 — Vocabulary size and compression

**Problem.** For example 2 (3 merges): how big is the vocabulary and how many tokens does the corpus need before and after?

**Solution.**

Base symbols: 7 (b, g, h, n, p, s, u). After 3 merges: vocabulary = 7 + 3 = **10** (adds ug, un, hug).

Tokens needed for the whole corpus (weighted by frequency): before = 113, after = 62 (**45 % fewer tokens**).

**✅ Answer: vocabulary 10, tokens 113 → 62**



---

## 19. Mixture-of-Experts routing (top-k gating)

*Typical exam form: route a token; compute active vs total parameters; capacity and load balancing*

**🧠 What is it?** A Transformer block whose feed-forward layer is replaced by **several expert FFNs** and a **router** that sends each token to its **top-k experts**; the experts' outputs are combined with the gate weights.

**⚙️ How does it work?**

1. Router: logits = W_g · x (one per expert).
2. Softmax → gate probabilities; keep the **top-k** and **renormalise** them.
3. Output y = Σ over chosen experts g_e · Expert_e(x).
4. Only the chosen experts run → compute per token is small, but **all experts must be in memory**.
5. Add an **auxiliary load-balancing loss** so that experts get similar numbers of tokens.

**❓ Why do we use it / why does it work?** Capacity (number of parameters) grows without growing the FLOPs per token (conditional computation).

**📐 Key formula / cost:** y = Σ_{e∈top-k} g_e·E_e(x); active parameters = shared + k·(expert size).

**⚠️ Exam traps:** Memory = **total** parameters; compute = **active** parameters. Router collapse (few experts get everything) needs a balancing loss. Switch routing uses k = 1.

### Solved examples

#### Example 1 — Top-2 gate weights

**Problem.** Router logits for 4 experts: [2.0, 1.0, 0.5, -1.0]. Compute the gate weights with top-2 routing.

**Solution.**

Softmax: (0.6095, 0.2242, 0.1360, 0.0303).

Top-2 = experts [1, 2] with 0.6095 and 0.2242; sum 0.8337. Renormalise: weights **0.7311** and **0.2689**.

**✅ Answer: experts [1, 2] with weights 0.731 / 0.269**

#### Example 2 — Combining expert outputs

**Problem.** If the two chosen experts output the scalar values 3.0 and 5.0 for this token, what is the layer output?

**Solution.**

y = 0.7311·3.0 + 0.2689·5.0 = **3.5379**.

**✅ Answer: 3.5379**

#### Example 3 — Mixtral 8×7B: total vs active parameters

**Problem.** Mixtral has 8 experts per layer and uses top-2. Total ≈ 46.7 B parameters, active per token ≈ 12.9 B. How large are the shared part and one expert-set?

**Solution.**

Let S = shared parameters and E = parameters of all experts of one expert index (8 experts). Then S + 8E = 46.7 and S + 2E = 12.9 (two active experts).

Subtract: 6E = 33.8 → E = 5.63 B; S = 1.63 B.

So each expert holds ≈ 5.63 B, the shared part (attention, embeddings) ≈ 1.63 B.

**✅ Answer: E ≈ 5.63 B per expert, shared ≈ 1.63 B**

#### Example 4 — Memory versus compute

**Problem.** For Mixtral (example 3) at 16-bit: how much memory do the weights need and how does the compute per token compare with a dense model of the same total size?

**Solution.**

Memory: 46.7 B × 2 bytes = **93.4 GB** (all experts must be loaded).

Compute per token ∝ active parameters: 12.9 B instead of 46.7 B → **28 %** of the FLOPs of a dense 46.7 B model (about like a 13 B dense model).

**✅ Answer: 93.4 GB memory, ≈28 % of the dense compute**

#### Example 5 — Switch routing with capacity (k = 1)

**Problem.** 16 tokens, 4 experts, capacity factor 1.25. The router sends [7, 5, 3, 1] tokens to experts 1–4. How many tokens are dropped, and what does load balancing aim for?

**Solution.**

Capacity per expert = (16/4)·1.25 = **5** tokens.

Expert 1 receives 7 → 2 overflow; expert 2 receives 5 → fits; experts 3, 4 are under-used.

Dropped tokens = **2** (they pass through the residual connection unchanged). Perfect balance would be 4 tokens per expert; the auxiliary loss pushes the router towards that.

**✅ Answer: capacity 5, 2 tokens dropped**



---

## 20. LoRA / QLoRA parameter-efficient fine-tuning

*Typical exam form: count trainable parameters; compute the merged weight; memory of LoRA vs full fine-tuning*

**🧠 What is it?** Instead of updating a big weight matrix W (d×k), **freeze W** and learn a small **low-rank update ΔW = B·A** with B (d×r), A (r×k), r ≪ d. The layer computes **h = Wx + (α/r)·B·A·x**.

**⚙️ How does it work?**

1. Freeze the pretrained W. Add two small trainable matrices A (r×k, random init) and B (d×r, **zero init**) → ΔW = 0 at the start.
2. Train only A and B (typically on the attention matrices W_Q, W_V, or on all linear layers).
3. Scale the update by α/r.
4. **Inference:** merge W' = W + (α/r)·B·A → no extra latency; adapters are tiny files and can be swapped per task.
5. **QLoRA:** keep the frozen W in **4-bit (NF4)**, train LoRA adapters in 16-bit; plus double quantization and paged optimizers.

**❓ Why do we use it / why does it work?** Fine-tuning updates have low intrinsic rank, so a rank-r update captures most of the benefit with a fraction of the parameters. Fewer trainable parameters means far less optimizer/gradient memory and less overfitting.

**📐 Key formula / cost:** Params per adapted matrix = r·(d+k) instead of d·k; trainable fraction ≈ r(d+k)/(dk).

**⚠️ Exam traps:** B is initialised to **zero** (not A). Optimizer states are needed only for the LoRA parameters. The base weights still have to sit in memory (QLoRA shrinks them). Rank r and α are hyper-parameters.

### Solved examples

#### Example 1 — Parameters of one matrix

**Problem.** W is 4096×4096. How many parameters does a full update need and how many does LoRA with r = 8 need?

**Solution.**

Full: 4096·4096 = **16777216**.

LoRA: A is 8×4096 = 32768, B is 4096×8 = 32768 → **65536** parameters = 0.39 % of the full matrix (256× fewer).

**✅ Answer: 65536 vs 16777216 (0.39 %)**

#### Example 2 — LLaMA-7B, only W_Q and W_V, r = 8

**Problem.** 32 layers, d = 4096. LoRA on W_Q and W_V in each layer with r = 8. How many trainable parameters and which share of 7 B?

**Solution.**

Per matrix 65,536; 2 matrices per layer → 131,072; 32 layers → **4194304** trainable parameters.

Share = 4194304 / 7·10⁹ = **0.060 %**.

**✅ Answer: 4194304 parameters ≈ 0.06 %**

#### Example 3 — All linear layers (QLoRA style)

**Problem.** Same model, r = 8, adapters on W_Q, W_K, W_V, W_O (4096×4096) and on the three MLP matrices (4096×11008) in all 32 layers.

**Solution.**

Attention: 4 matrices · 8·(4096+4096) = 262144 per layer.

MLP: 3 matrices · 8·(4096+11008) = 362496 per layer.

Per layer 624640; ×32 = **19988480** ≈ 0.29 % of 7 B.

**✅ Answer: 19988480 trainable ≈ 0.29 %**

#### Example 4 — Merging the adapter by hand

**Problem.** W = [[1,2],[0,1]], B = [[1],[0.5]] (2×1), A = [[0.2, 0.4]] (1×2), r = 1, α = 2 (scale α/r = 2), x = (1, 2). Compute the output both ways.

**Solution.**

BA = [[0.2, 0.4],[0.1, 0.2]]; ×2 → ΔW = [[0.400, 0.800],[0.200, 0.400]].

Merged: W' = W + ΔW = [[1.400, 2.800],[0.200, 1.400]].

Two-path: Wx = (5, 2); Ax = 0.2·1 + 0.4·2 = 1; B·Ax scaled = 2·(1, 0.5)·1 = (2, 1); sum = (7, 3).

Merged: W'x = (7, 3). **Identical** — so LoRA adds no inference cost after merging.

**✅ Answer: output (7, 3) both ways**

#### Example 5 — Memory: full fine-tuning vs LoRA vs QLoRA (7 B model)

**Problem.** Estimate the memory for weights/gradients/optimizer (ignore activations). Full fine-tuning with mixed precision and Adam: 16-bit weights (2 B), 16-bit gradients (2 B), fp32 master weights (4 B), Adam m and v (4 B + 4 B).

**Solution.**

- **Full:** (2+2+4+4+4) = 16 bytes per parameter → 7·10⁹·16 = **112 GB**.
- **LoRA (16-bit base):** frozen weights 7·10⁹·2 = **14 GB** + tiny adapter states (4.2 M·16 B ≈ 0.07 GB).
- **QLoRA (4-bit base):** 7·10⁹·0.5 = **3.5 GB** + adapters + activations → fits a single 24 GB (even 16 GB) GPU.

**✅ Answer: full ≈ 112 GB, LoRA ≈ 14 GB, QLoRA ≈ 3.5 GB (plus overhead)**



---

## 21. Quantization (absmax int8, zero-point, 4-bit, group-wise)

*Typical exam form: quantise and dequantise a vector; compute the rounding error; memory savings*

**🧠 What is it?** Store weights with fewer bits (float32/16 → int8/int4) plus a **scale factor** so that they can be mapped back approximately.

**⚙️ How does it work?**

1. **Absmax (symmetric):** scale s = max|x| / (2^(b−1) − 1) (127 for int8, 7 for int4).
2. Quantise: q = round(x / s). Dequantise: x̂ = q · s.
3. **Zero-point (asymmetric):** s = (max − min)/(2^b − 1), z = round(−min/s), q = round(x/s) + z.
4. **Group-wise:** use a separate scale per block of e.g. 64 weights, so a single outlier does not ruin the others.
5. Error per value ≤ s/2 (rounding).

**❓ Why do we use it / why does it work?** Memory and bandwidth are the bottleneck of LLM inference; 4× smaller weights (fp32 → int8) or 8× (→ int4) make big models fit and run faster, at a small accuracy loss.

**📐 Key formula / cost:** memory = parameters × bits / 8; |error| ≤ s/2.

**⚠️ Exam traps:** One outlier inflates the scale and crushes the resolution of all other values (→ group-wise scales, LLM.int8() outlier handling). Quantisation levels are 2^b. Do not confuse bits with bytes.

### Solved examples

#### Example 1 — Absmax int8

**Problem.** Quantise x = [0.5, -1.2, 3.0, 0.01] to int8 with absmax and dequantise.

**Solution.**

max|x| = 3.0 → s = 3.0/127 = 0.02362.

| x | x/s | q = round | x̂ = q·s | error |
|---|---|---|---|---|
| 0.5 | 21.17 | 21 | 0.4961 | 0.0039 |
| -1.2 | -50.80 | -51 | -1.2047 | 0.0047 |
| 3.0 | 127 | 127 | 3 | 0 |
| 0.01 | 0.42 | 0 | 0 | 0.0100 |

**✅ Answer: q = [21, -51, 127, 0]**

#### Example 2 — Same vector in 4-bit (symmetric, levels −7…7)

**Problem.** Quantise the same vector with 4 bits.

**Solution.**

s = 3.0/7 = 0.4286.

| x | x/s | q | x̂ | error |
|---|---|---|---|---|
| 0.5 | 1.17 | 1 | 0.429 | 0.071 |
| -1.2 | -2.80 | -3 | -1.286 | 0.086 |
| 3.0 | 7 | 7 | 3 | 0 |
| 0.01 | 0.02 | 0 | 0 | 0.010 |

The small value 0.01 becomes 0 and 0.5 becomes 0.429: 4-bit is much coarser (max error s/2 = 0.214) than int8 (0.0118).

**✅ Answer: q = [1, -3, 7, 0]**

#### Example 3 — Zero-point (asymmetric) uint8

**Problem.** Quantise x = [-1.0, 0.0, 1.0, 3.0] with min −1 and max 3 to uint8 (0…255).

**Solution.**

s = (3 − (−1))/255 = 0.01569; zero-point z = round(−min/s) = round(63.75) = **64**.

| x | x/s | q = round(x/s)+z | x̂ = (q − z)·s |
|---|---|---|---|
| -1.0 | -63.75 | 0 | -1.0039 |
| 0.0 | 0 | 64 | 0 |
| 1.0 | 63.75 | 128 | 1.0039 |
| 3.0 | 191.25 | 255 | 2.9961 |

The real value 0 maps exactly to q = z = 64 (important for zero padding / ReLU outputs).

**✅ Answer: q = [0, 64, 128, 255], z = 64**

#### Example 4 — Why group-wise? (outlier)

**Problem.** Weights = [0.1, 0.2, -0.15, 0.05, 20.0, 0.12, -0.08, 0.18], int8. Compare one global scale with two groups of four.

**Solution.**

**Global:** s = 20/127 = 0.1575. Small weights 0.1, 0.2, … become round(0.1/0.157) = 1 etc. → x̂ = ['0.157', '0.157', '-0.157', '0', '20', '0.157', '-0.157', '0.157'] → mean abs error 0.0369.

**Groups of 4:** group 1 (max 0.2) s = 0.00157, group 2 (max 20) s = 0.157. Dequantised: ['0.099', '0.200', '-0.150', '0.050', '20', '0.157', '-0.157', '0.157'].

Mean abs error = **0.0174** (2× smaller). Only the group containing the outlier is coarse.

**✅ Answer: global error 0.0369 vs group error 0.0174**

#### Example 5 — Memory table (exam style: "does it fit into 16 GB?")

**Problem.** Weights only (1 GB = 10⁹ bytes).

**Solution.**

| model | bytes/param | memory (GB) | fits 16 GB? |
|---|---|---|---|
| 4 B parameters, float32 | 4.0 | 16 | only just (no room for activations!) |
| 7 B, float16 | 2.0 | 14 | yes |
| 70 B, float16 | 2.0 | 140 | no |
| 7 B, int8 | 1.0 | 7 | yes |
| 70 B, int4 | 0.5 | 35 | no |
| 4 B, float16 | 2.0 | 8 | yes |
| 4 B, int8 | 1.0 | 4 | yes |

4 B × 4 bytes = 16 GB exactly fills the card but leaves nothing for the KV cache and activations → in practice use 16-bit (8 GB) or 8-bit (4 GB).

**✅ Answer: 4B fp32 = 16 GB (fits only on paper), 7B fp16 = 14 GB, 70B fp16 = 140 GB, 70B int4 = 35 GB**



---

## 22. GPU memory estimate and KV cache

*Typical exam form: weights, training memory, KV-cache size; will a model fit?*

**🧠 What is it?** A back-of-the-envelope calculation of how much GPU memory a model needs: **weights + (training: gradients + optimizer states) + activations + KV cache**.

**⚙️ How does it work?**

1. **Weights** = parameters × bytes per parameter (fp32 4, fp16/bf16 2, int8 1, int4 0.5).
2. **Training with Adam (mixed precision)** ≈ 16 bytes per parameter (2 weights + 2 grads + 4 master + 4 + 4 Adam).
3. **KV cache per token** = 2 (K and V) × layers × kv_heads × head_dim × bytes.
4. KV cache for a batch = per token × sequence length × batch size.
5. Compare with GPU memory (1 GB = 10⁹ B, 1 GiB = 2³⁰ B).

**❓ Why do we use it / why does it work?** Autoregressive decoding re-uses the keys and values of all previous tokens; caching them avoids recomputation but the cache grows linearly with the context length and batch size. **Grouped-query attention (GQA)** shrinks it by sharing K/V heads.

**📐 Key formula / cost:** weights = N·b; KV = 2·L·h_kv·d_head·b·T·B.

**⚠️ Exam traps:** Always say the units. 7 B in fp16 = 14 GB, not 7 GB. KV cache is per sequence → multiply by batch. GQA reduces h_kv. Activations during training are extra.

### Solved examples

#### Example 1 — Inference weights

**Problem.** How much memory do the weights of a 7 B model need in fp32, fp16, int8, int4?

**Solution.**

| precision | bytes | memory |
|---|---|---|
| fp32 | 4 | 28 GB |
| fp16 / bf16 | 2 | 14 GB |
| int8 | 1 | 7 GB |
| int4 | 0.5 | 3.5 GB |

**✅ Answer: 28 / 14 / 7 / 3.5 GB**

#### Example 2 — The WhatsApp question: 4 B model on 16 GB

**Problem.** Does a 4-billion-parameter model fit into 16 GB in 32-bit? What would you do?

**Solution.**

4·10⁹ × 4 B = **16 GB** → it equals the memory of the card, so **nothing is left** for activations and KV cache: it does not really fit. Options: 16-bit (8 GB), 8-bit (4 GB) or 4-bit (2 GB) quantisation, or a bigger GPU.

**✅ Answer: 16 GB exactly → not practical; use fp16 (8 GB) or quantise**

#### Example 3 — KV cache of LLaMA-2-7B

**Problem.** L = 32 layers, 32 K/V heads, head dimension 128, fp16, context 4096, batch 1 and 8.

**Solution.**

Per token: 2·32·32·128·2 B = **524288 bytes (0.5 MB)**.

One sequence of 4096 tokens: 2147483648 B = **2.15 GB**. Batch 8: **17.2 GB** (more than the 14 GB model itself would suggest!).

**✅ Answer: 0.5 MB/token, ≈2.1 GB per sequence, ≈17 GB for batch 8**

#### Example 4 — GQA: LLaMA-2-70B

**Problem.** L = 80, 8 K/V heads (GQA) instead of 64, head dimension 128, fp16, context 4096.

**Solution.**

Per token: 2·80·8·128·2 = **327680 B (0.31 MB)**; per 4096-token sequence **1.34 GB**. Without GQA (64 K/V heads) it would be 8× larger: 10.7 GB.

**✅ Answer: ≈1.34 GB per sequence (vs ≈10.7 GB without GQA)**

#### Example 5 — Training memory for 7 B and 70 B

**Problem.** Full fine-tuning with mixed-precision Adam (16 bytes per parameter). How many 80 GB GPUs are needed for the model state alone?

**Solution.**

7 B: 7·10⁹·16 = **112 GB** → at least 2 × 80 GB. 70 B: 70·10⁹·16 = **1120 GB** → at least 14 × 80 GB (before activations). This is why LoRA/QLoRA and ZeRO-style sharding are used.

**✅ Answer: 7B ≈ 112 GB (2 GPUs), 70B ≈ 1.12 TB (14 GPUs)**



# PART IV — Speech and ASR algorithms (decks 10, 11, 12)

Sampling, spectrograms, features, decoding, alignment, CTC and WER.



---

## 23. Sampling, Nyquist theorem and aliasing

*Typical exam form: minimum sampling rate; alias frequency; data rate*

**🧠 What is it?** Sound is a continuous pressure wave; the computer stores **samples** taken every 1/fs seconds. The **Nyquist theorem**: to represent a signal whose highest frequency is f_max you need **fs > 2·f_max**; the usable range is 0 … fs/2 (the Nyquist frequency).

**⚙️ How does it work?**

1. Find the highest frequency f_max that matters.
2. Choose fs ≥ 2·f_max (practically a bit more, with an anti-aliasing low-pass filter before sampling).
3. If a tone f is above fs/2, it **folds back** (aliasing) to |f − k·fs| for the integer k that brings it into 0…fs/2.
4. Data rate = fs · bits per sample · channels.

**❓ Why do we use it / why does it work?** Fewer than two samples per period cannot tell a fast oscillation from a slow one — different tones produce identical samples (aliasing) and the information is lost irreversibly.

**📐 Key formula / cost:** fs > 2·f_max; f_alias = |f − k·fs| ∈ [0, fs/2]; bit rate = fs·b.

**⚠️ Exam traps:** It is **2×** the highest frequency, not 1×. Telephone: 8 kHz → only up to 4 kHz (hence "s" and "f" are confusable). Speech ASR typically uses 16 kHz (up to 8 kHz). Filter **before** sampling.

### Solved examples

#### Example 1 — Minimum rate

**Problem.** Human hearing reaches about 20 kHz. Which sampling rate is needed? What do CD (44.1 kHz) and telephone (8 kHz) cover?

**Solution.**

fs > 2·20 kHz = 40 kHz → CD 44.1 kHz leaves a margin for the filter and covers up to **22.05 kHz**. Telephone 8 kHz covers up to **4 kHz**; typical ASR 16 kHz covers up to **8 kHz**.

**✅ Answer: > 40 kHz; CD 22.05 kHz; phone 4 kHz; ASR 8 kHz**

#### Example 2 — Alias of a 5 kHz tone at 8 kHz

**Problem.** A 5 kHz sine is sampled at fs = 8 kHz. What do we see?

**Solution.**

Nyquist = 4 kHz < 5 kHz → aliasing. f_alias = |5000 − 8000| = **3000 Hz**: the samples are identical to those of a 3 kHz tone.

**✅ Answer: 3 kHz**

#### Example 3 — More aliases

**Problem.** fs = 10 kHz. Alias frequencies of tones at 3, 6, 9 and 12 kHz?

**Solution.**

| tone | alias |
|---|---|
| 3000 | 3000 |
| 6000 | 4000 |
| 9000 | 1000 |
| 12000 | 2000 |

3 kHz is below Nyquist (5 kHz), so it is unchanged; 6 → 4, 9 → 1, 12 → 2 kHz.

**✅ Answer: 3000, 4000, 1000, 2000 Hz**

#### Example 4 — Data rate

**Problem.** 16 kHz, 16-bit, mono: bits per second and size of one minute? Compare with 8 kHz, 8-bit.

**Solution.**

16000·16 = **256000 bit/s** = 32 kB/s; one minute = 60·32,000 B = **1.92 MB**. 8 kHz/8 bit: 64 kbit/s (8 kB/s) → 0.48 MB per minute.

**✅ Answer: 256 kbit/s, 1.92 MB per minute**

#### Example 5 — Samples in a recording and period

**Problem.** How many samples does a 2.5 s recording at 16 kHz have? How many samples per period for a 200 Hz voice fundamental, and for a 4 kHz tone?

**Solution.**

Samples = 2.5·16000 = **40000**. Period of 200 Hz = 1/200 = 5 ms → 16000/200 = **80 samples per period**. 4 kHz: 16000/4000 = **4 samples per period** (≥ 2, fine).

**✅ Answer: 40,000 samples; 80 and 4 samples per period**



---

## 24. Short-time Fourier transform / spectrogram framing

*Typical exam form: number of frames, window/hop in samples, FFT bins and resolution*

**🧠 What is it?** Speech is only stationary for ~25 ms, so we cut the signal into **overlapping frames**, multiply each by a window (Hamming), take the **FFT** and stack the magnitude spectra over time → **spectrogram**.

**⚙️ How does it work?**

1. Frame length N_w = window_ms·fs; hop N_h = hop_ms·fs.
2. Number of frames = ⌊(L − N_w)/N_h⌋ + 1 for L samples.
3. Zero-pad to an FFT size N_fft (power of 2 ≥ N_w); keep N_fft/2 + 1 bins.
4. Frequency resolution Δf = fs/N_fft; bin k ↔ frequency k·fs/N_fft.
5. Take |FFT|² (power) and usually log (dB).

**❓ Why do we use it / why does it work?** The FFT shows which frequencies are present (formants, harmonics); sliding the window shows how they change over time (phonemes). Long windows → good frequency resolution (narrowband, shows harmonics), short windows → good time resolution (wideband, shows formants and pitch pulses).

**📐 Key formula / cost:** frames = ⌊(L−N_w)/N_h⌋+1; Δf = fs/N_fft; bins = N_fft/2+1.

**⚠️ Exam traps:** Time and frequency resolution cannot both be good (uncertainty). The window is needed to avoid spectral leakage. Frame-count formula uses the window length, not the hop. Overlap % = 1 − hop/window.

### Solved examples

#### Example 1 — Window and hop in samples

**Problem.** fs = 16 kHz, window 25 ms, hop 10 ms.

**Solution.**

N_w = 0.025·16000 = **400** samples; N_h = 0.010·16000 = **160** samples; overlap = 1 − 10/25 = **60 %**.

**✅ Answer: 400 and 160 samples, 60 % overlap**

#### Example 2 — Number of frames

**Problem.** One second of audio (16000 samples) with the parameters above.

**Solution.**

frames = ⌊(16000 − 400)/160⌋ + 1 = ⌊97.5⌋ + 1 = **98** frames (≈ 100 per second). A 3 s utterance → ⌊(48000−400)/160⌋+1 = **298** frames.

**✅ Answer: 98 frames (1 s), 298 (3 s)**

#### Example 3 — FFT size and frequency resolution

**Problem.** N_fft = 512 at fs = 16 kHz. Number of bins, resolution, and which bin holds 1 kHz?

**Solution.**

Bins = 512/2 + 1 = **257** (0 … 8 kHz). Δf = 16000/512 = **31.25 Hz**. 1000/31.25 = **bin 32**. Zero-padding 400 → 512 only interpolates; the true resolution is limited by the 25 ms window (≈ 1/0.025 = 40 Hz).

**✅ Answer: 257 bins, 31.25 Hz, bin 32**

#### Example 4 — Narrowband vs wideband

**Problem.** Voice fundamental F0 = 100 Hz (harmonics every 100 Hz). Which window length resolves the harmonics, and which shows pitch pulses?

**Solution.**

Resolution ≈ 1/window. To separate harmonics 100 Hz apart you need ≥ ~2 periods in the window → **window ≥ 20–30 ms (narrowband)**; a 5 ms window has resolution ≈ 200 Hz, so harmonics blur into broad formant bands but you see **individual glottal pulses as vertical striations (wideband)**. 25 ms is the compromise used for ASR.

**✅ Answer: long window: harmonics (narrowband); short window: formants/pulses (wideband)**

#### Example 5 — Size of the spectrogram image

**Problem.** 10 s of audio, 25/10 ms, N_fft = 512. What is the shape and how many numbers?

**Solution.**

Frames: ⌊(160000 − 400)/160⌋ + 1 = **998**; bins 257 → matrix **998 × 257 = 256486** values. With 80 mel bands instead of 257 bins: 998 × 80 = 79840 values.

**✅ Answer: 998 × 257 ≈ 256 k values; with 80 mel bands 998 × 80**



---

## 25. Vocal tract as a tube: resonance frequencies (formants)

*Typical exam form: compute F1, F2, F3 for a given length; effect of length*

**🧠 What is it?** The vocal tract (glottis → lips) is approximated as a **tube closed at one end (glottis) and open at the other (lips)**. Standing waves with a pressure node at the open end give the resonances = **formants**.

**⚙️ How does it work?**

1. Quarter-wavelength resonance: L = (2n−1)·λ/4.
2. Therefore F_n = (2n − 1)·c / (4L), n = 1, 2, 3, …
3. So F1 : F2 : F3 = 1 : 3 : 5.
4. Speed of sound c ≈ 340–350 m/s; typical adult male L ≈ 17.5 cm.

**❓ Why do we use it / why does it work?** It explains the neutral vowel (schwa): the formants at ≈ 500, 1500, 2500 Hz. Moving tongue and lips changes the effective tube shape and so F1/F2 — this is what distinguishes vowels in the spectrogram.

**📐 Key formula / cost:** F_n = (2n−1)·c/(4L).

**⚠️ Exam traps:** Closed–open tube → **odd** multiples only. Use consistent units (metres). Shorter tract (women, children) → higher formants. Formants are resonances of the filter, harmonics belong to the source.

### Solved examples

#### Example 1 — The standard case

**Problem.** L = 17.5 cm, c = 350 m/s. Compute F1, F2, F3.

**Solution.**

F₁ = 350/(4·0.175) = **500**, F₂ = 3·500 = **1500**, F₃ = 5·500 = **2500** Hz.

**✅ Answer: 500, 1500, 2500 Hz**

#### Example 2 — With c = 343 m/s

**Problem.** Same tube, c = 343 m/s.

**Solution.**

F₁ = 343/0.7 = **490**, F₂ = **1470**, F₃ = **2450** Hz (the 490/1470/2450 values often quoted).

**✅ Answer: 490, 1470, 2450 Hz**

#### Example 3 — A shorter tract

**Problem.** A child with L = 12 cm (c = 350 m/s).

**Solution.**

F₁ = 350/(4·0.12) = **729**, F₂ = **2188**, F₃ = **3646** Hz — all higher by 17.5/12 = 1.46.

**✅ Answer: 729, 2188, 3646 Hz**

#### Example 4 — Which length gives F1 = 600 Hz?

**Problem.** Solve for L (c = 350 m/s).

**Solution.**

L = c/(4·F₁) = 350/(4·600) = **0.1458 m = 14.6 cm**.

**✅ Answer: 14.6 cm**

#### Example 5 — Wavelength check

**Problem.** For the standard tube, what are the wavelengths at F₁, F₂ and how many quarter-wavelengths fit?

**Solution.**

λ₁ = c/F₁ = 350/500 = **0.70 m = 4L** (one quarter wave in the tube). λ₂ = 350/1500 = **0.233 m**: 3 quarter-waves = 0.175 m = L ✓.

**✅ Answer: λ₁ = 0.70 m, λ₂ = 0.233 m**



---

## 26. Mel scale, filterbank and MFCC pipeline

*Typical exam form: convert Hz ↔ mel; place mel filters; dimension of MFCC feature vector*

**🧠 What is it?** The ear resolves low frequencies finely and high frequencies coarsely. The **mel scale** warps frequency accordingly; **MFCCs** are decorrelated log-mel-filterbank energies, a compact description of the vocal-tract shape.

**⚙️ How does it work?**

1. Frame, window, FFT → power spectrum.
2. Apply a bank of triangular **mel filters** (equally spaced on the mel scale).
3. Take the **log** of each filter energy.
4. Apply the **DCT**, keep the first 12–13 coefficients (→ MFCC).
5. Optionally add Δ and ΔΔ (→ 39 numbers).

**❓ Why do we use it / why does it work?** Mel + log mimic human hearing; the DCT decorrelates neighbouring filters (which makes diagonal-covariance GMMs work) and separates the smooth envelope (vocal tract, low quefrency) from the fine structure (pitch, high quefrency). Dropping high coefficients removes pitch.

**📐 Key formula / cost:** mel(f) = 2595·log₁₀(1 + f/700); inverse f = 700·(10^{m/2595} − 1).

**⚠️ Exam traps:** Triangular filters are spaced evenly in **mel**, so they are narrow at low f and wide at high f. Log comes **before** DCT. Neural models usually use log-mel (no DCT) with 80 bands.

### Solved examples

#### Example 1 — Hz → mel

**Problem.** Convert 100, 500, 1000, 4000, 8000 Hz to mel.

**Solution.**

| Hz | mel |
|---|---|
| 100 | 150.5 |
| 500 | 607.4 |
| 1000 | 1000.0 |
| 4000 | 2146.1 |
| 8000 | 2840.0 |

Note 1000 Hz ≈ 1000 mel (the reference point) and the curve flattens: 0 → 1 kHz spans 1000 mel, 1 → 8 kHz only 1840 mel.

**✅ Answer: 2840 mel at 8 kHz**

#### Example 2 — mel → Hz

**Problem.** Which frequency corresponds to 500 mel and to 2000 mel?

**Solution.**

f = 700·(10^(500/2595) − 1) = **390.9 Hz**; for 2000 mel: **3429 Hz**.

**✅ Answer: 391 Hz and 3429 Hz**

#### Example 3 — Filter edges for 5 filters between 0 and 8 kHz

**Problem.** Place 5 triangular filters evenly on the mel scale between 0 and 8000 Hz.

**Solution.**

mel(8000) = 2840.0; step = 2840.0 / 6 = 473.3 mel. Edge points (mel): 0, 473, 947, 1420, 1893, 2367, 2840.

In Hz: **0, 365, 921, 1768, 3056, 5016, 8000**.

Filter i spans edges i … i+2 with its peak at i+1. Low filters are narrow (≈ 300 Hz) and the top filter is wide (≈ 3 kHz).

**✅ Answer: edges ≈ 0, 365, 921, 1768, 3056, 5016, 8000 Hz**

#### Example 4 — Dimension bookkeeping

**Problem.** 25 ms frames, 10 ms hop, 26 mel filters, keep 13 DCT coefficients, add Δ and ΔΔ. Feature size per frame and for 2 s of audio?

**Solution.**

Per frame: 13 + 13 + 13 = **39**. 2 s → ⌊(32000 − 400)/160⌋ + 1 = **198 frames** → matrix 198 × 39 = 7722 numbers (vs 2 s·16000 = 32,000 raw samples).

**✅ Answer: 39 per frame; 198 × 39**

#### Example 5 — Log + DCT by hand (4 filters)

**Problem.** Log-mel energies (after the log) are x = (3, 2, 1, 0.5). Compute the unnormalised DCT-II c_k = Σ x_n cos(πk(n+½)/4) for k = 0, 1, 2.

**Solution.**

c₀ = 3+2+1+0.5 = **6.50** (overall loudness).

c₁ = 3cos(π/8) + 2cos(3π/8) + 1cos(5π/8) + 0.5cos(7π/8) = 2.772 + 0.765 − 0.383 − 0.462 = **2.692** (spectral tilt: more energy at low bands).

c₂ = 3cos(π/4) + 2cos(3π/4) + cos(5π/4) + 0.5cos(7π/4) = 2.121 − 1.414 − 0.707 + 0.354 = **0.354**.

The first coefficients capture the smooth shape; the last ones capture fast ripples and are dropped.

**✅ Answer: c₀ = 6.50, c₁ = 2.69, c₂ = 0.35**



---

## 27. Delta and delta-delta features

*Typical exam form: compute Δ from a sequence of coefficients*

**🧠 What is it?** Delta features are the **slope over time** of a coefficient; they give the model information about movement (transitions between phones), which a single frame cannot show.

**⚙️ How does it work?**

1. Choose a context N (often 2).
2. Δ_t = Σ_{n=1..N} n·(c_{t+n} − c_{t−n}) / (2·Σ_{n=1..N} n²).
3. Edge frames are padded by repeating the first/last value.
4. ΔΔ = apply the same formula to Δ.

**❓ Why do we use it / why does it work?** Phones are dynamic (plosives, diphthongs); the first and second derivatives describe speed and acceleration of the spectral shape. 13 + 13 + 13 = 39 features.

**📐 Key formula / cost:** Δ_t = Σ n(c_{t+n} − c_{t−n}) / (2 Σ n²); denominator for N = 2: 2·(1+4) = 10; for N = 1: 2.

**⚠️ Exam traps:** Normalisation 2Σn² (= 10 for N = 2). Padding at the borders. Δ of a constant sequence is 0.

### Solved examples

#### Example 1 — Δ with N = 1

**Problem.** c = (1, 2, 4, 7, 11).

**Solution.**

Δ_t = (c_{t+1} − c_{t−1})/2 with edge padding: Δ0 = 0.50, Δ1 = 1.50, Δ2 = 2.50, Δ3 = 3.50, Δ4 = 2

**✅ Answer: Δ = [0.5, 1.5, 2.5, 3.5, 2.0]**

#### Example 2 — Δ with N = 2

**Problem.** Same sequence, N = 2 (denominator 10).

**Solution.**

Δ_t = [1·(c_{t+1}−c_{t−1}) + 2·(c_{t+2}−c_{t−2})]/10. Example t = 2: [1·(7−2) + 2·(11−1)]/10 = **2.5**. All: [0.7, 1.5, 2.5, 2.5, 1.8]

**✅ Answer: Δ = [0.7, 1.5, 2.5, 2.5, 1.8]**

#### Example 3 — ΔΔ

**Problem.** Compute the acceleration of the sequence of example 1 (N = 1 on Δ).

**Solution.**

Δ = [0.5, 1.5, 2.5, 3.5, 2.0] → ΔΔ_t = (Δ_{t+1} − Δ_{t−1})/2 = [0.5, 1.0, 1.0, -0.25, -0.75].

**✅ Answer: ΔΔ = [0.5, 1.0, 1.0, -0.25, -0.75]**

#### Example 4 — Constant and linear sequences

**Problem.** Δ (N = 2) of (5,5,5,5,5) and of the straight line (0,1,2,3,4).

**Solution.**

Constant: all Δ = **0**. Line: in the middle Δ = [1·2 + 2·4]/10 = **1** (the slope); at the edges padding makes it smaller: [0.5, 0.8, 1.0, 0.8, 0.5]

**✅ Answer: 0s; slope 1 in the middle, edges smaller**

#### Example 5 — Why helpful? Plosive

**Problem.** Energy in one band: (0, 0, 0, 8, 8, 8) (a sudden burst). Compute Δ with N = 1.

**Solution.**

Δ = [0.0, 0.0, 4.0, 4.0, 0.0, 0.0] → a **spike (4, 4) exactly at the onset** while the static value alone cannot tell "burst" from "steady loud sound".

**✅ Answer: Δ = [0.0, 0.0, 4.0, 4.0, 0.0, 0.0]**



---

## 28. DTMF decoding (dual-tone multi-frequency)

*Typical exam form: decode digits from two frequencies; FFT bin index; smoothing of frame decisions*

**🧠 What is it?** Each key of a phone keypad sends **two simultaneous sine waves**: one **row (low)** frequency and one **column (high)** frequency. Decoding = find the two spectral peaks and look them up.

**⚙️ How does it work?**

1. Cut the signal into frames (e.g. 20–40 ms).
2. Compute the spectrum (FFT or Goertzel) per frame.
3. Pick the strongest low-group and the strongest high-group frequency.
4. Look up the key in the table (rows 697/770/852/941 Hz, columns 1209/1336/1477/1633 Hz).
5. Clean up the frame sequence (**DP/Viterbi smoothing** with a switch penalty or majority vote) and collapse repeats.

**❓ Why do we use it / why does it work?** Rows and columns are chosen so that no frequency is a harmonic or sum/difference of another → easy, unambiguous detection even in noise.

**📐 Key formula / cost:** bin = round(f·N/fs); resolution fs/N.

**⚠️ Exam traps:** Two peaks, one per group. Frequency resolution must separate 697 from 770 Hz (73 Hz apart). Hold-time ≥ 40 ms. Silent frames are a separate state.

### Solved examples

#### Example 1 — Table look-up

**Problem.** Which digits do these frequency pairs encode: (770, 1477), (941, 1336), (697, 1209), (852, 1633)?

**Solution.**

Row = low frequency, column = high frequency: 770/1477 → **6**; 941/1336 → **0**; 697/1209 → **1**; 852/1633 → **C**.

**✅ Answer: 6, 0, 1, C**

#### Example 2 — Encode a number

**Problem.** Which two frequencies does "5" send? What about "#"?

**Solution.**

"5": row 2 (770 Hz), column 2 (1336 Hz). "#": row 4 (941 Hz), column 3 (1477 Hz).

**✅ Answer: 5 = 770+1336 Hz; # = 941+1477 Hz**

#### Example 3 — FFT bin index

**Problem.** fs = 8 kHz, N = 205 samples (classic Goertzel setting). Bin spacing and the nearest bins for 770 and 1336 Hz?

**Solution.**

Δf = 8000/205 = **39.02 Hz**. 770/39.02 = 19.73 → bin **20**; 1336/39.02 = 34.23 → bin **34**. The 697-770 Hz gap is 73 Hz ≈ 1.9 bins, so they are separable.

**✅ Answer: 39.06 Hz; bins 20 and 34**

#### Example 4 — Decode a recorded sequence

**Problem.** Detected (low, high) per frame: (770,1209), (770,1209), (770,1209), silence, (852,1336), (852,1336), silence, (941,1477). Digits?

**Solution.**

Collapse repeated frames and drop silence: 770/1209 → **4**; 852/1336 → **8**; 941/1477 → **#**. Number: **48#**.

**✅ Answer: 4 8 #**

#### Example 5 — Smoothing noisy frame decisions with DP

**Problem.** Raw per-frame decisions: 1 5 1 5 5 5 1 5 7. A Viterbi smoother uses cost = (label differs from raw) + λ·(label switches from the previous frame). Why is the output "5 5 5 5 5 5 5 5 5" for λ = 1?

**Solution.**

Cost of keeping everything 5: mismatches at frames 1, 3, 7, 9 = 4 (the sevens and ones) and 0 switches → **4**. Following the raw sequence: 0 mismatches but 6 switches → **6**. Hence the smoother prefers the constant 5 — isolated flips are treated as noise. With λ = 0.1 the raw sequence wins (0.6 < 4). The **switch cost is the tuning knob** (the lab used 0.8).

**✅ Answer: constant "5" (cost 4) beats following the noise (cost 6)**



---

## 29. ASR decoding with acoustic and language models (noisy-channel)

*Typical exam form: choose the best word sequence from log scores; effect of LM weight; N-best rescoring; WFST view*

**🧠 What is it?** ASR picks the word sequence W that maximises **P(W|X) ∝ P(X|W)·P(W)**: P(X|W) is the **acoustic model**, P(W) the **language model**. In practice we add log scores and weight the LM: **score = log P(X|W) + λ·log P(W) + β·|W|**.

**⚙️ How does it work?**

1. Generate candidate hypotheses (lattice / N-best list / beam search).
2. Compute the acoustic log-likelihood for each.
3. Compute the LM log-probability for each.
4. Add them with the LM weight λ and a word insertion bonus/penalty β.
5. Pick the arg max; **P(X) is dropped** because it is the same for all W.

**❓ Why do we use it / why does it work?** Bayes' theorem turns the hard direction P(W|X) into two easier models trained on different data (speech+text pairs and plain text). The LM resolves acoustically ambiguous input ("recognise speech" vs "wreck a nice beach").

**📐 Key formula / cost:** Ŵ = argmax_W [log P(X|W) + λ log P(W) + β|W|].

**⚠️ Exam traps:** Work in **logs** (products underflow). The acoustic scores are far larger in magnitude than the LM scores → LM weight λ ≈ 8–15 in classic systems. Too large an insertion penalty deletes words, too small inserts words. P(X) cancels.

### Solved examples

#### Example 1 — Basic decision (λ = 1)

**Problem.** Hypotheses with (log P(X|W), log P(W)): "recognize speech" (-120.0, -8.0), "wreck a nice beach" (-119.0, -14.0), "recognise peach" (-121.0, -17.0).

**Solution.**

| hypothesis | acoustic | LM | total (λ=1) |
|---|---|---|---|
| recognize speech | -120.0 | -8.0 | -128 |
| wreck a nice beach | -119.0 | -14.0 | -133 |
| recognise peach | -121.0 | -17.0 | -138 |

Best: **"recognize speech"**.

**✅ Answer: recognize speech**

#### Example 2 — Changing the LM weight

**Problem.** Compute the totals for λ = 0 (acoustic only), 0.1 and 2.

**Solution.**

| λ | best | scores |
|---|---|---|
| 0 | wreck a nice beach | -119, -120, -121 |
| 0.1 | wreck a nice beach | -120.4, -120.8, -122.7 |
| 2 | recognize speech | -136, -147, -155 |

With λ = 0 the acoustically closest wrong hypothesis "wreck a nice beach" wins; the LM corrects it once its weight is large enough (break-even λ = 1/6 ≈ 0.17).

**✅ Answer: λ=0 → "wreck a nice beach"; λ ≥ 0.17 → "recognize speech"**

#### Example 3 — Insertion penalty

**Problem.** Two hypotheses: A = "a b c" with total log score −50 and B = "a b c d e f" with −52 (more words → each word costs a little). Which wins with β = 0, 1, 2?

**Solution.**

| β | A (3 words) | B (6 words) | winner |
|---|---|---|---|
| 0 | -50 | -52 | A |
| 1 | -47 | -46 | B |
| 2 | -44 | -40 | B |

**✅ Answer: β=0 → A; β=1 → B; β=2 → B (β > 2/3 flips the decision)**

#### Example 4 — N-best rescoring

**Problem.** Pass 1 (acoustic + small LM) gave the list "i scream" (AM -30, LM_small -6), "ice cream" (AM -31, LM_small -4), "eye scream" (AM -30, LM_small -12). A big LM re-scores: log P_big = −9, −3, −15 (λ = 2).

**Solution.**

| hypothesis | AM | 2·LM_big | total |
|---|---|---|---|
| i scream | -30 | -18 | -48 |
| ice cream | -31 | -6 | -37 |
| eye scream | -30 | -30 | -60 |

**✅ Answer: "ice cream" (−31 − 6 = −37 vs −48 vs −60)**

#### Example 5 — Why logs? Underflow

**Problem.** A 3-second utterance has 300 frames; an average frame likelihood of 10⁻³. What is P(X|W) and what is its log₁₀?

**Solution.**

P = (10⁻³)^300 = **10⁻⁹⁰⁰** — far below the smallest double (≈ 10⁻³⁰⁸) → underflow to 0. In logs it is simply 300·(−3) = **−900** (log₁₀), a harmless number. Hence all decoders add log probabilities.

**✅ Answer: 10⁻⁹⁰⁰ underflows; log₁₀ = −900**



---

## 30. Greedy vs beam search

*Typical exam form: run greedy and beam search on a small probability tree; explain complexity*

**🧠 What is it?** **Greedy** keeps only the best token at each step; **beam search** keeps the **B best partial hypotheses**, expands each, and prunes back to B. It is an approximation to the (exponentially expensive) exact search.

**⚙️ How does it work?**

1. Start with the empty hypothesis (score 0).
2. Expand each of the B hypotheses with every possible next token; score = sum of log probabilities.
3. Keep the B best of all expansions (prune the rest).
4. Repeat until end-of-sequence; return the best finished hypothesis.
5. B = 1 is greedy; larger B is slower but finds better scores.

**❓ Why do we use it / why does it work?** The locally best choice can lead to a bad continuation; keeping several paths lets a better-in-total path overtake. Exhaustive search costs V^T, beam search only B·V·T.

**📐 Key formula / cost:** cost: greedy O(V·T), beam O(B·V·T), exact O(V^T).

**⚠️ Exam traps:** Beam search maximises the **product** of probabilities, which favours short sequences (→ length normalisation). Beam search is not guaranteed optimal. Sampling (top-k/p) is for creative generation, beam search for ASR/MT.

### Solved examples

#### Example 1 — Greedy fails

**Problem.** First step: A 0.5, B 0.4, C 0.1. Second step: after A: x 0.4, y 0.3, z 0.3; after B: x 0.9, y 0.05, z 0.05; after C: x 0.5, y 0.3, z 0.2. Run greedy and enumerate all 9 sequences.

**Solution.**

Greedy: choose A (0.5), then x (0.4) → **Ax with P = 0.20**.

All sequences: Bx=0.360, Ax=0.200, Ay=0.150, Az=0.150, Cx=0.050, Cy=0.030, By=0.020, Bz=0.020, Cz=0.020.

The optimum is **Bx with P = 0.36**, which greedy never reaches.

**✅ Answer: greedy Ax = 0.20, optimum Bx = 0.36**

#### Example 2 — Beam width 2

**Problem.** Run beam search with B = 2 on the same tree.

**Solution.**

Step 1: keep **A (0.5)** and **B (0.4)**; drop C.

Step 2: expand both: Ax 0.20, Ay 0.15, Az 0.15, Bx **0.36**, By 0.02, Bz 0.02 → keep the best two: **Bx 0.36**, Ax 0.20. Best = **Bx** (optimal).

**✅ Answer: Bx with P = 0.36**

#### Example 3 — Beam width 1 and 3

**Problem.** What do B = 1 and B = 3 give?

**Solution.**

B = 1 is greedy → Ax (0.20). B = 3 keeps A, B, C in step 1 (the whole alphabet) → equivalent to exhaustive for 2 steps → Bx (0.36). Moral: **a larger beam never gives a worse score** here, but the cost grows linearly in B.

**✅ Answer: B=1: Ax 0.20; B=3: Bx 0.36**

#### Example 4 — Length normalisation

**Problem.** Two finished hypotheses: H1 with 2 tokens, log P = −2.0; H2 with 5 tokens, log P = −3.5. Which wins with and without length normalisation (divide by length)?

**Solution.**

Raw: −2.0 > −3.5 → H1 (short). Normalised: H1 = −2.0/2 = **−1.0**, H2 = −3.5/5 = **−0.70** → **H2** wins. Without normalisation beam search is biased towards short outputs (or, in ASR, towards deleting words).

**✅ Answer: raw: H1; normalised: H2**

#### Example 5 — Cost comparison

**Problem.** Vocabulary V = 50,000, length T = 20, beam B = 5. Count the expansions.

**Solution.**

Exhaustive: V^T = 50000²⁰ ≈ 10⁹⁴ sequences — impossible. Greedy: V·T = **1000000** score evaluations. Beam: B·V·T = **5000000**. The beam is only B times more expensive than greedy.

**✅ Answer: 10⁹⁴ vs 1,000,000 vs 5,000,000**



---

## 31. Forced alignment (Viterbi on a fixed transcript)

*Typical exam form: align a known transcript to audio frames; count the possible alignments; convert frames to seconds*

**🧠 What is it?** Given the audio **and the correct transcript**, find the time boundaries of each phone/word. The path through the trellis must **visit tokens in order**, each for at least one frame.

**⚙️ How does it work?**

1. Build the trellis: frames (time) × tokens of the transcript, with log-probabilities from an acoustic model.
2. At each frame you may **stay** on the same token or **advance** to the next.
3. Viterbi: V[t][s] = log p[t][s] + max(V[t−1][s], V[t−1][s−1]); store back-pointers.
4. Backtrack from the last token at the last frame.
5. Segments → boundaries; time = frame·hop.

**❓ Why do we use it / why does it work?** It gives labelled data for training (phone boundaries), subtitles, karaoke and TTS data preparation. Without choosing an alignment the model would have to sum over all of them (see CTC).

**📐 Key formula / cost:** number of alignments of U tokens to T frames = C(T−1, U−1).

**⚠️ Exam traps:** Each token needs ≥ 1 frame (T ≥ U). The first frame must be token 1 and the last frame the last token. Frame index × hop = time (20 ms hop for wav2vec 2.0).

### Solved examples

#### Example 1 — Count the alignments

**Problem.** How many ways can U = 3 tokens (C A T) be spread over T = 6 frames? Over T = 5? T = 10?

**Solution.**

Choose the U−1 boundaries among the T−1 gaps: C(5,2) = **10**; C(4,2) = **6**; C(9,2) = **36**. Without the "at least one frame" rule the count would be larger.

**✅ Answer: 10, 6, 36**

#### Example 2 — Full Viterbi trellis

**Problem.** Tokens C, A, T; 6 frames; probabilities p[t] = (p_C, p_A, p_T):

| t | C | A | T |
|---|---|---|---|
| 0 | 0.7 | 0.2 | 0.1 |
| 1 | 0.6 | 0.3 | 0.1 |
| 2 | 0.2 | 0.6 | 0.2 |
| 3 | 0.1 | 0.7 | 0.2 |
| 4 | 0.1 | 0.3 | 0.6 |
| 5 | 0.1 | 0.2 | 0.7 |

Find the best alignment (natural log scores).

**Solution.**

Trellis V[t][token] (log):

| t | C | A | T |
|---|---|---|---|
| 0 | -0.357 | −∞ | −∞ |
| 1 | -0.868 | -1.561 | −∞ |
| 2 | -2.477 | -1.378 | -3.170 |
| 3 | -4.780 | -1.735 | -2.988 |
| 4 | -7.082 | -2.939 | -2.246 |
| 5 | -9.385 | -4.548 | -2.603 |

Backtracking from (t = 5, T): path = **C C A A T T**. Total log-probability = -2.603 (probability 0.0741).

**✅ Answer: C C A A T T**

#### Example 3 — Frames to seconds

**Problem.** With a 20 ms hop (wav2vec 2.0), what are the start and end times of C, A, T?

**Solution.**

Segments from example 2: C frames 0–1, A frames 2–3, T frames 4–5 (2 frames each). Time = frame·0.02 s: **C 0.00–0.04 s, A 0.04–0.08 s, T 0.08–0.12 s**. (End = (last frame + 1)·hop.)

**✅ Answer: C 0–40 ms, A 40–80 ms, T 80–120 ms**

#### Example 4 — Uneven durations

**Problem.** 5 frames with probabilities

| t | C | A | T |
|---|---|---|---|
| 0 | 0.9 | 0.05 | 0.05 |
| 1 | 0.3 | 0.6 | 0.1 |
| 2 | 0.2 | 0.7 | 0.1 |
| 3 | 0.1 | 0.6 | 0.3 |
| 4 | 0.1 | 0.1 | 0.8 |

Best alignment?

**Solution.**

Viterbi gives **C A A A T**: C is short (1 frame), A long (3 frames), T short (1 frame). Total log P = -1.707. Durations are free — the data decides — which is why forced alignment works for fast and slow speakers.

**✅ Answer: C A A A T**

#### Example 5 — Check by brute force

**Problem.** Enumerate all C(4,2) = 6 alignments of example 4 and verify that the Viterbi score is the maximum.

**Solution.**

| boundaries (C|A|T frames) | log P |
|---|---|
| 1|1|3 | -4.346 |
| 1|2|2 | -2.400 |
| 1|3|1 | -1.707 |
| 2|1|2 | -3.093 |
| 2|2|1 | -2.400 |
| 3|1|1 | -3.653 |

The maximum equals the Viterbi value -1.707 → DP finds the optimum without enumerating all (important when T and U are large).

**✅ Answer: maximum = -1.707**



---

## 32. CTC (Connectionist Temporal Classification)

*Typical exam form: collapse a path; count alignments; compute P(Y|X) by the forward algorithm; explain the blank*

**🧠 What is it?** CTC trains a sequence model **without a pre-computed alignment**. The network outputs one distribution per frame over the characters **plus a blank (−)**. A **collapse function B** (1. merge repeated symbols, 2. remove blanks) maps frame-level paths to text. P(Y|X) = **sum of the probabilities of all paths that collapse to Y**.

**⚙️ How does it work?**

1. Per frame output a softmax over {characters, blank}; the path probability is the product over frames (conditional independence).
2. Collapse: first merge repeats, then drop blanks: "cc−aa−t" → "cat".
3. P(Y|X) = Σ_{π: B(π)=Y} Π_t p_t(π_t).
4. Compute the sum with the **forward (DP) algorithm** on the extended label sequence (blanks between and around the labels): transitions stay, advance 1, or skip a blank (only between **different** labels).
5. Loss = −ln P(Y|X); decode with greedy (arg max per frame, then collapse) or beam search.

**❓ Why do we use it / why does it work?** The audio is much longer than the text and we do not know which frames belong to which letter; summing over all alignments makes this unnecessary. The blank lets the model say "nothing new here" and separates **repeated letters** (needed for "ll" in "hello").

**📐 Key formula / cost:** P(Y|X) = Σ_{B(π)=Y} Π p_t(π_t); minimum T = |Y| + #(adjacent equal letters).

**⚠️ Exam traps:** Collapse **repeats first, then blanks**. A real double letter needs a blank between the two copies (l − l). Blank ≠ space. CTC assumes frame-wise independence. Greedy decoding is not the same as the most probable **text**.

### Solved examples

#### Example 1 — Collapse function

**Problem.** Collapse: `cc-aa-t`, `c-a-a-t`, `caat`, `-c-a-t-`, `hh-e-ll-l-oo`, `hel-lo`, `aaa-aa`, `a-a-b-b-`.

**Solution.**

| path | collapse (merge repeats, remove blanks) |
|---|---|
| cc-aa-t | cat |
| c-a-a-t | caat |
| caat | cat |
| -c-a-t- | cat |
| hh-e-ll-l-oo | hello |
| hel-lo | hello |
| aaa-aa | aa |
| a-a-b-b- | aabb |

Note `c-a-a-t` → "caat" (blank between the two a's keeps them separate), whereas `caat` → "cat". "hello" needs the blank in "hel-lo" (or ...l-l...).

**✅ Answer: cat, caat, cat, cat, hello, hello, aa, aabb**

#### Example 2 — Count alignments for "ab" with T = 3

**Problem.** Alphabet {a, b, −}. Which of the 27 length-3 paths collapse to "ab"?

**Solution.**

Paths: `aab`, `abb`, `ab-`, `a-b`, `-ab` → **5** paths. With a uniform output (1/3 each) P("ab") = 5·(1/27) = **0.1852**.

**✅ Answer: 5 paths: aab, abb, ab-, a-b, -ab**

#### Example 3 — Count alignments for "cat" with T = 4

**Problem.** Alphabet {c, a, t, −}. How many 4-frame paths collapse to "cat"?

**Solution.**

Brute force over 4⁴ = 256 paths gives **7** alignments: `ccat`, `caat`, `catt`, `cat-`, `ca-t`, `c-at`, `-cat`. Reason: 3 letters in 4 frames → exactly one extra frame, which is either a repeat of a letter (3 ways) or a blank in one of the 4 gaps (4 ways) = 7.

**✅ Answer: 7 alignments**

#### Example 4 — P("ab") by brute force and by the forward algorithm

**Problem.** Frame probabilities (a, b, −):

| t | a | b | − |
|---|---|---|---|
| 0 | 0.6 | 0.1 | 0.3 |
| 1 | 0.2 | 0.5 | 0.3 |
| 2 | 0.1 | 0.7 | 0.2 |

Compute P("ab").

**Solution.**

**Brute force** (paths `aab`, `abb`, `ab-`, `a-b`, `-ab`):

| path | probability |
|---|---|
| aab | 0.0840 |
| abb | 0.2100 |
| ab- | 0.0600 |
| a-b | 0.1260 |
| -ab | 0.0420 |

Sum = **0.5220**.

**Forward algorithm** on the extended label sequence ["−","a","−","b","−"] (α[t][s]):

| t | "-" | "a" | "-" | "b" | "-" |
|---|---|---|---|---|---|
| 0 | 0.3000 | 0.6000 | 0 | 0 | 0 |
| 1 | 0.0900 | 0.1800 | 0.1800 | 0.3000 | 0 |
| 2 | 0.0180 | 0.0270 | 0.0720 | 0.4620 | 0.0600 |

P = α[T−1][last "−"] + α[T−1][last label "b"] = 0.0600 + 0.4620 = **0.5220** — the same number, but the DP needs only O(T·|Y|) work instead of enumerating all paths.

CTC loss = −ln P = **0.6501**.

**✅ Answer: P = 0.5220, loss = 0.650**

#### Example 5 — Minimum number of frames

**Problem.** What is the minimum T for "cat", "hello", "aab", "book"?

**Solution.**

Need |Y| frames plus one blank between every pair of **equal** adjacent letters: cat → 3; hello (l,l) → 5 + 1 = **6**; aab (a,a) → 3 + 1 = **4**; book (o,o) → 4 + 1 = **5**. Check "hello" with T = 5: only `h e l l o` would collapse to "helo", so it is impossible.

**✅ Answer: cat 3, hello 6, aab 4, book 5**



---

## 33. Word error rate (WER) and character error rate

*Typical exam form: compute S, D, I and WER for a reference/hypothesis pair*

**🧠 What is it?** The standard ASR metric: the **edit distance (Levenshtein) between reference and hypothesis at the word level**, divided by the number of reference words.

**⚙️ How does it work?**

1. Tokenise reference R and hypothesis H into words (normalise case/punctuation).
2. Compute the word-level Levenshtein alignment with costs 1 for substitution, deletion, insertion.
3. Count S (substitutions), D (deletions), I (insertions).
4. WER = (S + D + I) / N, N = number of reference words.
5. CER = same on characters; PER = on phones.

**❓ Why do we use it / why does it work?** It is the same dynamic programme as Levenshtein distance (deck 02), so the exam may ask for the matrix. WER can **exceed 100 %** because insertions are not bounded by N.

**📐 Key formula / cost:** WER = (S + D + I)/N.

**⚠️ Exam traps:** Denominator = **reference** length. WER > 1 is possible. Normalise text first (case, punctuation, numbers). WER treats all errors equally (a small word-form error counts as a whole word).

### Solved examples

#### Example 1 — Reference: "the cat sat on the mat"

**Problem.** Reference "the cat sat on the mat"; hypothesis "the cat sat on mat". Compute S, D, I and WER.

**Solution.**

Alignment operations: del the.

S = 0, D = 1, I = 0, N = 6 → WER = (0 + 1 + 0)/6 = **0.167 = 16.7 %**.

**✅ Answer: S=0, D=1, I=0 → WER = 16.7 %**

#### Example 2 — Reference: "i want to go home"

**Problem.** Reference "i want to go home"; hypothesis "i went to go to home". Compute S, D, I and WER.

**Solution.**

Alignment operations: sub want→went, ins to.

S = 1, D = 0, I = 1, N = 5 → WER = (1 + 0 + 1)/5 = **0.400 = 40 %**.

**✅ Answer: S=1, D=0, I=1 → WER = 40 %**

#### Example 3 — Reference: "turn on the light"

**Problem.** Reference "turn on the light"; hypothesis "turn off the lights". Compute S, D, I and WER.

**Solution.**

Alignment operations: sub on→off, sub light→lights.

S = 2, D = 0, I = 0, N = 4 → WER = (2 + 0 + 0)/4 = **0.500 = 50 %**.

**✅ Answer: S=2, D=0, I=0 → WER = 50 %**

#### Example 4 — Reference: "hello world"

**Problem.** Reference "hello world"; hypothesis "hello". Compute S, D, I and WER.

**Solution.**

Alignment operations: del world.

S = 0, D = 1, I = 0, N = 2 → WER = (0 + 1 + 0)/2 = **0.500 = 50 %**.

**✅ Answer: S=0, D=1, I=0 → WER = 50 %**

#### Example 5 — Reference: "good morning"

**Problem.** Reference "good morning"; hypothesis "oh good morning to you all". Compute S, D, I and WER.

**Solution.**

Alignment operations: ins oh, ins to, ins you, ins all.

S = 0, D = 0, I = 4, N = 2 → WER = (0 + 0 + 4)/2 = **2 = 200 %**.

**✅ Answer: S=0, D=0, I=4 → WER = 200 %**
