from lib import *
TITLE='Slide 11 – Speech processing: page-by-page visual walkthrough'
SHORT='Slide 11 · Speech: sound, production, perception, spectrograms'
BANNER='🔊 Slide 11 — Speech Processing (107 pages)'
INTRO='Page-by-page walkthrough of SRSL_11: properties of spoken language → sound, sampling, Nyquist → source–filter model and vocal tract → hearing → phonetics (IPA, consonants, vowels, formants, coarticulation, prosody) → short-time Fourier analysis → spectrograms, mel, MFCC, deltas.'
OUT='SLIDE11_VISUAL.html'
CHFILES=['ch11.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,4,'Title, expectations and agenda','y',
 tiles([('Sound','what it is, sampling, source–filter'),('Speaking','vocal organs, phonetics, formants, prosody'),('Hearing','ear, cochlea'),('Analysis','short-time Fourier, spectrogram, mel, MFCC')])
 +mem('Speech is <b>spoken language, not just audible text</b>: ambiguous, effortful, contrastive, prosodic, adaptive, context-dependent, meaningful, referential, indexical.'))

g(5,6,'Properties of spoken language: dialects and accents','o',
 ul('Dialect atlases (Bavarian dialect atlas, BBC Voices) and accent diversity: same text → very different acoustics.','Languages: 3 000–8 000 languages (e.g. Ladakhi, Kashmiri on p.6); many spoken by few people → <b>low-resource</b> ASR challenge.')
 +say('"Speech varies with speaker, region and context; an ASR system must be robust against this variability, which is why large and diverse training data matter."'))

g(7,11,'What is sound? Recording and measuring it','r',
 ul('Sound = <b>mechanical longitudinal waves</b>: compressions and rarefactions of air pressure; speed in air 343 m/s.','Microphone: converts acoustic energy into an electrical signal → ADC → sample array.','<b>Amplitude</b> (loudness, dB), <b>frequency</b> (pitch, Hz). Waveform = amplitude vs time; spectrum = amplitude vs frequency; spectrogram = both over time.')
 +tbl(['Sound type','Spectrum'],[['Impulsive (clap)','broad, very short'],['Noisy (wind)','random, continuous'],['Periodic (whistle, vowel)','discrete harmonics']])
 +trap('Loudness is logarithmic: +10 dB ≈ twice as loud perceived; +6 dB doubles sound pressure. Clipping occurs when amplitude exceeds the converter range (flat tops, distortion).')
 +'<p class="hint">Chapter 11 → clipping lab.</p>')

g(12,14,'Sampling rate and the Nyquist theorem','r',
 pre('Nyquist:  fs ≥ 2·f_max   (Nyquist frequency = fs/2)\nAlias:    f_alias = | f − k·fs |  with k the integer that brings it into [0, fs/2]')
 +ul('Page 12 offers audio samples of tones from 200 Hz to 7 000 Hz to demonstrate the effect of the sampling rate: any tone above fs/2 would be heard as a lower, wrong frequency (aliasing).','CD: 44.1 kHz (hearing up to 20 kHz). Telephone: 8 kHz → ≤ 4 kHz bandwidth (typically 300–3400 Hz) → /s/ and /f/ sound dull. ASR: 16 kHz, 16-bit.','Prevention: <b>anti-aliasing low-pass filter before the ADC</b>.')
 +ex('6 kHz tone sampled at 8 kHz: Nyquist 4 kHz &lt; 6 kHz → alias = |6 − 8| = <b>2 kHz</b>. 5 kHz at 8 kHz → 3 kHz. 7 kHz at 8 kHz → 1 kHz. 3 kHz at 8 kHz → no aliasing (3 &lt; 4).')
 +trap('Nyquist is about the <b>highest frequency</b> in the signal, not the fundamental. Speech has energy up to 8 kHz+ even though F0 is ≈ 100–250 Hz.')
 +'<p class="hint">Chapter 11 → Nyquist / aliasing lab (move the sliders).</p>')

