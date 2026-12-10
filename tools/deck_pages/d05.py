from lib import *
TITLE='Slide 05 – Language processing overview: page-by-page visual walkthrough'
SHORT='Slide 05 · Language processing overview'
BANNER='📝 Slide 05 — Language Processing Basics &amp; Overview (48 pages)'
INTRO='Page-by-page walkthrough of SRSL_05: NLP applications and history → autocorrect and spam → tokenisation, stemming, lemmatisation → Zipf, TF-IDF, retrieval → cosine similarity → POS, parsing, NER, WordNet → summarisation (MMR).'
OUT='SLIDE05_VISUAL.html'
CHFILES=['ch05.js']
PRE=['helpers_lev.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,2,'Title and agenda','y',
 tiles([('1','Applications of NLP'),('2','Classification &amp; regression: extracting text features (tokens, stems, TF-IDF)'),('3','Semantic information: POS, parsing, NER, world knowledge, summarisation')])
 +mem('This lecture is the <b>pre-neural toolbox</b>: you must know what each classic tool does, its formula and its limitation — the later lectures (embeddings, attention) replace many of them.'))

g(3,5,'Applications and research areas — and "But ChatGPT…"','o',
 tbl(['Area','Examples'],[['Text input','autocomplete, spell- and grammar checking'],['Summarisation','extractive vs abstractive'],['Dialogue','chatbots, assistants, dialogue managers'],['Parsing','dependency and constituency parsing'],['Information extraction','named entity recognition, relation extraction'],['Sentiment / topics','sentiment analysis, topic discovery/segmentation'],['QA / IR','information retrieval, knowledge bases'],['Machine translation','neural MT'],['NLG / NLU','generation vs understanding']])
 +say('"ChatGPT solves many of these tasks with one model, but the classic tasks still matter as <b>components, evaluation tasks and baselines</b> — and a small TF-IDF model is cheap, explainable and often good enough."'))

g(6,9,'History: symbolic → statistical → neural NLP','r',
 tbl(['Era','Idea','Key facts from the slides'],[
  ['Symbolic (1950s–1990)','rules from linguistic theory, phrase books + lexicon','Georgetown experiment (Russian→English; promised "solved in 3–5 years" after 10 years of research), <b>ELIZA</b> (Weizenbaum, MIT: pattern matching, no understanding)'],
  ['Statistical (1990s–2010s)','learn from corpora; n-grams, HMMs, SVMs','IBM leading; large parallel corpora (EU & Canadian parliament); annotated + unannotated data; compute was the limit'],
  ['Neural (2010s–now)','deep learning, representation learning','RNN/LSTM/GRU, MT "solved", sparse vectors → dense embeddings → <b>Transformers</b>']])
 +trap('Do not claim ELIZA "understood" — it used keyword patterns and templates (see Chapter 1 ELIZA lab). The Georgetown experiment is the classic example of an over-promised symbolic system.')
 +flow(['rules','statistics (counts)','neural nets','pre-trained Transformers / LLMs']))

g(10,10,'Autocorrect: the simplest NLP','r',
 steps('Check each word against a <b>lexicon</b>.','If unknown: generate candidates within small <b>edit distance</b> (Levenshtein).','Rank candidates by <b>word probability</b> (n-gram / Markov model, context).')
 +ul('Improvements: character-level Markov models, "surrounding" characters via Needleman–Wunsch (weighted costs), typing speed as precision indicator (fast typing = less reliable).','Models: Markov models, HMMs, RNNs — "but every word by itself as a sequence" of characters.')
 +ex('"teh" → candidates "the" (distance 2 as a pure edit, 1 with transposition), "ten", "tea" … pick by P(word | context): "the" wins.')
 +'<p class="hint">Chapter 5 → autocorrect lab; Chapter 2 → Levenshtein.</p>')

g(11,12,'Spam or ham? From keywords to machine learning','r',
 cmp_('Simple (rules)','<ul><li>hand-picked keywords ("Viagra", "Nigeria", "Prince")</li><li>white-/blacklists, SMTP AUTH</li></ul><p>❌ brittle, easy to evade</p>','Machine learning','<ul><li>learn weights from labelled mails</li><li>problems: <b>variable length</b>, text vs HTML, metadata (sender)</li><li>key question: <b>how to turn text into a numeric vector?</b></li></ul>')
 +say('"Spam detection is binary text classification. The main challenge is feature extraction: a variable-length document must become a fixed-length vector — bag-of-words / TF-IDF."'))

