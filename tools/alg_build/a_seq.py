from lib import *
from doc import *

def run():
    part('PART I — Sequence algorithms (decks 02 and 03)','These algorithms all fill a table cell by cell. Master the first three and the rest follow.')
    # ---------------- 1 Hamming ----------------
    algo(1,'Hamming distance','compute it for two strings; compare with edit distance',
     'The number of positions at which two strings of the **same length** have different symbols.',
     ['Check that both strings have the same length. If not, the distance is **undefined**.','Place the strings above each other.','Compare position by position and count every mismatch.'],
     'It is the simplest distance (used in error-detecting codes). It is an **upper bound** for edit distance: substituting every mismatching letter is one valid way to turn one string into the other, so the best way can never be worse.',
     'Hamming(x,y) = Σ [xᵢ ≠ yᵢ]; time O(n). Edit distance ≤ Hamming (equal lengths).',
     'Different lengths → undefined (the lecture code raises `ValueError`). Spaces are characters too. Insertions/deletions shift everything and make Hamming over-count.')
    pairs=[('karolin','kathrin','classic textbook pair'),('1011101','1001001','binary words'),('GCGTATGCGGCTAACGC','GCTATGCGGCTATACGC','the DNA pair from slide 19'),('nicht ausgeloggt','licht ausgenockt','pair from the exercise notebook (includes a space)'),('cat','cats','different lengths')]
    for k,(a,b,note) in enumerate(pairs,1):
        h=hamming(a,b)
        if h is None:
            sol='Lengths: |%s| = %d, |%s| = %d. They differ, so Hamming distance is **undefined**.\n\nIf you must compare them, use edit distance instead: %d (insert one letter).'%(a,len(a),b,len(b),lev(a,b)[-1][-1])
            ans='undefined (different lengths); edit distance would be 1'
        else:
            mark=''.join('^' if x!=y else ' ' for x,y in zip(a,b))
            sol='```\n%s\n%s\n%s\n```\nMismatching positions (1-based): %s → **%d** mismatches.'%(a,b,mark,', '.join(str(i+1) for i,(x,y) in enumerate(zip(a,b)) if x!=y),h)
            if k==3: sol+='\n\nCompare: the edit distance of the same pair is **%d**, because one deletion and one insertion re-align the shifted middle part. This is the slide\'s point: edit ≤ Hamming.'%lev(a,b)[-1][-1]
            ans='Hamming = %d'%h
        ex(k,'%s'%(note[0].upper()+note[1:]),'Compute the Hamming distance of `%s` and `%s`.'%(a,b),sol,ans)

    # ---------------- 2 DP problems ----------------
    algo(2,'Dynamic programming (recipe) – memoization and tabulation','"solve this real-world task with dynamic programming"',
     'A method for optimisation problems that can be split into **overlapping sub-problems** whose optimal solutions combine into the optimal solution of the whole problem (Bellman\'s principle). Each sub-problem is solved **once** and stored in a table.',
     ['**Define the sub-problem**: what does one table cell mean? (e.g. dp[i] = fewest coins for amount i).','**Base cases**: the smallest sub-problems you can answer directly.','**Recurrence**: express a cell through smaller cells (look at the last decision).','**Fill order**: so that every cell you need is already filled (or use recursion + a cache = memoization).','**Answer cell**: usually the last one.','**Backtrace** (optional): remember which choice won to recover the actual solution.','**Complexity** = number of cells × work per cell.'],
     'Brute force would try exponentially many combinations; DP reuses identical sub-problems, giving polynomial time. It works only if sub-problems **overlap** and the problem has **optimal substructure**.',
     'Time = (#cells) × (work per cell); space = #cells (often reducible to one row).',
     'Writing the recurrence without saying what a cell means; wrong fill order; forgetting base cases; greedy ≠ DP (see example 3).')
    # Fibonacci
    calls={}
    def fibn(n):
        calls['n']=calls.get('n',0)+1
        return n if n<2 else fibn(n-1)+fibn(n-2)
    calls['n']=0;fibn(6);naive=calls['n']
    memo={};cnt=[0];log=[]
    def fm(n,d=0):
        cnt[0]+=1
        if n in memo: log.append('%sfib(%d) → found in memo = %d'%('  '*d,n,memo[n]));return memo[n]
        log.append('%sfib(%d) called'%('  '*d,n))
        r=n if n<2 else fm(n-1,d+1)+fm(n-2,d+1)
        memo[n]=r;log.append('%sfib(%d) = %d stored'%('  '*d,n,r));return r
    fm(6)
    ex(1,'Fibonacci with memoization','Compute F(6) with memoization. How many calls compared with the naive recursion?','Recurrence F(n)=F(n−1)+F(n−2), base F(0)=0, F(1)=1.\n\nTrace (indentation = recursion depth):\n```\n%s\n```\nMemoized: **%d** calls (and only 7 values 0..6 are really computed). Naive recursion: **%d** calls.'%('\n'.join(log),cnt[0],naive),'F(6) = 8; %d calls memoized vs %d naive'%(cnt[0],naive))
    # stairs
    ways=[1,1]
    for n in range(2,8): ways.append(ways[-1]+ways[-2])
    ex(2,'Climbing stairs','You can climb 1 or 2 steps at a time. In how many ways can you reach step 7?','**Cell:** ways[n] = number of ways to reach step n. **Base:** ways[0]=1, ways[1]=1. **Recurrence:** the last move was 1 step (from n−1) or 2 steps (from n−2), so ways[n] = ways[n−1] + ways[n−2].\n\n'+tbl(['n']+list(range(8)),[['ways[n]']+ways])+'\n\nEach entry is the sum of the two before it (this is Fibonacci again).','ways[7] = %d'%ways[7])
    # coin change
    coins=[1,5,6];amt=10;dp=[0]+[INF]*amt;choice=[0]*(amt+1)
    for a in range(1,amt+1):
        for c in coins:
            if c<=a and dp[a-c]+1<dp[a]: dp[a]=dp[a-c]+1;choice[a]=c
    a=amt;used=[]
    while a>0: used.append(choice[a]);a-=choice[a]
    greedy=[];r=amt
    for c in sorted(coins,reverse=True):
        while r>=c: greedy.append(c);r-=c
    ex(3,'Coin change (shows why greedy fails)','Coins 1, 5, 6. What is the fewest number of coins that make 10?','**Cell:** dp[a] = fewest coins for amount a. **Base:** dp[0]=0. **Recurrence:** dp[a] = 1 + min over coins c ≤ a of dp[a−c].\n\n'+tbl(['a']+list(range(amt+1)),[['dp[a]']+[f(x) for x in dp],['last coin']+['–']+choice[1:]])+'\n\nBacktrace from a=10: coins %s.\n\nThe greedy strategy (always take the biggest coin) would give %s = %d coins. DP finds the better answer.'%(' + '.join(map(str,used)),' + '.join(map(str,greedy)),len(greedy)),'%d coins (%s)'%(dp[amt],' + '.join(map(str,used))))
    # grid
    G=[[1,3,1],[1,5,1],[4,2,1]];n=3
    P=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==0 and j==0: P[i][j]=G[i][j]
            elif i==0: P[i][j]=P[i][j-1]+G[i][j]
            elif j==0: P[i][j]=P[i-1][j]+G[i][j]
            else: P[i][j]=min(P[i-1][j],P[i][j-1])+G[i][j]
    i=j=n-1;path=[(i,j)]
    while (i,j)!=(0,0):
        if i==0: j-=1
        elif j==0: i-=1
        elif P[i-1][j]<=P[i][j-1]: i-=1
        else: j-=1
        path.append((i,j))
    ex(4,'Cheapest path in a grid (right/down only)','Costs per cell:\n\n'+tbl(['','c0','c1','c2'],[['r0']+G[0],['r1']+G[1],['r2']+G[2]])+'\n\nStart top-left, end bottom-right, move only right or down. Minimum total cost?','**Cell:** P[i][j] = cheapest cost to reach (i,j). **Recurrence:** P[i][j] = cost[i][j] + min(P[i−1][j], P[i][j−1]) (first row/column have only one predecessor).\n\n'+tbl(['','c0','c1','c2'],[['r0']+P[0],['r1']+P[1],['r2']+P[2]])+'\n\nBacktrace (always go to the cheaper predecessor): '+' → '.join('(%d,%d)'%p for p in path[::-1]),'minimum cost = %d'%P[2][2])
    # LCS
    X='ABCBDAB';Y='BDCABA'
    L=[[0]*(len(Y)+1) for _ in range(len(X)+1)]
    for i in range(1,len(X)+1):
        for j in range(1,len(Y)+1):
            L[i][j]=L[i-1][j-1]+1 if X[i-1]==Y[j-1] else max(L[i-1][j],L[i][j-1])
    i,j=len(X),len(Y);s=''
    while i>0 and j>0:
        if X[i-1]==Y[j-1]: s=X[i-1]+s;i-=1;j-=1
        elif L[i-1][j]>=L[i][j-1]: i-=1
        else: j-=1
    ex(5,'Longest common subsequence (same table idea as edit distance)','Find the length (and one example) of the longest common subsequence of `%s` and `%s`.'%(X,Y),'**Cell:** L[i][j] = LCS length of the first i letters of X and first j letters of Y. **Recurrence:** if Xᵢ = Yⱼ then L[i][j] = L[i−1][j−1] + 1, else max(L[i−1][j], L[i][j−1]). Base: row/column 0 = 0.\n\n'+grid_md(X,Y,L,corner='')+'\n\nBacktrace from the corner (take the diagonal on a match): one LCS is **%s**.'%s,'length %d (e.g. %s)'%(L[-1][-1],s))
    # knapsack
    wt=[1,3,4,5];val=[1,4,5,7];cap=7
    K=[[0]*(cap+1) for _ in range(len(wt)+1)]
    for i in range(1,len(wt)+1):
        for c in range(cap+1):
            K[i][c]=K[i-1][c]
            if wt[i-1]<=c: K[i][c]=max(K[i][c],K[i-1][c-wt[i-1]]+val[i-1])
    c=cap;take=[]
    for i in range(len(wt),0,-1):
        if K[i][c]!=K[i-1][c]: take.append(i);c-=wt[i-1]
    ex(6,'0/1 knapsack','Items (weight, value): '+', '.join('item%d=(%d,%d)'%(i+1,wt[i],val[i]) for i in range(4))+'. Capacity %d. Maximise the total value (each item at most once).'%cap,'**Cell:** K[i][c] = best value using the first i items with capacity c. **Recurrence:** K[i][c] = max( K[i−1][c] (skip item i), K[i−1][c−wᵢ] + vᵢ (take it, if wᵢ ≤ c) ).\n\n'+tbl(['items \\ capacity']+list(range(cap+1)),[['none']+K[0]]+[['item %d (w=%d,v=%d)'%(i,wt[i-1],val[i-1])]+K[i] for i in range(1,5)])+'\n\nBacktrace: items taken = %s (weights %s, values %s).'%(take[::-1],[wt[i-1] for i in take[::-1]],[val[i-1] for i in take[::-1]]),'best value = %d'%K[4][cap])

    # ---------------- 3 Levenshtein ----------------
    algo(3,'Levenshtein (edit) distance with backtrace','fill the table; give the edit operations; compare with Hamming; complexity; autocorrect situation',
     'The minimum number of **insertions, deletions and substitutions** (each cost 1) needed to turn string x into string y.',
     ['Let D[i][j] = edit distance between the first i letters of x and the first j letters of y.','**Base:** D[i][0] = i (delete i letters), D[0][j] = j (insert j letters).','**Recurrence:** D[i][j] = min( D[i−1][j] + 1 [delete xᵢ],  D[i][j−1] + 1 [insert yⱼ],  D[i−1][j−1] + (0 if xᵢ = yⱼ else 1) [match/substitute] ).','Fill row by row; the answer is the bottom-right cell D[n][m].','**Backtrace:** from (n,m) go back to the neighbour that produced the minimum: diagonal = match/substitution, up = delete, left = insert.'],
     'The best way to transform the prefixes only depends on three smaller prefix pairs (optimal substructure), and those sub-problems overlap, so a table gives O(n·m) instead of exponential brute force.',
     'Time O(n·m), space O(n·m) (O(min(n,m)) if no backtrace is needed). edit(x,y) ≤ Hamming(x,y). Used for autocorrect and WER.',
     'State your cost convention (substitution = 1 here; some books use 2). Rows/columns can be swapped; the answer is the same. Ties in the backtrace give different but equally good edit scripts.')
    prs=[('kitten','sitting'),('Sunday','Saturday'),('flaw','lawn'),('intention','execution'),('sunny','snowy')]
    for k,(s,t) in enumerate(prs,1):
        D=lev(s,t);ops,path=lev_trace(s,t,D)
        sol='Rows = `%s` (start), columns = `%s` (target). Path cells are **bold**.\n\n'%(s,t)+grid_md(s,t,D,path)+'\n\nBacktrace from the corner: %s.\n\nCost: %d non-match operations (%s).'%(', '.join(ops),sum(1 for o in ops if not o.startswith('match')),', '.join(o for o in ops if not o.startswith('match')))
        ex(k,'%s → %s'%(s,t),'Compute the edit distance from `%s` to `%s` and give an optimal edit script.'%(s,t),sol,'distance = %d'%D[-1][-1])

    # ---------------- 4 NW ----------------
    algo(4,'Needleman–Wunsch (global alignment)','fill the matrix, give the score and the alignment; compare with Levenshtein',
     'A dynamic-programming algorithm that finds the **best global alignment** of two sequences by **maximising a similarity score** (match reward, mismatch penalty, gap penalty).',
     ['Choose scores: match +1, mismatch −1, gap g = −2 (as in the lecture).','**Init:** M[0][0]=0, M[i][0]=i·g, M[0][j]=j·g.','**Recurrence:** M[i][j] = max( M[i−1][j−1] + s(aᵢ,bⱼ),  M[i−1][j] + g,  M[i][j−1] + g ).','Fill row by row; the **alignment score** is the bottom-right cell.','**Traceback:** from the corner: diagonal = pair the letters, up = gap in b, left = gap in a. Read off the two aligned strings.'],
     'Biology treats gaps and mismatches differently, so every event gets its own score. The same table idea as edit distance, but **max** and **scores**.',
     'Time/space O(m·n). Global = both sequences aligned end to end (local alignment = Smith–Waterman).',
     'The slide matrix ends at 3 because of its extra "," boundary symbols; the pure alignment score of AATGC vs ATGC is 2. With ties several optimal alignments exist.')
    cases=[('ATGC','AATGC',1,-1,-2,'the slide example (rows = ATGC)'),('ACGT','ACT',1,-1,-2,'one missing letter'),('GATTACA','GCATGCU',1,-1,-2,'the classic textbook pair'),('GATTACA','GATTACA',1,-1,-2,'identical sequences'),('ATGC','AATGC',1,-1,-1,'slide pair with a cheaper gap (g = −1)')]
    for k,(a,b,m,mm,g,note) in enumerate(cases,1):
        F=nw(a,b,m,mm,g);A,B,path=nw_trace(a,b,F,m,mm,g)
        sol='Scores: match %+d, mismatch %+d, gap %+d. Rows = `%s`, columns = `%s`.\n\n'%(m,mm,g,a,b)+grid_md(a,b,F,path)+'\n\nTraceback gives the alignment (underscore = gap):\n```\n%s\n%s\n```'%(A,B)
        ex(k,(note[0].upper()+note[1:]),'Align `%s` with `%s` using Needleman–Wunsch (match %+d, mismatch %+d, gap %+d).'%(a,b,m,mm,g),sol,'score = %d, alignment %s / %s'%(F[-1][-1],A,B))

    # ---------------- 5 DTW ----------------
    algo(5,'Dynamic Time Warping (DTW)','fill the cost matrix; give the distance and the warping path; use it for 1-NN classification; "which method for this time series?"',
     'A method to compare two sequences that differ in **speed or length** by finding the minimum-cost **monotone alignment** (warping path). It returns a distance and the point-to-point correspondence.',
     ['Choose a local cost, e.g. c(x,y) = |x − y|.','**Init:** D[0][0] = 0, all other cells of row 0 and column 0 = ∞.','**Recurrence:** D[i][j] = c(xᵢ,yⱼ) + min( D[i−1][j−1], D[i−1][j], D[i][j−1] ).','The **DTW distance** is D[N][M].','**Backtrack** from (N,M) to (1,1), always to the predecessor with the smallest value; the visited cells are the warping path.','**Path rules:** starts (1,1), ends (N,M), monotone, steps (1,0), (0,1), (1,1).','**Classify (1-NN):** compute DTW to one template per class and pick the smallest distance.'],
     'Euclidean distance compares point i with point i and fails when one signal is slower or shifted. DTW stretches/compresses time so similar shapes line up. DP makes it O(N·M) instead of enumerating exponentially many paths.',
     'D[i][j] = c + min(↖, ↑, ←). Time and space O(N·M); a Sakoe–Chiba band |i−j| ≤ w makes it O(N·w).',
     'Every cell **always** pays its local cost (unlike edit distance with +1 per step). Several optimal paths can exist. A band can make the distance ∞ if the corner is unreachable. DTW is not a metric.')
    A1=[0,0,1,1,1,0,-1];B1=[0,1,1,1,0,0,-1,2]
    D,pr=dtw(A1,B1);p=dtw_path(D,pr)
    ex(1,'The slide example','Compute DTW for rows `%s` and columns `%s`.'%(A1,B1),dtw_md(A1,B1,D,p)+'\n\nPath (i,j): '+' → '.join('(%d,%d)'%q for q in p)+'.  Cost along the path: '+' + '.join(str(abs(A1[i-1]-B1[j-1])) for i,j in p)+' = %d.'%D[-1][-1],'DTW = %d'%D[-1][-1])
    A2=[3,2,4,2,2];B2=[2,3,4,3]
    D,pr=dtw(A2,B2);p=dtw_path(D,pr)
    ex(2,'The exam example (3,2,4,2,2 vs 2,3,4,3)','Compute DTW with local cost |a−b|.',dtw_md(A2,B2,D,p)+'\n\nPath: '+' → '.join('(%d,%d)'%q for q in p)+'.  Cost: '+' + '.join(str(abs(A2[i-1]-B2[j-1])) for i,j in p)+' = %d.'%D[-1][-1],'DTW = %d'%D[-1][-1])
    A3=[1,2,3,3,3,2,1];B3=[1,2,3,2,1]
    D,pr=dtw(A3,B3);p=dtw_path(D,pr)
    eu='(different lengths, so Euclidean distance is not even defined)'
    ex(3,'Same shape, different speed','Sequence 1 = `%s` (slow), sequence 2 = `%s` (fast).'%(A3,B3),dtw_md(A3,B3,D,p)+'\n\nThe path matches the three 3s of the slow signal to the single 3 of the fast one at cost 0. '+eu+'.','DTW = %d (the shapes are identical)'%D[-1][-1])
    D1,_=dtw(A1,B1);Db,prb=dtw(A1,B1,band=1);pb=dtw_path(Db,prb)
    ex(4,'Effect of a Sakoe–Chiba band','Recompute the slide example with a band |i−j| ≤ 1 (cells outside are forbidden).',dtw_md(A1,B1,Db,pb)+'\n\nCells with |i−j| > 1 stay ∞. Without the band the distance was %d.'%D1[-1][-1]+(' With the band it is **%s**.'%f(Db[-1][-1]) if Db[-1][-1]!=INF else ' With the band the corner is **unreachable** (∞) because the lengths differ by 1 and the path has too little freedom — a typical band-too-narrow trap.'),'DTW with band w=1 = %s (without band %d)'%(f(Db[-1][-1]),D1[-1][-1]))
    T={'rising':[1,2,3,4,5],'peak':[1,3,5,3,1],'flat':[3,3,3,3,3]};test=[1,2,3,3,4,5]
    dist={k:dtw(test,v)[0][-1][-1] for k,v in T.items()}
    best=min(dist,key=dist.get)
    sol='Test series `%s` (length 6). One template per class (length 5):\n\n'%test+tbl(['class','template','DTW(test, template)'],[[k,v,f(dist[k])] for k,v in T.items()])+'\n\nPick the smallest distance → **%s**. (Each distance is a full DTW table; the first one is shown below.)\n\n'%best
    D,pr=dtw(test,T['rising']);sol+=dtw_md(test,T['rising'],D,dtw_path(D,pr))
    ex(5,'1-NN DTW classification','Classify the test series `%s` with 1-NN DTW using the templates rising / peak / flat.'%test,sol,'class "%s" (distance %s)'%(best,f(dist[best])))
    A6=[1,2,3,4,5,6];B6=[1,3,5,6]
    D,pr=dtw(A6,B6,mode='mod');p=dtw_path(D,pr)
    ex(6,'Variant: modified step sizes (2,1),(1,2),(1,1)','Compute DTW for `%s` and `%s` with the modified steps of slide 31.'%(A6,B6),'Recurrence: D[i][j] = c + min( D[i−1][j−1], D[i−2][j−1], D[i−1][j−2] ).\n\n'+dtw_md(A6,B6,D,p)+'\n\nPath: '+(' → '.join('(%d,%d)'%q for q in p) if p else 'none')+'. Note that not every element of sequence 1 is used (partial coverage, the trade-off mentioned on the slide).','DTW (modified steps) = %s'%f(D[-1][-1]))