g(15,18,'Source–filter model and resonant tube','r',
 lay('A <b>guitar string</b> buzzes (source), and the <b>guitar body</b> shapes the sound (filter). In your throat the vocal folds buzz and the shape of mouth/throat filters it: change the mouth shape → another vowel.')
 +pre('F_n = (2n − 1)·c / (4L)      tube closed at the glottis, open at the lips\nL = 17.5 cm, c = 343 m/s:  F₁ = 343/(4·0.175) = 490 Hz,  F₂ = 1470 Hz,  F₃ = 2450 Hz,  F₄ = 3430 Hz')
 +ul('Neutral "uh" (schwa): tract ≈ uniform tube → resonances ≈ 500, 1500, 2500 Hz.','Longer tract (men, 17.5 cm) → lower formants than shorter (women ≈ 14–15 cm, children).','Vibration source → source signal; <b>filter</b> = vocal-tract transfer function; output = <b>source × filter</b> in the spectrum (convolution in time).')
 +ex('Shorter tube L = 14.5 cm: F₁ = 343/(4·0.145) = <b>591 Hz</b>. (Pages call these "fundamental/1st/2nd harmonic" of the tube; do not confuse with F0 of the voice.)')
 +'<p class="hint">Chapter 11 → source–filter lab and tube calculator.</p>')

g(19,24,'Vocal organs and the voice source','r',
 ul('Vocal apparatus evolved for breathing and swallowing; speech is an overlaid function.','<b>Lungs</b> provide airflow/energy; <b>larynx</b> contains the <b>vocal folds</b> (vocal cords).','Air pressure builds behind closed folds → they are blown apart → elastic recoil closes them (<b>Bernoulli effect</b>) → repeated opening/closing = <b>phonation</b>.','Muscle tension and length control the rate = <b>F0</b> (pitch); because the vibration is not sinusoidal there are <b>harmonics at integer multiples of F0</b>; spectrum falls ≈ −12 dB/octave.')
 +tbl(['Term','Meaning'],[['F0','rate of vocal-fold vibration → perceived pitch'],['Harmonics','nF0: energy at integer multiples'],['Voiced','folds vibrate (vowels, /b d g z/)'],['Unvoiced','no vibration (/p t k s/)']])
 +trap('F0 ≠ formant. Raising pitch moves the harmonic lines apart but does not move the formant envelope.'))

g(25,31,'Voice filter and other sound sources in the vocal tract','r',
 ul('The vocal tract is a resonator with complex, <b>time-varying</b> shape (tongue, jaw, lips, velum) → formant frequencies change over time.','Sound sources in the tract: <b>voicing</b> (periodic), <b>frication</b> (turbulent noise at a constriction: s, f, sh), <b>burst/plosive</b> (sudden release of closure: p, t, k), <b>aspiration</b> (noise from the glottis: h), trills, whistles.','Beatboxing (p.31) shows the extremes of controllable sound sources.')
 +tbl(['Source','Excitation','Examples'],[['Voiced','periodic pulses at F0','vowels, nasals, /z v/'],['Frication','turbulent noise','/s ʃ f θ/'],['Plosive','closure + burst','/p t k b d g/'],['Aspiration','glottal noise','/h/']]))

g(32,35,'Articulation, voice frequencies and F0 of speakers','o',
 ul('Articulation is described by <b>voice</b> (voiced/voiceless), <b>place</b> and <b>manner</b> of articulation.','Typical F0: adult men ≈ 85–155 Hz, women ≈ 165–255 Hz, children higher; speakers use only a fraction of their range in conversation (mean f0 and range vary with language and style).','Voice frequencies: F0 (pitch), formants (vowel quality), noise (fricatives) all lie within 0–8 kHz.'))

