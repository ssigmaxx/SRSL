from lib import *
TITLE='Slide 07 – Neural networks for sequences: page-by-page visual walkthrough'
SHORT='Slide 07 · Neural networks for sequences'
BANNER='🧠 Slide 07 — Basics of Neural Networks with PyTorch (30 pages)'
INTRO='Page-by-page walkthrough of SRSL_07: ML recap → feed-forward layers → loss and backpropagation → activations → sequence problem types → CNN/TDNN → RNN, unrolling, BPTT, LSTM/GRU, with the PyTorch snippets explained line by line.'
OUT='SLIDE07_VISUAL.html'
CHFILES=['ch07.js']
G=[]
def g(a,b,t,imp,h): G.append((a,b,t,imp,h))

g(1,2,'Title and agenda','y',
 tiles([('1','Recap neural networks'),('2','PyTorch basics'),('3','Modelling sequential data'),('4','CNN / RNN / LSTM / GRU')])
 +mem('Bridge lecture: <b>fixed-size network → network for sequences</b>. Everything later (attention, Transformers, wav2vec) builds on this vocabulary.'))

g(3,6,'ML recap and the supervised pipeline','r',
 tbl(['Paradigm','Task examples'],[['Supervised','classification, regression (labels given)'],['Unsupervised','clustering, association rules, dimensionality reduction'],['Semi-supervised / representation learning','unsupervised <b>pre-training</b> then supervised fine-tuning (→ Chapter 8)']])
 +steps('Data (x, y) → <b>model</b> f(x; θ) → prediction ŷ.','<b>Loss</b> L(ŷ, y) measures the error.','<b>Optimiser</b> updates θ to reduce the loss (gradient descent).','Evaluate on unseen data.')
 +trap('Pages 4–6 are pictures (motivation, pipeline diagram). The crucial point: <b>training = minimising a loss by adjusting parameters</b>; inference = applying the fixed parameters.'))

g(7,8,'Feed-forward layer and its PyTorch implementation','r',
 pre('y = σ(W·x + b)        W: out×in matrix,  b: out-vector,  σ: non-linear activation')
 +ul('Each output = weighted sum of the inputs, then a non-linearity. Stacking layers gives a <b>multi-layer perceptron (MLP)</b>.','Without the non-linearity, many layers collapse into <b>one</b> linear map (W₂(W₁x) = (W₂W₁)x).')
 +ex('<code>nn.Linear(in_features=2, out_features=3)</code> → W is 3×2 (6 weights) + 3 biases = <b>9 parameters</b>; input x (2,) → output (3,); then <code>F.sigmoid</code> squashes each value into (0,1).')
 +lay('A layer is a panel of "voters": each output neuron weighs the inputs differently, adds its own bias, and the activation decides how strongly it "fires".')
 +'<p class="hint">Chapter 7 → feed-forward lab.</p>')

g(9,10,'Loss function, gradient descent, backpropagation','r',
 pre('θ ← θ − η · ∇θ L        (η = learning rate)\nMSE = (1/n) Σ (ŷᵢ − yᵢ)²')
 +steps('<b>Forward pass</b>: compute outputs and loss.','<b>Backward pass (backpropagation)</b>: chain rule of calculus gives ∂L/∂θ for every parameter efficiently, layer by layer from the output.','<b>Update</b>: move against the gradient.')
 +ex('Code p.10: <code>criterion = nn.MSELoss(); out = F.sigmoid(layer(x)); loss = criterion(out, y); loss.backward()</code> — <code>backward()</code> fills <code>.grad</code> of every parameter; an optimiser step (not shown) would then update them.')
 +say('"Backpropagation is the application of the chain rule to compute the gradient of the loss with respect to all weights in one backward sweep; gradient descent then moves the weights against the gradient."')
 +trap('The loss compares prediction and <b>target</b>; if the activation squashes to (0,1) the target should also lie in (0,1) (or use cross-entropy for classification).'))

g(11,13,'Activation functions','r',
 tbl(['Function','Formula','Good','Bad'],[
  ['Sigmoid','1/(1+e⁻ˣ)  ∈ (0,1)','smooth, probability-like output','<b>vanishing gradient</b> at extremes (σ′ ≤ 0.25), not zero-centred'],
  ['tanh','(eˣ−e⁻ˣ)/(eˣ+e⁻ˣ) ∈ (−1,1)','zero-centred','still saturates'],
  ['ReLU','max(0,x)','cheap, no saturation for x&gt;0, fast convergence','"dying ReLU": neurons stuck at 0'],
  ['Leaky ReLU','x if x&gt;0 else αx','fixes dying ReLU','extra hyper-parameter']])
 +ex('σ(0)=0.5, σ′(0)=0.25 (maximum!). σ(5)=0.9933, σ′(5)=0.0066 → gradient almost vanishes. Multiply 10 such layers: 0.25¹⁰ ≈ 10⁻⁶.')
 +why('Gradients are products of derivatives along the depth; if each factor is &lt; 1 the product → 0: the root cause of the vanishing-gradient problem (again in RNNs).')
 +'<p class="hint">Chapter 7 → activation plots.</p>')

g(14,18,'Modelling sequential data: input/output patterns','r',
 tbl(['Pattern','Input → Output','Example'],[
  ['one-to-one','fixed → fixed','image classification (vanilla NN)'],
  ['one-to-many','fixed → sequence','image captioning'],
  ['many-to-one','sequence → fixed','sentiment analysis, speaker ID, isolated-word classification'],
  ['many-to-many (async)','sequence → different-length sequence','machine translation, <b>ASR</b>'],
  ['many-to-many (synced)','sequence → sequence of the same length','frame-wise labelling, video classification, POS tagging']])
 +ul('Problems with sequences: <b>variable length</b>, order matters, long-range dependencies, parameter sharing across positions.','Red = inputs, blue = outputs, green = hidden state vector holding the model\'s <b>memory</b> (p.15).','p.18 "sequence modelling in the absence of sequences": a fixed-size network can still handle sequences by windowing (next pages).')
 +say('"Feed-forward networks need fixed-size inputs. For sequences we either use a sliding window (CNN/TDNN) or give the network a memory — a hidden state that is carried through time (RNN)."'))

