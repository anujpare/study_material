"""Connected approximate-DP chapter, authored independently of the old routes.

Probability, density and conditional-probability prerequisites are taught locally.
The named Gaussian and composition theorems are identified as supplied results;
the elementary arguments around them do not masquerade as their full proofs.
"""

SOURCES = {
    'L': 'Lecture 26–27–28: Approximate Differential Privacy, typed notes, PDF pages 1–10',
    'E': '2025 PETS Endterm (Solution), Q1(c), Q2(b), Q2(d)',
    'W8': 'Exercise Sheet 8 solution, Problem 2(a–b)',
    'T': 'Supplied lecture transcript 19.txt, Gaussian discussion',
    'P': 'Lecture 23–24–25: Differential Privacy, Laplace tails and Hoeffding bound',
}

BOX_LABELS = {
    'def-approx': 'Definition 1 · Approximate differential privacy (L p. 2)',
    'thm-basic': 'Theorem 1 · Basic composition (L p. 2)',
    'def-loss': 'Definition 2 · Privacy loss random variable (L p. 3)',
    'def-l2': r'Definition 3 · \(\ell_2\) sensitivity (L p. 3)',
    'def-gaussian': 'Definition 4 · Gaussian distribution (L p. 4)',
    'def-gmechanism': 'Definition 5 · Gaussian mechanism (L p. 4)',
    'thm-gaussian': 'Theorem 2 · Gaussian privacy guarantee (L p. 4)',
    'gaussian-tail': 'Gaussian tail bound (L p. 5)',
    'thm-advanced': 'Theorem 3 · Advanced composition (L p. 6)',
    'def-selection': 'Definition 6 · Selection problem (L p. 8)',
    'def-exp': 'Definition 7 · Exponential mechanism (L p. 8)',
    'thm-exp': 'Theorem 4 · Exponential mechanism privacy (L pp. 8–9)',
    'thm-utility': 'Theorem 5 · Exponential mechanism utility (L p. 9)',
}

SOURCE_ISSUES = [
    r'The impossible-output sentence on L p. 1 reverses the excluded database. An output possible under \(D\) and impossible under \(D^{\prime}\) excludes \(D^{\prime}\).',
    r'The privacy-loss tail criterion is sufficient, not equivalent to approximate DP. The definition does not provide one universal run-level failure switch.',
    r'W8 Q2(a) releases a uniformly sampled record with probability one half. Its constant chance of releasing some record is distinct from the 1/(2n) chance of choosing and releasing a specified person. The deck retains that original mechanism and proves the corresponding approximate-DP bound.',
    r'The Gaussian derivation retains the positive privacy-loss mean. A separately derived conservative scale is not claimed to prove the sharper \(1.25\) calibration.',
    r'The classic Gaussian theorem is restricted to \(0<\varepsilon\le1\) and \(0<\delta<1\). Zero sensitivity is handled as a data-independent release.',
    r'The counting-query sensitivities on L pp. 3–4 are upper bounds for arbitrary query families. Gaussian standard deviation grows with \(\sqrt{\ln(1/\delta)}\); variance grows with \(\ln(1/\delta)\).',
    r'Advanced composition retains the source’s per-step \(\varepsilon,\delta\) and the denominator \(e^{\varepsilon}+1\). Its full adaptive theorem is supplied, not inferred from independent mean-zero losses or a purported equivalence between approximate DP and a privacy-loss tail bound.',
    r'The exponential mechanism uses a fixed public candidate space. Continuous spaces also need a fixed base measure and a finite positive normalizer. The finite-candidate utility theorem retains \(2\Delta\), omitted in one sentence on L p. 9; the source’s accuracy tolerance \(\delta\) is explicitly called \(\beta\) to distinguish it from approximate privacy.',
    r'StableHistogram is an endterm application. The exact singleton-survival probability is \(\delta/4\), within the solution’s looser \(\delta/2\) bound. Suppression error is included; the thresholded estimator is not asserted to be unbiased.',
    r'The stable-learning application retains the source’s \(n=tm\) original records and distinguishes them from the \(t\) block labels. The histogram accuracy theorem is applied with input size \(t\). An explicit Hoeffding bound supplies the course solution’s concentration step, and the winning-gap calculation retains the privacy parameters.',
]

SOURCE_INTRO = '<p>This forty-card chapter follows a university survey from approximate privacy to Gaussian releases and adaptive questions. It then uses approval voting to develop private selection, and a sparse histogram to connect privacy with stable learning. All thirteen boxed items from lectures 26–28 remain mapped below, together with HW8 Q2 and the applicable 2025 endterm questions.</p>'
SOURCE_CONTEXT = '<p>The reading sequence develops each calculation from the observation or release being analyzed. Its Gaussian proof retains the positive loss mean and distinguishes an elementary conservative calibration from the sharper supplied theorem. Basic and advanced approximate composition are stated with their full conditional-history premises; their general proofs are not claimed here. The source notes below record exact assumptions and corrections.</p>'


LABS = {'events': '<div class="adpr-lab" data-course-lab="events">\n'
           '<table><thead><tr><th>Answer</th><th>\\(P\\)</th><th>\\(Q\\)</th></tr></thead><tbody>\n'
           '<tr><td>\\(a\\)</td><td>\\(0.3\\)</td><td>\\(0.2\\)</td></tr><tr><td>\\(b\\)</td><td>\\(0.3\\)</td><td>\\(0.2\\)</td></tr><tr><td>\\(c\\)</td><td>\\(0.2\\)</td><td>\\(0.3\\)</td></tr><tr><td>\\(d\\)</td><td>\\(0.2\\)</td><td>\\(0.3\\)</td></tr></tbody></table>\n'
           '<p>Combine answers into \\(S\\) and compare the probabilities using '
           '\\(|P(S)-Q(S)|\\le0.1\\).</p><div class="adpr-choices"><label><input type="checkbox" '
           'data-param="a" value="0" checked>\\(a\\)</label><label><input type="checkbox" '
           'data-param="b" value="1">\\(b\\)</label><label><input type="checkbox" data-param="c" '
           'value="2">\\(c\\)</label><label><input type="checkbox" data-param="d" '
           'value="3">\\(d\\)</label></div>\n'
           '<p class="adpr-readout">\\(P(S)=\\) <output data-value="p">0.30</output>; \\(Q(S)=\\) '
           '<output data-value="q">0.20</output>.<br>\\(P(S)-Q(S)=\\) <output '
           'data-value="gap">0.10</output>.</p><p data-value="verdict">This event meets the '
           'proposed bound in both directions.</p></div>',
 'loss': '<div class="adpr-lab" data-course-lab="loss"><div class="adpr-buttons"><button '
         'type="button" data-param="answer" data-answer="1" '
         'aria-pressed="true">\\(Y=1\\)</button><button type="button" data-param="answer" '
         'data-answer="0" aria-pressed="false">\\(Y=0\\)</button></div><p>Sampling from \\(P\\) '
         'gives this answer probability <output data-value="mass">0.75</output>. Its probability '
         'ratio is <output data-value="ratio">3.000</output>, so its privacy loss is <output '
         'data-value="loss">1.099</output>.</p></div>',
 'gaussian-loss': '<div class="adpr-lab" data-course-lab="gaussian-loss"><label>Relative change '
                  '\\(s=h/\\sigma\\): <output data-value="s">0.50</output><input type="range" '
                  'min="0.1" max="2" step="0.05" value="0.5" '
                  'data-param="s"></label><label>Standard Gaussian draw \\(G\\): <output '
                  'data-value="g">0.0</output><input type="range" min="-4" max="4" step="0.1" '
                  'value="0" data-param="g"></label><p>\\(m=\\) <output '
                  'data-value="mean">0.125</output>; \\(L=m-sG=\\) <output '
                  'data-value="loss">0.125</output>.</p></div>',
 'composition': '<div class="adpr-lab" data-course-lab="composition"><label>Releases \\(k\\): '
                '<output data-value="k">100</output><input type="range" min="1" max="500" step="1" '
                'value="100" data-param="k"></label><label>Per-release \\(\\varepsilon\\): <output '
                'data-value="epsilon">0.020</output><input type="range" min="0.005" max="0.10" '
                'step="0.005" value="0.02" data-param="epsilon"></label><p>Keeping the stated '
                '\\(\\delta,\\delta^{\\prime}\\), the basic total is '
                '\\(\\varepsilon_{\\mathrm{basic}}=\\) <output data-value="basic">2.000</output>, '
                'while the advanced total is \\(\\widetilde\\varepsilon=\\) <output '
                'data-value="advanced">0.980</output>.<br>The advanced allowance is '
                '\\(\\widetilde\\delta=\\) <output '
                'data-value="delta">0.0000200</output>.</p></div>',
 'weights': '<div class="adpr-lab" data-course-lab="weights"><label>Privacy parameter '
            '\\(\\varepsilon\\): <output data-value="epsilon">0.20</output><input type="range" '
            'min="0" max="1" step="0.02" value="0.2" data-param="epsilon"></label><p>These three '
            'course scores use \\(\\Delta=1\\): </p><div '
            'class="adpr-prob"><span>\\(q(a;D)=40\\)</span><output '
            'data-value="a">57.4%</output><div class="adpr-track"><div '
            'data-bar="a"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(b;D)=35\\)</span><output '
            'data-value="b">34.8%</output><div class="adpr-track"><div '
            'data-bar="b"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(c;D)=20\\)</span><output '
            'data-value="c">7.8%</output><div class="adpr-track"><div '
            'data-bar="c"></div></div></div></div>',
 'histogram': '<div class="adpr-lab" data-course-lab="histogram"><p>For this example, the '
              'parameters are \\(\\varepsilon=1\\), \\(\\delta=0.01\\), giving '
              '\\(\\tau\\approx11.60\\).</p><label>True count \\(c\\): <output '
              'data-value="count">20</output><input type="range" min="1" max="30" step="1" '
              'value="20" data-param="count"></label><label>Possible drawn noise \\(z\\): <output '
              'data-value="noise">-5</output><input type="range" min="-20" max="20" step="1" '
              'value="-5" data-param="noise"></label><p>\\(c+z=\\) <output '
              'data-value="raw">15.00</output>; \\(\\widetilde c=\\) <output '
              'data-value="release">15.00</output>; \\(|\\widetilde c-c|=\\) <output '
              'data-value="error">5.00</output>.</p></div>',
 'gaussian-figure': '<figure class="adpr-figure"><svg viewBox="0 0 300 92" role="img" '
                    'aria-label="Symmetric Gaussian density centered at its mean"><path '
                    'class="adpr-axis" d="M10 80H290 M150 80V8"/><path class="adpr-curve" d="M10.0 '
                    '79.85 L14.0 79.78 L18.0 79.70 L22.0 79.58 L26.0 79.43 L30.0 79.22 L34.0 78.96 '
                    'L38.0 78.61 L42.0 78.17 L46.0 77.62 L50.0 76.92 L54.0 76.07 L58.0 75.03 L62.0 '
                    '73.78 L66.0 72.28 L70.0 70.53 L74.0 68.49 L78.0 66.15 L82.0 63.50 L86.0 60.54 '
                    'L90.0 57.27 L94.0 53.73 L98.0 49.93 L102.0 45.93 L106.0 41.77 L110.0 37.54 '
                    'L114.0 33.31 L118.0 29.17 L122.0 25.21 L126.0 21.53 L130.0 18.23 L134.0 15.38 '
                    'L138.0 13.08 L142.0 11.39 L146.0 10.35 L150.0 10.00 L154.0 10.35 L158.0 11.39 '
                    'L162.0 13.08 L166.0 15.38 L170.0 18.23 L174.0 21.53 L178.0 25.21 L182.0 29.17 '
                    'L186.0 33.31 L190.0 37.54 L194.0 41.77 L198.0 45.93 L202.0 49.93 L206.0 53.73 '
                    'L210.0 57.27 L214.0 60.54 L218.0 63.50 L222.0 66.15 L226.0 68.49 L230.0 70.53 '
                    'L234.0 72.28 L238.0 73.78 L242.0 75.03 L246.0 76.07 L250.0 76.92 L254.0 77.62 '
                    'L258.0 78.17 L262.0 78.61 L266.0 78.96 L270.0 79.22 L274.0 79.43 L278.0 79.58 '
                    'L282.0 79.70 L286.0 79.78 L290.0 79.85"/></svg><figcaption>The displayed '
                    'standard Gaussian uses \\(\\mu=0\\) and \\(\\sigma=1\\); probability '
                    'accumulates as area under its curve.</figcaption></figure>'}

