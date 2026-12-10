from lib import *
TITLE='Slide 04 – Language basics: page-by-page visual walkthrough'
SHORT='Slide 04 · Markov chains, n-grams, HMM, Viterbi'
BANNER='🎲 Slide 04 — Basics of Language Processing (97 pages)'
INTRO='Page-by-page walkthrough of SRSL_04: Markov chains → n-gram language models → perplexity → sampling → smoothing → interpolation/backoff → HMM → Viterbi. Each card shows the real lecture pages, explains them, and gives exam answers.'
OUT='SLIDE04_VISUAL.html'
CHFILES=['ch04.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,2,'Title and agenda','y',
 tiles([('Part 1','Markov chains (pp.3–15)'),('Part 2','N-gram language models: estimation, evaluation, sampling, smoothing (pp.16–81)'),('Part 3','Hidden Markov Models + Viterbi (pp.82–96) — the lecture says "we come back to this when we do speech recognition"')])
 +mem('Everything in this deck is <b>"predict the next thing from a limited past"</b>: weather, next word, hidden weather from umbrellas. Same maths, different labels.'))

g(3,5,'What is a Markov chain?','r',
 lay('Weather tomorrow depends on <b>today</b>, not on the whole history. Like a board game: your next square depends only on the square you stand on now and the dice, not on how you got there.')
 +tbl(['Term','Meaning'],[['State','situation at one moment (Sunny/Cloudy/Rainy; or "current word")'],['Transition probability','P(next state | current state); each row sums to 1'],['Markov property','P(Xₙ₊₁ | X₁…Xₙ) = P(Xₙ₊₁ | Xₙ) — memoryless'],['Discrete-time','one step per tick (what we use)'],['Continuous-time','jumps at random times (just named)'],['Order k','next state depends on the last k states; "higher-order" chain']])
 +say('"A Markov chain is a stochastic model of a sequence of states where the probability of the next state depends only on the current state — the Markov property. It is fully described by states, an initial distribution and a transition matrix whose rows sum to one."')
 +trap('Do not say "independent". Successive states are <b>dependent</b>, but only through the <b>current</b> state (conditional independence of the future from the past given the present).'))

g(6,8,'Weather example and transition matrix','r',
 pre('            Sunny  Cloudy  Rainy\nSunny        0.80   0.15   0.05\nCloudy       0.20   0.50   0.30\nRainy        0.20   0.20   0.60')
 +ul('Read a row as "from this state, where do I go?" — <b>each row sums to 1</b>.','Diagonal = staying: sunny stays sunny 80 %, rainy stays rainy 60 % (weather is "sticky").','The same table drawn as a state diagram: circles = states, arrows = probabilities.')
 +ex('P(Sunny→Rainy) = 0.05 — a sunny day almost never turns rainy directly; it usually goes via cloudy (0.15 · 0.30 = 0.045 in two steps).')
 +trap('Mixing up rows and columns. Convention in this lecture: <b>row = from, column = to</b>.'))

g(9,10,'Transition matrix, chain rule and higher-order chains','r',
 steps('Probability of a whole sequence by the <b>chain rule</b>: P(x₁,…,xₙ) = P(x₁)·P(x₂|x₁)·P(x₃|x₁,x₂)·…','Markov assumption of order 1 shortens each factor to P(xₜ | xₜ₋₁).','Order 2 keeps two previous states: P(xₜ | xₜ₋₁, xₜ₋₂) — more memory, but the matrix grows from S×S to S²×S.')
 +tbl(['Order','Condition on','Table size (S states)'],[['1','last state','S × S'],['2','last 2 states','S² × S'],['k','last k states','Sᵏ × S']])
 +why('Higher order captures more context but needs <b>exponentially more parameters and data</b> — exactly the n-gram sparsity problem later.'))

g(11,13,'Three worked Markov examples (do these by hand)','r',
 '<p>Use the matrix from p.7. Ask the lecture\'s three questions: <b>order? transition probabilities? current state? which sequences?</b></p>'
 +tbl(['#','Question','Solution'],[
  ['1','Rained yesterday, cloudy today → P(sunny tomorrow)?','First-order chain: yesterday is irrelevant! Cloudy→Sunny = <b>0.2</b>'],
  ['2','Sunny today → P(sunny tomorrow AND rainy day after)?','S→S→R = 0.8 × 0.05 = <b>0.04</b>'],
  ['3','Cloudy today → P(rain in two days)?','Sum over 3 paths: C→S→R 0.2·0.05 = 0.01; C→C→R 0.5·0.3 = 0.15; C→R→R 0.3·0.6 = 0.18 → <b>0.34</b> (= entry [C,R] of P²)']])
 +mem('<b>Product along a path, sum over alternative paths.</b> Two-step probability = matrix square.')
 +trap('Example 1 is a trap question: the extra information "rained yesterday" is a <b>distractor</b> for a first-order chain.')
 +'<p class="hint">Try it live: Chapter 4 → Markov lab (same numbers).</p>')

