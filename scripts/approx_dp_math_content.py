"""Approximate DP: math introduced with its meaning, within 30 phone-sized cards."""
from math import exp, pi, sqrt

SOURCES = {
    'A': 'Lectures 26–28 — Approximate Differential Privacy, FS2026, 10 PDF pages.',
    'P': 'Lectures 23–25 — Differential Privacy, FS2026, 11 PDF pages.',
    'E': 'Privacy Enhancing Technologies HS2025 Endterm (Solution), 8 PDF pages.',
    'W8': 'Exercise Sheet 8 solutions, FS2025, version 1.1.',
    'T18': 'Supplied lecture transcript 18.txt, ending on approximate-DP motivation.',
    'T19': 'Supplied lecture transcript 19.txt, approximate DP through Gaussian privacy.',
}
BOX_LABELS = {
    'def-approx-dp': 'Definition 1 · Approximate differential privacy · A p. 2',
    'thm-basic-composition': 'Theorem 1 · Basic composition · A p. 2',
    'def-privacy-loss': 'Definition 2 · Privacy-loss random variable · A p. 3',
    'def-l2-sensitivity': 'Definition 3 · Euclidean sensitivity · A p. 3',
    'def-gaussian': 'Definition 4 · Gaussian distribution · A p. 4',
    'def-gaussian-mechanism': 'Definition 5 · Gaussian mechanism · A p. 4',
    'thm-gaussian': 'Theorem 2 · Gaussian privacy guarantee · A p. 4',
    'gaussian-tail': 'Gaussian tail bound · A p. 5',
    'thm-advanced-composition': 'Theorem 3 · Advanced composition · A p. 6',
    'def-selection': 'Definition 6 · Selection problem · A p. 8',
    'def-exponential': 'Definition 7 · Exponential mechanism · A p. 8',
    'thm-exponential-privacy': 'Theorem 4 · Exponential-mechanism privacy · A pp. 8–9',
    'thm-exponential-utility': 'Theorem 5 · Exponential-mechanism utility · A p. 9',
}
SOURCE_INTRO = r'''<p>This deck continues the pure-DP survey story with the typed lectures 26–28. It covers all 13 boxed items: seven definitions, five theorems, and the Gaussian tail bound. The supplied transcripts clarify lecture emphasis; no separate handwritten supplement for these lectures was available.</p>
<p>The final seven cards apply the ideas to the actual 2025 endterm’s sparse histogram and stable-learning problems. The exponential mechanism belongs to this lecture block even though its privacy guarantee is pure. Differentially private stochastic gradient descent belongs to the later lectures.</p>'''
SOURCE_CONTEXT = r'''<p>The same replacement convention is used throughout: \(D\sim D'\) means equal-sized databases differing in at most one row. Core explanations and mathematical notation are visible immediately. Only optional practice answers may start closed. Every mathematical object is typeset consistently, including figure and control labels.</p>'''
SOURCE_ISSUES = [
    r'The typed notes determine formal scope; transcripts 18 and 19 support interpretation through the Gaussian discussion. Advanced composition and exponential selection are sourced to the typed notes.',
    r"The p. 1 “smoking gun” sentence reverses the impossible input: an output possible under \(D\) and impossible under \(D'\) excludes \(D'\).",
    r'Approximate DP is an event inequality, not an equivalence with a literal pure-DP-or-failure switch. The privacy-loss tail criterion is sufficient, not necessary with the same parameters.',
    r'For privacy loss, positive numerator and zero denominator give \(+\infty\); zero numerator and positive denominator give \(-\infty\). A zero numerator is not encountered with positive probability when sampling from that numerator distribution.',
    r'Continuous-output privacy loss uses densities. The probability of one exact real-valued Gaussian output is zero.',
    r'The Gaussian privacy-loss mean is retained. The source’s informal proof drops that mean and changes its logarithmic constant; that calculation is not presented as a proof of the exact \(1.25\) calibration.',
    r'The classic Gaussian calibration is used only for \(0<\varepsilon\le1\) and \(0<\delta<1\). The p. 5 privacy-profile claim cannot be extended to every positive \(\varepsilon\) using that theorem alone.',
    r'For arbitrary normalized counting queries, \(\Delta_1\le k/n\) and \(\Delta_2\le\sqrt{k}/n\) are general upper bounds, not necessarily equalities for every query family.',
    r'Gaussian standard deviation has a square-root logarithmic dependence on \(1/\delta\); variance has the logarithm. Taking \(\delta=e^{-n}\) costs a factor of order \(\sqrt n\), whereas a fixed target such as \(2^{-80}\) is constant with respect to \(n\).',
    r'Advanced composition retains the source’s denominator \(e^{\varepsilon_0}+1\). The per-release parameters are renamed \(\varepsilon_0,\delta_0\) to distinguish them from the totals. A square-root dependence on the number of releases is not unconditional.',
    r'The exponential mechanism’s output space and base measure are fixed independently of the private database. Infinite/continuous versions need a finite positive normalizer.',
    r'The exponential mechanism is pure DP. Its accuracy failure probability is called \(\beta\), replacing the source’s overloaded \(\delta\). The factor \(2\Delta\), missing in one prose sentence on p. 9, is retained.',
    r'The stable-histogram algorithm is the actual endterm Q2(b) mechanism. The exact singleton-survival probability is \(\delta/4\); the solution’s looser \(\delta/2\) bound is sufficient.',
    r'The endterm’s displayed histogram accuracy tail mixes a threshold with its scale. The deck consistently uses an error threshold \(r\) and the tail \(e^{-r/b}\).',
    r'Thresholded stable histograms are generally biased. The final’s unbiasedness question Q2(c.2) refers to the separate, unthresholded Laplace histogram.',
    r'The stable learner uses a fixed partition. Its winning-gap proof bounds all competing labels together; no union bound over an enormous hypothesis class is necessary.',
    r'Private multiplicative weights, detailed lower-bound proofs, full advanced-composition proofs, and later DP-SGD are outside this compact reading route.',
]