CARDS = []
REASONING_AUDIT = {}
SECTION = ''

def section(name):
    global SECTION
    SECTION = name

def card(ident, title, body, sources, concepts, justification, boxes=()):
    requires = [CARDS[-1]['id']] if CARDS else []
    CARDS.append(dict(id=ident, title=title, section=SECTION, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=requires, boxes=list(boxes)))
    REASONING_AUDIT[ident] = [dict(claim=concepts[0], justification=justification)]

section('Compare possible releases')

card('compare-randomized-answers', 'The cost of a rare answer', r'''
<p>A university publishes a noisy medical-survey count. Its database \(D=(x_1,\ldots,x_n)\) contains \(n\) records, and its mechanism \(M\) adds a randomly drawn number to the count. Different draws can produce different answers even with the records fixed.</p>
<p>To isolate Mira's influence, compare \(D\) with \(D'\), replacing only her record. These neighbors are written \(D\sim D'\). An observation, such as a published count exceeding ten, corresponds to a set of answers called an event \(S\). Write \(P(S)=\Pr[M(D)\in S]\) and \(Q(S)=\Pr[M(D')\in S]\).</p>
<p>Pure DP requires, for every event and neighboring pair,</p>
\[P(S)\le e^\varepsilon Q(S).\]
<p>The allowed factor is \(e^\varepsilon\), with \(e\approx2.718\); smaller \(\varepsilon\) allows less change. Exchanging inputs is required too, bounding both directions.</p>
<p>If an output has probability \(2^{-128}\) under \(D\) and zero under \(D'\), no finite factor satisfies the comparison. Observing it rules out \(D'\), however rare that observation is. Approximate DP relaxes this restriction with a small additive allowance.</p>
''', ['L pp. 1–2; pure-DP recap'], ['Fixed inputs and randomized outputs', 'Events and pure differential privacy'], 'Fix each database and vary only the algorithm’s random draws; compare the probability of the same event in the two runs.')

card('allow-a-small-excess', 'Allow a small probability excess', r'''
<p>The rare-answer comparison fails because the neighboring probability is zero. Adding an allowance \(\delta\) accommodates a small excess while retaining the multiplicative comparison.</p>
<section class="statement"><h2>Definition 1 · Approximate DP</h2><p>A randomized algorithm \(M:\mathcal X^n\to\mathcal Y\) is \((\varepsilon,\delta)\)-DP if every \(D\sim D'\) and measurable event \(S\subseteq\mathcal Y\) satisfy</p>
\[\begin{gathered}
\Pr[M(D)\in S]\\
\le e^\varepsilon\Pr[M(D')\in S]+\delta.
\end{gathered}\]
<p>Here \(\varepsilon\ge0\), \(0\le\delta<1\); \(\mathcal X\) contains records, \(\mathcal X^n\) databases of size \(n\), and \(\mathcal Y\) answers. Measurable events have defined probabilities, as intervals do for real answers.</p></section>
<p>When the neighboring event is impossible, the first probability may be as large as \(\delta\). For \(\delta=0.001\), that permits a one-tenth-of-a-percentage-point excess. Otherwise, the same allowance is added after multiplying the neighboring probability by \(e^\varepsilon\).</p>
<p>The condition also applies with inputs exchanged. Setting \(\delta=0\) recovers pure DP; increasing either parameter enlarges the permitted right side. One allowance covers the entire event, however many answers it includes.</p>
''', ['L Definition 1, p. 2'], ['Approximate-DP definition', 'Meaning of epsilon and delta'], 'Substitute a zero event probability, reverse the ordered neighboring pair, and set delta to zero to interpret the full quantified inequality.', ['def-approx'])

card('one-event-one-allowance', 'One event gets one allowance', r'''
<p>A mechanism reports four count ranges \(a,b,c,d\), with neighboring probabilities \(P,Q\) below. With proposed parameters \(\varepsilon=0\), \(\delta=0.1\), both directions require \(|P(S)-Q(S)|\le0.1\).</p>
''' + LABS['events'] + r'''
<p>Each answer passes because its probabilities differ by \(0.1\). But event \(S=\{a,b\}\) combines two mutually exclusive answers, so their probabilities add:</p>
\[\begin{gathered}
P(S)=0.3+0.3=0.6,\\
Q(S)=0.2+0.2=0.4.
\end{gathered}\]
<p>The excess \(0.2\) exceeds the allowance. Checking one-answer events, called singletons, cannot prove approximate DP: adding their bounds would spend \(\delta\) repeatedly. The guarantee must control an entire observation's combined excess.</p>
''', ['L pp. 2–3'], ['Why singleton checks do not prove approximate DP'], 'Explicitly add the two selected output probabilities and compare their difference with the single allowed delta.')

card('a-random-record-can-leak', 'A small allowance can disclose', r'''
<p><strong>HW8 Q2(a)</strong> asks how a small additive allowance can permit direct disclosure. Choose \(J\) uniformly from \(\{1,\ldots,n\}\), giving each index probability \(1/n\). Independently, publish \(x_J\) with probability \(1/2\); otherwise return the empty symbol \(\bot\).</p>
<p>Compare neighbors differing at position \(j\) by imagining both analytical runs use the same index and release decision. Each still follows the prescribed mechanism. Their answers agree unless \(J=j\) and release is chosen, with probability \((1/n)(1/2)=1/(2n)\).</p>
<p>Membership in any event can differ only when those answers differ. Consequently, in either direction,</p>
\[P(S)\le Q(S)+\frac1{2n}.\]
<p>The mechanism is \((0,1/(2n))\)-DP but releases some actual record with probability \(1/2\). A specified student's selection and release probability is only \(1/(2n)\); these are different disclosure events.</p>
<p>The example motivates \(\delta=o(1/n)\), meaning \(n\delta\to0\) as the population grows. For instance, \(\delta=1/n^2\) meets this condition. A small allowance can otherwise permit frequent disclosure somewhere in the database.</p>
''', ['W8 Q2(a), exact construction; L p. 2'], ['Random-record disclosure and the population scale'], 'Give both analytical runs common draws while preserving each marginal mechanism; bound event disagreement by the probability of choosing and releasing the changed position. Distinguish any disclosed record from a fixed target.')

card('additive-privacy-has-a-utility-limit', 'Additive privacy limits accuracy', r'''
<p>Could we set \(\varepsilon=0\) and choose \(\delta<1/(2n)\) to avoid the preceding disclosure while estimating every binary survey accurately? <strong>HW8 Q2(b)</strong> shows why that is impossible.</p>
<p>Consider databases \(D_j\) with \(j\) initial ones and \(n-j\) zeros. Moving from \(D_j\) to \(D_{j+1}\) replaces one row. For any fixed event \(S\), write \(P_j(S)\) for its output probability. Approximate privacy at \(\varepsilon=0\) bounds each successive probability difference by \(\delta\). Adding across all \(n\) replacements gives</p>
\[\begin{gathered}|P_0(S)-P_n(S)|\le n\delta,\\n\delta<\frac12.\end{gathered}\]
<p>The endpoint means are zero and one. Choose \(S=\{y:|y|<1/4\}\), the estimates close to zero. If \(P_0(S)<3/4\), the all-zero survey already has error at least \(1/4\) with probability greater than \(1/4\).</p>
<p>Otherwise \(P_0(S)\ge3/4\). The displayed comparison forces \(P_n(S)>1/4\). But every estimate in \(S\) is more than \(3/4\) away from the all-one survey's mean. That survey therefore has a large error with constant probability.</p>
<p>Either way, some database incurs \(\Omega(1)\) error, meaning an error bounded below by a positive constant as \(n\) grows.</p>
''', ['W8 Q2(b)'], ['Additive group comparison implies an accuracy obstruction'], 'Chain the n neighboring event bounds; split on the zero-database success probability and use separated intervals at the two endpoint means.')