g(14,15,'Applications and conclusion','y',
 tiles([('Finance','stock/regime models'),('Biology','population dynamics, DNA'),('Language','n-gram LMs, text generation'),('Speech','HMM states for phones'),('Web','PageRank = Markov chain on links')])
 +say('"Markov chains are simple, powerful models for sequences with short memory; their limit is exactly that short memory — long-range dependencies need other models (RNN, Transformer)."'))

g(16,18,'Motivation: "You can\'t make an omelette without breaking a few ___"','r',
 lay('Your phone keyboard guesses the next word. You do it too: "eggs" is very likely, "elephants" is not. A <b>language model</b> is a machine that assigns such likelihoods.')
 +ul('Language has strong local structure → a Markov model of words is a decent first model.','"Markov models for language" = treat words as states, transition = next-word probability.'))

g(19,23,'Probabilistic language models and the chain rule','r',
 tbl(['Used for','Because'],[['Speech recognition','"recognise speech" vs "wreck a nice beach": pick the likelier word string'],['Machine translation','prefer fluent output'],['Spell correction','"about fifteen minuets from" → minutes'],['Autocomplete / generation','predict next word']])
 +pre('P(w₁…wₙ) = Πᵢ P(wᵢ | w₁…wᵢ₋₁)      (chain rule)')
 +ul('<b>Counting-and-dividing</b> P(w|history) = C(history,w)/C(history) fails: almost every long history has <b>never been seen</b> → count 0.','Therefore: <b>approximate the history</b> by its last n−1 words.')
 +why('Language is creative: there are more possible sentences than atoms in the universe — you can never count whole sentences.'))

g(24,29,'Markov assumption → unigram, bigram, trigram models','r',
 pre('unigram  P(w₁…wₙ) ≈ Π P(wᵢ)\nbigram   P(w₁…wₙ) ≈ Π P(wᵢ | wᵢ₋₁)\ntrigram  P(w₁…wₙ) ≈ Π P(wᵢ | wᵢ₋₂, wᵢ₋₁)')
 +tbl(['Model','Context','Random Shakespeare looks like…'],[['Unigram','none (word bag)','word salad: "To him swallowed confess hear both…"'],['Bigram','1 previous word','locally plausible, globally nonsense'],['Trigram','2 previous words','almost sentences, borrowed phrases'],['4-gram','3 previous words','often copies Shakespeare verbatim (too little data → overfits)']])
 +mem('Order n = <b>n−1 words of history</b>. Bigram = 1 word, trigram = 2 words. Larger n = better fit but sparser counts.')
 +trap('"Bigram" ≠ "2 words of context". Bigram uses <b>one</b> previous word (a pair is the n-gram).')
 +'<p class="hint">Chapter 4 → n-gram / sampling labs.</p>')

g(30,33,'Estimating bigram probabilities with MLE','r',
 pre('P(wᵢ | wᵢ₋₁) = count(wᵢ₋₁, wᵢ) / count(wᵢ₋₁)')
 +'<p>Add sentence markers <code>&lt;s&gt;</code> and <code>&lt;/s&gt;</code>. The page-32 corpus:</p><pre>&lt;s&gt; I am Sebastian &lt;/s&gt;\n&lt;s&gt; Sebastian I am &lt;/s&gt;\n&lt;s&gt; I do not like cauliflower &lt;/s&gt;</pre>'
 +tbl(['Probability','Count ratio','Value'],[['P(I | &lt;s&gt;)','2 / 3','0.667'],['P(am | I)','2 / 3','0.667'],['P(Sebastian | am)','1 / 2','0.5'],['P(&lt;/s&gt; | Sebastian)','1 / 2','0.5']])
 +ex('P(&lt;s&gt; I am Sebastian &lt;/s&gt;) = 2/3 · 2/3 · 1/2 · 1/2 = <b>1/9 ≈ 0.111</b>.')
 +trap('Forget the <code>&lt;/s&gt;</code> factor and you get 2/9. The end marker is part of the probability. Also: the denominator is count(<b>previous word</b>), not the total number of tokens.')
 +say('"MLE maximises the likelihood of the training data: relative frequency of the bigram divided by the count of its first word. It gives zero to anything unseen, which is why we need smoothing."'))