def statement(label, body):
    return f'<section class="statement"><h2>{label}</h2>{body}</section>'

def check(question, answer):
    return f'<div class="checkpoint"><p>{question}</p><details class="answer"><summary>Show the reasoning</summary><div>{answer}</div></details></div>'

def event_lab():
    return r'''<div class="lab" data-adp-lab="event" aria-label="Select output events to compare their probabilities">
    <div class="lab-controls event-buttons"><span>Choose the outputs in \(S\):</span><button type="button" data-choice="0" aria-pressed="true">\(1\)</button><button type="button" data-choice="1" aria-pressed="true">\(2\)</button><button type="button" data-choice="2" aria-pressed="false">\(3\)</button><button type="button" data-choice="3" aria-pressed="false">\(4\)</button></div>
    <table class="small-table"><thead><tr><th>\(y\)</th><th>\(p_D(y)\)</th><th>\(p_{D'}(y)\)</th></tr></thead><tbody><tr><th>\(1\)</th><td>0.3</td><td>0.2</td></tr><tr><th>\(2\)</th><td>0.3</td><td>0.2</td></tr><tr><th>\(3\)</th><td>0.2</td><td>0.3</td></tr><tr><th>\(4\)</th><td>0.2</td><td>0.3</td></tr></tbody></table>
    <div class="readout-grid" aria-live="polite"><span>\(P_D(S)\): <output data-value="p">0.60</output></span><span>\(P_{D'}(S)\): <output data-value="q">0.40</output></span><span>Absolute difference: <output data-value="gap">0.20</output></span></div>
    <p class="lab-readout" data-value="verdict">This event exceeds the allowance of 0.10.</p></div>'''

def density_path(center, sigma):
    values = []
    for i in range(321):
        x = -8 + i / 20
        density = exp(-(x-center)**2/(2*sigma*sigma))/(sigma*sqrt(2*pi))
        values.append(('M' if i == 0 else 'L') + f'{18+(x+8)*284/16:.2f},{126-density*130:.2f}')
    return ' '.join(values)

def gaussian_lab():
    return r'''<div class="lab" data-adp-lab="gaussian" aria-label="Gaussian noise spread and variance">
    <label class="lab-controls">Standard deviation \(\sigma\): <output data-value="sigma">1.0</output><input type="range" min="0.5" max="3" step="0.5" value="1" data-param="sigma" aria-label="Gaussian standard deviation"></label>
    <div class="plot-label">Density \(p_Z(z)\)</div><svg class="density-plot" viewBox="0 0 320 144" role="img" aria-label="Gaussian density centered at zero"><path class="plot-axis" d="M18 10V126H302"/><path class="curve" data-curve="normal" d="''' + density_path(0,1) + r'''"/></svg><div class="plot-ticks"><span>\(-8\)</span><span>Noise value \(z\)</span><span>\(8\)</span></div>
    <p class="lab-readout" aria-live="polite">Mean \(\mu=0\) · Variance \(\sigma^2=\) <output data-value="variance">1.00</output></p></div>'''

def loss_lab():
    return r'''<div class="lab" data-adp-lab="loss" aria-label="Compare Gaussian densities and the privacy loss at a chosen output">
    <noscript><p>Shown: \(\sigma=2\), candidate \(y=0\).</p></noscript>
    <div class="lab-controls control-pair"><label>Noise scale \(\sigma\): <output data-value="sigma">2.0</output><input type="range" min="1" max="4" step="0.5" value="2" data-param="sigma" aria-label="Noise standard deviation"></label><label>Candidate output \(y\): <output data-value="y">0</output><input type="range" min="-6" max="6" step="0.5" value="0" data-param="y" aria-label="Candidate output"></label></div>
    <div class="plot-legend"><span>\(p_D(y)\), center \(0\)</span><span>\(p_{D'}(y)\), center \(1\)</span></div>
    <svg class="density-plot" viewBox="0 0 320 144" role="img" aria-label="Two Gaussian output densities with their centers one unit apart"><path class="plot-axis" d="M18 10V126H302"/><path class="curve" data-curve="left" d="''' + density_path(0,2) + r'''"/><path class="curve second" data-curve="right" d="''' + density_path(1,2) + r'''"/><path class="output-marker" data-marker="y" d="M160 12V126"/></svg>
    <div class="plot-ticks"><span>\(-8\)</span><span>Output \(y\)</span><span>\(8\)</span></div>
    <p class="lab-readout" aria-live="polite">\(L(y)=\) <output data-value="loss">0.125</output> · \(\mathbb E[L]=\) <output data-value="mean">0.125</output> · \(\operatorname{Var}(L)=\) <output data-value="variance">0.250</output></p></div>'''

def composition_lab():
    return r'''<div class="lab" data-adp-lab="composition" aria-label="Basic and advanced composition of repeated releases">
    <noscript><p>Shown: \(k=100\), \(\varepsilon_0=0.02\).</p></noscript>
    <div class="lab-controls control-pair"><label>Releases \(k\): <output data-value="k">100</output><input type="range" min="1" max="400" step="1" value="100" data-param="k" aria-label="Number of releases"></label><label>Per-release \(\varepsilon_0\): <output data-value="epsilon">0.02</output><input type="range" min="0.01" max="0.3" step="0.01" value="0.02" data-param="epsilon" aria-label="Per release privacy parameter"></label></div>
    <table class="small-table"><tbody><tr><th>Basic \(k\varepsilon_0\)</th><td data-value="basic">2.000</td></tr><tr><th>Advanced \(\widetilde\varepsilon\)</th><td data-value="advanced">0.980</td></tr><tr><th>Total \(\widetilde\delta\)</th><td data-value="delta">0.0000200</td></tr></tbody></table>
    <p class="lab-readout">\(\delta_0=10^{-7}\), \(\delta'=10^{-5}\). <span data-value="verdict">Advanced composition gives the smaller bound.</span></p></div>'''