section('Measure evidence in an answer')

card('probabilities-densities-and-logarithms', 'Measure an answer’s evidence', r'''
<p>To prove approximate privacy, we will identify answers strongly favoring one neighbor and bound how often they occur. For a discrete answer \(y\), we compare \(p_D(y)/p_{D'}(y)\), where \(p_D(y)=\Pr[M(D)=y]\).</p>
<p>A continuously distributed answer has zero probability at each exact number, so we instead compare densities. Their areas give interval probabilities. Uniform noise on \([0,2]\), for example, has density \(1/2\); interval \([0.5,1]\) has probability \(0.5\cdot(1/2)=1/4\). The notation \(\int_a^b p_D(y)\,dy\) records the area from \(a\) to \(b\).</p>
<p>Pure privacy bounds the ratio by \(e^\varepsilon\). Taking its natural logarithm compares directly with \(\varepsilon\), because</p>
\[\ln(e^a)=a,\qquad e^{\ln r}=r\]
<p>for \(r>0\). Both functions are increasing, so inequalities retain their direction. Also, \(\ln(ab)=\ln a+\ln b\) and \(\ln(a/b)=\ln a-\ln b\). These rules convert products into sums and simplify exponential noise densities, which is why the privacy proof uses a log-ratio.</p>
''', ['L privacy-loss and Gaussian prerequisites, pp. 3–4'], ['Densities and logarithms used by privacy loss'], 'Use a uniform-density rectangle to explain integration, and read the logarithm as the inverse of exponentiation before using its product and ratio rules.')

card('sample-before-taking-the-log', 'Sample the privacy loss', r'''
<p>For a fixed ordered pair \(D,D'\), each specified answer \(y\) has a definite probability or density ratio. The privacy-loss function assigns it the logarithm of that ratio.</p>
<section class="statement"><h2>Definition 2 · Privacy loss</h2><p>The lecture writes</p>
\[L_{M(D)\Vert M(D')}(y)=\ln\frac{p_D(y)}{p_{D'}(y)}.\]
<p>Abbreviate this fixed-pair function as \(\ell(y)\). Drawing \(Y\) from \(M(D)\) and evaluating it gives the random privacy loss \(L=\ell(Y)\).</p></section>
<p>For a binary answer, suppose \(P(1)=3/4\) and \(Q(1)=1/4\). The probabilities of answer \(0\) are then \(1/4\) and \(3/4\), giving \(\ell(1)=\ln3\) and \(\ell(0)=-\ln3\).</p>
''' + LABS['loss'] + r'''
<p>Sampling from \(P\) makes these losses occur with probabilities \(3/4\) and \(1/4\). Reversing the inputs changes both the ratio and the sampling distribution. For discrete outputs, a positive numerator and zero denominator give infinite loss; answers of zero probability under the sampling distribution are never drawn.</p>
''', ['L Definition 2, p. 3; E Q1(c)'], ['Ordered privacy-loss random variable'], 'State the original indexed function and define ell(y) only for the fixed ordered pair; evaluate that function at a sampled Y to obtain L, then calculate both values and their probabilities.', ['def-loss'])

card('a-tail-bound-proves-events', 'From a loss tail to privacy', r'''
<p>Suppose we can show that \(\Pr[L>\varepsilon]\le\delta\) for every ordered neighboring pair. We will turn this statement about a sampled answer into the required statement about any event.</p>
<p>For one pair, collect the large-loss answers in \(B=\{y:\ell(y)>\varepsilon\}\), and call the remaining answers \(G\). The assumption says \(P(B)\le\delta\). On \(G\), exponentiating \(\ell(y)\le\varepsilon\) gives \(p_D(y)\le e^\varepsilon p_{D'}(y)\), the ordinary multiplicative bound.</p>
<p>An arbitrary observation \(S\) splits into its part in \(G\) and its part in \(B\). The notation \(S\cap G\) means answers belonging to both sets. These two parts are disjoint, so their probabilities add:</p>
\[\begin{gathered}
P(S)\\=P(S\cap G)+P(S\cap B)\\
\le e^\varepsilon Q(S\cap G)+\delta\\
\le e^\varepsilon Q(S)+\delta.
\end{gathered}\]
<p>The first bound sums the pointwise inequalities on the good portion, or integrates them for densities, and charges at most \(P(B)\le\delta\) for the other portion. The second uses that \(S\cap G\) is contained in \(S\).</p>
<p>This proves approximate DP. A bound on \(\Pr[|L|>\varepsilon]\) also suffices because every loss above \(\varepsilon\) is included in that larger failure event. Such a probability of exceeding a threshold is called a tail probability.</p>
''', ['L p. 3, sufficient tail criterion'], ['A loss-tail bound proves every event inequality'], 'Partition S into disjoint good and bad outputs, sum the likelihood bound on the good portion and charge at most delta for the bad portion.')

card('excess-is-not-a-failure-flag', 'Excess differs from failure', r'''
<p>The loss-tail test can charge more allowance than the definition needs: it counts the entire probability of each large-loss answer, rather than only its excess.</p>
<p>Consider binary probabilities \(P=(0.6,0.4)\) and \(Q=(0.5,0.5)\), listing answers one and zero. Each singleton differs by \(0.1\). The full event has probability one in both cases; the empty event has probability zero. These exhaust the events, so the pair satisfies the \((0,0.1)\)-DP comparison.</p>
<p>Nevertheless, answer one has positive loss \(\ln(0.6/0.5)\) and occurs under \(P\) with probability \(0.6\). Thus</p>
\[\Pr_P[L>0]=0.6>0.1.\]
<p>The definition needs only excess \(0.6-0.5=0.1\), while the tail test counts all \(0.6\). A small large-loss probability is therefore sufficient for privacy, but not necessary.</p>
<p>Describing \(\delta\) as a universal probability of a “failed” run would obscure this distinction. We will use the sufficient test to prove Gaussian privacy while retaining the event inequality as the guarantee.</p>
''', ['L p. 3, non-equivalence qualification'], ['The tail criterion is sufficient but not necessary'], 'Enumerate all four events on a two-answer space and compute the positive-loss mass separately from the excess event probability.')

section('Construct and analyze Gaussian noise')

card('measure-the-whole-change', 'Measure a vector’s change', r'''
<p>The university now wants \(k\) survey statistics. Their answers form a vector \(\mathbf f(D)=(f_1(D),\ldots,f_k(D))\), a list with one coordinate per question. Replacing Mira's record changes this list by \(\mathbf v=\mathbf f(D)-\mathbf f(D')\), subtracting corresponding coordinates.</p>
<p>Laplace calibration adds absolute changes. Gaussian calibration instead uses their Euclidean length, extending the right-triangle formula.</p>
<section class="statement"><h2>Definition 3 · Euclidean sensitivity</h2><p>For a change vector with \(k\) coordinates,</p>
\[\begin{gathered}
\|\mathbf v\|_2=\sqrt{v_1^2+\cdots+v_k^2},\\
\Delta_2=\max_{D\sim D'}\|\mathbf v\|_2.
\end{gathered}\]
<p>The sensitivity \(\Delta_2\) is the largest such length among neighboring changes.</p></section>
<p>For changes \((3,4)\), this length is \(\sqrt{9+16}=5\). In our survey, suppose each question asks for a fraction. One replacement changes each answer by at most \(1/n\), so each squared change is at most \(1/n^2\). Adding \(k\) such bounds and taking a square root gives</p>
\[\Delta_2\le\frac{\sqrt k}{n}.\]
<p>The inequality allows query families whose maximum coordinate changes cannot all occur together. A valid upper bound is sufficient to choose private noise.</p>
''', ['L Definition 3, pp. 3–4'], ['Vector length and Euclidean sensitivity'], 'Interpret coordinates numerically, bound each squared coordinate change by 1/n², add k bounds and take the nonnegative square root.', ['def-l2'])

card('compare-vector-lengths', 'Compare the two lengths', r'''
<p>To understand the possible improvement over Laplace noise, compare Euclidean length with \(\|\mathbf v\|_1=\sum_j|v_j|\), the total absolute change. For \(k\) coordinates, the relation is</p>
\[\|\mathbf v\|_2\le\|\mathbf v\|_1\le\sqrt k\|\mathbf v\|_2.\]
<p>Write \(a_j=|v_j|\). Expanding \((\sum_j a_j)^2\) gives \(\sum_j a_j^2\) plus nonnegative cross terms. Taking nonnegative square roots proves the first inequality.</p>
<p>For the other direction, compare every distinct pair of magnitudes through \((a_i-a_j)^2\ge0\). In their sum, each \(a_j^2\) appears \(k-1\) times and each product \(a_i a_j\) has coefficient \(-2\). These are exactly the terms obtained by expanding</p>
\[\begin{gathered}
0\le\sum_{i<j}(a_i-a_j)^2\\
=k\sum_j a_j^2-\left(\sum_j a_j\right)^2.
\end{gathered}\]
<p>Moving the last square to the left and taking square roots proves the second inequality. Maximizing over neighbors consequently gives \(\Delta_2\le\Delta_1\le\sqrt k\Delta_2\).</p>
<p>If every coordinate changes by \(1/n\), the two lengths are \(\sqrt k/n\) and \(k/n\). If only one coordinate changes, they agree. The gain therefore depends on how one person's influence is distributed across answers.</p>
''', ['L norm comparison, p. 4'], ['The relation between one-norm and Euclidean sensitivity'], 'Expand the square of a sum; count each square in k-1 distinct pairs and each negative cross term once, identify the resulting difference of squares, then maximize pairwise inequalities.')