g(13,15,'Feature extraction: tokenisation, document vectors, messy text','r',
 steps('<b>Tokenisation</b>: split into words or sub-words; define the scope (sentence / paragraph / document).','<b>Vocabulary</b>: its size = dimension of the vector.','<b>Bag of words</b>: vector = count of each vocabulary word in the document (word order lost).')
 +ex('Vocabulary [cat, dog, sat]; document "cat sat sat" → vector <b>[1, 0, 2]</b>.')
 +ul('Compute with document vectors: mean, variance, cosine similarity, Euclidean and Manhattan distance.','"Text is messy": capitalisation, plurals, inflections, typos, punctuation, emojis → normalisation needed (next pages).')
 +trap('Bag-of-words loses order: "dog bites man" and "man bites dog" get the same vector.'))

g(16,20,'Stemming vs lemmatisation','r',
 tbl(['','Stemming','Lemmatisation'],[['Idea','chop prefixes/suffixes with <b>rules</b> (e.g. Porter)','map to the dictionary form (<b>lemma</b>) using POS + dictionary'],['Result','may be a non-word: flies → <b>fli</b>','real word: went → <b>go</b>, better → <b>good</b>'],['Speed','fast, simple','slower (lookup + morphology)'],['Precision','lower','higher'],['Use','search/IR, indexing, speed','semantic tasks, sentiment, understanding']])
 +ex('Stemmer: running→run, cats→cat, jumped→jump, lovely→love, flies→<b>fli</b>. Lemmatiser: houses→house, loved→love, shorter→short, <b>went→go</b> (needs the dictionary — a rule cannot get this).')
 +why('Both reduce vocabulary size (fewer dimensions, less sparsity), so counts concentrate; the price is lost information (over-stemming merges unrelated words like "universe"/"university").')
 +'<p class="hint">Chapter 5 → stemming lab.</p>')

g(21,24,'Document vectors, Zipf\'s law, TF, DF, IDF','r',
 pre('Zipf:  f(r) = C / r^s   (s ≈ 1)  — frequency inversely proportional to rank')
 +ul('A few words (the, of, and) are extremely frequent; the vast majority are rare → raw counts are dominated by useless function words.','<b>TF</b>: how often a term occurs in a document — problem: fillers/articles dominate.','<b>DF</b>: in how many documents it occurs; domain-specific (e.g. "account number" in banking).','<b>Norming</b>: relative or log frequency to remove document-length effects.')
 +pre('TF(t,d) = count(t,d) / max_t′ count(t′,d)     (or / total words)\nIDF(t)   = log( N / df(t) )\nTF-IDF   = TF · IDF')
 +mem('<b>TF-IDF = how frequent here × how rare everywhere</b>. Words in every document get IDF = log(1) = 0.')
 +trap('Say which logarithm/normalisation you use; ratios between words do not depend on the base. Smoothing variants: log(N/(1+df)) + 1 (scikit-learn).'))

g(25,27,'TF-IDF worked example (3 sentences)','r',
 pre('D1: The red car stops at the red traffic light.\nD2: The red bus stops at the yellow traffic light.\nD3: The blue bus stops at the yellow traffic light.')
 +tbl(['Term','count in D1','TF in D1 (÷ max = 2)','df','IDF = ln(3/df)','TF-IDF in D1'],[['red','2','1.0','2 (D1,D2)','ln 1.5 = 0.405','<b>0.405</b>'],['car','1','0.5','1 (D1)','ln 3 = 1.099','<b>0.549</b>'],['the','2','1.0','3','ln 1 = 0','<b>0</b>'],['traffic','1','0.5','3','0','0']])
 +ex('Reading: "car" is the most characteristic word of D1 (unique to it); "the", "stops", "at", "traffic", "light" occur in all three → weight 0. "red" appears twice but also in D2, so it is less distinctive.')
 +trap('The lecture\'s exact log base may differ (log₁₀ gives 0.176 and 0.477); the <b>ordering</b> of terms stays identical. Always state your base.')
 +'<p class="hint">Chapter 5 → TF-IDF lab (change the documents).</p>')

g(28,34,'Wine-review retrieval with TF-IDF','o',
 steps('Table: rows = terms, columns = reviews, cell = raw count.','Normalise per review (so long reviews are not favoured) → TF.','Multiply with IDF (distinctiveness) → TF-IDF matrix.','Query "a cherry wine": <b>score(d) = Σ over query terms of TF-IDF(term,d)</b> → rank documents.')
 +ul('"wine" appears in almost every review → IDF ≈ 0 → useless for distinguishing; "cherry" is rare → high weight.','Exercise on p.34: how to retrieve <b>non-cherry</b> wines ("wine NOT cherry")? → subtract/penalise the cherry term (negative weight) or filter documents with TF-IDF(cherry) &gt; 0. Does order of query terms matter? Not in this additive score (bag of words).')
 +say('"TF-IDF retrieval is a sparse vector space model: represent query and documents with TF-IDF weights and rank by sum of weights or cosine similarity. It is fast, interpretable and a strong baseline, but it cannot match synonyms (car vs automobile)."'))