g(34,36,'Practical issues: log space and tools','o',
 ul('<b>Underflow</b>: multiplying 20 probabilities of 10⁻³ gives 10⁻⁶⁰ — below float precision territory. Do everything in <b>log space</b>: log(p₁·p₂·…) = Σ log pᵢ.','Tools: <b>SRILM</b> (SRI speech lab), KenLM; Google N-gram corpus (web-scale counts).')
 +ex('log₁₀: p = 10⁻³ ten times → sum of logs = −30, perfectly representable; the product 10⁻³⁰ is still ok, but for 200 words it is 10⁻⁶⁰⁰ → 0.0 in float64.')
 +why('Log turns product into sum (fast, stable) and monotonic, so argmax is unchanged.'))

g(37,42,'How to evaluate LMs: extrinsic vs intrinsic, train/dev/test','r',
 cmp_('Extrinsic (in-vivo)','<p>Plug the LM into a task (ASR, MT) and compare task accuracy of A vs B.</p><p>✅ most realistic · ❌ expensive, slow</p>','Intrinsic (in-vitro)','<p>Measure how well the LM predicts <b>held-out text</b> → <b>perplexity</b>.</p><p>✅ quick, task-independent · ❌ only a proxy (improvement should be verified extrinsically)</p>')
 +tbl(['Set','Purpose'],[['Training','estimate probabilities'],['Development / validation','tune λ, k, hyper-parameters; avoids implicit overfitting to test'],['Test','final unbiased score, used rarely']])
 +trap('Never tune on the test set; never let test sentences leak into training. Test data must resemble the target task (genre, domain).'))

g(43,50,'Perplexity — intuition 1…7','r',
 lay('Perplexity is the <b>average number of equally likely choices</b> the model feels it has at each word. PP = 3 means "as unsure as a fair 3-sided die at every step". Lower is better.')
 +pre('PP(W) = P(w₁…w_N)^(−1/N) = ᴺ√(1 / P(w₁…w_N))\nbigram: PP = ᴺ√( Π 1 / P(wᵢ|wᵢ₋₁) )\nlog form: PP = exp( −(1/N) Σ log P(wᵢ|…) )')
 +ul('Raw probability shrinks with text length → <b>normalise by N</b> (geometric mean).','Shannon game: how well can you predict upcoming words?','Minimising perplexity ≡ maximising test-set probability.','<b>Branching factor</b> = number of possible next words; for uniform LM over V words PP = V.')
 +ex('Deterministic language {red, blue, green}, LM A: every word 1/3 → PP = (1/3)^(−1) = <b>3</b> for any test text. If LM B gives "red" a high probability (training had mostly red) the test string "red red red red blue" gets a <b>higher probability and lower perplexity</b> than 3 — page 49.')
 +ex('Worked: sentence of N=4 words, probabilities 0.5, 0.25, 0.5, 0.25 → P = 1/64 → PP = 64^(1/4) = <b>2.83</b>.')
 +trap('Perplexities are only comparable if the <b>test set and vocabulary are identical</b> (p.50: constant test set). A model that assigns P=1 to every word looks perfect — check that probabilities sum to 1.')
 +'<p class="hint">Chapter 4 → perplexity lab.</p>')

g(51,56,'Sampling and generation (Shannon visualisation)','o',
 steps('Start with <code>&lt;s&gt;</code>.','Sample the next word from P(·|previous) — like rolling a weighted die.','Continue until <code>&lt;/s&gt;</code>.')
 +ul('<b>Shannon 1948</b>: open a book at random, pick a letter, then look for another occurrence of that letter and take the next letter — first n-gram text generator.','Pure sampling can pick unlikely tail words → neural LMs use <b>temperature</b>, <b>top-k</b>, <b>top-p (nucleus)</b> sampling (details in Chapter 4 labs and the LLM lecture).')
 +tbl(['Method','What it does'],[['Greedy','always the most likely word → repetitive'],['Temperature T','p ∝ exp(logit/T); T&lt;1 sharper, T&gt;1 flatter'],['Top-k','sample only from the k most probable words'],['Top-p','smallest set whose cumulative probability ≥ p']])
 +'<p class="hint">Chapter 4 → sampling lab.</p>')