g(36,38,'The human ear and the cochlea','r',
 flow(['outer ear (pinna, canal)','eardrum','middle ear: malleus–incus–stapes','oval window','cochlea (fluid)','basilar membrane + hair cells','auditory nerve'])
 +ul('<b>Outer ear</b>: collects sound, direction cues. <b>Middle ear</b>: impedance matching air → fluid, amplifies by lever action, protects against loud sounds. <b>Cochlea</b>: coiled fluid-filled tube; the <b>basilar membrane</b> is stiff and narrow at the base (responds to <b>high</b> frequencies) and wide and flexible at the apex (<b>low</b> frequencies) → a travelling wave peaks at a place depending on frequency.','<b>Place coding</b>: position along the membrane = frequency → hair cells there fire → the cochlea acts as a <b>bank of overlapping band-pass filters</b> (a frequency analyser).')
 +say('"The cochlea performs a mechanical frequency analysis; its roughly logarithmic frequency resolution motivates the mel scale and the filterbank features used in ASR."')
 +trap('The cochlea does not "record" sound — the eardrum/ossicles transmit; the cochlea analyses. Hearing range 20 Hz–20 kHz, most sensitive 1–5 kHz.')
 +'<p class="hint">Chapter 11 → vocal organs &amp; hearing card (cochlea unrolled).</p>')

g(39,41,'Wideband vs narrowband spectrograms','r',
 tbl(['','Wideband','Narrowband'],[['Window','short (≈ 3–10 ms)','long (≥ 25–40 ms)'],['Time resolution','good','poor'],['Frequency resolution','poor (≈ 100–300 Hz)','good (≈ 25–40 Hz)'],['Looks like','formants as broad dark bands; vertical striations = individual glottal pulses','horizontal harmonic lines; spacing = F0; pitch contour visible']])
 +why('Time–frequency uncertainty: Δt·Δf ≳ constant. Resolving harmonics spaced 100 Hz apart needs a window of at least ≈ 10 ms ×(a few) ≈ 25 ms; resolving single pitch periods (≈ 8 ms) needs a window shorter than that.')
 +trap('<b>"Spectrogram is under-specified unless the window length is given"</b> (p.41). The default in ASR (25 ms) is a compromise.')
 +'<p class="hint">Chapter 11 → spectrogram lab with 5 / 25 / 50 ms windows.</p>')

g(42,46,'Writing systems, phones and the IPA','o',
 ul('Writing is an ancient technology; sound-based systems: alphabets (phonemic), syllabaries (Japanese kana), abjads; logographic (Chinese) are not sound-based.','Languages select from 200–300 basic speech sounds (<b>phones</b>); IPA (founded 1886) provides standard symbols in [ ] brackets: "hello" [hələʊ], "speech processing" [spiːtʃ pɹəʊsɛsɪŋ].','<b>Phoneme</b> = smallest unit that distinguishes meaning in a language (≈ 40–60 per language) — written in / /; <b>phone</b> = physical realisation.')
 +ex('/p/ in "pin" (aspirated [pʰ]) and "spin" (unaspirated [p]) are two phones of one English phoneme; /p/ vs /b/ distinguishes pat/bat → two phonemes.')
 +trap('Spelling ≠ sound: "though, through, tough" — ASR needs a pronunciation lexicon or grapheme-based models.'))

g(47,50,'How sounds are formed: cavities, articulators, tongue, syllable','r',
 ul('Resonant cavities: pharyngeal, oral, nasal; the velum (soft palate) opens/closes the nasal route.','Articulators: lips, teeth, <b>alveolar ridge</b>, hard palate, soft palate (velum), uvula, <b>tongue</b> (tip, blade, front, back, root), jaw.')
 +'<h4>Syllable structure (p.50)</h4>'+flow(['onset (consonants before)','<b>nucleus</b> (vowel, most sonorous)','coda (consonants after)'])
 +ex('"strengths" /strɛŋθs/: onset /str/, nucleus /ɛ/, coda /ŋθs/. A simple <b>CVC</b> syllable corresponds to opening and closing of the mouth.')
 +mem('Vowel = unobstructed vocal tract; consonant = airflow at least partly obstructed.'))