g(35,37,'Document similarity: Euclidean vs cosine','r',
 pre('cos(a,b) = a·b / (‖a‖·‖b‖)')
 +ul('Euclidean distance on TF-IDF: a <b>distance</b> not a similarity, and in very high-dimensional sparse spaces all distances look alike (<b>curse of dimensionality</b>); also affected by document length.','Cosine ignores vector length, only the <b>angle</b>: 0° → cos 1 (same terms), 90° → cos 0 (nothing in common); TF-IDF vectors are non-negative → range 0…1.')
 +ex('a = (1,2,0), b = (2,1,1): a·b = 4, ‖a‖ = √5, ‖b‖ = √6 → cos = 4/√30 = <b>0.730</b> (≈ 43°).')
 +ex('Same direction, different length: a = (1,2), b = (2,4) → cos = 10/(√5·√20) = <b>1</b>, but Euclidean distance = √5. → cosine says "same content".')
 +'<p class="hint">Chapter 5 → bag-of-words / cosine lab.</p>')

g(38,38,'Dimensionality reduction','y',
 ul('Word vectors are high-dimensional and sparse → reduce with <b>PCA, SVD (LSA), LDA</b>.','Latent dimensions capture co-occurrence (topics); a stepping stone to dense learned <b>embeddings</b> (Chapter 8).'))

g(39,42,'Part-of-speech tagging and parsing (Buffalo sentence)','o',
 tbl(['Task','What','Techniques'],[['POS tagging','assign noun/verb/adjective… to each word using context','rules; <b>HMM (~95 % accuracy)</b>; RNN/Transformers'],['Constituency parsing','split the sentence into nested phrases (NP, VP…)','grammar → parse tree'],['Dependency parsing','directed links word→word (subject–verb, verb–object)','used in information extraction']])
 +ex('"The can is full." — "can" could be a modal verb or a noun; the article "the" makes noun much more likely → POS tagging uses context (an HMM over tags!).')
 +ex('<b>Buffalo buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo</b> is grammatically correct: Buffalo (city, adjective) buffalo (animal, noun) [that] Buffalo buffalo buffalo (verb: intimidate) buffalo Buffalo buffalo → "Bison from Buffalo that bison from Buffalo intimidate, intimidate bison from Buffalo." Point: syntax and ambiguity are hard.')
 +say('"POS tagging disambiguates words using context; classic taggers are HMMs (hidden states = tags, observations = words, decoded with Viterbi) — nice link to Chapter 4."'))

g(43,43,'Named entity recognition (NER)','o',
 ul('Identify names of <b>persons, organisations, locations, dates</b> in text.','Typical models: <b>CRF</b>, BiLSTM(-CRF), today Transformers; needs labelled data (BIO tags).','Feeds information extraction, QA, sentiment analysis.')
 +ex('"Vancouver is a coastal seaport city on the mainland of British Columbia. The city\'s mayor is Gregor Robertson." → Vancouver = LOC, British Columbia = LOC, Gregor Robertson = PER.')
 +'<p class="hint">Chapter 5 → NER card.</p>')

g(44,45,'World knowledge: ontologies and WordNet','y',
 ul('Ontologies from the 1980s: hand-built knowledge.','<b>WordNet</b> (Princeton): English words grouped into <b>synsets</b> (cognitive synonyms), links: antonyms, hypernyms, entailments.','Graph distance between words = similarity measure.')
 +mem('WordNet gives <b>symbolic</b> semantic similarity; embeddings give <b>learned</b> similarity (next lecture).'))

g(46,47,'Summarisation and Maximal Marginal Relevance (MMR)','o',
 tbl(['Type','How'],[['Extractive','select the most relevant existing sentences'],['Abstractive','generate new sentences (neural)'],['Query-based','document vector for the query; iteratively pick the most relevant sentence'],['Without query','centroid of all sentences']])
 +pre('MMR = argmax_{Dᵢ ∈ R\\S} [ λ·Sim₁(Dᵢ, Q) − (1−λ)·max_{Dⱼ ∈ S} Sim₂(Dᵢ, Dⱼ) ]')
 +ul('Relevance to the query (first term) <b>minus</b> redundancy with what is already selected (second term). λ = 1 → pure relevance; λ = 0 → pure diversity.','R = retrieved ranked list, S = already selected subset, R\\S = remaining candidates.')
 +ex('Candidates with query-similarity 0.9 (but 0.95 similar to selected), 0.8 (0.1 similar), λ = 0.7: MMR = 0.7·0.9 − 0.3·0.95 = <b>0.345</b> vs 0.7·0.8 − 0.3·0.1 = <b>0.53</b> → pick the second, less redundant sentence.')
 +'<p class="hint">Chapter 5 → MMR card.</p>')

g(48,48,'Sources','y',ul('Jurafsky &amp; Martin (3rd ed. draft, Feb 2024) and further web sources listed on the slide.'))
