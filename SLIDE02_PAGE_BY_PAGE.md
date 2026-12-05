# Slide deck 02 — page by page, in detail
**File:** `srsl26-main/slides/SRSL_02_edit_distance.pdf` · *Sequence Processing Basics 2: Dynamic Programming & Edit Distance* · 35 PDF pages.
Page numbers below are **PDF page numbers**. The number printed in the slide corner is lower (it skips the animation builds), so don't be confused if the corner says 20 on PDF page 22.

How each page is explained:
- **On the page** = what the slide literally shows.
- **Explained** = what it means, step by step, in plain language.
- **Example** = a small concrete case you can redo on paper.
- **Exam angle** = how the prof could ask about it.

All numbers in the examples were computed with a program and checked.

---

# PART A — Dynamic programming (pages 1–13)

## Page 1 — Title
**On the page:** "Speech Recognition and Sequence Learning — Sequence Processing Basics 2".
**Explained:** This is the second deck about *sequences*. Deck 1 was regex (matching text patterns). Deck 2 introduces a method (dynamic programming) and uses it to compare strings. Deck 3 reuses the same method to compare signals (DTW), and later decks reuse it for Viterbi and CTC. So this deck is the foundation for almost everything algorithmic in the course.
**Exam angle:** "How are edit distance, DTW and Viterbi related?" Answer: all are dynamic programming tables over sequences.

## Page 2 — Section header: *Dynamic Programming / Edit Distance*
**On the page:** just the two topic names.
**Explained:** The deck has two halves: (1) the general idea of DP (pages 3–13), (2) edit distance and alignment as the main application (pages 14–33).

## Page 3 — What DP is (three bullets)
**On the page:** "Algorithmically solving an optimization problem · Divide a problem into smaller subproblems · Systematically save intermediate solutions" (decorative image).
**Explained:**
1. *Optimisation problem*: we want the best answer (shortest path, cheapest edit, most probable sequence), not just any answer.
2. *Divide into smaller sub-problems*: the big problem is built from the same problem on smaller inputs.
3. *Save intermediate solutions*: write each sub-answer down once so you never recompute it.

**Example (everyday):** you want the cheapest way to travel A→D. If you already know the cheapest A→B and A→C, then the cheapest A→D is just "min over the last hop". You never re-derive A→B. DP is organised laziness: compute every small answer once, in a good order, and reuse it.
**Exam angle:** "Define dynamic programming in two sentences." Say: *a method that solves an optimisation problem by splitting it into overlapping sub-problems, storing their solutions in a table, and combining them.*

## Page 4 — Richard Bellman quote
**On the page:** a photo of Richard Bellman and his quote from the autobiography *Eye of the Hurricane* (1984). He says the 1950s were not good years for mathematical research, the Secretary of Defense had a "pathological fear and hatred of the word research", so he picked "programming" ("multistage, dynamic") because "dynamic" has a precise meaning and can't be used in a pejorative sense. "Something not even a Congressman could object to."
**Explained:** It's a story about the *name*. "Programming" here does **not** mean writing code; it means *planning in stages* (like "linear programming"). "Dynamic" means multi-stage. So the name was partly political camouflage.
**Example:** "Linear programming" is also not about code — it's an optimisation problem with linear constraints.
**Exam angle:** probably only as a fun fact ("who named it, and does 'programming' mean coding?").

## Page 5 — The general principle (principle of optimality)
**On the page:** "Optimization problem that consists of many similar subproblems. **General principle:** The optimal overall solution is made up of the sum of optimal partial solutions."
**Explained:** This is **Bellman's principle of optimality / optimal substructure**. If the best solution to the whole problem passes through some intermediate state, then the part leading up to that state must itself be the best way to reach it. If that weren't so, you could swap in a better partial solution and improve the whole — a contradiction.
**Example:** best road trip Rosenheim → Hamburg passes through Nuremberg. Then the Rosenheim→Nuremberg part must be the fastest Rosenheim→Nuremberg route; otherwise replacing it with a faster one would make the whole trip faster.
**Where it matters later:** it is exactly why edit distance, DTW and Viterbi can throw away all but the best path into each cell.
**Counter-example (when it fails):** the *longest simple path* in a graph does not have optimal substructure, so DP doesn't apply.

