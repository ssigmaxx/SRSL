# Exercise 02 – Edit Distance: solved, explained, and how it is asked orally

All code below was **run and checked** against every assert in the notebook (Hamming 10/13/4; Levenshtein 3/6/8/4/7/3/3/0).
Part 4 (autocorrect) needs the Norvig word list from the internet – the logic is explained, but the download was not run here.

---
## 0. The idea in one breath (what / how / why)
- **What:** minimum number of single-character edits (insert, delete, substitute; each costs 1) to turn string A into string B.
- **How:** table `dp[i][j]` = distance between the first `i` letters of A and the first `j` letters of B. Fill it cell by cell from three neighbours.
- **Why (SRSL):** same table-filling idea as **DTW**, **Viterbi**, **forced alignment**, and it is how **WER** is computed (words instead of letters). The prof's notebook literally says: *"This is what the oral exam might ask you to trace."*

## 1. Hamming distance
```python
def hamming(s1, s2):
    if len(s1) != len(s2): raise ValueError("equal length required")
    return sum(c1 != c2 for c1, c2 in zip(s1, s2))
```
Compare position by position, count mismatches. Only substitutions, so lengths must match (or pad the shorter one with spaces – that is what the test `'kühler schrank'` vs `'schüler krank '` does → 13). Time O(n).
**Use for:** error-correcting codes, fixed-length DNA reads/bit strings. **Weakness:** one inserted letter shifts everything → huge, misleading distance (13 vs. Levenshtein 6 on the same pair).

## 2. Levenshtein – the recurrence (learn this by heart)
```
dp[0][j] = j        dp[i][0] = i
dp[i][j] = dp[i-1][j-1]                          if A[i] == B[j]   (match, free)
         = 1 + min( dp[i-1][j]    ← up    = delete,
                    dp[i][j-1]    ← left  = insert,
                    dp[i-1][j-1]  ← diag  = substitute )   otherwise
answer = dp[n][m]
```
```python
def levenshtein(s1, s2):
    n, m = len(s1), len(s2)
    dp = np.zeros((n+1, m+1), dtype=int)
    dp[:,0] = range(n+1); dp[0,:] = range(m+1)
    for i in range(1, n+1):
        for j in range(1, m+1):
            if s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1]
            else: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return int(dp[n][m])
```
Why first row/column = i, j: turning a prefix into the empty string needs i deletions; building a prefix from nothing needs j insertions.
Why the formula is right (**optimal substructure**): the last operation on the best path is a match/sub, a delete or an insert; whatever came before must itself be optimal for the smaller prefixes.

## 3. Hand-trace 1: kitten → sitting (answer 3)
Rows = kitten, columns = sitting.

|   | ε | s | i | t | t | i | n | g |
|---|---|---|---|---|---|---|---|---|
| ε | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| k | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| i | 2 | 2 | 1 | 2 | 3 | 4 | 5 | 6 |
| t | 3 | 3 | 2 | 1 | 2 | 3 | 4 | 5 |
| t | 4 | 4 | 3 | 2 | 1 | 2 | 3 | 4 |
| e | 5 | 5 | 4 | 3 | 2 | 2 | 3 | 4 |
| n | 6 | 6 | 5 | 4 | 3 | 3 | 2 | **3** |

Example cell (k,s): k≠s → 1+min(up 1, left 1, diag 0) = **1**. Cell (i,i): match → copy diag = 1.
Alignment (backtrack): `smmmsmi` = **s**ubstitute k→s, match "itt", **s**ubstitute e→i, match n, **i**nsert g.

## 4. Hand-trace 2: pirutes → pirates (answer 1)
|   | ε | p | i | r | a | t | e | s |
|---|---|---|---|---|---|---|---|---|
| ε | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| p | 1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| i | 2 | 1 | 0 | 1 | 2 | 3 | 4 | 5 |
| r | 3 | 2 | 1 | 0 | 1 | 2 | 3 | 4 |
| u | 4 | 3 | 2 | 1 | 1 | 2 | 3 | 4 |
| t | 5 | 4 | 3 | 2 | 2 | 1 | 2 | 3 |
| e | 6 | 5 | 4 | 3 | 3 | 2 | 1 | 2 |
| s | 7 | 6 | 5 | 4 | 4 | 3 | 2 | **1** |

Diagonal of zeros (p,i,r match), one `s` (u→a), then matches: alignment `mmmsmmm`.
Note: autocorrect of "pirutes" therefore finds "pirates" at distance **1**; the word "pirates" itself is at distance 0.

## 5. Hand-trace 3 (classic): saturday → sunday (answer 3)
|   | ε | s | u | n | d | a | y |
|---|---|---|---|---|---|---|---|
| ε | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| s | 1 | 0 | 1 | 2 | 3 | 4 | 5 |
| a | 2 | 1 | 1 | 2 | 3 | 3 | 4 |
| t | 3 | 2 | 2 | 2 | 3 | 4 | 4 |
| u | 4 | 3 | 2 | 3 | 3 | 4 | 5 |
| r | 5 | 4 | 3 | 3 | 4 | 4 | 5 |
| d | 6 | 5 | 4 | 4 | 3 | 4 | 5 |
| a | 7 | 6 | 5 | 5 | 4 | 3 | 4 |
| y | 8 | 7 | 6 | 6 | 5 | 4 | **3** |

Alignment `mddmsmmm`: keep s, delete a, delete t, keep u, substitute r→n, keep d,a,y.