g(51,55,'Consonants: voice, place and manner','r',
 tbl(['Manner ↓ / Place →','bilabial','labiodental','dental','alveolar','postalveolar','velar','glottal'],[['plosive (stop)','p b','','','t d','','k g','ʔ'],['nasal','m','','','n','','ŋ',''],['fricative','','f v','θ ð','s z','ʃ ʒ','','h'],['affricate','','','','','tʃ dʒ','',''],['approximant','w','','','ɹ l','','j','']])
 +ul('<b>Voice</b>: voiced (folds vibrate) vs voiceless: /p/-/b/, /t/-/d/, /s/-/z/ differ only in voicing.','<b>Place</b>: where the constriction is (lips → glottis).','<b>Manner</b>: how air is modified — stop (complete closure), fricative (narrow, turbulent), nasal (velum lowered), approximant (little obstruction), affricate (stop + fricative).')
 +ex('Describe /s/: voiceless alveolar fricative. /m/: voiced bilabial nasal. /g/: voiced velar plosive. /ʃ/: voiceless postalveolar fricative.')
 +trap('Describe a consonant in the order <b>voice – place – manner</b>; the exam likes "what distinguishes /s/ from /z/?" → voicing only.'))

g(56,61,'Vowels and the IPA vowel and consonant charts','r',
 ul('Vowels are articulated by raising the <b>front</b> or <b>back</b> of the tongue, the <b>height</b> (high/mid/low) and <b>lip rounding</b>.','Vowel chart: x = backness (front ↔ back) ≈ <b>F2</b>, y = height ≈ <b>inverted F1</b>.','Languages differ in inventory: Spanish has 5 vowels, German many (long/short, umlauts).')
 +tbl(['Vowel','Height','Backness','F1 ≈','F2 ≈'],[['/i/ (beet)','high','front','270 Hz','2290 Hz'],['/ɑ/ (father)','low','back','730 Hz','1090 Hz'],['/u/ (boot)','high','back','300 Hz','870 Hz']])
 +mem('<b>F1 up = mouth more open (lower tongue). F2 up = tongue more front.</b>')
 +'<p class="hint">Chapter 11 → click-the-vowel chart (phonetics card).</p>')

g(62,69,'Stationary sounds, formants and formant analysis','r',
 ul('<b>Stationary (continuants)</b> can be sustained and keep their quality: monophthong vowels, fricatives, nasals, some approximants.','<b>Formant</b> = broad spectral maximum from the acoustic resonance of the vocal tract; the first two (F1, F2) mainly determine <b>vowel quality</b>; usually ≥ 4 visible (up to 6).','Distinct from F0 (vibration rate).')
 +tbl(['Vowel','F1','F2','Reading from a spectrogram'],[['/i/','low (200–300 Hz)','high (≈ 2100 Hz)','dark band low, another high — widely separated'],['/a/','high (≈ 700+)','mid/low','F1 and F2 close together'],['/u/','low','low (≈ 800)','both bands low and close']])
 +trap('Formants are properties of the <b>filter</b>; harmonics are properties of the <b>source</b>. On a narrowband spectrogram you see harmonics; the formants are the envelope of their amplitudes.'))

g(69,71,'Non-stationary sounds and coarticulation','r',
 ul('<b>Non-stationary</b>: the essence is the <b>change</b> — diphthongs [aɪ], glides, plosives, affricates → need time-resolved analysis.','<b>Coarticulation</b>: articulation of one sound is influenced by neighbouring sounds (lip rounding spreading over syllables, nasalisation; not limited to adjacent phones). Engineer: <b>context dependency</b>. Phonetician: motor planning.','"Why are you early you owl?" — rounding of /w/ to /oʊ/ across words.')
 +say('"Coarticulation is the reason why context-independent phone models fail and why ASR uses triphones or long-context neural encoders."'))