## Page 6 — The general approach (recipe)
**On the page:** three steps: (1) find the optimal solution for the smallest sub-problem — computed directly; (2) store the solutions of sub-problems in a table; (3) combine solutions of the smallest sub-problems into the next bigger one, reading the stored results.
**Explained:** This is the *bottom-up* recipe: base cases → table → fill upwards → read the answer from the final cell. Add a fourth step that the slide implies later (backtrace): remember which choice won, so you can recover the *actual* solution, not just its value.
**Example (stairs):** you may climb 1 or 2 steps; how many ways to reach step n? Base: ways(0)=1, ways(1)=1. Table: ways(2)=2, ways(3)=3, ways(4)=5, ways(5)=8 (each = sum of the previous two). Answer for step 5: 8.
**Exam angle:** "Describe the DP procedure." Give the four steps: sub-problem definition, base cases + recurrence, fill order, read answer / backtrace.

## Page 7 — Section divider: *Dynamic Programming Example* (the Fibonacci call tree)
**On the page:** the title and the full recursion tree of F(5): F(5) splits into F(4) and F(3); F(4) into F(3) and F(2); and so on down to F(1) and F(0).
**Explained:** The tree is the picture of what the naive recursive function does. Every box is a function call. Notice that the same boxes (F(3), F(2), F(1), F(0)) show up in several places. The next pages highlight those repeats.

## Page 8 — Fibonacci and the naive code
**On the page:** Fibonacci sequence 0, 1, 1, 2, 3, 5, 8, 13, 21, …; definition F(n)=F(n−1)+F(n−2) with F(0)=0, F(1)=1; the recursive function `fib(n)`; the question "What could be the problem?"; the answer "gets very expensive for large n (exponential time complexity), because many subproblems are calculated multiple times".
**Explained:** The code is a perfect copy of the maths, so it is correct — but slow. Each call makes two more calls, so the work roughly doubles with every increase of n.
**Example (measured call counts of the naive code):**

| n | number of calls |
|---|---|
| 5 | 15 |
| 10 | 177 |
| 20 | 21,891 |
| 30 | 2,692,537 |

For n=30 you need 2.7 million calls to compute something that needs only 30 additions.
**Exam angle:** "Why is naive Fibonacci exponential?" Because the sub-problems overlap and are recomputed; the recursion tree has exponentially many nodes but only n+1 distinct ones.

## Pages 9, 10, 11 — The animation: marking the repeated work
**On the pages:** the same F(5) tree again; red crosses appear on boxes that duplicate something already computed (first a whole right-hand F(3) sub-tree on page 10, then more on page 11).
**Explained:** Read it as "everything with a red cross is wasted". After crossing out all duplicates, only one box per value F(0)…F(5) remains: six boxes instead of fifteen. That's the saving DP exploits.
**Example (the F(3) duplicate):** in the tree, F(3) is computed once under F(4) and again directly under F(5). The sub-tree below it (F(2), F(1), F(0)) is identical both times.
**Exam angle:** if you are asked to "explain with a picture", draw this tree and cross out repeats.

## Page 12 — The recipe for DP and the fix (memoization)
**On the page:** "Subproblems are calculated multiple times! That's the recipe for Dynamic Programming: (Highly) overlapping subproblems; Recursive structure. Solution: **Memoization** — an optimization technique to primarily speed up computer programs, by storing the results of expensive function calls, returning cached results if previous inputs occur again."
**Explained:** Two conditions make a problem a DP candidate:
1. **Overlapping sub-problems** — the same small questions come up again and again.
2. **Recursive structure** — the big answer can be written in terms of smaller answers.

**Memoization** = keep a dictionary `memo[input] = result`. Before computing, look in the dictionary; after computing, store the result.
**Example (trace of memoized fib(5)):** fib(5) → fib(4) → fib(3) → fib(2) → fib(1) = 1 and fib(0) = 0 are computed and stored. Going back up, fib(2)=1, fib(3)=2 are stored; when fib(4) needs fib(2) again it is found in the dictionary at once; fib(4)=3; fib(5)=5. Total calls: 9 (of which only 6 compute anything new), versus 15 for the naive version, and the gap explodes for larger n.
**Two styles to know:** *top-down memoization* (recursion + cache, as here) and *bottom-up tabulation* (fill a table from 0 to n).