g(57,63,'Corpora matter: Shakespeare, WSJ, "Who said it?", Trump tweets, classification','o',
 ul('Shakespeare: N=884 647 tokens, V=29 066 types; 4-gram output is Shakespeare copied because there are only a few continuations (very sparse).','WSJ n-grams look like news (months, exchange, recession) → <b>the model reflects the genre of its training data</b>.','"Who said it?" and Trump-tweet n-grams: each author has a typical style, so n-gram models can <b>classify authors / genres</b>.','Cookie-Theft picture test: train one n-gram model per class (e.g. healthy vs dementia speakers), pick the class with the lower perplexity / higher probability on the new text.')
 +say('"N-gram models mirror their training corpus — so for a task choose training text of the same genre. They can also be used for classification: train one LM per class and pick the class whose LM gives the test text the highest probability."'))

g(64,64,'Problems of n-grams: zeros and overfitting','r',
 tiles([('Zeros','Many valid n-grams never occur in training → P = 0 → whole sentence probability 0 and <b>perplexity = ∞</b>'),('Overfitting','Works only if test text looks like training text; higher n = worse sparsity'),('Fixes','smoothing, backoff/interpolation, better models (neural)')])
 +trap('A zero count does not mean impossible — only <b>unseen</b>. Smoothing moves probability mass from seen to unseen events.'))

g(65,72,'Add-one (Laplace) and add-k smoothing','r',
 pre('add-1:  P(wᵢ|wᵢ₋₁) = ( C(wᵢ₋₁,wᵢ) + 1 ) / ( C(wᵢ₋₁) + V )\nadd-k:  P = ( C + k ) / ( C(wᵢ₋₁) + kV )')
 +ex('From the p.32 corpus, V = 9 types (&lt;s&gt;, &lt;/s&gt;, I, am, Sebastian, do, not, like, cauliflower). Unseen bigram "I like": C(I like)=0, C(I)=3 → P = (0+1)/(3+9) = <b>1/12 = 0.083</b>. Seen "I am": (2+1)/(3+9) = <b>0.25</b> (instead of 0.667 — massive discounting!).')
 +ul('Add V to the <b>denominator</b>: each of the V possible continuations got +1 pseudo-count.','Add-1 steals far too much mass from frequent events when V is large → "blunt instrument", not used for n-grams (fine for text classification).','Add-k with k &lt; 1 (e.g. 0.05) is gentler; choose k on the dev set.','Pages 68–69: Berkeley Restaurant counts before/after smoothing — look at how drastically reconstituted counts shrink.')
 +trap('Forgetting +V in the denominator → probabilities no longer sum to 1. MLE slide (p.71) reminds: MLE = the parameters that maximise training-data likelihood — hence zero for unseen.')
 +'<p class="hint">Chapter 4 → smoothing calculator.</p>')

g(73,80,'Backoff, interpolation, unknown words, web-scale models','r',
 pre('P̂(wᵢ|wᵢ₋₂wᵢ₋₁) = λ₁·P(wᵢ|wᵢ₋₂wᵢ₋₁) + λ₂·P(wᵢ|wᵢ₋₁) + λ₃·P(wᵢ)      Σλ = 1')
 +tbl(['Idea','How it works'],[['Backoff','use the trigram if its count &gt; 0, else back off to the bigram, then unigram (with discounting)'],['Interpolation','<b>always</b> mix all orders with weights λ'],['Setting λ','fix n-gram probabilities on training data, then choose λ that maximise probability of a <b>held-out</b> set (EM / grid search); λ may depend on the context'],['Unknown words','open vocabulary: map rare words to <b>&lt;UNK&gt;</b> (decide a vocabulary V first, replace the rest), then train as usual'],['Web-scale','Google N-gram: pruning (drop low counts), efficient data structures'],['Stupid backoff','S(w|ctx) = relative frequency if seen else <b>0.4 · S(shorter ctx)</b>; no discounting → <b>not a probability distribution</b> but works well at huge scale (Brants 2007)']])
 +ex('λ = (0.5, 0.3, 0.2): P(trigram)=0, P(bigram)=0.1, P(unigram)=0.01 → P̂ = 0 + 0.03 + 0.002 = <b>0.032</b> — nonzero despite the unseen trigram.')
 +say('"Interpolation mixes higher- and lower-order models with weights tuned on held-out data, so unseen higher-order n-grams still receive probability from lower orders. Kneser–Ney, the best classic method, additionally discounts counts and uses continuation probability."')
 +trap('λ must sum to 1 and must be tuned on <b>held-out</b>, not training data (otherwise they all go to the highest order).'))