g(72,74,'Prosody','r',
 tbl(['Prosodic feature','Meaning'],[['Intonation','pitch contour over an utterance: statement vs question ("It\'s cold!" vs "It\'s cold?")'],['Lexical stress','prominent syllable in a word (<i>PRO</i>duce vs pro<i>DUCE</i>): longer, louder, higher pitch'],['Lexical tone','pitch pattern distinguishes words — about <b>half the world\'s languages</b>; Mandarin has <b>4 tones</b> (mā, má, mǎ, mà)'],['Rhythm / duration','timing, stress-timed vs syllable-timed']])
 +ul('Prosody is <b>suprasegmental</b>: it spans several segments/syllables/whole utterances.','Carries emphasis, emotion, speech acts, speaker attitude — the part that plain text lacks.')
 +trap('Pitch-based tonal languages: an ASR with F0-removing features may lose lexical tone information.'))

g(75,79,'Speech is… continuous, adaptive, multimodal, disfluent, noisy','o',
 tbl(['Property','Explanation'],[['continuous','no pauses between words; boundaries must be inferred'],['adaptive','Lombard effect (louder, hyper-articulated in noise), reduction when predictable ("fish\'n\'chips")'],['multimodal','lips and face help; <b>McGurk effect</b>: visual /ga/ + audio /ba/ is heard as /da/'],['disfluent','filled pauses (uh, um), restarts, repetitions (special guest talk)'],['noisy','background, breath, lip smacks, channel'],['paralinguistic','speaker identity, emotion, health, age'],['ambiguous','homophones; "recognise speech" vs "wreck a nice beach"']])
 +mem('p.79: the following slides turn all this into engineering — how to feed speech to AI systems.'))

g(80,82,'Short-time analysis and windowing','r',
 steps('Speech is <b>quasi-stationary</b> for ≈ 20–30 ms (articulators move slowly).','Cut the signal into <b>frames</b>: window ≈ 25 ms, hop (shift) ≈ 10 ms → 60 % overlap.','Multiply by a <b>window function</b> (Hann/Hamming) to taper edges and reduce spectral leakage.','Compute the Fourier transform of every windowed frame.')
 +ex('1 s of 16 kHz audio: window 400 samples, hop 160 → frames = ⌊(16000 − 400)/160⌋ + 1 = <b>98</b> frames (≈ 100 frames/s).')
 +trap('Without windowing the abrupt frame edges act like discontinuities → broadband leakage that smears the spectrum.')
 +'<p class="hint">Chapter 11 → short-time analysis calculator.</p>')

g(83,88,'Fourier series, Fourier transform, DFT','o',
 pre('Fourier series: periodic x(t) = Σ aₖ·e^{j2πkt/T}   (sum of sinusoids)\nDFT:  X[k] = Σ_{n=0}^{N−1} x[n]·e^{−j2πkn/N},   k = 0…N−1\n|X[k]| = √(Re² + Im²) (magnitude),  ∠X[k] = atan2(Im, Re) (phase)')
 +ul('The FT measures the <b>similarity of the signal with sinusoids</b> of each frequency (correlation with cos and −j·sin by Euler\'s formula e^{jθ} = cos θ + j sin θ).','Digital signals need the <b>discrete</b> version after sampling; computed by the <b>FFT</b> in O(N log N) instead of O(N²).','Bin k ↔ frequency k·fs/N; resolution <b>Δf = fs/N</b>; for real signals only N/2 + 1 bins are unique (up to fs/2).')
 +ex('fs = 16 kHz, 25 ms window → N = 400 → Δf = 40 Hz; with N_FFT = 512 (zero-padding) → bins every 31.25 Hz, 257 bins from 0 to 8 kHz.')
 +trap('Zero-padding interpolates the spectrum (finer grid) but does <b>not</b> improve the true resolution, which is set by the window length.'))