## Page 13 — The memoized code and its complexity
**On the page:** `fib_dynamic(n, memo={})` with an error check for negative n, a lookup `if n in memo`, base cases, and the recursive step that stores `memo[n]`. "Time complexity: O(n). Space complexity: O(n) (due to the memoization dictionary)".
**Explained line by line:**
- `if n < 0: raise ValueError` — input validation.
- `if n in memo: return memo[n]` — cache hit, free.
- base cases `n == 0 → 0`, `n == 1 → 1`.
- else compute `fib_dynamic(n-1)+fib_dynamic(n-2)`, **store** it in `memo[n]`, return it.

**Why O(n) time:** each value from 0 to n is *computed* once; every other request is an O(1) lookup. **Why O(n) space:** the dictionary holds n+1 numbers (plus recursion stack depth n).
**Small trap in the code:** `memo={}` as a *default argument* is created once and then shared by all calls of the function. Here that's harmless (even helpful), but in general mutable default arguments are a classic Python gotcha.
**Exam angle:** "Time and space of memoised Fibonacci?" O(n) and O(n). "Can you do it in less space?" Yes, bottom-up with two variables: O(1) space.

---

# PART B — Hamming vs. edit distance (pages 14–20)

## Page 14 — Approximate matching for biosequences
**On the page:** "Many algorithms for sequence matching come from the processing of DNA sequences. Long sequences consisting of Adenine, Cytosine, Guanine, and Thymine. Goal: match with biological processes (mutations, working treatments, etc.)."
**Explained:** DNA is a long string over {A, C, G, T}. Biologists need to compare two DNA strands that are *almost* the same (different species, or a mutated copy) and ask "how many changes separate them?" Mutations are exactly three kinds of event: a letter is **replaced**, **inserted** or **deleted**. That's where edit distance comes from, and it's why the same maths later helps with spell-checking and speech.
**Example:** the sequences ACGTTA and ACGTA differ by one deletion (a T lost); a position-by-position comparison would misjudge it.

## Page 15 — Hamming distance
**On the page:** "Measure from information theory. Defined for same length strings / vectors. **Hamming distance** is the number of positions at which the corresponding symbols of two equal-length strings are different."
**Explained:** Line the two strings up, one above the other, and count the columns where the letters differ. It was invented for error-detecting codes (how many bits flipped in transmission?).
**Examples (verified):**
- `karolin` vs `kathrin`: compare position by position: k=k, a=a, **r≠t**, **o≠h**, **l≠r**, i=i, n=n → **3** differences (Hamming = 3).
- `10110` vs `10011`: positions 3 and 5 differ → 2.
- Strings of different length (e.g. "cat" vs "cats") — **undefined**.

## Page 16 — Hamming in code
**On the page:** `hamming_distance(s1, s2)`: raises `ValueError` if lengths differ; otherwise `sum(el1 != el2 for el1, el2 in zip(s1, s2))`. "Easy; but only works for strings of the same length, and doesn't capture insertions or deletions."
**Explained:** `zip(s1, s2)` pairs up the letters; each pair gives `True/False` for "different"; `sum` adds the Trues (True counts as 1). Complexity O(n).
**Why the limitation matters:** a *single* inserted letter shifts everything after it, so Hamming would call the rest "wrong" even though they match perfectly once shifted. The next pages show this dramatically.

## Page 17 — Edit (Levenshtein) distance
**On the page:** definition box: minimum number of edits needed to turn one string into the other; possible edits: **insertion, deletion, substitution**. Two small pictured examples, "Edit distance = 2 in both examples".
**Explained:** Each edit costs 1. You want the *cheapest sequence* of edits.
- **Insertion:** add a letter (cat → cart).
- **Deletion:** remove a letter (cart → cat).
- **Substitution:** replace a letter (cat → cut).

**Example (verified):** `kitten` → `sitting`: replace k by s (1), replace e by i (2), insert g at the end (3) → edit distance **3**. No shorter script exists.
Names: "Levenshtein distance" after Vladimir Levenshtein (1965).

## Page 18 — Quiz: edit vs. Hamming
**On the page:** "Finding Hamming distance between strings is easy. What about edit distance? If |X| = |Y|, what can we say about the relationship between edit distance and Hamming distance? edit < hamming? edit > hamming? edit = hamming?"
**Explained (think before looking at the next page):** Hamming only uses substitutions, which is one *valid* way to turn X into Y (when lengths are equal). Edit distance is the *best* over all ways, including that one. So the best cannot be worse: edit ≤ Hamming. Sometimes strictly smaller, sometimes equal, never larger.
**Example of "equal":** `cat` vs `dog`: all three letters differ → Hamming 3, edit 3.
**Example of "strictly smaller":** the next page.