## 6. Backtracking (Part 3)
Start at `dp[n][m]`, walk to `dp[0][0]`, recording the move, then **reverse** the list:
```
while i>0 or j>0:
    if s1[i-1]==s2[j-1]:            'm'  go diagonal
    elif dp[i][j]==dp[i-1][j-1]+1:  's'  go diagonal
    elif dp[i][j]==dp[i][j-1]+1:    'i'  go left   (insert)
    else:                           'd'  go up     (delete)
```
Verified outputs: `GCGTATGAGGCTAACGC → GCTATGCGGCTATACGC` = 3, `mmdmmmmsmmmmmimmmm` (matches the notebook's hint); `kühler schrank → schüler krank` = 6, `ssmimmmmddsmmmm`.
**Ties:** if two neighbours are equally good, several optimal alignments exist; the distance is unique, the alignment is not (your answer may differ from the sheet and still be correct – say so!).
Direction convention: **up = delete, left = insert, diagonal = match/substitute** (rows = source/reference, columns = target).

## 7. Autocorrect (Part 4)
1. Load top 50 000 words with counts; `log_prob = log(count/total)`.
2. For a typo, compute Levenshtein to every vocabulary word.
3. Sort by `(distance, −log_prob)`: closest first, ties → most frequent word.
4. Speed-up: if `|len(w)−len(word)| > best_dist`, skip – length difference is a **lower bound** on edit distance.

This is the noisy-channel idea in miniature: *P(word | typo) ∝ P(typo | word) · P(word)*, where distance stands in for P(typo|word) and frequency is the prior P(word) – the same Bayes structure as the ASR fundamental equation (acoustic model × language model).

## 8. The four reflection questions – model answers (≈60 s each)
1. **Complexity:** time O(n·m) (one O(1) step per cell); space O(n·m) for the full table, O(min(n,m)) if only the distance is needed (keep two rows) – but then no backtracking.
2. **Hamming vs. Levenshtein:** Hamming when lengths are equal and only substitutions are meaningful (codes, fixed-length reads); otherwise one shift ruins it.
3. **Better autocorrect:** context (bigram/LM of neighbouring words), character-level LM, keyboard-proximity substitution costs, word-specific/user dictionary, phonetic similarity.
4. **Relation to DTW:** same (n+1)×(m+1) table, same three neighbours (diag/left/up), same backtracking. Difference: Levenshtein compares *discrete symbols* (equal or not, cost 0/1) and every step costs 1; DTW compares *continuous vectors* (|a−b| or Euclidean distance) and accumulates real-valued costs. DTW typically has no separate "insert/delete" – a horizontal/vertical step means "stretch" one sequence.

## 9. How it can be asked in the oral exam
| Style | Typical question | What to do |
|---|---|---|
| **Define** | "What is edit distance / Hamming vs. Levenshtein?" | 2 sentences + one example each |
| **Write down** | "Give me the recurrence." | Base cases + match case + `1+min(...)` and say which neighbour = which operation |
| **Trace** | "Compute the distance of *kitten*/*sitting* (or *pirutes*/*pirates*) on paper." | Draw table, fill row by row, circle result, *then* backtrack to give alignment |
| **Understand** | "Why do we initialise first row/col with i/j?" "Why is it correct?" | empty-prefix argument; optimal substructure |
| **Complexity** | "Time/space? Can you do better?" | O(nm); two-row trick O(min(n,m)); Hirschberg for alignment in linear space (mention only if asked) |
| **Backtracking** | "How do you get the actual edits? Is it unique?" | pointers/compare values, reverse; ties → not unique |
| **Connect** | "How does this relate to WER / DTW / forced alignment / Viterbi?" | WER = word-level edit distance divided by #reference words (S+D+I)/N, can exceed 100 %; DTW = continuous costs; Viterbi = max-probability path in a similar lattice |
| **Apply** | "How would you build an autocorrect / what could go wrong?" | candidate generation by distance, rank by frequency/context, speed-up via length bound; weakness: no context, slow on big vocab (use BK-trees / n-gram index) |
| **Variants** | "What if substitution costs 2?" "Weighted costs?" | Just change the cost in the `1+min` terms; with sub=2 the metric becomes the LCS-based "indel" distance. Needleman–Wunsch = same DP with scores/gap penalties |

### Likely follow-up traps
- *"Is Levenshtein symmetric?"* Yes (insert ↔ delete swap), and it satisfies the triangle inequality, so it is a true metric.
- *"Why isn't greedy enough?"* A locally cheap choice can force expensive edits later; DP considers all alignments through shared sub-problems (memoisation/tabulation instead of exponential recursion).
- *"What is the brute-force cost?"* Exponential (~3^max(n,m) recursive branching) without overlapping-subproblem reuse.
- *"Doc to WER?"* Reference "the cat sat", hypothesis "the sat on" → align: the=the (m), cat deleted (d), sat=sat (m), on inserted (i) → S=0, D=1, I=1, N=3 → WER = 2/3 ≈ 67 %.

## 10. 30-second self-test
1. Write the recurrence without looking. 2. Fill the *saturday/sunday* table in 3 minutes. 3. Backtrack it and say the ops. 4. Name the complexity and the space trick. 5. Give two differences to DTW. 6. Explain how WER uses it.

> Note: the exercise sheet says "no AI assistance". For the *exam* what matters is that you can **reproduce and explain** this by yourself – so close this file and redo the three traces on paper.