def exponential_lab():
    return r'''<div class="lab" data-adp-lab="exponential" aria-label="Select a course using exponential score weights">
    <noscript><p>Shown: \(\varepsilon=1\), \(\Delta=1\).</p></noscript>
    <label class="lab-controls">Privacy parameter \(\varepsilon\): <output data-value="epsilon">1.0</output><input type="range" min="0" max="2" step="0.1" value="1" data-param="epsilon" aria-label="Exponential mechanism privacy parameter"></label>
    <table class="small-table"><thead><tr><th>Course</th><th>\(q(y;D)\)</th><th>\(p_D(y)\)</th></tr></thead><tbody><tr><th>\(a\)</th><td>12</td><td data-value="p0">69.0%</td></tr><tr><th>\(b\)</th><td>10</td><td data-value="p1">25.4%</td></tr><tr><th>\(c\)</th><td>7</td><td data-value="p2">5.7%</td></tr></tbody></table>
    <div class="probability-stack" aria-hidden="true"><div data-bar="p0" style="width:68.97%"></div><div data-bar="p1" style="width:25.37%"></div><div data-bar="p2" style="width:5.66%"></div></div>
    <p class="lab-readout" data-value="verdict">Higher scores are more likely; every course remains possible.</p></div>'''

def stable_histogram_lab():
    return r'''<div class="lab" data-adp-lab="stablehist" aria-label="Probability that a histogram bin survives the privacy threshold">
    <noscript><p>Shown: \(c_i=1\), \(\varepsilon=1\).</p></noscript>
    <div class="lab-controls control-pair"><label>True count \(c_i\): <output data-value="count">1</output><input type="range" min="0" max="30" step="1" value="1" data-param="count" aria-label="True bin count"></label><label>Privacy \(\varepsilon\): <output data-value="epsilon">1.0</output><input type="range" min="0.5" max="2" step="0.1" value="1" data-param="epsilon" aria-label="Privacy parameter for stable histogram"></label></div>
    <div class="readout-grid" aria-live="polite"><span>Threshold \(\tau=\) <output data-value="threshold">11.597</output></span><span>\(\Pr[\widehat c_i>0]=\) <output data-value="survival">0.250%</output></span></div>
    <p class="lab-readout">Fixed \(\delta=0.01\). <span data-value="verdict">A present bin is noised, then thresholded.</span></p></div>'''

CARDS = []
def card(id, title, section, body, sources, concepts, requires=(), boxes=()):
    if isinstance(sources, str):
        sources = (sources,)
    CARDS.append(dict(id=id,title=title,section=section,body=body,sources=list(sources),concepts=list(concepts),requires=list(requires),boxes=list(boxes)))

card('the-new-guarantee','A small additive allowance changes what we can release.','Read the guarantee',r'''
<p>The university wants more statistics from its student survey. Keep the same comparison: \(D\sim D'\) means equal-sized databases differing in one student’s row. A randomized mechanism \(M\) publishes an answer.</p>
'''+statement('Definition 1 · Approximate differential privacy',r'''
<p>Let \(M:\mathcal X^n\to\mathcal Y\), with \(\varepsilon\ge0\) and \(0\le\delta<1\). For every neighboring pair and every output event \(S\subseteq\mathcal Y\), require</p>
\[\begin{gathered}\Pr[M(D)\in S]\\ \le e^\varepsilon\Pr[M(D')\in S]+\delta.\end{gathered}\]
''')+r'''
<p>Here \(\mathcal X\) is the record space, \(n\) the number of records, and \(\mathcal Y\) the output space. The probability comes from the mechanism’s randomness.</p>
<p><strong>The factor \(e^\varepsilon\) controls relative change; \(\delta\) allows a small additive excess.</strong> Setting \(\delta=0\) recovers pure DP.</p>
<p>An event with probabilities \(2^{-128}\) and \(0\) breaks pure DP. Approximate DP can accommodate that event with \(\delta\ge2^{-128}\). We will see what this relaxation buys.</p>
''',('A pp. 1–2','T18 ending'),('approximate DP definition','replacement adjacency','additive allowance'),boxes=('def-approx-dp',))

card('what-delta-pays','Read the extra term as a probability allowance.','Read the guarantee',r'''
<p>Write \(P_D(S)=\Pr[M(D)\in S]\) to shorten the notation. Suppose \(e^\varepsilon=2\), \(\delta=0.01\), and \(P_{D'}(S)=0.01\). The permitted probability in the other world is</p>
\[\begin{gathered}P_D(S)\\\le2(0.01)+0.01=0.03.\end{gathered}\]
<p>The additive term matters most for rare events. It has the same units as a probability; it is not multiplied by \(P_{D'}(S)\).</p>
<p>At \(\varepsilon=0\), applying the definition in both directions gives</p>
\[|P_D(S)-P_{D'}(S)|\le\delta.\]
<p>For example, consider two possible outputs with these probabilities:</p>
<table class="small-table"><thead><tr><th>Output</th><th>Under \(D\)</th><th>Under \(D'\)</th></tr></thead><tbody><tr><th>\(1\)</th><td>0.6</td><td>0.5</td></tr><tr><th>\(2\)</th><td>0.4</td><td>0.5</td></tr></tbody></table>
<p>Every event differs by at most \(0.1\), so this pair satisfies the \((0,0.1)\) bound. Both output probabilities changed. <strong>The definition compares distributions; it does not mark individual runs “private” or “failed”.</strong></p>
''',('A pp. 2–3'),('event probability','zero epsilon with positive delta','distribution versus bad execution'),('the-new-guarantee',))

card('one-budget-per-event','One allowance covers the whole event.','Read the guarantee',r'''
<p>For pure DP, checking each individual output is enough: summing the inequalities preserves the same factor. With an additive term, summing would pay \(\delta\) <em>once per output</em>.</p>
<p>Consider \(\varepsilon=0\) and \(\delta=0.1\). Each row below differs by only \(0.1\), but combine the first two outputs into \(S=\{1,2\}\):</p>
'''+event_lab()+r'''
<p>The difference is \(0.6-0.4=0.2>\delta\). Thus every singleton passes while the mechanism fails the required event test.</p>
<p>Algebraically, adding singleton bounds gives</p>
\[P_D(S)\le P_{D'}(S)+|S|\delta.\]
<p>Here \(|S|\) counts the outputs in the event. The definition permits only <strong>one \(\delta\)</strong>, regardless of that count. This is why approximate-DP proofs need a way to control whole events.</p>
''',('A pp. 2–3'),('singleton counterexample','event-wide additive budget'),('what-delta-pays',))