g(81,81,'Advanced language modelling','y',
 ul('<b>Discriminative</b> models: choose n-gram weights to improve a <i>task</i> (e.g. WER), not to fit the text.','Parsing-based, caching, topic/long-distance models, and above all <b>neural LMs</b> (RNN, Transformer → later lectures).','Kneser–Ney smoothing: the strongest classical technique.'))

g(82,85,'Hidden Markov Model: the umbrella story','r',
 lay('You sit in a windowless office. You cannot see the weather, but the pizza guy shows up with or without an umbrella. From the umbrellas you want to infer the weather. <b>Hidden</b>: weather; <b>observed</b>: umbrella yes/no.')
 +tbl(['','Markov chain','HMM'],[['States','visible','<b>hidden</b>'],['Output','the state itself','an <b>observation</b> emitted by the state'],['Parameters','A (transitions), π','A, π and <b>B (emission probabilities)</b>']])
 +mem('HMM = Markov chain on hidden states + each state emits an observation. Used in speech: hidden = phone states, observed = acoustic frames.'))

g(86,91,'HMM mathematics and parameters','r',
 pre('P(Q|O) = P(O|Q)·P(Q) / P(O)       (Bayes)\nQ̂ = argmax_Q P(O|Q)·P(Q)   (P(O) is constant → ignore)\nP(O|Q) ≈ Π P(oₜ|qₜ)   (observations independent given state)\nP(Q) ≈ π(q₁) Π P(qₜ|qₜ₋₁)   (Markov assumption)')
 +tbl(['Parameter','Meaning'],[['A = P(qₜ|qₜ₋₁)','state transition matrix'],['B = P(oₜ|qₜ)','emission probabilities — discrete (count) or continuous (Gaussian / mixture of Gaussians)'],['π','initial state probabilities'],['S','fixed number of states']])
 +trap('Two assumptions to name: (1) <b>Markov</b> (state depends on previous state only), (2) <b>output independence</b> (observation depends only on its own state).')
 +say('"An HMM is defined by transition matrix, emission probabilities and initial distribution. Decoding means finding the most likely hidden-state sequence given the observations — maximise P(O|Q)P(Q); P(O) can be ignored."'))

g(92,96,'Viterbi algorithm','r',
 '<p>Question (p.92): given the umbrella observations <b>☂🚫🚫🚫☂☂☂🚫</b>, what is the most likely weather sequence and its probability?</p>'
 +steps('<b>Initialisation</b>: δ₁(s) = π(s)·B(s,o₁).','<b>Recursion</b>: δₜ(s) = maxₛ′ δₜ₋₁(s′)·A(s′,s)·B(s,oₜ); store backpointer ψₜ(s) = argmax.','<b>Termination</b>: best final probability = maxₛ δ_T(s); start from argmax.','<b>Backtrace</b>: follow ψ from T to 1 → state sequence.')
 +ul('Brute force: Sᵀ paths. Bellman\'s principle: every optimal path is built from optimal sub-paths → keep only the <b>best path into each state at each time</b>.','Memory: T×S probabilities + T×S backpointers. Time: <b>O(T·S²)</b> (each of S states looks at S predecessors).')
 +ex('Check Chapter 4 → Viterbi lab: umbrella example gives S→R→R with P = 0.062208 (verified by hand and by brute force). Forward algorithm = same table with <b>sum</b> instead of max.')
 +trap('Viterbi gives the <b>single best path</b>; forward gives the <b>total likelihood</b> of the observations. Probabilities multiply → work with logs (add) to avoid underflow.')
 +'<p class="hint">Full practice: EXAM_ALGORITHMS §Viterbi (5 solved examples).</p>')

g(97,97,'Sources','y',ul('Jurafsky &amp; Martin, <i>Speech and Language Processing</i> (3rd ed. draft) — the lecture is "heavily inspired by Dan Jurafsky\'s slides"; read chapter 3 (n-grams) and Appendix A (HMMs).'))