g(19,20,'Convolutional neural networks (CNN)','o',
 pre('x: (1, 28, 28) → Conv2d(1→16, k=3) → (16, 26, 26) → MaxPool2d(2, stride 2) → (16, 13, 13)')
 +ul('A small <b>kernel</b> slides over the input, <b>sharing weights</b> across positions → translation equivariance, few parameters.','Conv2d(1,16,3): 16·(1·3·3)+16 = <b>160 parameters</b> regardless of image size.','Output size = (28 − 3)/1 + 1 = 26 (no padding). Max-pooling halves it → 13.','For sequences use <b>1-D convolution</b>: a window over time. In speech the same idea is the <b>TDNN</b> (time-delay NN), also the CNN feature encoder of wav2vec 2.0.')
 +trap('Convolution has a <b>fixed, local receptive field</b> — long-range dependencies need many layers or dilation; that is why RNNs/attention appear next.')
 +'<p class="hint">Chapter 7 → CNN/TDNN card.</p>')

g(21,26,'Recurrent neural networks (RNN): idea, unrolling, vanilla RNN','r',
 lay('Reading a sentence word by word while keeping a <b>mental note</b> that you update at every word. The note is the hidden state; the same "note-updating rule" (same weights) is used at every step.')
 +pre('hₜ = tanh( W_xh·xₜ + W_hh·hₜ₋₁ + b_h )\nyₜ = W_hy·hₜ + b_y')
 +ul('<b>Same weights at every time step</b> (parameter sharing) → handles any length.','<b>Unrolling</b> (p.24): draw the loop as a chain x₁→h₁→h₂→… — it becomes a very deep feed-forward net whose layers share weights.','h₀ is usually zeros; the final hₜ summarises the whole sequence (many-to-one) or each hₜ gives an output (synced many-to-many).')
 +'<div class="box"><b>One RNN step by hand</b> (scalars): W_xh=0.5, W_hh=0.8, b=0, h₀=0, x=(1, 1, 1): h₁ = tanh(0.5) = 0.462; h₂ = tanh(0.5+0.8·0.462) = tanh(0.870) = 0.701; h₃ = tanh(0.5+0.8·0.701) = tanh(1.061) = <b>0.786</b>.</div>'
 +'<p class="hint">Chapter 7 → RNN lab with unrolling.</p>')

g(27,27,'Vanilla RNN in PyTorch — shapes!','r',
 pre('x = torch.randn(1, 10, 3)\nrnn = nn.RNN(input_size=3, hidden_size=5, num_layers=1)\nout, h = rnn(x)')
 +tbl(['Object','Shape','Meaning'],[['x as written','(1, 10, 3)','by default <b>batch_first=False</b> → (seq_len=1, batch=10, features=3)'],['out','(1, 10, 5)','hidden state at every time step'],['h','(1, 10, 5)','final hidden state (layers × batch × hidden)']])
 +ul('Parameters: W_ih 5×3 = 15, W_hh 5×5 = 25, two biases 5+5 → <b>50</b>.','If you meant "one sequence of 10 steps" you must use <code>batch_first=True</code> with x of shape (1,10,3) → out (1,10,5), h (1,1,5).')
 +trap('The most common PyTorch RNN bug: <b>dimension order</b> (seq, batch, feature) vs (batch, seq, feature).'))

g(28,29,'LSTM, GRU and backpropagation through time (BPTT)','r',
 tbl(['','LSTM','GRU'],[['Idea','separate <b>cell state</b> + 3 gates (forget, input, output)','merged state, 2 gates (update, reset)'],['Parameters','more','fewer (~25 % less)'],['Strength','long-term dependencies, mitigates vanishing gradient','faster, simpler, good on small data / embedded'],['Typical use','speech recognition, language modelling','mobile, real-time']])
 +pre('LSTM:  fₜ = σ(W_f[hₜ₋₁,xₜ]+b_f)   iₜ = σ(W_i[…])   oₜ = σ(W_o[…])\n       c̃ₜ = tanh(W_c[…])   cₜ = fₜ⊙cₜ₋₁ + iₜ⊙c̃ₜ    hₜ = oₜ⊙tanh(cₜ)')
 +ul('<b>BPTT</b>: backpropagation on the <b>unrolled</b> network; gradient flows through many multiplications by W_hh and tanh′ → <b>vanishes</b> (factor &lt; 1) or <b>explodes</b> (&gt; 1; fixed by gradient clipping).','LSTM cell state: gradient flows through <code>cₜ = fₜ⊙cₜ₋₁ + …</code> — an almost <b>additive</b> path → survives long ranges.')
 +say('"LSTMs add a cell state with forget, input and output gates; the additive cell-state update lets gradients flow over long distances, mitigating the vanishing gradient problem of vanilla RNNs. GRUs are a lighter variant with two gates."')
 +trap('Even LSTMs struggle with very long sequences and process tokens sequentially (no parallel training) → Transformers (Chapter 8).')
 +'<p class="hint">Chapter 7 → LSTM/GRU card, RNN vs Transformer.</p>')

g(30,30,'Sources','y',ul('Maier, Syben, Lasser, Riess — <i>A Gentle Introduction to Deep Learning in Medical Image Processing</i>; Raschka slides for BPTT.'))