card('delta-and-records','A small number can still permit a serious disclosure.','Read the guarantee',r'''
<p>How small should \(\delta\) be? Try the homework’s mechanism: choose an index \(J\) uniformly from \(\{1,\ldots,n\}\). With probability \(1/2\), release the entire chosen record \(x_J\); otherwise release the symbol \(\bot\), meaning “nothing”.</p>
<p>Compare neighbors that differ at row \(j\). Run both worlds with the same index and coin flip. Their outputs agree unless the mechanism both selects \(j\) and releases:</p>
\[\begin{gathered}\Pr(\text{outputs can differ})\\=\frac1n\cdot\frac12=\frac1{2n}.\end{gathered}\]
<p>Consequently, for every event \(S\),</p>
\[|P_D(S)-P_{D'}(S)|\le\frac1{2n}.\]
<p>The mechanism is \((0,1/(2n))\)-DP, yet it publishes <em>some</em> selected record with probability \(1/2\). A particular row is selected and released with probability \(1/(2n)\).</p>
<p>This motivates choosing \(\delta\) much smaller than \(1/n\), often written \(\delta=o(1/n)\): the product \(n\delta\) tends to zero as the dataset grows.</p>
''',('A p. 2','W8 Q2(a)'),('random-record disclosure','delta relative to sample size','coupling argument'),('one-budget-per-event',))

card('reuse-or-requery','Reusing an answer and asking again still differ.','Read the guarantee',r'''
<p>Suppose \(M\) is \((\varepsilon,\delta)\)-DP. Any processing \(g(M(D))\) that uses no fresh private-data access keeps the <strong>same pair \((\varepsilon,\delta)\)</strong>. The old post-processing argument still applies.</p>
<p>Fresh releases require composition:</p>
'''+statement('Theorem 1 · Basic composition',r'''
<p>For \(k\) mechanisms with guarantees \((\varepsilon_i,\delta_i)\), their joint release has the bound</p>
\[\left(\sum_{i=1}^{k}\varepsilon_i,\ \sum_{i=1}^{k}\delta_i\right).\]
<p>Queries may be chosen adaptively, provided each next guarantee holds for every fixed earlier history.</p>
''')+r'''
<p>Twenty fresh \((0.05,10^{-8})\)-DP answers therefore give</p>
\[\begin{gathered}(\varepsilon_{\rm total},\delta_{\rm total})\\=(1,2\cdot10^{-7}).\end{gathered}\]
<p>Twenty plots of <em>one saved answer</em> retain its original pair. If a composition bound reaches \(\delta_{\rm total}\ge1\), the event inequality becomes vacuous.</p>
<p>Later, advanced composition will improve this accounting. First we need a way to measure the evidence in a particular output.</p>
''',('A p. 2','T19 basic composition'),('approximate post-processing','basic composition','adaptive conditional guarantee'),('delta-and-records',),('thm-basic-composition',))

card('sample-then-measure','Sample an answer, then measure its evidence.','Measure privacy loss',r'''
<p>Fix an ordered neighboring pair \(D,D'\). Let \(p_D(y)\) and \(p_{D'}(y)\) describe how likely output \(y\) is in the two worlds: probabilities for discrete outputs, densities for continuous ones.</p>
'''+statement('Definition 2 · Privacy-loss random variable',r'''
<p>Draw \(Y\leftarrow M(D)\), then evaluate</p>
\[L_{D\Vert D'}(Y)=\ln\frac{p_D(Y)}{p_{D'}(Y)}.\]
<p>For this fixed pair, we abbreviate the expression as \(L(Y)\), or simply \(L\).</p>
''')+r'''
<p>The order matters: <strong>sample from the numerator’s world</strong>. At a fixed candidate \(y\), \(L(y)\) is a number. It becomes a random variable because the sampled \(Y\) varies.</p>
<p>A ratio of \(2\) gives \(L(y)=\ln2\), favoring \(D\). A ratio of \(1/2\) gives \(L(y)=-\ln2\), favoring \(D'\). A positive numerator and zero denominator give \(+\infty\).</p>
<p>Taking a logarithm will also help with repeated releases: products of likelihood ratios become sums of privacy losses.</p>
''',('A p. 3','T19 privacy loss'),('privacy-loss definition','ordered pair','sampling distribution','density versus mass'),('reuse-or-requery',),('def-privacy-loss',))

card('tails-prove-privacy','A rare large loss gives a bound for every event.','Measure privacy loss',r'''
<p>Suppose, for every ordered neighboring pair,</p>
\[\Pr_{Y\leftarrow M(D)}[L(Y)>\varepsilon]\le\delta.\]
<p>Call those large-loss outputs \(B\), the “bad” set, and its complement \(G\). On \(G\), the log-ratio bound means \(p_D(y)\le e^\varepsilon p_{D'}(y)\).</p>
<p>Now take <em>any</em> event \(S\). Split it into its two parts:</p>
\[\begin{gathered}P_D(S)\\
=P_D(S\cap G)+P_D(S\cap B)\\
\le e^\varepsilon P_{D'}(S\cap G)+\delta\\
\le e^\varepsilon P_{D'}(S)+\delta.\end{gathered}\]
<p>The good part pays the multiplicative factor; the bad part has total probability at most \(\delta\). This proves the required event inequality.</p>
<p>The lecture uses the stronger condition \(\Pr[|L|>\varepsilon]\le\delta\). That also works, since \(L>\varepsilon\) implies \(|L|>\varepsilon\). These are <strong>sufficient proof methods</strong>; the converse needs care.</p>
''',('A p. 3'),('privacy-loss sufficient condition','good-bad event decomposition','all events'),('sample-then-measure',))