card('read-a-bell-density', 'Describe Gaussian noise', r'''
<p>We want to add noise whose privacy analysis uses Euclidean sensitivity. The Gaussian distribution provides this connection through a density based on squared distance from its center.</p>
<section class="statement"><h2>Definition 4 · Gaussian distribution</h2><p>A draw \(Z\sim\mathcal N(\mu,\sigma^2)\), with \(\sigma>0\), has density</p>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}
\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right).\]
<p>Here \(z\) is a possible noise value and \(\exp(a)=e^a\). The leading factor makes the total area one.</p></section>
''' + LABS['gaussian-figure'] + r'''
<p>The center \(\mu\) is the expectation \(\mathbb E[Z]\), meaning the probability-weighted average. To quantify spread, we average the squared distance from this center:</p>
\[\mathbb E[(Z-\mu)^2]=\sigma^2.\]
<p>This is the variance; its square root \(\sigma\) is the standard deviation, measured in the same units as the noise. Increasing \(\sigma\) spreads the curve and lowers its peak. Thus the notation's second parameter is variance, even though we will usually calibrate noise by its standard deviation.</p>
''', ['L Definition 4, p. 4'], ['Gaussian density, expectation, variance and standard deviation'], 'Interpret center and spread through weighted average and squared deviation; distinguish the density from interval probability and variance from its square root.', ['def-gaussian'])