g(89,93,'Spectrograms: linear, log and mel','r',
 ul('A spectrogram stacks magnitude spectra of successive frames: x = time, y = frequency, colour = amplitude (dB).','<b>Log spectrogram</b> (dB): compresses dynamic range to match loudness perception. <b>Log-frequency</b> axis: more resolution at low frequencies.','<b>Mel spectrogram</b>: warp the frequency axis to the <b>mel scale</b> — approximately linear below 1 kHz and logarithmic above; closer to hearing → standard for ASR/audio.')
 +pre('mel(f) = 2595·log₁₀(1 + f/700)         mel(1000 Hz) ≈ 1000 mel')
 +ex('mel(500) = 2595·log₁₀(1.714) = 607 mel; mel(4000) = 2595·log₁₀(6.714) = 2146 mel; mel(8000) = 2840 mel — 4000→8000 Hz (an octave) only adds 694 mel, while 0→1000 Hz adds 1000 mel.')
 +'<p class="hint">Chapter 11 → mel/MFCC card with filterbank slider.</p>')

g(94,101,'MFCCs, deltas and the DCT','r',
 steps('Spectrogram (STFT magnitude², 25/10 ms).','Apply a <b>mel filterbank</b> (e.g. 26–40 triangular filters).','Take the <b>logarithm</b> (≈ loudness perception; separates source and filter).','Apply the <b>DCT</b> → <b>decorrelates</b> the log-mel energies and compacts the information; keep the first 12–13 coefficients (c₀ = energy).')
 +pre('Δₜ = Σ_{n=1..N} n·(cₜ₊ₙ − cₜ₋ₙ) / (2·Σ_{n=1..N} n²)      N = 2 → denominator 10\nΔΔ = same formula applied to Δ')
 +ul('Low coefficients describe the <b>spectral envelope</b> (vocal-tract shape → phoneme); high ones fine detail (pitch). Dropping them removes F0/speaker detail.','<b>Deltas</b> are derivatives capturing <b>dynamics</b>: 13 static + 13 Δ + 13 ΔΔ = <b>39</b> features.','p.98–101 (bonus): the DCT-II multiplies each log-mel vector by cosines of increasing frequency; coefficient k = how strongly the spectrum shape has k half-oscillations across the mel axis.')
 +ex('c = (1, 2, 4, 7, 11) around t = 3 with N = 2: Δ₃ = (1·(7 − 2) + 2·(11 − 1)) / 10 = (5 + 20)/10 = <b>2.5</b>.')
 +trap('Why DCT? It <b>decorrelates</b> the filterbank outputs (needed for diagonal-covariance GMMs). Deep networks do not need it → modern systems use <b>log-mel</b> directly (Whisper: 80 channels).'))

g(102,104,'MFCC vs spectrogram; Python; data-based features','o',
 tbl(['','Spectrogram / log-mel','MFCC'],[['Size','large (e.g. 80–257 per frame)','compact (13–39)'],['Use','visualisation, CNN/Transformer input','classical ML (GMM-HMM), speaker ID'],['Info','detailed, correlated','decorrelated, envelope only']])
 +ul('Python: <code>librosa.feature.melspectrogram</code>, <code>librosa.feature.mfcc</code>, <code>scipy.signal.spectrogram</code>, <code>torchaudio.transforms.MelSpectrogram</code>.','Data-based features: <b>i-vectors</b> (GMM), <b>x-vectors</b> / ECAPA-TDNN (speaker embeddings), <b>wav2vec 2.0</b> (self-supervised contextual features from waveform).'))

g(105,107,'Summary and sources','y',
 say('"Speech is a complex signal, much more than spoken text. It is produced by a source filtered by the vocal tract, perceived through the cochlea\'s frequency analysis and analysed with short-time Fourier transforms into spectrograms and mel/MFCC features."')
 +ul('Source: Interspeech 2020 tutorial "Speech 101"; Jurafsky &amp; Martin; Bayerl lecture notes.'))