card('not-a-failure-switch','The sufficient test is not the definition itself.','Measure privacy loss',r'''
<p>Return to our two-output example: under \(D\), the probabilities are \(0.6,0.4\); under \(D'\), they are \(0.5,0.5\). We already checked the \((0,0.1)\) event bound.</p>
<p>But its two privacy-loss values are</p>
\[\begin{gathered}L(1)=\ln(0.6/0.5)\\=\ln1.2>0,\\
L(2)=\ln(0.4/0.5)\\=\ln0.8<0.\end{gathered}\]
<p>Both have nonzero magnitude. With \(\varepsilon=0\),</p>
\[\begin{gathered}\Pr_{Y\leftarrow M(D)}[|L(Y)|>0]\\=1.\end{gathered}\]
<p>That is much larger than \(\delta=0.1\), although the approximate-DP inequality holds. The tail test from the previous card is stronger than the definition with the same parameters.</p>
<p><strong>Use a privacy-loss tail to prove approximate DP. Do not infer the same tail bound merely from an approximate-DP claim.</strong></p>
<p>We now have the proof strategy for Gaussian noise: its privacy loss can be large, but large values can be rare.</p>
''',('A pp. 2–3'),('sufficient not necessary','approximate DP versus probabilistic interpretation'),('tails-prove-privacy','what-delta-pays'))

card('measure-a-vector-change','A different measure of one person’s influence.','Build a Gaussian release',r'''
<p>We want to release a vector \(\mathbf f(D)\in\mathbb R^k\) of numerical answers. For neighbors, let \(\mathbf v=\mathbf f(D)-\mathbf f(D')\) be the vector of changes.</p>
'''+statement('Definition 3 · Euclidean sensitivity',r'''
\[\begin{gathered}\Delta_2=\\
\max\limits_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_2.\end{gathered}\]
<p>Here \(v_j\) is the change in answer \(j\). The Euclidean, or \(\ell_2\), norm squares the changes, adds them, then takes a square root:</p>
\[\|\mathbf v\|_2=\sqrt{\sum_{j=1}^{k}v_j^2}.\]
''')+r'''
<p>Suppose four fraction queries each change by \(0.01\). Then</p>
\[\begin{gathered}\|\mathbf v\|_1=4(0.01)=0.04,\\
\|\mathbf v\|_2=\sqrt{4(0.01)^2}=0.02.\end{gathered}\]
<p>Both measure the same change, using different rules. Generally,</p>
\[\Delta_2\le\Delta_1.\]
<p>Squaring a sum of absolute values includes all the squares plus nonnegative cross-terms, so the sum cannot be smaller than the Euclidean norm. Taking maxima preserves this inequality. Gaussian privacy will use the Euclidean change.</p>
''',('A pp. 3–4'),(r'\(\ell_2\) sensitivity','norm operations','norm comparison'),('not-a-failure-switch',),('def-l2-sensitivity',))

card('read-a-gaussian','Read the bell curve’s parameters correctly.','Build a Gaussian release',r'''
<p>A Gaussian distribution has a center \(\mu\) and a spread \(\sigma\), its <strong>standard deviation</strong>. The notation uses the <em>variance</em> \(\sigma^2\) as its second parameter.</p>
'''+statement('Definition 4 · Gaussian distribution',r'''
<p>For \(Z\sim\mathcal N(\mu,\sigma^2)\), with \(\sigma>0\),</p>
\[\begin{aligned}p_Z(z)&=\frac{1}{\sigma\sqrt{2\pi}}\\&\cdot\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right).\end{aligned}\]
''')+gaussian_lab()+r'''
<p>The expression measures distance from \(\mu\), squares it, then reduces the density exponentially. The front factor makes total area equal to \(1\).</p>
<p>Increasing \(\sigma\) spreads the mass out. Doubling \(\sigma\) multiplies the variance by \(4\). For added noise, we use \(\mu=0\) so its mean is zero.</p>
<p>As before, an interval’s probability is an area under the curve. The density at \(z\) is not \(\Pr[Z=z]\).</p>
''',('A p. 4'),('Gaussian distribution','standard deviation versus variance','density'),('measure-a-vector-change',),('def-gaussian',))

card('the-gaussian-mechanism','Choose the noise from sensitivity and both privacy parameters.','Build a Gaussian release',r'''
<p>We now choose the spread large enough to hide a one-row change. Let \(\Delta_2>0\), \(0<\varepsilon\le1\), and \(0<\delta<1\).</p>
'''+statement('Definition 5 · Gaussian mechanism',r'''
<p>Release \(M(D)=\mathbf f(D)+\mathbf Z\). The coordinates \(Z_j\) are independent with \(Z_j\sim\mathcal N(0,\sigma^2)\), where</p>
\[\sigma=\frac{\Delta_2}{\varepsilon}\sqrt{2\ln\frac{1.25}{\delta}}.\]
''')+statement('Theorem 2 · Privacy guarantee',r'''
<p>This mechanism is \((\varepsilon,\delta)\)-DP in the stated parameter range.</p>
''')+r'''
<p>The source writes the equivalent variance:</p>
\[\sigma^2=\frac{2\ln(1.25/\delta)\Delta_2^2}{\varepsilon^2}.\]
<p>Larger sensitivity or stronger privacy requires more noise. The standard deviation depends on \(\sqrt{\ln(1/\delta)}\), so reducing \(\delta\) has a gradual cost.</p>
<p>For one count, \(\Delta_2=1\). With \(\varepsilon=1\) and \(\delta=10^{-6}\), the rule gives \(\sigma\approx5.30\). If \(\Delta_2=0\), release the unchanged answer directly.</p>
''',('A p. 4','T19 Gaussian calibration'),('Gaussian mechanism','classic parameter range','noise calibration'),('read-a-gaussian',),('def-gaussian-mechanism','thm-gaussian'))