## Page 19 — The DNA example: Hamming 10 vs edit 2
**On the page:** two 17-letter DNA strings in groups of three:
`X: GCG TAT GCG GCT AAC GC` / `Y: GCT ATG CGG CTA TAC GC`.
Hamming alignment (position by position): **Hamming = 10**. Alignment with indels (gaps shown as −): **Edit distance = 2**.
**Explained:** Y is almost X *shifted by one position*. Comparing letter by letter, nearly everything misaligns (10 of 17 positions differ). If you allow one deletion and one insertion, the long middle part lines up perfectly.
**Verified numbers:** length 17 each, Hamming 10, Levenshtein 2.
**Exam angle:** this is the standard answer to "why is edit distance better than Hamming for sequences?".

## Page 20 — How to get from X to Y; Hamming is an upper bound
**On the page:** the two edits spelled out:
1. **DELETE** G from X at position 3 → `GC TAT GCG GCT AAC GC`
2. **INSERT** T in X at position 14 → `GC TAT GCG GCT ATAC GC`

Result alignment shown. Then: "**Hamming Distance is the upper bound for the edit distance**: edit_distance(x, y) ≤ hamming_distance(x, y)."
**Explained, step by step:** X = GCGTATGCGGCTAACGC. Delete the third letter (G) → GCTATGCGGCTAACGC. Insert a T between the first and second A of "AAC" → GCTATGCGGCTATACGC, which is exactly Y. Two edits, so edit ≤ 2, while Hamming is 10.
**Upper bound** means "edit distance can never be bigger than this number".

---

# PART C — The Levenshtein algorithm (pages 21–26)

## Page 21 — From a trivial example to an algorithm
**On the page:** "The previous example was trivial. Looking for an optimal solution of turning two strings x, y of length m, n into each other and minimizing the necessary operations at each time step."
**Explained:** In the DNA example we found the two edits by eye. In general we can't: for strings of length m and n there are enormous numbers of possible edit scripts. The trick (DP): define the problem for all **prefixes** — "what is the cheapest way to turn the first i letters of x into the first j letters of y?" — and build up from the small prefixes.

## Page 22 — The recurrence (the core formula)
**On the page:**
D(i,j) = min of
- D(i−1, j) + 1 → **deletion**
- D(i, j−1) + 1 → **insertion**
- D(i−1, j−1) + (0 if xᵢ = yⱼ, 1 otherwise) → **substitution / match**

Initialisation: D(i,0) = i and D(0,j) = j.
**Explained:** D(i,j) means "edit distance between x[1..i] and y[1..j]". To reach it, the *last* operation must be one of three:
- **Delete xᵢ** (it has no partner in y): cost 1 plus D(i−1, j) — the cell *above*.
- **Insert yⱼ** (it has no partner in x): cost 1 plus D(i, j−1) — the cell to the *left*.
- **Match or substitute** (pair xᵢ with yⱼ): cost 0 if equal, else 1, plus D(i−1, j−1) — the *diagonal* cell.

Take the cheapest of the three.
**Initialisation:** turning i letters into nothing costs i deletions; turning nothing into j letters costs j insertions.
**Example (one cell):** to fill D for prefixes "Su" and "Sa": the letters u ≠ a, so options: above + 1, left + 1, diagonal + 1 (substitution). Look at the neighbouring numbers and take the min.
**Complexity:** the table has (m+1)(n+1) cells, each needs 3 look-ups → **O(m·n) time**, O(m·n) space.

