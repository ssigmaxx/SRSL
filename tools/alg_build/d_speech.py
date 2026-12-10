from lib import *
from doc import *
from math import comb

def run():
    part('PART IV — Speech and ASR algorithms (decks 10, 11, 12)','Sampling, spectrograms, features, decoding, alignment, CTC and WER.')
    # ---------------- 23 Nyquist ----------------
    algo(23,'Sampling, Nyquist theorem and aliasing','minimum sampling rate; alias frequency; data rate',
     'Sound is a continuous pressure wave; the computer stores **samples** taken every 1/fs seconds. The **Nyquist theorem**: to represent a signal whose highest frequency is f_max you need **fs > 2·f_max**; the usable range is 0 … fs/2 (the Nyquist frequency).',
     ['Find the highest frequency f_max that matters.','Choose fs ≥ 2·f_max (practically a bit more, with an anti-aliasing low-pass filter before sampling).','If a tone f is above fs/2, it **folds back** (aliasing) to |f − k·fs| for the integer k that brings it into 0…fs/2.','Data rate = fs · bits per sample · channels.'],
     'Fewer than two samples per period cannot tell a fast oscillation from a slow one — different tones produce identical samples (aliasing) and the information is lost irreversibly.',
     'fs > 2·f_max; f_alias = |f − k·fs| ∈ [0, fs/2]; bit rate = fs·b.',
     'It is **2×** the highest frequency, not 1×. Telephone: 8 kHz → only up to 4 kHz (hence "s" and "f" are confusable). Speech ASR typically uses 16 kHz (up to 8 kHz). Filter **before** sampling.')
    ex(1,'Minimum rate','Human hearing reaches about 20 kHz. Which sampling rate is needed? What do CD (44.1 kHz) and telephone (8 kHz) cover?','fs > 2·20 kHz = 40 kHz → CD 44.1 kHz leaves a margin for the filter and covers up to **22.05 kHz**. Telephone 8 kHz covers up to **4 kHz**; typical ASR 16 kHz covers up to **8 kHz**.','> 40 kHz; CD 22.05 kHz; phone 4 kHz; ASR 8 kHz')
    def alias(fq,fs):
        r=fq%fs
        return min(r,fs-r)
    ex(2,'Alias of a 5 kHz tone at 8 kHz','A 5 kHz sine is sampled at fs = 8 kHz. What do we see?','Nyquist = 4 kHz < 5 kHz → aliasing. f_alias = |5000 − 8000| = **%d Hz**: the samples are identical to those of a 3 kHz tone.'%alias(5000,8000),'3 kHz')
    ex(3,'More aliases','fs = 10 kHz. Alias frequencies of tones at 3, 6, 9 and 12 kHz?',tbl(['tone','alias'],[[t,alias(t,10000)] for t in [3000,6000,9000,12000]])+'\n\n3 kHz is below Nyquist (5 kHz), so it is unchanged; 6 → 4, 9 → 1, 12 → 2 kHz.','3000, 4000, 1000, 2000 Hz')
    ex(4,'Data rate','16 kHz, 16-bit, mono: bits per second and size of one minute? Compare with 8 kHz, 8-bit.','16000·16 = **%s bit/s** = %s kB/s; one minute = 60·32,000 B = **%s MB**. 8 kHz/8 bit: 64 kbit/s (8 kB/s) → 0.48 MB per minute.'%(f(16000*16,0),f(32,0),f(60*32000/1e6,2)),'256 kbit/s, 1.92 MB per minute')
    ex(5,'Samples in a recording and period','How many samples does a 2.5 s recording at 16 kHz have? How many samples per period for a 200 Hz voice fundamental, and for a 4 kHz tone?','Samples = 2.5·16000 = **%s**. Period of 200 Hz = 1/200 = 5 ms → 16000/200 = **80 samples per period**. 4 kHz: 16000/4000 = **4 samples per period** (≥ 2, fine).'%f(40000,0),'40,000 samples; 80 and 4 samples per period')

    # ---------------- 24 STFT ----------------
    algo(24,'Short-time Fourier transform / spectrogram framing','number of frames, window/hop in samples, FFT bins and resolution',
     'Speech is only stationary for ~25 ms, so we cut the signal into **overlapping frames**, multiply each by a window (Hamming), take the **FFT** and stack the magnitude spectra over time → **spectrogram**.',
     ['Frame length N_w = window_ms·fs; hop N_h = hop_ms·fs.','Number of frames = ⌊(L − N_w)/N_h⌋ + 1 for L samples.','Zero-pad to an FFT size N_fft (power of 2 ≥ N_w); keep N_fft/2 + 1 bins.','Frequency resolution Δf = fs/N_fft; bin k ↔ frequency k·fs/N_fft.','Take |FFT|² (power) and usually log (dB).'],
     'The FFT shows which frequencies are present (formants, harmonics); sliding the window shows how they change over time (phonemes). Long windows → good frequency resolution (narrowband, shows harmonics), short windows → good time resolution (wideband, shows formants and pitch pulses).',
     'frames = ⌊(L−N_w)/N_h⌋+1; Δf = fs/N_fft; bins = N_fft/2+1.',
     'Time and frequency resolution cannot both be good (uncertainty). The window is needed to avoid spectral leakage. Frame-count formula uses the window length, not the hop. Overlap % = 1 − hop/window.')
    fs=16000;Nw=int(0.025*fs);Nh=int(0.010*fs);L=fs
    ex(1,'Window and hop in samples','fs = 16 kHz, window 25 ms, hop 10 ms.','N_w = 0.025·16000 = **%d** samples; N_h = 0.010·16000 = **%d** samples; overlap = 1 − 10/25 = **60 %%**.'%(Nw,Nh),'400 and 160 samples, 60 % overlap')
    ex(2,'Number of frames','One second of audio (16000 samples) with the parameters above.','frames = ⌊(16000 − 400)/160⌋ + 1 = ⌊97.5⌋ + 1 = **%d** frames (≈ 100 per second). A 3 s utterance → ⌊(48000−400)/160⌋+1 = **%d** frames.'%((L-Nw)//Nh+1,(3*fs-Nw)//Nh+1),'98 frames (1 s), 298 (3 s)')
    ex(3,'FFT size and frequency resolution','N_fft = 512 at fs = 16 kHz. Number of bins, resolution, and which bin holds 1 kHz?','Bins = 512/2 + 1 = **257** (0 … 8 kHz). Δf = 16000/512 = **31.25 Hz**. 1000/31.25 = **bin 32**. Zero-padding 400 → 512 only interpolates; the true resolution is limited by the 25 ms window (≈ 1/0.025 = 40 Hz).','257 bins, 31.25 Hz, bin 32')
    ex(4,'Narrowband vs wideband','Voice fundamental F0 = 100 Hz (harmonics every 100 Hz). Which window length resolves the harmonics, and which shows pitch pulses?','Resolution ≈ 1/window. To separate harmonics 100 Hz apart you need ≥ ~2 periods in the window → **window ≥ 20–30 ms (narrowband)**; a 5 ms window has resolution ≈ 200 Hz, so harmonics blur into broad formant bands but you see **individual glottal pulses as vertical striations (wideband)**. 25 ms is the compromise used for ASR.','long window: harmonics (narrowband); short window: formants/pulses (wideband)')
    ex(5,'Size of the spectrogram image','10 s of audio, 25/10 ms, N_fft = 512. What is the shape and how many numbers?','Frames: ⌊(160000 − 400)/160⌋ + 1 = **%d**; bins 257 → matrix **%d × 257 = %s** values. With 80 mel bands instead of 257 bins: %d × 80 = %s values.'%((160000-400)//160+1,(160000-400)//160+1,f(((160000-400)//160+1)*257,0),(160000-400)//160+1,f(((160000-400)//160+1)*80,0)),'998 × 257 ≈ 256 k values; with 80 mel bands 998 × 80')

    # ---------------- 25 tube ----------------
    algo(25,'Vocal tract as a tube: resonance frequencies (formants)','compute F1, F2, F3 for a given length; effect of length',
     'The vocal tract (glottis → lips) is approximated as a **tube closed at one end (glottis) and open at the other (lips)**. Standing waves with a pressure node at the open end give the resonances = **formants**.',
     ['Quarter-wavelength resonance: L = (2n−1)·λ/4.','Therefore F_n = (2n − 1)·c / (4L), n = 1, 2, 3, …','So F1 : F2 : F3 = 1 : 3 : 5.','Speed of sound c ≈ 340–350 m/s; typical adult male L ≈ 17.5 cm.'],
     'It explains the neutral vowel (schwa): the formants at ≈ 500, 1500, 2500 Hz. Moving tongue and lips changes the effective tube shape and so F1/F2 — this is what distinguishes vowels in the spectrogram.',
     'F_n = (2n−1)·c/(4L).',
     'Closed–open tube → **odd** multiples only. Use consistent units (metres). Shorter tract (women, children) → higher formants. Formants are resonances of the filter, harmonics belong to the source.')
    c=350
    def Fn(n,L,c=350): return (2*n-1)*c/(4*L)
    ex(1,'The standard case','L = 17.5 cm, c = 350 m/s. Compute F1, F2, F3.','F₁ = 350/(4·0.175) = **%s**, F₂ = 3·%s = **%s**, F₃ = 5·%s = **%s** Hz.'%(f(Fn(1,.175),0),f(Fn(1,.175),0),f(Fn(2,.175),0),f(Fn(1,.175),0),f(Fn(3,.175),0)),'500, 1500, 2500 Hz')
    ex(2,'With c = 343 m/s','Same tube, c = 343 m/s.','F₁ = 343/0.7 = **%s**, F₂ = **%s**, F₃ = **%s** Hz (the 490/1470/2450 values often quoted).'%(f(Fn(1,.175,343),0),f(Fn(2,.175,343),0),f(Fn(3,.175,343),0)),'490, 1470, 2450 Hz')
    ex(3,'A shorter tract','A child with L = 12 cm (c = 350 m/s).','F₁ = 350/(4·0.12) = **%s**, F₂ = **%s**, F₃ = **%s** Hz — all higher by 17.5/12 = %s.'%(f(Fn(1,.12),0),f(Fn(2,.12),0),f(Fn(3,.12),0),f(17.5/12,2)),'729, 2188, 3646 Hz')
    ex(4,'Which length gives F1 = 600 Hz?','Solve for L (c = 350 m/s).','L = c/(4·F₁) = 350/(4·600) = **%s m = %s cm**.'%(f(350/2400,4),f(35000/2400,1)),'14.6 cm')
    ex(5,'Wavelength check','For the standard tube, what are the wavelengths at F₁, F₂ and how many quarter-wavelengths fit?','λ₁ = c/F₁ = 350/500 = **0.70 m = 4L** (one quarter wave in the tube). λ₂ = 350/1500 = **0.233 m**: 3 quarter-waves = 0.175 m = L ✓.','λ₁ = 0.70 m, λ₂ = 0.233 m')

    # ---------------- 26 mel ----------------
    algo(26,'Mel scale, filterbank and MFCC pipeline','convert Hz ↔ mel; place mel filters; dimension of MFCC feature vector',
     'The ear resolves low frequencies finely and high frequencies coarsely. The **mel scale** warps frequency accordingly; **MFCCs** are decorrelated log-mel-filterbank energies, a compact description of the vocal-tract shape.',
     ['Frame, window, FFT → power spectrum.','Apply a bank of triangular **mel filters** (equally spaced on the mel scale).','Take the **log** of each filter energy.','Apply the **DCT**, keep the first 12–13 coefficients (→ MFCC).','Optionally add Δ and ΔΔ (→ 39 numbers).'],
     'Mel + log mimic human hearing; the DCT decorrelates neighbouring filters (which makes diagonal-covariance GMMs work) and separates the smooth envelope (vocal tract, low quefrency) from the fine structure (pitch, high quefrency). Dropping high coefficients removes pitch.',
     'mel(f) = 2595·log₁₀(1 + f/700); inverse f = 700·(10^{m/2595} − 1).',
     'Triangular filters are spaced evenly in **mel**, so they are narrow at low f and wide at high f. Log comes **before** DCT. Neural models usually use log-mel (no DCT) with 80 bands.')
    mel=lambda f_:2595*math.log10(1+f_/700);imel=lambda m:700*(10**(m/2595)-1)
    ex(1,'Hz → mel','Convert 100, 500, 1000, 4000, 8000 Hz to mel.',tbl(['Hz','mel'],[[v,f(mel(v),1)] for v in [100,500,1000,4000,8000]])+'\n\nNote 1000 Hz ≈ 1000 mel (the reference point) and the curve flattens: 0 → 1 kHz spans 1000 mel, 1 → 8 kHz only %s mel.'%f(mel(8000)-mel(1000),0),'%s mel at 8 kHz'%f(mel(8000),0))
    ex(2,'mel → Hz','Which frequency corresponds to 500 mel and to 2000 mel?','f = 700·(10^(500/2595) − 1) = **%s Hz**; for 2000 mel: **%s Hz**.'%(f(imel(500),1),f(imel(2000),0)),'%s Hz and %s Hz'%(f(imel(500),0),f(imel(2000),0)))
    m_hi=mel(8000);pts=[imel(i*m_hi/(5+1)) for i in range(7)]
    ex(3,'Filter edges for 5 filters between 0 and 8 kHz','Place 5 triangular filters evenly on the mel scale between 0 and 8000 Hz.','mel(8000) = %s; step = %s / 6 = %s mel. Edge points (mel): %s.\n\nIn Hz: **%s**.\n\nFilter i spans edges i … i+2 with its peak at i+1. Low filters are narrow (≈ 300 Hz) and the top filter is wide (≈ 3 kHz).'%(f(m_hi,1),f(m_hi,1),f(m_hi/6,1),', '.join(f(i*m_hi/6,0) for i in range(7)),', '.join(f(p,0) for p in pts)),'edges ≈ '+', '.join(f(p,0) for p in pts)+' Hz')
    ex(4,'Dimension bookkeeping','25 ms frames, 10 ms hop, 26 mel filters, keep 13 DCT coefficients, add Δ and ΔΔ. Feature size per frame and for 2 s of audio?','Per frame: 13 + 13 + 13 = **39**. 2 s → ⌊(32000 − 400)/160⌋ + 1 = **%d frames** → matrix %d × 39 = %s numbers (vs 2 s·16000 = 32,000 raw samples).'%((32000-400)//160+1,(32000-400)//160+1,f(((32000-400)//160+1)*39,0)),'39 per frame; 198 × 39')
    X=[3.0,2.0,1.0,0.5]
    dct=[sum(X[n]*math.cos(math.pi*k*(n+0.5)/4) for n in range(4)) for k in range(4)]
    ex(5,'Log + DCT by hand (4 filters)','Log-mel energies (after the log) are x = (3, 2, 1, 0.5). Compute the unnormalised DCT-II c_k = Σ x_n cos(πk(n+½)/4) for k = 0, 1, 2.','c₀ = 3+2+1+0.5 = **%s** (overall loudness).\n\nc₁ = 3cos(π/8) + 2cos(3π/8) + 1cos(5π/8) + 0.5cos(7π/8) = 2.772 + 0.765 − 0.383 − 0.462 = **%s** (spectral tilt: more energy at low bands).\n\nc₂ = 3cos(π/4) + 2cos(3π/4) + cos(5π/4) + 0.5cos(7π/4) = 2.121 − 1.414 − 0.707 + 0.354 = **%s**.\n\nThe first coefficients capture the smooth shape; the last ones capture fast ripples and are dropped.'%(f(dct[0],2),f(dct[1],3),f(dct[2],3)),'c₀ = %s, c₁ = %s, c₂ = %s'%(f(dct[0],2),f(dct[1],2),f(dct[2],2)))

    # ---------------- 27 delta ----------------
    algo(27,'Delta and delta-delta features','compute Δ from a sequence of coefficients',
     'Delta features are the **slope over time** of a coefficient; they give the model information about movement (transitions between phones), which a single frame cannot show.',
     ['Choose a context N (often 2).','Δ_t = Σ_{n=1..N} n·(c_{t+n} − c_{t−n}) / (2·Σ_{n=1..N} n²).','Edge frames are padded by repeating the first/last value.','ΔΔ = apply the same formula to Δ.'],
     'Phones are dynamic (plosives, diphthongs); the first and second derivatives describe speed and acceleration of the spectral shape. 13 + 13 + 13 = 39 features.',
     'Δ_t = Σ n(c_{t+n} − c_{t−n}) / (2 Σ n²); denominator for N = 2: 2·(1+4) = 10; for N = 1: 2.',
     'Normalisation 2Σn² (= 10 for N = 2). Padding at the borders. Δ of a constant sequence is 0.')
    def delta(c,N=2):
        den=2*sum(n*n for n in range(1,N+1));T=len(c);g=lambda i:c[min(max(i,0),T-1)]
        return [sum(n*(g(t+n)-g(t-n)) for n in range(1,N+1))/den for t in range(T)]
    c=[1,2,4,7,11]
    ex(1,'Δ with N = 1','c = (1, 2, 4, 7, 11).','Δ_t = (c_{t+1} − c_{t−1})/2 with edge padding: '+', '.join('Δ%d = %s'%(i,f(v,2)) for i,v in enumerate(delta(c,1))),'Δ = '+str([round(v,2) for v in delta(c,1)]))
    ex(2,'Δ with N = 2','Same sequence, N = 2 (denominator 10).','Δ_t = [1·(c_{t+1}−c_{t−1}) + 2·(c_{t+2}−c_{t−2})]/10. Example t = 2: [1·(7−2) + 2·(11−1)]/10 = **2.5**. All: '+str([round(v,2) for v in delta(c,2)]),'Δ = '+str([round(v,2) for v in delta(c,2)]))
    ex(3,'ΔΔ','Compute the acceleration of the sequence of example 1 (N = 1 on Δ).','Δ = %s → ΔΔ_t = (Δ_{t+1} − Δ_{t−1})/2 = %s.'%([round(v,2) for v in delta(c,1)],[round(v,3) for v in delta(delta(c,1),1)]),'ΔΔ = '+str([round(v,3) for v in delta(delta(c,1),1)]))
    ex(4,'Constant and linear sequences','Δ (N = 2) of (5,5,5,5,5) and of the straight line (0,1,2,3,4).','Constant: all Δ = **0**. Line: in the middle Δ = [1·2 + 2·4]/10 = **1** (the slope); at the edges padding makes it smaller: '+str([round(v,2) for v in delta([0,1,2,3,4],2)]),'0s; slope 1 in the middle, edges smaller')
    ex(5,'Why helpful? Plosive','Energy in one band: (0, 0, 0, 8, 8, 8) (a sudden burst). Compute Δ with N = 1.','Δ = '+str([round(v,2) for v in delta([0,0,0,8,8,8],1)])+' → a **spike (4, 4) exactly at the onset** while the static value alone cannot tell "burst" from "steady loud sound".','Δ = '+str([round(v,2) for v in delta([0,0,0,8,8,8],1)]))

    # ---------------- 28 DTMF ----------------
    algo(28,'DTMF decoding (dual-tone multi-frequency)','decode digits from two frequencies; FFT bin index; smoothing of frame decisions',
     'Each key of a phone keypad sends **two simultaneous sine waves**: one **row (low)** frequency and one **column (high)** frequency. Decoding = find the two spectral peaks and look them up.',
     ['Cut the signal into frames (e.g. 20–40 ms).','Compute the spectrum (FFT or Goertzel) per frame.','Pick the strongest low-group and the strongest high-group frequency.','Look up the key in the table (rows 697/770/852/941 Hz, columns 1209/1336/1477/1633 Hz).','Clean up the frame sequence (**DP/Viterbi smoothing** with a switch penalty or majority vote) and collapse repeats.'],
     'Rows and columns are chosen so that no frequency is a harmonic or sum/difference of another → easy, unambiguous detection even in noise.',
     'bin = round(f·N/fs); resolution fs/N.',
     'Two peaks, one per group. Frequency resolution must separate 697 from 770 Hz (73 Hz apart). Hold-time ≥ 40 ms. Silent frames are a separate state.')
    keys=[['1','2','3','A'],['4','5','6','B'],['7','8','9','C'],['*','0','#','D']];rows=[697,770,852,941];cols=[1209,1336,1477,1633]
    def dec(fl,fh): return keys[rows.index(fl)][cols.index(fh)]
    ex(1,'Table look-up','Which digits do these frequency pairs encode: (770, 1477), (941, 1336), (697, 1209), (852, 1633)?','Row = low frequency, column = high frequency: 770/1477 → **%s**; 941/1336 → **%s**; 697/1209 → **%s**; 852/1633 → **%s**.'%(dec(770,1477),dec(941,1336),dec(697,1209),dec(852,1633)),'6, 0, 1, C')
    ex(2,'Encode a number','Which two frequencies does "5" send? What about "#"?','"5": row 2 (770 Hz), column 2 (1336 Hz). "#": row 4 (941 Hz), column 3 (1477 Hz).','5 = 770+1336 Hz; # = 941+1477 Hz')
    fsd=8000;N=205
    ex(3,'FFT bin index','fs = 8 kHz, N = 205 samples (classic Goertzel setting). Bin spacing and the nearest bins for 770 and 1336 Hz?','Δf = 8000/205 = **%s Hz**. 770/%s = %s → bin **%d**; 1336/%s = %s → bin **%d**. The 697-770 Hz gap is 73 Hz ≈ 1.9 bins, so they are separable.'%(f(fsd/N,2),f(fsd/N,2),f(770*N/fsd,2),round(770*N/fsd),f(fsd/N,2),f(1336*N/fsd,2),round(1336*N/fsd)),'39.06 Hz; bins 20 and 34')
    ex(4,'Decode a recorded sequence','Detected (low, high) per frame: (770,1209), (770,1209), (770,1209), silence, (852,1336), (852,1336), silence, (941,1477). Digits?','Collapse repeated frames and drop silence: 770/1209 → **%s**; 852/1336 → **%s**; 941/1477 → **%s**. Number: **%s%s%s**.'%(dec(770,1209),dec(852,1336),dec(941,1477),dec(770,1209),dec(852,1336),dec(941,1477)),'458#'.replace('458#','4 8 #'))
    labels=['1','5','1','5','5','5','1','5','7']
    ex(5,'Smoothing noisy frame decisions with DP','Raw per-frame decisions: 1 5 1 5 5 5 1 5 7. A Viterbi smoother uses cost = (label differs from raw) + λ·(label switches from the previous frame). Why is the output "5 5 5 5 5 5 5 5 5" for λ = 1?','Cost of keeping everything 5: mismatches at frames 1, 3, 7, 9 = 4 (the sevens and ones) and 0 switches → **4**. Following the raw sequence: 0 mismatches but 6 switches → **6**. Hence the smoother prefers the constant 5 — isolated flips are treated as noise. With λ = 0.1 the raw sequence wins (0.6 < 4). The **switch cost is the tuning knob** (the lab used 0.8).','constant "5" (cost 4) beats following the noise (cost 6)')

    # ---------------- 29 ASR decode ----------------
    algo(29,'ASR decoding with acoustic and language models (noisy-channel)','choose the best word sequence from log scores; effect of LM weight; N-best rescoring; WFST view',
     'ASR picks the word sequence W that maximises **P(W|X) ∝ P(X|W)·P(W)**: P(X|W) is the **acoustic model**, P(W) the **language model**. In practice we add log scores and weight the LM: **score = log P(X|W) + λ·log P(W) + β·|W|**.',
     ['Generate candidate hypotheses (lattice / N-best list / beam search).','Compute the acoustic log-likelihood for each.','Compute the LM log-probability for each.','Add them with the LM weight λ and a word insertion bonus/penalty β.','Pick the arg max; **P(X) is dropped** because it is the same for all W.'],
     'Bayes\' theorem turns the hard direction P(W|X) into two easier models trained on different data (speech+text pairs and plain text). The LM resolves acoustically ambiguous input ("recognise speech" vs "wreck a nice beach").',
     'Ŵ = argmax_W [log P(X|W) + λ log P(W) + β|W|].',
     'Work in **logs** (products underflow). The acoustic scores are far larger in magnitude than the LM scores → LM weight λ ≈ 8–15 in classic systems. Too large an insertion penalty deletes words, too small inserts words. P(X) cancels.')
    H=[('recognize speech',-120.0,-8.0),('wreck a nice beach',-119.0,-14.0),('recognise peach',-121.0,-17.0)]
    def best(lam,beta=0):
        sc=[(a+lam*l+beta*len(h.split()),h) for h,a,l in H];return sorted(sc,reverse=True)
    ex(1,'Basic decision (λ = 1)','Hypotheses with (log P(X|W), log P(W)): '+', '.join('"%s" (%s, %s)'%h for h in H)+'.',tbl(['hypothesis','acoustic','LM','total (λ=1)'],[[h,a,l,f(a+l,1)] for h,a,l in H])+'\n\nBest: **"%s"**.'%best(1)[0][1],best(1)[0][1])
    ex(2,'Changing the LM weight','Compute the totals for λ = 0 (acoustic only), 0.1 and 2.',tbl(['λ','best','scores'],[[lam,best(lam)[0][1],', '.join('%s'%f(s,1) for s,_ in best(lam))] for lam in [0,0.1,2]])+'\n\nWith λ = 0 the acoustically closest wrong hypothesis "wreck a nice beach" wins; the LM corrects it once its weight is large enough (break-even λ = 1/6 ≈ 0.17).','λ=0 → "wreck a nice beach"; λ ≥ 0.17 → "recognize speech"')
    ex(3,'Insertion penalty','Two hypotheses: A = "a b c" with total log score −50 and B = "a b c d e f" with −52 (more words → each word costs a little). Which wins with β = 0, 1, 2?',tbl(['β','A (3 words)','B (6 words)','winner'],[[b,f(-50+3*b,0),f(-52+6*b,0),'A' if -50+3*b>-52+6*b else ('B' if -50+3*b<-52+6*b else 'tie')] for b in [0,1,2]]),'β=0 → A; β=1 → B; β=2 → B (β > 2/3 flips the decision)')
    N_best=[('i scream',-30,-6),('ice cream',-31,-4),('eye scream',-30,-12)]
    ex(4,'N-best rescoring','Pass 1 (acoustic + small LM) gave the list '+', '.join('"%s" (AM %s, LM_small %s)'%t for t in N_best)+'. A big LM re-scores: log P_big = −9, −3, −15 (λ = 2).',tbl(['hypothesis','AM','2·LM_big','total'],[[h,a,2*l,a+2*l] for (h,a,_),l in zip(N_best,[-9,-3,-15])]),'"ice cream" (−31 − 6 = −37 vs −48 vs −60)')
    ex(5,'Why logs? Underflow','A 3-second utterance has 300 frames; an average frame likelihood of 10⁻³. What is P(X|W) and what is its log₁₀?','P = (10⁻³)^300 = **10⁻⁹⁰⁰** — far below the smallest double (≈ 10⁻³⁰⁸) → underflow to 0. In logs it is simply 300·(−3) = **−900** (log₁₀), a harmless number. Hence all decoders add log probabilities.','10⁻⁹⁰⁰ underflows; log₁₀ = −900')

    # ---------------- 30 beam ----------------
    algo(30,'Greedy vs beam search','run greedy and beam search on a small probability tree; explain complexity',
     '**Greedy** keeps only the best token at each step; **beam search** keeps the **B best partial hypotheses**, expands each, and prunes back to B. It is an approximation to the (exponentially expensive) exact search.',
     ['Start with the empty hypothesis (score 0).','Expand each of the B hypotheses with every possible next token; score = sum of log probabilities.','Keep the B best of all expansions (prune the rest).','Repeat until end-of-sequence; return the best finished hypothesis.','B = 1 is greedy; larger B is slower but finds better scores.'],
     'The locally best choice can lead to a bad continuation; keeping several paths lets a better-in-total path overtake. Exhaustive search costs V^T, beam search only B·V·T.',
     'cost: greedy O(V·T), beam O(B·V·T), exact O(V^T).',
     'Beam search maximises the **product** of probabilities, which favours short sequences (→ length normalisation). Beam search is not guaranteed optimal. Sampling (top-k/p) is for creative generation, beam search for ASR/MT.')
    tree={'':{'A':0.5,'B':0.4,'C':0.1},'A':{'x':0.4,'y':0.3,'z':0.3},'B':{'x':0.9,'y':0.05,'z':0.05},'C':{'x':0.5,'y':0.3,'z':0.2}}
    def beam(tree,B):
        hyps=[('',0.0)]
        # two steps
        for step in range(2):
            new=[]
            for h,sc in hyps:
                key=h[:1] if step==1 else ''
                for tok,p in tree[key].items(): new.append((h+tok,sc+math.log(p)))
            hyps=sorted(new,key=lambda t:-t[1])[:B]
        return hyps
    allp={a+b:p1*p2 for a,p1 in tree[''].items() for b,p2 in tree[a].items()}
    ex(1,'Greedy fails','First step: A 0.5, B 0.4, C 0.1. Second step: after A: x 0.4, y 0.3, z 0.3; after B: x 0.9, y 0.05, z 0.05; after C: x 0.5, y 0.3, z 0.2. Run greedy and enumerate all 9 sequences.','Greedy: choose A (0.5), then x (0.4) → **Ax with P = 0.20**.\n\nAll sequences: '+', '.join('%s=%s'%(k,f(v,3)) for k,v in sorted(allp.items(),key=lambda kv:-kv[1]))+'.\n\nThe optimum is **Bx with P = 0.36**, which greedy never reaches.','greedy Ax = 0.20, optimum Bx = 0.36')
    r2=beam(tree,2)
    ex(2,'Beam width 2','Run beam search with B = 2 on the same tree.','Step 1: keep **A (0.5)** and **B (0.4)**; drop C.\n\nStep 2: expand both: Ax 0.20, Ay 0.15, Az 0.15, Bx **0.36**, By 0.02, Bz 0.02 → keep the best two: **Bx 0.36**, Ax 0.20. Best = **Bx** (optimal).','Bx with P = %s'%f(math.exp(r2[0][1]),2))
    ex(3,'Beam width 1 and 3','What do B = 1 and B = 3 give?','B = 1 is greedy → Ax (0.20). B = 3 keeps A, B, C in step 1 (the whole alphabet) → equivalent to exhaustive for 2 steps → Bx (0.36). Moral: **a larger beam never gives a worse score** here, but the cost grows linearly in B.','B=1: Ax 0.20; B=3: Bx 0.36')
    ex(4,'Length normalisation','Two finished hypotheses: H1 with 2 tokens, log P = −2.0; H2 with 5 tokens, log P = −3.5. Which wins with and without length normalisation (divide by length)?','Raw: −2.0 > −3.5 → H1 (short). Normalised: H1 = −2.0/2 = **−1.0**, H2 = −3.5/5 = **−0.70** → **H2** wins. Without normalisation beam search is biased towards short outputs (or, in ASR, towards deleting words).','raw: H1; normalised: H2')
    V=50000;T=20;B=5
    ex(5,'Cost comparison','Vocabulary V = 50,000, length T = 20, beam B = 5. Count the expansions.','Exhaustive: V^T = 50000²⁰ ≈ 10⁹⁴ sequences — impossible. Greedy: V·T = **%s** score evaluations. Beam: B·V·T = **%s**. The beam is only B times more expensive than greedy.'%(f(V*T,0),f(B*V*T,0)),'10⁹⁴ vs 1,000,000 vs 5,000,000')

    # ---------------- 31 forced alignment ----------------
    algo(31,'Forced alignment (Viterbi on a fixed transcript)','align a known transcript to audio frames; count the possible alignments; convert frames to seconds',
     'Given the audio **and the correct transcript**, find the time boundaries of each phone/word. The path through the trellis must **visit tokens in order**, each for at least one frame.',
     ['Build the trellis: frames (time) × tokens of the transcript, with log-probabilities from an acoustic model.','At each frame you may **stay** on the same token or **advance** to the next.','Viterbi: V[t][s] = log p[t][s] + max(V[t−1][s], V[t−1][s−1]); store back-pointers.','Backtrack from the last token at the last frame.','Segments → boundaries; time = frame·hop.'],
     'It gives labelled data for training (phone boundaries), subtitles, karaoke and TTS data preparation. Without choosing an alignment the model would have to sum over all of them (see CTC).',
     'number of alignments of U tokens to T frames = C(T−1, U−1).',
     'Each token needs ≥ 1 frame (T ≥ U). The first frame must be token 1 and the last frame the last token. Frame index × hop = time (20 ms hop for wav2vec 2.0).')
    ex(1,'Count the alignments','How many ways can U = 3 tokens (C A T) be spread over T = 6 frames? Over T = 5? T = 10?','Choose the U−1 boundaries among the T−1 gaps: C(5,2) = **%d**; C(4,2) = **%d**; C(9,2) = **%d**. Without the "at least one frame" rule the count would be larger.'%(comb(5,2),comb(4,2),comb(9,2)),'10, 6, 36')
    P=[[0.7,0.2,0.1],[0.6,0.3,0.1],[0.2,0.6,0.2],[0.1,0.7,0.2],[0.1,0.3,0.6],[0.1,0.2,0.7]]
    lp=[[math.log(x) for x in r] for r in P];V_,path=forced_align(lp)
    ex(2,'Full Viterbi trellis','Tokens C, A, T; 6 frames; probabilities p[t] = (p_C, p_A, p_T):\n\n'+tbl(['t','C','A','T'],[[t]+r for t,r in enumerate(P)])+'\n\nFind the best alignment (natural log scores).','Trellis V[t][token] (log):\n\n'+tbl(['t','C','A','T'],[[t]+[('−∞' if v==-INF else f(v,3)) for v in V_[t]] for t in range(6)])+'\n\nBacktracking from (t = 5, T): path = **%s**. Total log-probability = %s (probability %s).'%(' '.join('CAT'[s] for s in path),f(V_[5][2],3),f(math.exp(V_[5][2]),4)),'C C A A T T')
    seg=[(c_,sum(1 for p in path if p=='CAT'.index(c_))) for c_ in 'CAT']
    ex(3,'Frames to seconds','With a 20 ms hop (wav2vec 2.0), what are the start and end times of C, A, T?','Segments from example 2: C frames 0–1, A frames 2–3, T frames 4–5 (2 frames each). Time = frame·0.02 s: **C 0.00–0.04 s, A 0.04–0.08 s, T 0.08–0.12 s**. (End = (last frame + 1)·hop.)','C 0–40 ms, A 40–80 ms, T 80–120 ms')
    P2=[[0.9,0.05,0.05],[0.3,0.6,0.1],[0.2,0.7,0.1],[0.1,0.6,0.3],[0.1,0.1,0.8]]
    lp2=[[math.log(x) for x in r] for r in P2];V2,path2=forced_align(lp2)
    ex(4,'Uneven durations','5 frames with probabilities\n\n'+tbl(['t','C','A','T'],[[t]+r for t,r in enumerate(P2)])+'\n\nBest alignment?','Viterbi gives **%s**: C is short (1 frame), A long (3 frames), T short (1 frame). Total log P = %s. Durations are free — the data decides — which is why forced alignment works for fast and slow speakers.'%(' '.join('CAT'[s] for s in path2),f(V2[4][2],3)),' '.join('CAT'[s] for s in path2))
    ex(5,'Check by brute force','Enumerate all C(4,2) = 6 alignments of example 4 and verify that the Viterbi score is the maximum.',tbl(['boundaries (C|A|T frames)','log P'],[[ '%d|%d|%d'%(b1,b2-b1,5-b2),f(sum(lp2[t][0 if t<b1 else (1 if t<b2 else 2)] for t in range(5)),3)] for b1 in range(1,4) for b2 in range(b1+1,5)])+'\n\nThe maximum equals the Viterbi value %s → DP finds the optimum without enumerating all (important when T and U are large).'%f(V2[4][2],3),'maximum = %s'%f(V2[4][2],3))

    # ---------------- 32 CTC ----------------
    algo(32,'CTC (Connectionist Temporal Classification)','collapse a path; count alignments; compute P(Y|X) by the forward algorithm; explain the blank',
     'CTC trains a sequence model **without a pre-computed alignment**. The network outputs one distribution per frame over the characters **plus a blank (−)**. A **collapse function B** (1. merge repeated symbols, 2. remove blanks) maps frame-level paths to text. P(Y|X) = **sum of the probabilities of all paths that collapse to Y**.',
     ['Per frame output a softmax over {characters, blank}; the path probability is the product over frames (conditional independence).','Collapse: first merge repeats, then drop blanks: "cc−aa−t" → "cat".','P(Y|X) = Σ_{π: B(π)=Y} Π_t p_t(π_t).','Compute the sum with the **forward (DP) algorithm** on the extended label sequence (blanks between and around the labels): transitions stay, advance 1, or skip a blank (only between **different** labels).','Loss = −ln P(Y|X); decode with greedy (arg max per frame, then collapse) or beam search.'],
     'The audio is much longer than the text and we do not know which frames belong to which letter; summing over all alignments makes this unnecessary. The blank lets the model say "nothing new here" and separates **repeated letters** (needed for "ll" in "hello").',
     'P(Y|X) = Σ_{B(π)=Y} Π p_t(π_t); minimum T = |Y| + #(adjacent equal letters).',
     'Collapse **repeats first, then blanks**. A real double letter needs a blank between the two copies (l − l). Blank ≠ space. CTC assumes frame-wise independence. Greedy decoding is not the same as the most probable **text**.')
    cases=['cc-aa-t','c-a-a-t','caat','-c-a-t-','hh-e-ll-l-oo','hel-lo','aaa-aa','a-a-b-b-']
    ex(1,'Collapse function','Collapse: '+', '.join('`%s`'%c_ for c_ in cases)+'.',tbl(['path','collapse (merge repeats, remove blanks)'],[[c_,collapse(c_)] for c_ in cases])+'\n\nNote `c-a-a-t` → "caat" (blank between the two a\'s keeps them separate), whereas `caat` → "cat". "hello" needs the blank in "hel-lo" (or ...l-l...).','cat, caat, cat, cat, helo, hello, a, aabb' if False else ', '.join(collapse(c_) for c_ in cases))
    al=list('ab-')
    uni=[{c_:1/3 for c_ in 'ab-'} for _ in range(3)];tot,als=ctc_bruteforce(uni,'ab',al)
    ex(2,'Count alignments for "ab" with T = 3','Alphabet {a, b, −}. Which of the 27 length-3 paths collapse to "ab"?','Paths: '+', '.join('`%s`'%p for p,_ in als)+' → **%d** paths. With a uniform output (1/3 each) P("ab") = %d·(1/27) = **%s**.'%(len(als),len(als),f(tot,4)),'%d paths: %s'%(len(als),', '.join(p for p,_ in als)))
    al4=list('cat-');uni4=[{c_:0.25 for c_ in al4} for _ in range(4)];tot4,als4=ctc_bruteforce(uni4,'cat',al4)
    ex(3,'Count alignments for "cat" with T = 4','Alphabet {c, a, t, −}. How many 4-frame paths collapse to "cat"?','Brute force over 4⁴ = 256 paths gives **%d** alignments: %s. Reason: 3 letters in 4 frames → exactly one extra frame, which is either a repeat of a letter (3 ways) or a blank in one of the 4 gaps (4 ways) = 7.'%(len(als4),', '.join('`%s`'%p for p,_ in als4)),'%d alignments'%len(als4))
    pr=[{'a':0.6,'b':0.1,'-':0.3},{'a':0.2,'b':0.5,'-':0.3},{'a':0.1,'b':0.7,'-':0.2}]
    tot5,al5=ctc_bruteforce(pr,'ab','ab-');Y,tabl,Pf=ctc_forward(pr,'ab')
    ex(4,'P("ab") by brute force and by the forward algorithm','Frame probabilities (a, b, −):\n\n'+tbl(['t','a','b','−'],[[t,p['a'],p['b'],p['-']] for t,p in enumerate(pr)])+'\n\nCompute P("ab").','**Brute force** (paths `'+'`, `'.join(p for p,_ in al5)+'`):\n\n'+tbl(['path','probability'],[[p,f(v,4)] for p,v in al5])+'\n\nSum = **%s**.\n\n**Forward algorithm** on the extended label sequence ["−","a","−","b","−"] (α[t][s]):\n\n'%f(tot5,4)+tbl(['t']+['"%s"'%y for y in Y],[[t]+[f(v,4) for v in r] for t,r in enumerate(tabl)])+'\n\nP = α[T−1][last "−"] + α[T−1][last label "b"] = %s + %s = **%s** — the same number, but the DP needs only O(T·|Y|) work instead of enumerating all paths.\n\nCTC loss = −ln P = **%s**.'%(f(tabl[2][4],4),f(tabl[2][3],4),f(Pf,4),f(-math.log(Pf),4)),'P = %s, loss = %s'%(f(Pf,4),f(-math.log(Pf),3)))
    ex(5,'Minimum number of frames','What is the minimum T for "cat", "hello", "aab", "book"?','Need |Y| frames plus one blank between every pair of **equal** adjacent letters: cat → 3; hello (l,l) → 5 + 1 = **6**; aab (a,a) → 3 + 1 = **4**; book (o,o) → 4 + 1 = **5**. Check "hello" with T = 5: only `h e l l o` would collapse to "helo", so it is impossible.','cat 3, hello 6, aab 4, book 5')

    # ---------------- 33 WER ----------------
    algo(33,'Word error rate (WER) and character error rate','compute S, D, I and WER for a reference/hypothesis pair',
     'The standard ASR metric: the **edit distance (Levenshtein) between reference and hypothesis at the word level**, divided by the number of reference words.',
     ['Tokenise reference R and hypothesis H into words (normalise case/punctuation).','Compute the word-level Levenshtein alignment with costs 1 for substitution, deletion, insertion.','Count S (substitutions), D (deletions), I (insertions).','WER = (S + D + I) / N, N = number of reference words.','CER = same on characters; PER = on phones.'],
     'It is the same dynamic programme as Levenshtein distance (deck 02), so the exam may ask for the matrix. WER can **exceed 100 %** because insertions are not bounded by N.',
     'WER = (S + D + I)/N.',
     'Denominator = **reference** length. WER > 1 is possible. Normalise text first (case, punctuation, numbers). WER treats all errors equally (a small word-form error counts as a whole word).')
    pairs=[('the cat sat on the mat','the cat sat on mat'),('i want to go home','i went to go to home'),('turn on the light','turn off the lights'),('hello world','hello'),('good morning','oh good morning to you all')]
    for k,(r,h) in enumerate(pairs,1):
        R=r.split();Hh=h.split();S,Dl,I,ops=wer_ops(R,Hh);N=len(R)
        ex(k,'Reference: "%s"'%r,'Reference "%s"; hypothesis "%s". Compute S, D, I and WER.'%(r,h),'Alignment operations: %s.\n\nS = %d, D = %d, I = %d, N = %d → WER = (%d + %d + %d)/%d = **%s = %s %%**.'%(', '.join(ops) if ops else 'none',S,Dl,I,N,S,Dl,I,N,f((S+Dl+I)/N,3),f(100*(S+Dl+I)/N,1)),'S=%d, D=%d, I=%d → WER = %s %%'%(S,Dl,I,f(100*(S+Dl+I)/N,1)))