card('derive-gaussian-loss','The squared distances simplify into a line.','Build a Gaussian release',r'''
<p>Why can Gaussian noise satisfy approximate DP? Shift our neighboring true counts from \(40,41\) to \(0,1\). More generally, let their separation be \(h\), with \(0<h\le\Delta_2\).</p>
<p>Under \(D\), draw \(Y\sim\mathcal N(0,\sigma^2)\). The neighboring distribution is centered at \(h\). For the <em>same candidate output</em> \(y\), divide the densities:</p>
\[L(y)=\ln\frac{e^{-y^2/(2\sigma^2)}}{e^{-(y-h)^2/(2\sigma^2)}}.\]
<p>The common normalizing factors cancel. A logarithm of an exponential ratio subtracts the exponents:</p>
\[L(y)=\frac{(y-h)^2-y^2}{2\sigma^2}.\]
<p>Expand \((y-h)^2=y^2-2hy+h^2\). The \(y^2\) terms cancel:</p>
\[L(y)=\frac{h^2}{2\sigma^2}-\frac{hy}{\sigma^2}.\]
<p>The loss is now a constant minus a multiple of \(y\). This makes its distribution easy to identify.</p>
''',('A pp. 4–5','E Q1(c)','T19 Gaussian privacy loss'),('Gaussian likelihood ratio','expansion and cancellation','neighbor separation'),('the-gaussian-mechanism','sample-then-measure'))

card('gaussian-loss-distribution','The privacy loss is itself Gaussian.','Build a Gaussian release',r'''
<p>Write \(Y=\sigma G\), where \(G\sim\mathcal N(0,1)\). Substituting into the last card gives</p>
\[\begin{gathered}L=m-sG,\\
m=\frac{h^2}{2\sigma^2},\qquad s=\frac{h}{\sigma}.\end{gathered}\]
<p>Scaling a Gaussian multiplies its variance by the squared scale; adding a constant shifts its mean. Therefore \(L\sim\mathcal N(m,s^2)\).</p>
'''+loss_lab()+r'''
<p>The curves show the output densities for \(h=1\). Moving \(y\) changes the displayed loss \(L(y)\).</p>
<p><strong>The mean \(m\) is positive.</strong> Larger \(\sigma\) makes both \(m\) and \(s\) smaller. Yet Gaussian tails extend indefinitely, so loss remains unbounded: no finite pure-DP guarantee follows.</p>
<p>Approximate DP allows rare large losses. Next, we bound their probability.</p>
''',('A p. 5','E Q1(c)','T19 nonzero loss mean'),('Gaussian privacy-loss distribution','positive mean','unbounded loss','variance scaling'),('derive-gaussian-loss',))

card('use-the-gaussian-tail','A tail bound turns noise spread into an accuracy promise.','Build a Gaussian release',r'''
<p>The error in a noisy scalar answer is its added noise \(Z\). How likely is a large error?</p>
'''+statement('Gaussian tail bound',r'''
<p>For \(Z\sim\mathcal N(0,\sigma^2)\) and \(t>0\),</p>
\[\Pr(|Z|>t\sigma)\le2e^{-t^2/2}.\]
<p>The number \(t\) measures distance in standard deviations.</p>
''')+r'''
<p>Choose an accuracy failure probability \(0<\beta<1\). To make the bound equal \(\beta\), divide by \(2\) and take logarithms:</p>
\[\begin{gathered}e^{-t^2/2}=\beta/2,\\
t^2/2=\ln(2/\beta).\end{gathered}\]
<p>Take the positive square root. With probability at least \(1-\beta\),</p>
\[|Z|\le\sigma\sqrt{2\ln(2/\beta)}.\]
<p><strong>\(\beta\) concerns accuracy; \(\delta\) concerns privacy.</strong> For privacy, apply the same bound to \(L-m\), whose standard deviation is \(s\). A sufficient condition is</p>
\[m+s\sqrt{2\ln(2/\delta)}\le\varepsilon.\]
<p>Then \(\Pr[L>\varepsilon]\le\delta\), as our event proof requires. Check \(h=\Delta_2\) to cover every scalar pair. This conservative test can require more noise than the theorem’s \(1.25\) calibration, which uses a sharper bound.</p>
''',('A p. 5'),('Gaussian tail','accuracy confidence','privacy delta versus accuracy beta'),('gaussian-loss-distribution',),('gaussian-tail',))

card('many-counting-queries','The gain comes from how several changes add up.','Build a Gaussian release',r'''
<p>Return to \(k\) fraction queries on \(n\) students. One replacement changes each coordinate by at most \(1/n\). Squaring and adding gives</p>
\[\Delta_2\le\sqrt{k(1/n)^2}=\frac{\sqrt{k}}n.\]
<p>The vector Laplace scale used \(\Delta_1\le k/n\). The Gaussian standard deviation instead becomes</p>
\[\sigma=\frac{\sqrt{k}}{\varepsilon n}\sqrt{2\ln(1.25/\delta)}.\]
<p>For all \(k\) answers to be accurate together, the union bound gives</p>
\[\begin{gathered}\Pr\!\left[\max_j|Z_j|>t\sigma\right]\\\le2k e^{-t^2/2}.\end{gathered}\]
<p>Set this to \(\beta\), giving \(t=\sqrt{2\ln(2k/\beta)}\). Thus the simultaneous error is at most \(\sigma t\) with confidence \(1-\beta\).</p>
<p>Ignoring logarithmic factors, this grows like \(\sqrt{k}/(\varepsilon n)\), compared with \(k/(\varepsilon n)\) for the direct Laplace approach. The logarithmic privacy cost means Gaussian noise need not win for small \(k\).</p>
<p>The vector proof uses sums of squared coordinate changes—the same quantity in \(\Delta_2\). These sensitivities are safe upper bounds, not equalities for every query family.</p>
''',('A pp. 3–6'),('multiple normalized counts',r'\(\ell_2\) improvement','simultaneous Gaussian accuracy','upper-bound sensitivities'),('measure-a-vector-change','use-the-gaussian-tail'))