## Page 23 — The initialised table (Saturday → Sunday)
**On the page:** columns S a t u r d a y (that's *Saturday*), rows S u n d a y (*Sunday*); the first row 0 1 2 … 8, the first column 0 1 … 6 and the cell (S,S) = 0 are filled.

|   | ε | S | a | t | u | r | d | a | y |
|---|---|---|---|---|---|---|---|---|---|
| ε | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| S | 1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| u | 2 | 1 |   |   |   |   |   |   |   |
| n | 3 | 2 |   |   |   |   |   |   |   |
| d | 4 | 3 |   |   |   |   |   |   |   |
| a | 5 | 4 |   |   |   |   |   |   |   |
| y | 6 | 5 |   |   |   |   |   |   |   |

**Explained:** the first row and column come straight from the initialisation (cost of building a string letter by letter from nothing). The S row is also filled because the first letters match.
**Orientation tip:** rows = the string you start from (Sunday), columns = the target (Saturday). If you swap the roles, the table is transposed and the answer is the same.

## Page 24 — Filling the table step by step (the finished table)
**On the page:** the complete table; bottom-right cell = **3**.

|   | ε | S | a | t | u | r | d | a | y |
|---|---|---|---|---|---|---|---|---|---|
| ε | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| S | 1 | **0** | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| u | 2 | 1 | 1 | 2 | **2** | 3 | 4 | 5 | 6 |
| n | 3 | 2 | 2 | 2 | 3 | **3** | 4 | 5 | 6 |
| d | 4 | 3 | 3 | 3 | 3 | 4 | **3** | 4 | 5 |
| a | 5 | 4 | 3 | 4 | 4 | 4 | 4 | **3** | 4 |
| y | 6 | 5 | 4 | 4 | 5 | 5 | 5 | 4 | **3** |

**How to fill a cell — worked example, cell (u, a)** (row u, column a, value 1):
- the letters u and a differ, so the diagonal route costs 1 on top of the diagonal neighbour (row S, column S) = 0 → 0 + 1 = 1;
- the route from above uses the cell (row S, column a) = 1 → 1 + 1 = 2;
- the route from the left uses the cell (row u, column S) = 1 → 1 + 1 = 2;
- minimum = **1** ✓.

**Another cell, (u, u)** (row u, column u, value 2): u = u, so the diagonal cell (S, t) = 2 plus 0 → **2**, while above (S, u) = 3+1 and left (u, t) = 2+1 are larger.
**The answer:** the bottom-right corner = distance(Sunday, Saturday) = **3**.
**Study tip:** fill row by row, always glancing at the three neighbours; a number never changes by more than 1 between neighbouring cells — a good sanity check.

## Pages 25–26 — Backtrace (recovering the edits)
**On the page:** "Somehow remember the path taken at each step — this enables backtracking." The same table with the path highlighted from the corner back to the start (page 26 shows more of the path).
**Explained:** The table only gives the *number*. For the edits themselves, start at the bottom-right and repeatedly step to the neighbour that produced the minimum:
- came from the **diagonal** → match (cost 0) or substitution (cost 1);
- came from **above** → deletion of a letter of x;
- came from the **left** → insertion of a letter of y.

Either store a little arrow in each cell while filling, or recompute which neighbour fits.
**Worked backtrace for Saturday ↔ Sunday (from corner (y,y)=3):**
1. (y,y)=3: letters equal, diagonal (a,a)=3 → **match y**.
2. (a,a)=3: equal, diagonal (d,d)=3 → **match a**.
3. (d,d)=3: equal, diagonal (n,r)=3 → **match d**.
4. (n,r)=3: n ≠ r, diagonal (u,u)=2 → 2+1=3 → **substitute r→n**.
5. (u,u)=2: equal, diagonal (S,t)=2 → **match u**.
6. (S,t)=2: left neighbour (S,a)=1 → 1+1 → **insert/delete t**.
7. (S,a)=1: left neighbour (S,S)=0 → 0+1 → **insert/delete a**.
8. (S,S)=0: **match S**.

Reading from the start: S ✓ · drop *a* · drop *t* · u ✓ · r→n · d ✓ · a ✓ · y ✓ → **2 deletions + 1 substitution = 3** (Saturday → Sunday).
**Ties:** if two neighbours both give the minimum there are several equally good edit scripts; any of them is correct.
**Memory trick:** to save memory you can keep only two rows if you just need the number, but then no backtrace (Hirschberg's algorithm recovers it in linear space).

---

# PART D — Needleman–Wunsch alignment (pages 27–33)

## Page 27 — Section header: Needleman–Wunsch Algorithm
Same table idea, now for *biological* sequence alignment.

## Page 28 — What it is
**On the page:** "Dynamic programming approach for **global sequence alignment**. Origin: protein / nucleotide sequences. Compute a 2-D matrix using: match scores, mismatch penalties, gap penalties. Saul Ben Needleman + Christian Dennis Wunsch (1970)."
**Explained:** *Global* alignment means **both whole sequences** are lined up from start to end (as opposed to *local* alignment, which finds the best-matching sub-regions — Smith–Waterman). The three score types:
- **match score** (reward, e.g. +1) when the letters are equal,
- **mismatch penalty** (e.g. −1) when different letters are paired,
- **gap penalty** (e.g. −2) when a letter is paired with nothing (a gap).

**Example of what "alignment" looks like:** AATGC against ATGC →
`AATGC`
`A_TGC` (the underscore is a gap).

## Page 29 — Why not just edit distance? Similarity, gaps
**On the page:** "In biology, not all edits cost the same — gaps are typically treated separately. Gap penalty (e.g. per gap character). Similarity: match reward, mismatch penalty. DP finds **maximum similarity** (rather than minimum distance)."
**Explained:** In Levenshtein every edit costs exactly 1 and we **minimise** the total. Biologists want finer control: a deletion in a gene is a different biological event from a point mutation, so gaps and mismatches get *different* penalties, and matches are *rewarded*. So we assign a **score** and **maximise** it.
**Contrast table:**

| | Levenshtein | Needleman–Wunsch |
|---|---|---|
| what it measures | distance (small = similar) | similarity score (large = similar) |
| match | cost 0 | reward + |
| mismatch | cost 1 | penalty − |
| gap | cost 1 | penalty g (can differ from mismatch) |
| operator | min | max |

## Page 30 — The formal definition
**On the page:**
Initialisation: M(0,0)=0; M(i,0)=M(i−1,0)+g (1≤i≤m); M(0,j)=M(0,j−1)+g (1≤j≤n).
Recursion: M(i,j) = max of
- M(i−1, j−1) + s(aᵢ, bⱼ) → match / mismatch,
- M(i−1, j) + g → deletion,
- M(i, j−1) + g → insertion.

Notation: a, b ∈ Σ* the input strings over alphabet Σ; m = |a|, n = |b|; M(i,j) = the best similarity score for the length-i prefix of a and the length-j prefix of b; s(c,d) = substitution score function; g ∈ ℝ the **linear gap penalty** (g < 0), could be replaced by a more general gap function f.
**Explained:** it is the Levenshtein recurrence with three changes: max instead of min; a score function s(·,·) (e.g. +1 / −1) instead of 0/1; and the gap penalty g in place of +1. The first row and column are cumulative gap penalties: aligning i letters against nothing means i gaps, so score i·g.
**"Linear gap penalty"** means each gap letter costs the same g. A more general (e.g. *affine*) penalty charges a big price to open a gap and a smaller one to extend it, which models "one long deletion" better than "many separate ones".

## Page 31 — Example set-up: AATGC vs ATGC
**On the page:** sequences AATGC and ATGC; gap penalty g = −2, match +1, mismatch −1. The table is initialised: first row 0, −2, −4, −6, −8, −10, −12 and first column 0, −2, −4, −6, −8, −10. The header and row labels contain extra "," symbols at the borders.
**Explained:** the first row shows the score of aligning *nothing* of ATGC with the first j letters of AATGC (all gaps): −2 per letter. The "," symbols are boundary markers (the empty prefix at the start, and an end marker on the last row/column). The end marker is matched against itself in the last cell, which adds +1 to the final number (see page 33).

## Page 32 — The first cell
**On the page:** the cell (A, A) is filled with **1**.
**Explained:** the letters A and A match, so the diagonal gives M(0,0) + s(A,A) = 0 + 1 = 1. The alternatives are above −2 + (−2) = −4 and left −2 + (−2) = −4, so the best is 1.
**Generalising the fill:** for each cell compute the three candidates and keep the **largest**.
**Example (the next cell: row A, column 2 = the second A of AATGC):** the letters match, so diagonal = M(0,1) + 1 = −2 + 1 = −1; from the left = M(1,1) + g = 1 − 2 = −1; from above = M(0,2) + g = −4 − 2 = −6 → best **−1**, which is what the completed matrix shows.

## Page 33 — The completed matrix and traceback
**On the page:** the finished matrix (rows , A T G C , and columns , A A T G C ,); the last row ends with … −3, 0, **3**. A greedy traceback produces the two aligned strings: `ALI 1: AATGC` and `ALI 2: A_TGC`.
**Matrix without the end marker (verified):**

|   | ε | A | A | T | G | C |
|---|---|---|---|---|---|---|
| ε | 0 | −2 | −4 | −6 | −8 | −10 |
| A | −2 | 1 | −1 | −3 | −5 | −7 |
| T | −4 | −1 | 0 | 0 | −2 | −4 |
| G | −6 | −3 | −2 | −1 | 1 | −1 |
| C | −8 | −5 | −4 | −3 | −1 | **2** |

**Explained:** the real alignment score is the bottom-right of this table: **2** (four matches = +4, one gap = −2). The slide's extra "," row and column match each other at the very end and add +1, which is why its last cell shows **3**. (The numbers in the slide's matrix agree with this table, e.g. the C row ends "… −1, 2, 0": the 2 is our score and the 0 is 2 minus one more gap.)
**Traceback:** from the corner follow the choice that produced each maximum: diagonal = pair letters, up/left = gap. Here: A=A, then a gap against the second A of AATGC, then T=T, G=G, C=C → `AATGC / A_TGC`.
**"Greedy" traceback** means you simply take one of the best moves at every step. Ties would give other equally scoring alignments.
**Exam angle:** "Fill this NW matrix" or "what is the score and alignment?"; "how does it differ from Levenshtein?" (max, scores, gap penalty).

---

# PART E — Exercise and sources (pages 34–35)

## Page 34 — Exercise
**On the page:** "Implement the Hamming Distance + Levenshtein Distance in Python, w.o. AI. The implementation for the Levenshtein distance should also output the sequence of operations performed (backtracing). More in the notebook."
**Explained:** The assignment is in `exercises/02_edit_distance_exercise.ipynb` (solution in `02_edit_distance_solution.ipynb`). The test cases in the solution notebook include: Hamming of `GCGTATGAGGCTAACGC` vs `GCTATGCGGCTATACGC` = 10; `kühler schrank` vs `schüler krank` Levenshtein = 6; `nicht ausgeloggt` vs `licht ausgenockt` = 4; empty string vs `abc` = 3. The notebook's backtrace output uses the letters m (match), s (substitute), i (insert), d (delete).
**Note the difference you will notice:** the slide's DNA example gives edit distance 2, the notebook's variant (it contains an A where the slide has a C) gives 3. Both are right for their own strings.
**Exam angle:** the prof may ask you to describe your implementation or to trace a small example by hand.

## Page 35 — Sources
**On the page:** "Heavily inspired by Stanford's Dan Jurafsky" (book and slides online); further reading: Avik Das — *A Graphical Introduction to Dynamic Programming*; Baeldung — Fibonacci top-down vs bottom-up DP; JHU lecture notes on DP and edit distance; Tavenard's DTW blog.
**Explained:** If something on the slides is unclear, these are the prof's recommended explanations. They are all in the Resource Hub.

---

# Quick revision sheet for deck 02

**Dynamic programming:** overlapping sub-problems + optimal substructure → table → combine → backtrace. Memoization turns Fibonacci from O(2ⁿ) into O(n) time and O(n) space.
**Hamming:** substitutions only, equal lengths, O(n). **Levenshtein:** insert/delete/substitute, any lengths, O(m·n). **Edit ≤ Hamming.**
**Levenshtein recurrence:** D(i,j)=min(D(i−1,j)+1, D(i,j−1)+1, D(i−1,j−1)+[xᵢ≠yⱼ]); D(i,0)=i, D(0,j)=j.
**Numbers to remember:** Saturday↔Sunday = 3; kitten↔sitting = 3; slide DNA example: Hamming 10, edit 2.
**Backtrace:** diagonal = match/substitute, up = delete, left = insert.
**Needleman–Wunsch:** global alignment, max of three cases, match/mismatch scores + gap penalty g; AATGC vs ATGC with (+1, −1, −2) scores 2 (the slide's matrix shows 3 because of its end markers).

## Self-test (answers below)
1. Why is naive `fib(30)` slow, and roughly how many calls does it make?
2. Two conditions a problem needs for DP?
3. Hamming distance of `10110` and `10011`?
4. Fill the first row and column for turning "cat" into "cut", and give the final distance.
5. In the Levenshtein table, which neighbour corresponds to insertion, deletion, substitution?
6. What does "global" mean in global alignment?
7. How does NW differ from Levenshtein (three differences)?

**Answers:** (1) the same sub-problems are recomputed; about 2.7 million calls. (2) overlapping sub-problems and optimal substructure. (3) 2. (4) first row 0 1 2 3 and first column 0 1 2 3; the final answer for cat→cut is 1 (substitute a→u). (5) left = insertion, above = deletion, diagonal = match/substitution. (6) the whole of both sequences is aligned end to end. (7) max instead of min, scores (match/mismatch) instead of unit costs, a separate gap penalty g.