card('gaussian-scaling-and-sums', 'Combine Gaussian noises', r'''
<p>The standard Gaussian \(G\sim\mathcal N(0,1)\) has mean zero and variance one. We can create the desired noise as \(Z=\mu+\sigma G\). Averaging gives \(\mathbb E[Z]=\mu+\sigma\mathbb E[G]=\mu\), while \(Z-\mu=\sigma G\) gives squared deviation \(\sigma^2\mathbb E[G^2]=\sigma^2\). Shifting and scaling also preserves the Gaussian shape.</p>
<p>The privacy proof will combine several independent centered noises \(Y_j\), each of variance \(\sigma^2\), using fixed coefficients \(a_j\). For \(W=\sum_j a_jY_j\), the mean remains zero. To calculate variance, expand \(W^2\).</p>
<p>Each squared term averages to \(a_j^2\sigma^2\). Cross terms average to zero: fixing \(Y_i=y_i\) leaves the independent \(Y_j\) with mean zero, so the average of \(y_iY_j\) is zero; averaging again over \(Y_i\) keeps zero. Therefore</p>
\[\operatorname{Var}(W)=\sigma^2\sum_j a_j^2.\]
<p>A supplied Gaussian fact also says that a linear combination of independent Gaussian variables is Gaussian. The variance calculation explains its spread; this separate fact supplies its distributional shape. Together they will let us analyze the privacy loss of a vector release.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; Gaussian closure fact'], ['Scaling and adding independent Gaussian variables'], 'Compute shifted mean and squared deviation; hold one independent draw fixed to explain zero cross-term expectation, then average the square expansion and separate Gaussian closure from the variance calculation.')

card('state-the-calibration-precisely', 'Calibrate Gaussian noise', r'''
<p>For the answer vector \(\mathbf f(D)\), Gaussian calibration uses \(\Delta_2\). The lecture denotes the added noises by \(Y_j\), which we collect in \(\mathbf Y\).</p>
<section class="statement"><h2>Definition 5 · Gaussian mechanism</h2><p>Release \(M(D)=\mathbf f(D)+\mathbf Y\), with independent \(Y_j\sim\mathcal N(0,\sigma^2)\). For \(\Delta_2>0\), choose</p>
\[\sigma=\frac{\Delta_2}{\varepsilon}
\sqrt{2\ln(1.25/\delta)}.\]
<h2>Theorem 2 · Gaussian privacy</h2><p>For \(0<\varepsilon\le1\) and \(0<\delta<1\), this release is \((\varepsilon,\delta)\)-DP.</p></section>
<p>Each published coordinate is its true value plus centered noise. Squaring the displayed scale gives the variance required by \(\mathcal N(0,\sigma^2)\). Larger sensitivity requires proportionally larger noise; stricter privacy parameters also increase it.</p>
<p>This exact calibration is a supplied theorem. We will derive the Gaussian privacy loss and prove a more conservative scale, making the reasoning behind its parameter dependence explicit. That elementary proof will not establish the sharper constant \(1.25\).</p>
<p>When \(\Delta_2=0\), neighboring answers already coincide. Replacing rows successively shows that the query is constant, so its exact release is private without noise.</p>
''', ['L Definition 5 and Theorem 2, p. 4'], ['Precisely calibrated Gaussian mechanism'], 'Retain the source noise coordinates Y_j and identify their coordinatewise addition; state the theorem with its full range and distinguish standard deviation from the distribution’s variance parameter and the later conservative proof.', ['def-gmechanism','thm-gaussian'])

card('expand-the-gaussian-log-ratio', 'Derive the Gaussian loss', r'''
<p>For one query, shift both neighboring true answers and the observed output by the first answer. Their density ratio is unchanged. Reflecting if needed gives means zero and \(h\ge0\), their difference.</p>
<p>Call the resulting densities \(p_0,p_h\); both have variance \(\sigma^2\). Their common leading factors cancel. Dividing exponentials subtracts exponents, and taking the logarithm removes the exponential:</p>
\[\begin{aligned}
\ell(y)&=\ln\frac{p_0(y)}{p_h(y)}\\
&=\frac{(y-h)^2-y^2}{2\sigma^2}\\
&=\frac{y^2-2hy+h^2-y^2}{2\sigma^2}\\
&=\frac{h^2}{2\sigma^2}-\frac{hy}{\sigma^2}.
\end{aligned}\]
<p>The \(y^2\) terms cancel, leaving a function linear in the observed answer. For \(h>0\), increasingly negative answers give increasingly large loss. A sufficiently far-left interval therefore has density ratio above any specified \(e^\varepsilon\) throughout; integrating over that interval violates pure DP.</p>
<p>This explains endterm Q1(c): Gaussian privacy loss is not bounded with probability one when a neighboring change is nonzero. Approximate privacy remains possible if the outputs creating large loss are sufficiently unlikely.</p>
''', ['L pp. 4–5; E Q1(c)'], ['Gaussian log-ratio and failure of pure DP'], 'Translate both means together, cancel equal density constants, subtract exponents and expand the square; select a far-tail interval where the likelihood ratio exceeds any finite bound.')

card('keep-the-positive-mean', 'Keep the positive loss mean', r'''
<p>Under the first shifted input, the output is \(Y=\sigma G\), with \(G\sim\mathcal N(0,1)\). Substituting it into the loss formula, and writing \(s=h/\sigma\) and \(m=s^2/2\), gives</p>
\[L=\ell(Y)=m-sG.\]
<p>Its mean is \(m\) and standard deviation is \(s\). The positive mean when \(h>0\) must be retained when bounding the loss.</p>
''' + LABS['gaussian-loss'] + r'''
<p>For several answers, write \(h_j=f_j(D')-f_j(D)\) and \(h^2=\sum_jh_j^2\). Independent coordinate noises give a product density; logarithms turn its ratio into a sum of scalar losses:</p>
\[L=\frac{h^2}{2\sigma^2}-\sum_j\frac{h_jY_j}{\sigma^2}.\]
<p>The Gaussian-sum rule gives the centered sum variance \(\sum_j(h_j/\sigma^2)^2\sigma^2=h^2/\sigma^2=s^2\). Thus the vector's loss has the same mean \(s^2/2\) and spread \(s\). Reversing the neighboring inputs changes the displacement signs, but leaves their squared length, and hence these two parameters, unchanged.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; E Q1(c)'], ['Scalar and vector Gaussian loss retain their positive mean'], 'Evaluate the fixed-output function at Y=sigma G; explain the product density through independent coordinate intervals, then sum log-ratios and calculate the centered variance with the original Y_j noise notation.')

card('turn-a-gaussian-tail-into-privacy', 'Bound large losses', r'''
<p>We need to control \(L=m-sG\), including its positive mean. A bound on the magnitude of the standard Gaussian draw will control its fluctuating part.</p>
<section class="statement"><h2>Gaussian tail bound</h2><p>The supplied theorem states that for \(G\sim\mathcal N(0,1)\) and \(u>0\),</p>
\[\Pr[|G|>u]\le2e^{-u^2/2}.\]</section>
<p>Choosing \(u=\sqrt{2\ln(2/\delta)}\) makes the right side \(2e^{-\ln(2/\delta)}=\delta\). With probability at least \(1-\delta\), therefore, \(|G|\le u\). On this event, nonnegative \(s\) gives</p>
\[\begin{gathered}L=m-sG\\\le m+s|G|\le m+su.\end{gathered}\]
<p>If the noise scale ensures \(m+su\le\varepsilon\), a loss above \(\varepsilon\) can occur only outside this event, with probability at most \(\delta\). The earlier event-splitting proof then establishes approximate DP.</p>
<p>Both \(m=h^2/(2\sigma^2)\) and \(s=h/\sigma\) increase with the neighboring distance \(h\). It therefore suffices to check their largest permitted value, \(h=\Delta_2\). This reduces privacy of every neighboring pair to one explicit inequality involving sensitivity and noise scale.</p>
''', ['L Gaussian tail bound, p. 5'], ['A centered Gaussian tail controls the uncentered privacy loss'], 'Substitute the chosen u into the tail theorem; bound m-sG on its complement, then use event containment and the proved loss-tail criterion.', ['gaussian-tail'])

card('prove-a-conservative-scale', 'Verify a conservative scale', r'''
<p>The condition \(m+su\le\varepsilon\) suggests choosing enough noise to bound the mean and fluctuation separately. Retain \(u=\sqrt{2\ln(2/\delta)}\), with \(0<\varepsilon\le1\), \(0<\delta<1\), and positive sensitivity. Consider</p>
\[\sigma=\frac{2\Delta_2u}{\varepsilon}.\]
<p>For every neighboring distance \(h\le\Delta_2\), division by this scale gives \(s=h/\sigma\le\varepsilon/(2u)\). Consequently the fluctuation term satisfies \(su\le\varepsilon/2\).</p>
<p>Squaring that same bound controls the mean:</p>
\[m=\frac{s^2}{2}\le\frac{\varepsilon^2}{8u^2}\le\frac{\varepsilon}{8}.\]
<p>The final inequality uses \(u^2>2\ln2>1\), since \(\delta<1\), and \(\varepsilon^2\le\varepsilon\), since \(\varepsilon\le1\). Adding both contributions gives \(m+su\le5\varepsilon/8\le\varepsilon\), as required.</p>
<p>This proves privacy for the stated conservative scale. It also explains why noise grows proportionally to sensitivity, inversely with \(\varepsilon\), and with the square root of \(\ln(1/\delta)\). The smaller scale containing \(1.25\) remains supported by the exact supplied theorem, whose stronger analysis is separate from this calculation.</p>
''', ['L informal Gaussian proof, pp. 4–5; explicit corrected derivation'], ['A conservative calibration proves privacy without discarding the mean'], 'Bound su and s²/2 separately after substituting sigma; justify each positive-denominator and epsilon inequality before adding the bounds.')

card('translate-noise-into-accuracy', 'Bound the answer errors', r'''
<p>For a released coordinate \(f_j(D)+Y_j\), the error from its own true answer is \(|Y_j|\). Since \(Y_j/\sigma\) is standard Gaussian, the same tail theorem now gives an accuracy bound:</p>
\[\Pr[|Y_j|>r]\le2e^{-r^2/(2\sigma^2)}.\]
<p>Choose accuracy-failure allowance \(\beta\in(0,1)\), distinct from privacy allowance \(\delta\). To make this upper bound at most \(\beta\), divide by two and take logarithms. Multiplication by \(-2\sigma^2\) reverses the inequality, yielding</p>
\[r^2\ge2\sigma^2\ln(2/\beta).\]
<p>The nonnegative square root gives a sufficient one-coordinate radius \(r=\sigma\sqrt{2\ln(2/\beta)}\).</p>
<p>To protect accuracy across \(k\) answers, assign each failure allowance \(\beta/k\). The union bound says that the probability of at least one failure is at most their sum, hence at most \(\beta\). It may count overlapping failures repeatedly, so no independence assumption is needed for this step. Substitution gives</p>
\[\max_j|Y_j|\le\sigma\sqrt{2\ln(2k/\beta)}\]
<p>with probability at least \(1-\beta\). Gaussian calibration chooses \(\sigma\) for privacy; this formula translates that choice into simultaneous answer accuracy.</p>
''', ['L Gaussian accuracy, pp. 5–6'], ['From one-coordinate Gaussian error to simultaneous accuracy'], 'Solve the exponential tail inequality with its sign reversal, then allocate beta/k per coordinate and sum failure probabilities.')

card('why-many-queries-benefit', 'Compare the query rates', r'''
<p>For \(k\) survey fractions on \(n\) records, sensitivity is at most \(k/n\) in one-norm and \(\sqrt k/n\) in Euclidean length. Laplace scale is therefore \(k/(\varepsilon n)\), while Gaussian standard deviation is</p>
\[\sigma=\frac{\sqrt k}{\varepsilon n}\sqrt{2\ln(1.25/\delta)}.\]
<p>For \(0<\varepsilon\le1\), suppressing logarithmic factors gives these error rates:</p>
<table class="dp-table"><thead><tr><th>Mechanism</th><th>Error rate</th></tr></thead><tbody>
<tr><td>Randomized response</td><td>\(1/(\varepsilon\sqrt n)\)</td></tr>
<tr><td>Laplace</td><td>\(k/(\varepsilon n)\)</td></tr>
<tr><td>Gaussian</td><td>\(\sqrt k/(\varepsilon n)\)</td></tr></tbody></table>
<p>Randomized response protects reports before collection. Laplace gives pure central DP; Gaussian gives approximate central DP.</p>
<p>For finite record domain \(\mathcal X\), the lecture also reports private multiplicative weights, which updates an approximate data distribution, with rate</p>
\[\left(\frac{\sqrt{\log|\mathcal X|}\,\log k}{\varepsilon n}\right)^{1/2}.\]
<p>Here \(|\mathcal X|\) counts possible records. Upper notation \(\widetilde O\) suppresses logarithms; lower rates \(\Omega\) exclude smaller errors in their applicable regimes. The lecture supplies matching lower rates without proofs or full regimes; they are not universal for every domain.</p>
''', ['L counting-query comparison and table, pp. 5–7'], ['The Gaussian advantage depends on the query geometry and privacy parameters'], 'Substitute the two sensitivity bounds into their respective calibrations and distinguish noise-scale units, confidence bounds and the scope of the lecture comparison.')

section('Analyze several releases together')

card('reuse-and-compose-carefully', 'Reuse a saved private answer', r'''
<p>An analyst can round a published private count without reading the records again. For a fixed rounding rule \(g\), an event \(T\) about the rounded answer corresponds to original answers</p>
\[S=\{y:g(y)\in T\}.\]
<p>These name the same executions. With \(Q(S)=\Pr[M(D')\in S]\), the original guarantee gives</p>
\[\begin{gathered}
\Pr[g(M(D))\in T]\\
\le e^\varepsilon Q(S)+\delta.
\end{gathered}\]
<p>Since \(Q(S)=\Pr[g(M(D'))\in T]\), this is exactly the transformed answer's privacy bound. Such post-processing preserves the parameters.</p>
<p>The rule may also make independent fresh random choices. Fixing those choices gives a deterministic rule with the same bound. Averaging uses identical choice probabilities on both databases; they sum to one, so the additive term remains \(\delta\).</p>
<p>Printing a saved answer twice is therefore post-processing. Running the mechanism again creates a new database observation whose combined effect needs a composition argument.</p>
''', ['L post-processing, p. 2'], ['Post-processing preserves approximate DP'], 'Map a final event back to its original-output event, apply the same bound, and average fixed-randomness inequalities with identical weights.')

card('condition-on-the-first-answer', 'Fix the earlier answer', r'''
<p>Suppose the analyst asks about one student group only when the first noisy count is high. The second release now depends on the first. To evaluate its privacy, we must compare the same follow-up question on neighboring databases, which means fixing the same earlier answer in both analyses.</p>
<p>Write \(Y_1,Y_2\) for the answers. The conditional probability \(\Pr[Y_2=b\mid Y_1=a]\) means the chance of \(b\) among runs whose first answer was \(a\). If \(40\%\) of runs first produce \(a\), and half of those then produce \(b\), the pair occurs in \(20\%\) of runs. This gives the multiplication rule</p>
\[\begin{gathered}
\Pr[Y_1=a,Y_2=b]\\
=\Pr[Y_1=a]\\\cdot\Pr[Y_2=b\mid Y_1=a].
\end{gathered}\]
<p>Independence is the special case where restricting to the first-answer group does not change the second-answer probabilities. We do not assume that here.</p>
<p>The released answer sequence is the transcript. Choosing later calculations from earlier answers is called adaptive choice. Fixing the earlier answers ensures that the same adaptive rule selects the same next query on both inputs; it does not require actual random executions to produce identical histories.</p>
''', ['L adaptive composition, pp. 2, 6'], ['Conditional probability and an adaptive transcript'], 'Interpret the probability of a pair as a fraction of a fraction, then distinguish fixing a common observed history from coupling actual executions.')

card('basic-composition-for-a-sequence', 'Add repeated-release costs', r'''
<p>For a follow-up question to have a stated privacy cost, its mechanism must meet that guarantee after every possible earlier answer is fixed. Merely checking its unconditional output distribution would ignore relationships between the answers.</p>
<section class="statement"><h2>Theorem 1 · Basic composition</h2><p>If each of \(k\) releases is \((\varepsilon_i,\delta_i)\)-DP for every fixed earlier history, their complete transcript is</p>
\[\left(\sum_{i=1}^k\varepsilon_i,
\sum_{i=1}^k\delta_i\right)\text{-DP}.\]</section>
<p>For example, a first release with parameters \((0.2,10^{-6})\) and a follow-up with \((0.3,2\cdot10^{-6})\) have combined parameters \((0.5,3\cdot10^{-6})\). Further calculations using only these saved answers preserve this combined guarantee by post-processing.</p>

<p>The course supplies the general approximate-composition theorem without proof. We can nevertheless derive the transcript's probability structure and prove the pure case directly. That calculation identifies what the sharper composition theorem will control.</p>
''', ['L Theorem 1, p. 2'], ['Basic adaptive composition and its conditional premise'], 'State the supplied theorem with its necessary fixed-history guarantee, substitute numerical per-step parameters, and distinguish reaccess from post-processing.', ['thm-basic'])

card('why-transcript-losses-add', 'Add the conditional losses', r'''
<p>Consider a transcript \((y_1,y_2)\) with positive probability, or density, under both neighbors. Write their probabilities or densities as \(p,q\). The conditional rule gives \(p(y_1,y_2)=p(y_1)p(y_2\mid y_1)\), and likewise for \(q\). Dividing and taking logarithms yields</p>
\[\begin{gathered}
\ln\frac{p(y_1,y_2)}{q(y_1,y_2)}\\
=\ln\frac{p(y_1)}{q(y_1)}\\
+\ln\frac{p(y_2\mid y_1)}{q(y_2\mid y_1)}.
\end{gathered}\]
<p>The second term compares answers to the same question selected after \(y_1\). Repeating the factorization gives total loss \(L_1+\cdots+L_k\), with conditional release losses \(L_i\). Densities give the same identity for continuous releases.</p>
<p>For pure DP, each term is at most \(\varepsilon_i\). Adding, exponentiating, and summing over transcript events therefore proves \((\sum_i\varepsilon_i)\)-DP without independent answers.</p>
<p>Approximate DP does not imply \(\Pr[L_i>\varepsilon_i]\le\delta_i\), as the binary counterexample showed. Thus this loss identity explains the structure, but cannot supply that missing premise. The general approximate bound still uses the supplied composition theorem.</p>
''', ['L composition interpretation, pp. 2, 6'], ['Conditional transcript losses add'], 'Factor joint probabilities, divide and take logarithms while retaining identical histories; add pure-DP bounds, and explicitly distinguish the unsupported per-step tail claim from the supplied approximate composition theorem.')

card('use-the-advanced-theorem', 'Use advanced composition', r'''
<p>Basic composition adds the per-release \(\varepsilon\) and \(\delta\) parameters. A stronger theorem can give a smaller total \(\varepsilon\) while spending an additional additive allowance \(\delta'\).</p>
<section class="statement"><h2>Theorem 3 · Advanced composition</h2><p>Suppose every one of \(k\) releases is \((\varepsilon,\delta)\)-DP for every fixed earlier history. For \(\varepsilon>0\), \(0\le\delta<1\), and \(0<\delta'<1\), the transcript is \((\widetilde\varepsilon,\widetilde\delta)\)-DP, where</p>
\[\begin{aligned}
\widetilde\varepsilon
&=\varepsilon\sqrt{2k\ln(1/\delta')}\\
&\quad+k\varepsilon\frac{e^\varepsilon-1}{e^\varepsilon+1},\\
\widetilde\delta&=k\delta+\delta'.
\end{aligned}\]</section>
<p>The lecture's \(\varepsilon,\delta\) are per-release parameters; tildes mark the complete transcript's parameters. The square-root term controls fluctuations, but a positive accumulation term remains. Privacy losses cannot be assumed independent or mean zero, so dropping that second term would be unjustified.</p>
<p>Choose \(k\delta+\delta'<1\) for an informative total allowance. The theorem includes adaptive releases, and its general proof is supplied rather than developed here. The preceding calculation identifies the loss sum it concerns; the exact formula determines when it improves on basic composition.</p>
''', ['L Theorem 3, p. 6'], ['Exact advanced composition retains both epsilon terms and all delta contributions'], 'Specify every parameter and fixed-history assumption; distinguish the established loss-sum identity from the supplied probabilistic theorem.', ['thm-advanced'])

card('compare-two-privacy-budgets', 'Compare the total budgets', r'''
<p>For \(k=100\) releases, each with \(\varepsilon=0.02\), \(\delta=10^{-7}\), basic composition gives \((2,10^{-5})\). Choose additional allowance \(\delta'=10^{-5}\). The two advanced contributions are</p>
\[\begin{gathered}
0.02\sqrt{200\ln(10^5)}\\\approx0.9597,\\
2\frac{e^{0.02}-1}{e^{0.02}+1}\approx0.0200.
\end{gathered}\]
<p>They add to \(\widetilde\varepsilon\approx0.9797\), while \(\widetilde\delta=2\cdot10^{-5}\). The control varies these choices.</p>
''' + LABS['composition'] + r'''
<p>Both bounds can use the advanced total allowance: increasing the basic bound's additive term preserves its inequality. At this allowance, use the smaller total \(\varepsilon\).</p>
<p>For fixed per-release parameters, the advanced terms grow as \(\sqrt k\) and \(k\). Square-root growth describes the total only while its linear term remains small relative to the first.</p>
''', ['L numerical interpretation of Theorem 3, p. 6'], ['Compare complete privacy budgets with the same delta'], 'Substitute each numerical value into both epsilon terms and the full delta expression; compare at a common allowance and retain the linear accumulation term.')

section('Choose an output by its score')

card('choose-an-object-by-its-score', 'Choose a popular course', r'''
<p>The university may want to announce one popular course instead of publishing every survey count. Suppose each student can approve any number of courses. A candidate course's score \(q(y;D)\) counts the students approving it, and we want a course whose score is near the highest.</p>
<section class="statement"><h2>Definition 6 · Selection problem</h2><p>A fixed public candidate set \(\mathcal Y\), a quality score \(q(y;D)\), and a sensitivity bound \(\Delta\) specify the problem. For every candidate and neighboring pair, require</p>
\[|q(y;D)-q(y;D')|\le\Delta.\]</section>
<p>In approval voting, replacing one vote changes any fixed course's score by at most one, so \(\Delta=1\). The student may change many courses' scores simultaneously; this sensitivity concerns one fixed candidate.</p>
<p>Always choosing the maximum is vulnerable near a tie: one changed vote can change the announced name with certainty. We will instead randomize the selected name, favoring courses with larger scores. The candidate set stays public and fixed so a course's mere possibility of appearing does not disclose its presence in a private record.</p>
''', ['L Definition 6 and approval voting, pp. 7–8'], ['A fixed-candidate score sensitivity differs from vector sensitivity'], 'Interpret the selected name and its numeric score, bound one score under replacement, and identify the deterministic tie change and fixed-output-space assumption.', ['def-selection'])

card('normalize-exponential-weights', 'Turn scores into probabilities', r'''
<p>Assign each candidate a positive exponential weight to favor larger scores. Weights need not lie below one; dividing them by their total converts them into probabilities.</p>
<section class="statement"><h2>Definition 7 · Exponential mechanism</h2><p>For a finite nonempty candidate set, \(\Delta>0\), and \(\varepsilon\ge0\), use</p>
\[\begin{gathered}
w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)},\\
A_D=\sum_{u\in\mathcal Y}w_D(u),\\
p_D(y)=w_D(y)/A_D.
\end{gathered}\]
<p>The mechanism draws the selected candidate using probabilities \(p_D(y)\). Their sum is one because their numerators sum to \(A_D\).</p></section>
''' + LABS['weights'] + r'''
<p>The lecture writes \(p_D(y)\propto w_D(y)\): all weights share multiplier \(1/A_D\), where \(A_D\) is the normalizing constant. At \(\varepsilon=0\), every weight is one and the choice is uniform. Increasing \(\varepsilon\) amplifies score differences. The denominator also changes with the database, so its contribution must appear in the privacy proof.</p>
''', ['L Definition 7, p. 8'], ['Normalize exponential score weights'], 'Use positive weights, divide by their total and compute their sum to verify a probability distribution; retain the dependence of both numerator and denominator on D.', ['def-exp'])

card('bound-both-changing-factors', 'Bound both changing factors', r'''
<p>Fix neighbors and candidate \(y\). Its probability ratio contains both its own weight and the total weights:</p>
\[\frac{p_D(y)}{p_{D'}(y)}
=\frac{w_D(y)}{w_{D'}(y)}\frac{A_{D'}}{A_D}.\]
<p>Subtracting exponents and using the score change bound gives</p>
\[\begin{gathered}
\frac{w_D(y)}{w_{D'}(y)}\\
=e^{\varepsilon[q(y;D)-q(y;D')]/(2\Delta)}\\
\le e^{\varepsilon/2}.
\end{gathered}\]
<p>For the normalizer, apply this reasoning in the reverse direction to every candidate \(u\): \(w_{D'}(u)\le e^{\varepsilon/2}w_D(u)\). Adding over the same public candidates yields \(A_{D'}\le e^{\varepsilon/2}A_D\). Since \(A_D>0\), division bounds the normalizer ratio too.</p>
<p>Multiplication of the two bounds gives \(e^{\varepsilon/2}e^{\varepsilon/2}=e^\varepsilon\). Summing the resulting answer-probability inequalities over an event proves:</p>
<section class="statement"><h2>Theorem 4 · Exponential selection privacy</h2><p>The exponential mechanism is pure \(\varepsilon\)-DP.</p></section>
<p>The factor two in its definition reserves half the exponent for each changing factor. Treating the normalizer as unchanged would miss part of the privacy loss.</p>
''', ['L Theorem 4 and proof, pp. 8–9'], ['The two-factor exponential-mechanism privacy proof'], 'Bound the weight ratio by score sensitivity, sum the reverse weight bound for the normalizer, multiply, and then sum over events.', ['thm-exp'])

card('continuous-candidate-spaces', 'Select a numerical candidate', r'''
<p>The candidate need not be a course name. It could be a threshold \(y\in[0,1]\), with score \(q(y;D)\) measuring its quality. Individual real values then have probability zero, so we normalize a density rather than a list of probabilities.</p>
<p>Using the same weight \(w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)}\), the total weight becomes an area:</p>
\[\begin{gathered}
A_D=\int_0^1 w_D(u)\,du,\\
p_D(y)=w_D(y)/A_D.
\end{gathered}\]
<p>We require \(0<A_D<\infty\) so this division defines a distribution. The fixed public rule measuring candidate regions is the base measure; here it is ordinary interval length.</p>
<p>The privacy proof survives this change. Sensitivity bounds each weight ratio as before. Integrating the reverse weight inequality bounds the ratio of normalizers. Their product bounds the density ratio by \(e^\varepsilon\), and integration over any event proves privacy.</p>
<p>Accuracy needs more care: an isolated best threshold may receive little probability if nearby thresholds score poorly. The next score guarantee counts a finite number of candidates; it does not automatically apply to a continuous candidate space.</p>
''', ['L continuous exponential mechanism, p. 8'], ['Continuous exponential selection with a fixed base measure'], 'Replace sums by integrals under the same public measuring rule, require a finite positive normalizer, and carry the two factor inequalities through integration.')

card('bound-the-chance-of-a-poor-choice', 'Bound a poor choice’s chance', r'''
<p>Return to \(k=|\mathcal Y|\) courses. On a fixed database, the highest score is \(\mathrm{OPT}(D)=\max_y q(y;D)\). If \(Y\) is the selected course, its shortfall is \(R=\mathrm{OPT}(D)-q(Y;D)\).</p>
<p>For \(\varepsilon>0\), call a candidate poor when its score is at least \(a>0\) below the best. Its weight is at most \(e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}\). Meanwhile the normalizer contains a best candidate's weight, so it is at least \(e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}\).</p>
<p>Replacing a probability's numerator by an upper bound and its denominator by a positive lower bound can only increase the ratio. Thus any poor candidate has probability at most</p>
\[\begin{gathered}
\frac{e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}}
{e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}}\\
=e^{-\varepsilon a/(2\Delta)}.
\end{gathered}\]
<p>The optimum cancels when exponents subtract. There are at most \(k\) poor candidates; adding their probabilities consequently gives</p>
\[\Pr[R\ge a]\le k e^{-\varepsilon a/(2\Delta)}.\]
<p>The remaining task is to choose a shortfall \(a\) large enough to make this failure bound acceptable.</p>
''', ['L Theorem 5 proof, p. 9'], ['Exponential selection has a quantitative shortfall bound'], 'Bound each poor weight above and the normalizer below by a best weight; cancel the shared optimum and sum across at most k poor candidates.')

card('solve-for-a-useful-score-gap', 'Choose a score shortfall', r'''
<p>Let \(\beta\in(0,1)\) be the allowed probability of a poor choice. The lecture calls this utility parameter \(\delta\); using \(\beta\) keeps it separate from approximate privacy's allowance. Solving the bound for \(a\) gives</p>
\[\begin{aligned}
k e^{-\varepsilon a/(2\Delta)}&\le\beta,\\
-\varepsilon a/(2\Delta)&\le\ln(\beta/k),\\
a&\ge\frac{2\Delta}{\varepsilon}\ln(k/\beta).
\end{aligned}\]
<p>The second line divides by \(k\) and takes logarithms. The third multiplies by a negative number, reversing the inequality, and uses \(-\ln(\beta/k)=\ln(k/\beta)\).</p>
<section class="statement"><h2>Theorem 5 · Selection quality</h2><p>For the finite-candidate mechanism with \(\varepsilon,\Delta>0\),</p>
\[\Pr\!\left[R\ge\frac{2\Delta}{\varepsilon}\ln\frac k\beta\right]\le\beta.\]</section>
<p>With \(k=1000\), \(\Delta=1\), \(\varepsilon=0.5\), and \(\beta=0.01\), the shortfall threshold is \(4\ln(100000)\approx46.1\) votes. With probability at least \(99\%\), the chosen course scores less than that amount below the best.</p>
<p>The mechanism remains pure \(\varepsilon\)-DP. The extra parameter here describes choice quality, and the factor \(2\Delta\) is required even though one explanatory line in the lecture omits it.</p>
''', ['L Theorem 5 and example, p. 9'], ['Solve the exponential-mechanism utility threshold'], 'Solve the exponential inequality with its sign reversal, retain the factor two and distinguish the failure probability for score quality from privacy.', ['thm-utility'])

section('Build a sparse private histogram')

card('publish-only-stable-bins', 'Publish a sparse histogram', r'''
<p>Endterm Q2(b) returns to a histogram, whose bin \(j\) contains category count \(c_j\). The category domain may be enormous, while \(n\) records occupy at most \(n\) bins. We want to publish a short list of nonzero estimates.</p>
<p>Publishing every occupied category would expose a category supported by just one student: replacing that record makes it disappear. The proposed mechanism therefore suppresses small noisy counts.</p>
<section class="statement"><h2>StableHistogram</h2><p>For \(\varepsilon>0\), \(0<\delta<1\), set</p>
\[\begin{gathered}b=\frac2\varepsilon,\\\tau=1+b\ln(2/\delta).\end{gathered}\]
<p>An empty bin stays zero. For each positive count, independently draw \(Z_j\sim\operatorname{Lap}(0,b)\), with symmetric density \(e^{-|z|/b}/(2b)\), and form \(u_j=c_j+Z_j\). Release</p>
\[\widetilde c_j=\begin{cases}
u_j,&u_j\ge\tau,\\
0,&u_j<\tau.
\end{cases}\]</section>
<p>The released list contains only nonzero pairs \((j,\widetilde c_j)\); omitted categories mean zero. At most \(n\) pairs require processing, even if the domain has \(2^n\) categories. Privacy must now cover both ordinary count changes and the exceptional change between an empty and occupied bin.</p>
''', ['E Q2(b.1–b.3); P Laplace distribution'], ['Sparse histogram mechanism and its two privacy cases'], 'Explain counts, Laplace noise, thresholding and sparse representation; distinguish positive-count neighbors from a bin whose existence changes.')

card('protect-a-bin-that-stays-present', 'A bin stays present', r'''
<p>First compare a bin whose counts \(c,c'\) are positive on both neighboring inputs. A replacement changes that count by at most one. Since both inputs take the noise branch, the unthresholded output densities have the same Laplace form:</p>
\[p_c(y)=\frac1{2b}e^{-|y-c|/b}.\]
<p>The shared factor cancels in their ratio, leaving</p>
\[\frac{p_c(y)}{p_{c'}(y)}
=\exp\!\left(\frac{|y-c'|-|y-c|}{b}\right).\]
<p>Because \(y-c'=(y-c)+(c-c')\), the absolute-value triangle inequality gives \(|y-c'|\le|y-c|+|c-c'|\). Subtraction bounds the exponent's numerator by \(|c-c'|\le1\). With \(b=2/\varepsilon\), therefore, the density ratio is at most \(e^{1/b}=e^{\varepsilon/2}\).</p>
<p>Integrating over an event proves an \(\varepsilon/2\)-DP comparison for the noisy count. Applying the same public threshold rule afterward preserves it by post-processing, answering Q2(b.2).</p>
<p>The argument depends on both counts receiving noise. When one becomes zero, the mechanism instead returns zero deterministically. That branch must be compared directly with the noisy singleton, which is why the threshold was needed.</p>
''', ['E Q2(b.2); P Laplace privacy proof'], ['Positive-count changes cost at most epsilon/2'], 'Cancel density constants, subtract exponents, use the distance inequality and count sensitivity, substitute the noise scale, and apply fixed threshold post-processing.')

card('protect-a-bin-that-can-disappear', 'A bin can disappear', r'''
<p>If a neighboring count becomes zero, its previous value was one. The empty bin always returns zero; the singleton produces a nonzero release only when \(1+Z\ge\tau\).</p>
<p>For Laplace scale \(b\) and \(r\ge0\), the supplied one-sided tail is \(\Pr[Z\ge r]=\tfrac12e^{-r/b}\). Substituting \(\tau-1=b\ln(2/\delta)\) gives survival probability</p>
\[\begin{aligned}
p&=\Pr[Z\ge\tau-1]\\
&=\tfrac12e^{-\ln(2/\delta)}=\delta/4.
\end{aligned}\]
<p>Except on this survival event, both inputs release zero. Hence the probability of any event differs by at most \(p\), in either direction. This proves a \((0,\delta/4)\) comparison, within the exam's looser allowance \((\varepsilon/2,\delta/2)\).</p>
<p>The positive-count case also satisfies that looser bound. A record replacement affects at most two bins, removing a record from one and adding it to another. Independent noises preserve each bound after conditioning on the other bin's output, so basic composition adds their parameters to \((\varepsilon,\delta)\). Unchanged bins have identical independent distributions and contribute no additional loss. This proves Q2(b.3–4) for the entire histogram.</p>
''', ['E Q2(b.3–b.4)'], ['Singleton survival and the full histogram privacy guarantee'], 'Compute the Laplace tail at the threshold, bound all-event differences by disagreement probability, and compose the two changed-bin comparisons.')

card('account-for-deleted-counts', 'Account for suppressed counts', r'''
<p>Suppressing a bin can discard a genuine positive count, so bounding the noise alone does not establish accuracy. Suppose every drawn noise satisfies \(|Z_j|\le r\).</p>
<p>A retained count has error \(|Z_j|\le r\). A suppressed bin satisfies \(c_j+Z_j<\tau\), which rearranges to</p>
\[\begin{gathered}
c_j<\tau-Z_j\\
\le\tau+|Z_j|\le\tau+r.
\end{gathered}\]
<p>Its estimate is zero, so its error is the entire count \(c_j\), bounded by \(\tau+r\). Empty bins remain exact. This gives one error bound for every bin whenever the noises lie within \(r\).</p>
''' + LABS['histogram'] + r'''
<p>Crossing the threshold changes the error from noise magnitude to the original count. For this reason, zero-mean noise alone cannot establish unbiasedness after suppression. We will assign a probability to the absolute-error bound instead.</p>
''', ['E Q2(b.5)'], ['Accuracy includes retained, empty and suppressed bins'], 'Split by the algorithm branches, rearrange the deletion inequality and bound negative noise by its absolute magnitude before taking a uniform bound.')

card('make-all-noises-small-together', 'Bound every bin’s error', r'''
<p>Only occupied bins receive noise, so at most \(n\) draws can spoil the accuracy condition. The Laplace tail \(\Pr[|Z_j|>r]=e^{-r/b}\) and the union bound give</p>
\[\begin{gathered}\Pr[\text{some }|Z_j|>r]\\\le ne^{-r/b}.\end{gathered}\]
<p>Choosing \(r=b\ln(n/\beta)\) makes this upper bound \(\beta\). Every count then has error at most \(\tau+r\) with probability at least \(1-\beta\).</p>
<p>For Q2(b.5), take \(\beta=1/n\), \(n\ge2\), \(\delta\le1/n\), and \(\varepsilon\le\ln(2/\delta)\). Writing \(B=\ln(2/\delta)/\varepsilon\), the radius and threshold satisfy</p>
\[\begin{gathered}
r=\frac4\varepsilon\ln n\le4B,\\
\tau=1+2B\le3B.
\end{gathered}\]
<p>The first inequality uses \(\ln n\le\ln(2/\delta)\); the second uses \(B\ge1\), supplied by the restriction on \(\varepsilon\). Adding them gives</p>
\[\max_j|\widetilde c_j-c_j|
\le\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>with probability at least \(1-1/n\). Empty categories contribute neither a noise draw nor an error, which is why the bound does not grow with the full category domain.</p>
''', ['E Q2(b.5)'], ['Derive the simultaneous histogram error and constant seven'], 'Apply a union bound to at most n noises, solve for r, and use each exam parameter condition explicitly to bound r by 4B and threshold by 3B.')

section('Apply the histogram to private learning')

card('make-a-stable-learner-private', 'Privatize a stable learner', r'''
<p>Endterm Q2(d) uses the histogram to privatize a learner \(A\), an algorithm that converts training records into a prediction rule, or hypothesis. A population distribution \(\mathcal P\) assigns probabilities to possible records.</p>
<p>The learner is deterministic once its training data are fixed. The problem assumes it is super-stable: one fixed hypothesis \(h^\ast\) is returned with probability at least \(3/4\) when its training block contains \(m\) independent samples from \(\mathcal P\). Randomness comes from sampled records; the same \(h^\ast\) works across blocks.</p>
<p>Partition \(n=tm\) records into \(t\) fixed disjoint blocks \(S_j\), each of size \(m\). Train \(h_j=A(S_j)\), treat these hypotheses as category labels, and run StableHistogram on their \(t\)-element list. Publish the label with largest noisy count, using public rules for ties or an entirely suppressed histogram.</p>
<p>A replacement in the original database affects only one block and therefore at most one hypothesis. The two label lists are neighboring histogram inputs, so its \((\varepsilon,\delta)\) guarantee applies. Selecting the winner is post-processing. This proves Q2(d.1); the super-stability assumption will make the private choice accurate.</p>
''', ['E Q2(d.1–d.2)'], ['Fixed-block privacy transfer for the super-stable learner'], 'Define the population, deterministic learner and fixed hypothesis, then map one raw-record replacement to at most one histogram-label replacement and apply post-processing.')

card('count-independent-block-votes', 'Establish the winning lead', r'''
<p>Now assume all original records are independent population samples. The fixed disjoint training blocks are then independent; deterministic training preserves that independence between their returned rules.</p>
<p>For each block, let \(I_j=1\) if its rule equals \(h^\ast\), otherwise zero. This indicator's expectation equals its chance of being one, at least \(3/4\). Thus the number of votes \(C=\sum_{j=1}^t I_j\) has mean \(\mathbb E[C]\ge0.75t\), since expectations add.</p>
<p>The supplied Hoeffding bound says that a sum of \(t\) independent variables in \([0,1]\) falls at least \(at\) below its mean with probability at most \(e^{-2ta^2}\), for \(a>0\). If \(C<0.7t\), the downward change is at least \(0.05t\). Substituting gives</p>
\[\begin{gathered}\Pr[C<0.7t]\le e^{-2t(0.05)^2}\\=e^{-t/200}.\end{gathered}\]
<p>Outside this event, the desired rule has at least \(0.7t\) votes. Every other rule together has at most \(0.3t\), so each individual competitor also has at most that many. The private histogram can perturb both counts; its error must be small enough to preserve this lead.</p>
''', ['E Q2(d.2); P Hoeffding bound'], ['Concentrate the number of blocks returning the stable hypothesis'], 'Compute indicator expectations, add them, verify independent bounded variables and substitute a downward mean gap of .05t into the stated Hoeffding theorem.')

card('preserve-the-winning-gap', 'Preserve the lead privately', r'''
<p>The original database has \(n=tm\) records, but the histogram receives \(t\) labels. Since \(t\le n\), the exam assumption \(\delta\le1/n\) also implies \(\delta\le1/t\). Apply the histogram theorem at size \(t\ge2\), retaining \(\varepsilon\le\ln(2/\delta)\).</p>
<p>With failure probability at most \(1/t\), every count error, including suppressed counts, is bounded by \(\eta=7\ln(2/\delta)/\varepsilon\). On the good vote event, the desired rule's estimate is at least \(0.7t-\eta\), while every competitor's is at most \(0.3t+\eta\). A strict win requires</p>
\[\begin{gathered}
0.7t-\eta>0.3t+\eta,\\
0.4t>2\eta,\qquad t>5\eta.
\end{gathered}\]
<p>Moving the competing count and both error terms gives the second line. Also, choosing \(t\ge200\ln n\) makes the vote failure \(e^{-t/200}\le1/n\).</p>
<p>If the available \(t=n/m\) meets both conditions, the union bound gives success probability at least \(1-1/n-1/t\). Thus a sufficient target is \(t>\max\{200\ln n,5\eta\}\). Up to constant and logarithmic factors, this has the requested dependence \(\widetilde O(\ln(1/\delta)/\varepsilon)\), with feasibility determined by the available blocks.</p>
''', ['E Q2(d.2), complete winning-gap calculation'], ['The noisy histogram preserves the stable winner under explicit block conditions'], 'Retain the source n=tm and explicitly substitute t for the histogram theorem’s input size; cover suppressed counts, solve the strict gap inequality and combine the vote and histogram failure probabilities.')


ALIASES = {'why-relax': 'allow-a-small-excess',
 'approx-definition': 'allow-a-small-excess',
 'small-delta': 'a-random-record-can-leak',
 'all-events': 'one-event-one-allowance',
 'basic-properties': 'reuse-and-compose-carefully',
 'privacy-loss': 'sample-before-taking-the-log',
 'loss-distribution': 'sample-before-taking-the-log',
 'loss-tail-proof': 'a-tail-bound-proves-events',
 'gaussian-tails': 'expand-the-gaussian-log-ratio',
 'two-norms': 'measure-the-whole-change',
 'many-counts': 'why-many-queries-benefit',
 'gaussian-density': 'read-a-bell-density',
 'gaussian-mechanism': 'state-the-calibration-precisely',
 'gaussian-loss-algebra': 'expand-the-gaussian-log-ratio',
 'gaussian-loss-distribution': 'keep-the-positive-mean',
 'gaussian-tail': 'turn-a-gaussian-tail-into-privacy',
 'rigorous-mean': 'prove-a-conservative-scale',
 'gaussian-accuracy': 'translate-noise-into-accuracy',
 'advanced-theorem': 'use-the-advanced-theorem',
 'composition-intuition': 'why-transcript-losses-add',
 'composition-budget': 'compare-two-privacy-budgets',
 'sparse-histogram': 'publish-only-stable-bins',
 'stable-algorithm': 'publish-only-stable-bins',
 'stable-cases': 'protect-a-bin-that-stays-present',
 'stable-proof': 'protect-a-bin-that-can-disappear',
 'stable-accuracy': 'make-all-noises-small-together',
 'selection-problem': 'choose-an-object-by-its-score',
 'exponential-mechanism': 'normalize-exponential-weights',
 'exponential-proof': 'bound-both-changing-factors',
 'exponential-utility': 'solve-for-a-useful-score-gap',
 'the-new-guarantee': 'allow-a-small-excess',
 'what-delta-pays': 'allow-a-small-excess',
 'one-budget-per-event': 'one-event-one-allowance',
 'delta-and-records': 'a-random-record-can-leak',
 'reuse-or-requery': 'reuse-and-compose-carefully',
 'sample-then-measure': 'sample-before-taking-the-log',
 'tails-prove-privacy': 'a-tail-bound-proves-events',
 'not-a-failure-switch': 'a-tail-bound-proves-events',
 'measure-a-vector-change': 'measure-the-whole-change',
 'read-a-gaussian': 'read-a-bell-density',
 'the-gaussian-mechanism': 'state-the-calibration-precisely',
 'derive-gaussian-loss': 'expand-the-gaussian-log-ratio',
 'use-the-gaussian-tail': 'turn-a-gaussian-tail-into-privacy',
 'many-counting-queries': 'why-many-queries-benefit',
 'losses-add': 'why-transcript-losses-add',
 'advanced-composition': 'use-the-advanced-theorem',
 'read-the-two-terms': 'compare-two-privacy-budgets',
 'select-a-course': 'choose-an-object-by-its-score',
 'exponential-weights': 'normalize-exponential-weights',
 'two-factors-in-the-proof': 'bound-both-changing-factors',
 'select-near-the-best': 'bound-the-chance-of-a-poor-choice',
 'why-selection-needs-log-k': 'solve-for-a-useful-score-gap',
 'sparse-histogram-problem': 'publish-only-stable-bins',
 'stable-histogram-rule': 'publish-only-stable-bins',
 'stable-histogram-privacy': 'protect-a-bin-that-can-disappear',
 'noise-and-deletion': 'account-for-deleted-counts',
 'histogram-error-bound': 'make-all-noises-small-together',
 'private-learning-from-blocks': 'make-a-stable-learner-private',
 'winning-gap': 'preserve-the-winning-gap'}