card('losses-add','Repeated releases add privacy loss.','Compose many releases',r'''
<p>The university may choose its next question after seeing the first answer. Let \(y_1,y_2\) be two released answers. Joint probabilities factor as</p>
\[\begin{gathered}p_D(y_1,y_2)\\=p_D(y_1)\,p_D(y_2\mid y_1).\end{gathered}\]
<p>The vertical bar means “after fixing the first answer to \(y_1\)”. Divide the corresponding products under \(D\) and \(D'\), then take a logarithm:</p>
\[\begin{gathered}L_{\rm total}
=\ln\frac{p_D(y_1)}{p_{D'}(y_1)}\\
+\ln\frac{p_D(y_2\mid y_1)}{p_{D'}(y_2\mid y_1)}\\
=L_1+L_2.\end{gathered}\]
<p>Here \(L_2\) is the loss of the <em>conditional</em> second mechanism. For \(k\) releases, the same reasoning gives \(L_{\rm total}=\sum_iL_i\).</p>
<p>Basic composition adds the per-release privacy parameters. Advanced composition controls the tail of the accumulated loss more carefully, allowing an extra probability allowance \(\delta'\).</p>
<p>This is why adaptive composition needs guarantees for every fixed earlier history. Independence of all the released answers is not required.</p>
''',('A pp. 2,6','T19 adaptive composition'),('chain rule for probabilities','conditional privacy loss','sum of log ratios'),('many-counting-queries','reuse-or-requery'))

card('advanced-composition','Account for accumulated privacy loss and its tail.','Compose many releases',r'''
<p>Use \((\varepsilon_0,\delta_0)\) for <em>each release’s</em> parameters, and \((\widetilde\varepsilon,\widetilde\delta)\) for the total. The subscript prevents confusing the two budgets.</p>
'''+statement('Theorem 3 · Advanced composition',r'''
<p>Compose \(k\) mechanisms, each \((\varepsilon_0,\delta_0)\)-DP, with \(\varepsilon_0>0\), \(0\le\delta_0\le1\). Choose \(0<\delta'\le1\). The joint release is \((\widetilde\varepsilon,\widetilde\delta)\)-DP for</p>
\[\begin{gathered}\widetilde\varepsilon
=\varepsilon_0\sqrt{2k\ln(1/\delta')}\\
+k\varepsilon_0\frac{e^{\varepsilon_0}-1}{e^{\varepsilon_0}+1},\\
\widetilde\delta=k\delta_0+\delta'.\end{gathered}\]
<p>Adaptive choice is allowed with the same conditional guarantee as before.</p>
''')+r'''
<p>The first term controls fluctuations in the accumulated loss. The second accounts for its positive drift. The extra \(\delta'\) pays for a tail event; it is added to the existing \(k\delta_0\).</p>
<p>Choose parameters with \(\widetilde\delta<1\) for a meaningful bound. Even if every release is pure DP, so \(\delta_0=0\), this improved accounting uses a positive final allowance \(\widetilde\delta=\delta'\).</p>
''',('A p. 6'),('advanced composition','per-release versus total budget','additional delta','adaptive theorem'),('losses-add',),('thm-advanced-composition',))

card('read-the-two-terms','Square-root growth has a condition.','Compose many releases',r'''
<p>For small \(\varepsilon_0\), use \(e^{\varepsilon_0}\approx1+\varepsilon_0\). Then</p>
\[\frac{e^{\varepsilon_0}-1}{e^{\varepsilon_0}+1}
\approx\frac{\varepsilon_0}{2},\]
<p>so the drift term is approximately \(k\varepsilon_0^2/2\). The other term grows with \(\sqrt{k}\). If \(\varepsilon_0\) stays fixed while \(k\) grows, the linear drift eventually matters.</p>
'''+composition_lab()+r'''
<p>At the displayed defaults, advanced composition gives \(\widetilde\varepsilon\approx0.980\), while basic composition gives \(2\). Try one release: basic composition is tighter.</p>
<p>Both bounds remain valid. At the advanced bound’s larger \(\widetilde\delta\), choose the smaller of the two privacy parameters.</p>
<p>This improves accounting for numerical releases. Our next question changes the task: the university wants to select <em>one course</em>, rather than publish all course scores.</p>
''',('A p. 6'),('advanced-composition scaling','linear drift','comparison with basic bound'),('advanced-composition',))

card('select-a-course','Choose a good answer without releasing every score.','Choose an outcome',r'''
<p>The university now wants to select one course to offer. Fix the candidate set \(\mathcal Y\) before reading the survey. A score \(q(y;D)\) measures how good candidate \(y\) is on database \(D\); higher is better.</p>
'''+statement('Definition 6 · Selection problem',r'''
<p>A quality function \(q:\mathcal Y\times\mathcal X^n\to\mathbb R\) has sensitivity at most \(\Delta\) when, for every fixed candidate \(y\) and neighbors \(D\sim D'\),</p>
\[|q(y;D)-q(y;D')|\le\Delta.\]
''')+r'''
<p>For approval voting, let \(q(y;D)\) count the students who approve course \(y\). One replacement changes that count by at most \(1\), so \(\Delta=1\).</p>
<p>A student may approve many courses. Replacing their row can therefore change <em>many scores</em>, but each fixed candidate’s score changes by at most \(1\). This is a per-candidate bound, not the sensitivity of the entire score vector.</p>
<p>Always choosing the highest score can reveal which side of a tie one student supports. We will randomize the choice while making high scores more likely.</p>
''',('A p. 8'),('selection problem','quality function','per-candidate score sensitivity','fixed candidate set'),('read-the-two-terms',),('def-selection',))

card('exponential-weights','Turn scores into weights, then weights into probabilities.','Choose an outcome',r'''
<p>For finite \(\mathcal Y\) and \(\Delta>0\), give each candidate a weight, then divide by the total so the probabilities sum to \(1\).</p>
'''+statement('Definition 7 · Exponential mechanism',r'''
\[\begin{gathered}
w_D(y)=\exp\!\left(\frac{\varepsilon q(y;D)}{2\Delta}\right),\\
W_D=\sum_{v\in\mathcal Y}w_D(v),\\
p_D(y)=\frac{w_D(y)}{W_D}.
\end{gathered}\]
<p>Draw \(Y\) with probabilities \(p_D(y)\); \(v\) indexes the candidates in the sum.</p>
''')+exponential_lab()+r'''
<p>Here \(\Delta=1\). At \(\varepsilon=0\), all weights equal \(1\), giving a uniform choice. Larger \(\varepsilon\) favors higher scores.</p>
<p>The shorthand \(p_D(y)\propto w_D(y)\) means “proportional to”: divide by \(W_D\). For continuous outputs, use a density and replace the sum by an integral. Keep the domain and underlying measure fixed, with \(0<W_D<\infty\).</p>
''',('A p. 8'),('exponential mechanism','normalization','proportional notation','finite versus continuous outputs'),('select-a-course',),('def-exponential',))

card('two-factors-in-the-proof','Both the chosen weight and the total weight can change.','Choose an outcome',r'''
'''+statement('Theorem 4 · Exponential-mechanism privacy',r'''
<p>The exponential mechanism is <strong>pure \(\varepsilon\)-DP</strong>, using the score sensitivity \(\Delta\).</p>
''')+r'''
<p>To see why, fix \(y\) and neighbors \(D,D'\). Since \(q(y;D)-q(y;D')\le\Delta\), the chosen weight satisfies</p>
\[\begin{gathered}\frac{w_D(y)}{w_{D'}(y)}\\
=e^{\varepsilon(q(y;D)-q(y;D'))/(2\Delta)}\\
\le e^{\varepsilon/2}.\end{gathered}\]
<p>We also need the denominator. The reverse score bound gives \(w_{D'}(v)\le e^{\varepsilon/2}w_D(v)\) for every candidate \(v\). Add these inequalities:</p>
\[W_{D'}\le e^{\varepsilon/2}W_D.\]
<p>Now divide the two normalized probabilities:</p>
\[\begin{gathered}
\frac{p_D(y)}{p_{D'}(y)}
=\frac{w_D(y)}{w_{D'}(y)}\frac{W_{D'}}{W_D}\\
\le e^{\varepsilon/2}e^{\varepsilon/2}
=e^\varepsilon.
\end{gathered}\]
<p>Summing over an event preserves this factor; for densities, integrate instead. The factor \(2\) in the mechanism pays for <strong>both</strong> changes. The normalizers generally differ, so they cannot just cancel.</p>
''',('A pp. 8–9'),('exponential privacy proof','normalizer ratio','two half-budgets','pure DP'),('exponential-weights',),('thm-exponential-privacy',))

card('select-near-the-best','Accuracy means a small score gap.','Choose an outcome',r'''
<p>Let \(k=|\mathcal Y|\) be the number of candidates. Define the best possible score by</p>
\[\begin{gathered}\operatorname{OPT}(D)\\=\max_{y\in\mathcal Y}q(y;D).\end{gathered}\]
<p>If the mechanism selects \(Y\), its score deficit is \(R=\operatorname{OPT}(D)-q(Y;D)\). A deficit of \(0\) means it chose an optimum; a small deficit means its choice was nearly as good.</p>
'''+statement('Theorem 5 · Exponential-mechanism utility',r'''
<p>For a finite candidate set and accuracy failure probability \(0<\beta<1\),</p>
\[\begin{gathered}\Pr\!\left[R\ge
\frac{2\Delta}{\varepsilon}\ln\frac{k}{\beta}\right]\le\beta,\\
\varepsilon>0.\end{gathered}\]
''')+r'''
<p>With confidence at least \(1-\beta\), the chosen score lies within that gap of the best. This does not promise that the exact winning candidate is always selected.</p>
<p>Larger \(\varepsilon\) allows a smaller gap. More candidates or higher confidence enlarge the gap only logarithmically. The mechanism still provides <strong>pure DP</strong>; \(\beta\) is an accuracy parameter, not a privacy allowance.</p>
<p>The next card derives the logarithm by counting how much probability bad choices can receive.</p>
''',('A p. 9'),('optimal score','score deficit','exponential utility','accuracy beta versus privacy delta'),('two-factors-in-the-proof',),('thm-exponential-utility',))

card('why-selection-needs-log-k','Bound one bad choice, then all bad choices.','Choose an outcome',r'''
<p>Abbreviate \(\alpha=\varepsilon/(2\Delta)\). A candidate whose score is at least \(t>0\) below the optimum has weight at most \(e^{\alpha(\operatorname{OPT}-t)}\).</p>
<p>The total weight includes an optimal candidate, so \(W_D\ge e^{\alpha\operatorname{OPT}}\). Divide to bound one bad candidate’s probability:</p>
\[p_D(y)\le
\frac{e^{\alpha(\operatorname{OPT}-t)}}{e^{\alpha\operatorname{OPT}}}
=e^{-\alpha t}.\]
<p>There are at most \(k\) bad candidates. Adding their probabilities gives \(\Pr[R\ge t]\le k e^{-\alpha t}\). Set this bound equal to \(\beta\):</p>
\[\begin{gathered}
e^{-\alpha t}=\beta/k,\\
-\alpha t=\ln(\beta/k),\\
t=\frac{2\Delta}{\varepsilon}\ln(k/\beta).
\end{gathered}\]
<p>For \(k=1000\) courses, \(\Delta=1\), \(\varepsilon=0.5\), and \(\beta=0.01\), this gives \(t=4\ln(100000)\approx46.05\) votes. The chosen course is within about \(46.1\) approvals of the best with at least \(99\%\) confidence.</p>
<p>We now apply approximate DP to the exam’s harder counting task: a domain so large that even listing all empty categories is impractical.</p>
''',('A p. 9'),('exponential utility proof','union over candidates','logarithmic candidate cost','approval-voting example'),('select-near-the-best',))

from approx_dp_math_exam import append_cards
append_cards(card, statement, check, stable_histogram_lab)
