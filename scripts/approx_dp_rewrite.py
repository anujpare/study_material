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

SOURCE_INTRO = r'''<p>This connected chapter covers all thirteen boxed definitions and results in lectures 26–28. Its final eight cards apply the same proof tools to the actual endterm’s stable histogram and stable learner. Both earlier approximate-DP routes now lead here.</p>'''
SOURCE_CONTEXT = r'''<p>Each claim is either derived in visible steps or introduced as a named result with its assumptions. The source issue notes distinguish corrected transcription, deliberate scope choices, and an elementary conservative proof from the sharper supplied Gaussian theorem. Interactive figures evaluate the displayed formulas; they do not estimate privacy by sampling.</p><p>The selection chapter teaches finite public candidates first and then continuous candidates: integrate the weights instead of summing them, using one fixed public rule for measuring candidate regions, such as ordinary length. This rule is called the base measure. The integrated weight must be finite and positive; the same weight and normalizer inequalities can then be integrated over events. The displayed utility theorem uses a finite candidate count.</p>'''


LABS = {'events': '<div class="adpr-lab" data-course-lab="events">\n'
           '<table><thead><tr><th>Answer</th><th>\\(P\\)</th><th>\\(Q\\)</th></tr></thead><tbody>\n'
           '<tr><td>\\(a\\)</td><td>\\(0.3\\)</td><td>\\(0.2\\)</td></tr><tr><td>\\(b\\)</td><td>\\(0.3\\)</td><td>\\(0.2\\)</td></tr><tr><td>\\(c\\)</td><td>\\(0.2\\)</td><td>\\(0.3\\)</td></tr><tr><td>\\(d\\)</td><td>\\(0.2\\)</td><td>\\(0.3\\)</td></tr></tbody></table>\n'
           '<p>Choose \\(S\\). With \\(\\varepsilon=0\\), test both directions using '
           '\\(|P(S)-Q(S)|\\le0.1\\).</p><div class="adpr-choices"><label><input type="checkbox" '
           'data-param="a" value="0" checked>\\(a\\)</label><label><input type="checkbox" data-param="b" '
           'value="1">\\(b\\)</label><label><input type="checkbox" data-param="c" '
           'value="2">\\(c\\)</label><label><input type="checkbox" data-param="d" '
           'value="3">\\(d\\)</label></div>\n'
           '<p class="adpr-readout">\\(P(S)=\\) <output data-value="p">0.30</output>; \\(Q(S)=\\) <output '
           'data-value="q">0.20</output>.<br>\\(P(S)-Q(S)=\\) <output data-value="gap">0.10</output>.</p><p '
           'data-value="verdict">Both directions meet the proposed bound.</p></div>',
 'loss': '<div class="adpr-lab" data-course-lab="loss"><p>Here \\(P(1)=3/4\\) and \\(Q(1)=1/4\\). Inspect '
         'each possible sampled answer.</p><div class="adpr-buttons"><button type="button" '
         'data-param="answer" data-answer="1" aria-pressed="true">\\(Y=1\\)</button><button type="button" '
         'data-param="answer" data-answer="0" aria-pressed="false">\\(Y=0\\)</button></div><p>Under \\(P\\), '
         'this answer has probability <output data-value="mass">0.75</output>; its ratio is <output '
         'data-value="ratio">3.000</output> and its log-ratio is <output '
         'data-value="loss">1.099</output>.</p></div>',
 'gaussian-loss': '<div class="adpr-lab" data-course-lab="gaussian-loss"><label>Relative change '
                  '\\(s=h/\\sigma\\): <output data-value="s">0.50</output><input type="range" min="0.1" '
                  'max="2" step="0.05" value="0.5" data-param="s"></label><label>Possible draw \\(G\\): '
                  '<output data-value="g">0.0</output><input type="range" min="-4" max="4" step="0.1" '
                  'value="0" data-param="g"></label><p>\\(m=\\) <output data-value="mean">0.125</output>; '
                  '\\(L=m-sG=\\) <output data-value="loss">0.125</output>.</p></div>',
 'composition': '<div class="adpr-lab" data-course-lab="composition"><label>Releases \\(k\\): <output '
                'data-value="k">100</output><input type="range" min="1" max="500" step="1" value="100" '
                'data-param="k"></label><label>Per-release \\(\\varepsilon\\): <output '
                'data-value="epsilon">0.020</output><input type="range" min="0.005" max="0.10" step="0.005" '
                'value="0.02" data-param="epsilon"></label><p>With the same fixed '
                '\\(\\delta,\\delta^{\\prime}\\), basic \\(\\varepsilon_{\\mathrm{basic}}=\\) <output '
                'data-value="basic">2.000</output>, advanced \\(\\widetilde\\varepsilon=\\) <output '
                'data-value="advanced">0.980</output>.<br>Advanced \\(\\widetilde\\delta=\\) <output '
                'data-value="delta">0.0000200</output>.</p></div>',
 'weights': '<div class="adpr-lab" data-course-lab="weights"><label>Privacy parameter \\(\\varepsilon\\): '
            '<output data-value="epsilon">0.20</output><input type="range" min="0" max="1" step="0.02" '
            'value="0.2" data-param="epsilon"></label><p>For \\(\\Delta=1\\), compare three course '
            'scores.</p><div class="adpr-prob"><span>\\(q(a;D)=40\\)</span><output '
            'data-value="a">57.4%</output><div class="adpr-track"><div data-bar="a"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(b;D)=35\\)</span><output data-value="b">34.8%</output><div '
            'class="adpr-track"><div data-bar="b"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(c;D)=20\\)</span><output data-value="c">7.8%</output><div '
            'class="adpr-track"><div data-bar="c"></div></div></div></div>',
 'histogram': '<div class="adpr-lab" data-course-lab="histogram"><p>Inspect a possible noise realization '
              'with \\(\\varepsilon=1\\), \\(\\delta=0.01\\), and \\(\\tau\\approx11.60\\).</p><label>True '
              'count \\(c\\): <output data-value="count">20</output><input type="range" min="1" max="30" '
              'step="1" value="20" data-param="count"></label><label>Chosen noise \\(z\\): <output '
              'data-value="noise">-5</output><input type="range" min="-20" max="20" step="1" value="-5" '
              'data-param="noise"></label><p>\\(c+z=\\) <output data-value="raw">15.00</output>; '
              '\\(\\widetilde c=\\) <output data-value="release">15.00</output>; \\(|\\widetilde c-c|=\\) '
              '<output data-value="error">5.00</output>.</p></div>',
 'gaussian-figure': '<figure class="adpr-figure"><svg viewBox="0 0 300 92" role="img" aria-label="Symmetric '
                    'Gaussian density centered at its mean"><path class="adpr-axis" d="M10 80H290 M150 '
                    '80V8"/><path class="adpr-curve" d="M10.0 79.85 L14.0 79.78 L18.0 79.70 L22.0 79.58 '
                    'L26.0 79.43 L30.0 79.22 L34.0 78.96 L38.0 78.61 L42.0 78.17 L46.0 77.62 L50.0 76.92 '
                    'L54.0 76.07 L58.0 75.03 L62.0 73.78 L66.0 72.28 L70.0 70.53 L74.0 68.49 L78.0 66.15 '
                    'L82.0 63.50 L86.0 60.54 L90.0 57.27 L94.0 53.73 L98.0 49.93 L102.0 45.93 L106.0 41.77 '
                    'L110.0 37.54 L114.0 33.31 L118.0 29.17 L122.0 25.21 L126.0 21.53 L130.0 18.23 L134.0 '
                    '15.38 L138.0 13.08 L142.0 11.39 L146.0 10.35 L150.0 10.00 L154.0 10.35 L158.0 11.39 '
                    'L162.0 13.08 L166.0 15.38 L170.0 18.23 L174.0 21.53 L178.0 25.21 L182.0 29.17 L186.0 '
                    '33.31 L190.0 37.54 L194.0 41.77 L198.0 45.93 L202.0 49.93 L206.0 53.73 L210.0 57.27 '
                    'L214.0 60.54 L218.0 63.50 L222.0 66.15 L226.0 68.49 L230.0 70.53 L234.0 72.28 L238.0 '
                    '73.78 L242.0 75.03 L246.0 76.07 L250.0 76.92 L254.0 77.62 L258.0 78.17 L262.0 78.61 '
                    'L266.0 78.96 L270.0 79.22 L274.0 79.43 L278.0 79.58 L282.0 79.70 L286.0 79.78 L290.0 '
                    '79.85"/></svg><figcaption>The standard Gaussian has \\(\\mu=0\\) and \\(\\sigma=1\\). Areas beneath the curve give probabilities.</figcaption></figure>'}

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

card('compare-randomized-answers', 'What changes when one person changes?', r'''
<p>A university wants to publish a statistic while limiting what one student's record reveals. Write \(D=(x_1,\ldots,x_n)\) for its \(n\) records. A <strong>mechanism</strong> \(M\) is the algorithm producing the answer.</p>
<p>The algorithm is <strong>randomized</strong>: it draws random values during its calculation, such as a noise value added to a count. Even with \(D\) held fixed, repeated runs can give different answers. The possible answers and their probabilities form its <strong>output distribution</strong>.</p>
<p>Compare \(D\) with \(D^{\prime}\), obtained by replacing one record. Write \(D\sim D^{\prime}\) for this relationship. An <strong>event</strong> \(S\) is a set of answers, such as “the published count is at least ten”. Write \(P(S)\) and \(Q(S)\) for its probabilities under the two databases. Pure differential privacy requires</p>
\[P(S)\le e^\varepsilon Q(S).\]
<p>The symbol \(\Pr\) means probability. The constant \(e\approx2.718\) is the base of the exponential; \(e^\varepsilon\) is the permitted multiplicative factor. This inequality must hold for every neighboring pair and every event, including after exchanging the two databases. Smaller \(\varepsilon\) requires closer probabilities. We next relax this comparison.</p>
''', ['L pp. 1–2; pure-DP recap'], ['Fixed inputs and randomized outputs', 'Events and pure differential privacy'], 'Fix each database and vary only the algorithm’s random draws; compare the probability of the same event in the two runs.')

card('allow-a-small-excess', 'Allow a small additive difference', r'''
<p>Pure DP has a strict consequence: if an event has probability zero under one neighboring database, it must have probability zero under the other. Multiplying zero by any finite factor still gives zero. Approximate DP allows a small additive difference.</p>
<section class="statement"><h2>Definition 1 · Approximate DP</h2><p>Let \(\mathcal X\) be the set of possible records and \(\mathcal Y\) the set of possible answers. The notation \(M:\mathcal X^n\to\mathcal Y\) describes a randomized algorithm taking \(n\) records and returning an answer. It is \((\varepsilon,\delta)\)-DP if, for every \(D\sim D^{\prime}\) and event \(S\subseteq\mathcal Y\),</p>
\[\begin{gathered}\Pr[M(D)\in S]\\\le e^\varepsilon\Pr[M(D^{\prime})\in S]+\delta.\end{gathered}\]
<p>Here \(\varepsilon\ge0\) and \(0\le\delta<1\). For real-valued answers, events must be measurable: their probabilities must be defined, as they are for intervals and their ordinary combinations.</p></section>
<p>If the neighboring probability is zero, the first probability may now be as large as \(\delta\). For example, \(\delta=0.001\) permits a difference of one tenth of a percentage point in that case. The definition also applies in the reverse direction. Setting \(\delta=0\) recovers pure DP; increasing either parameter weakens the requirement.</p>
''', ['L Definition 1, p. 2'], ['Approximate-DP definition', 'Meaning of epsilon and delta'], 'Substitute a zero event probability, reverse the ordered neighboring pair, and set delta to zero to interpret the full quantified inequality.', ['def-approx'])

card('one-event-one-allowance', 'One allowance covers the entire event', r'''
<p>With an additive allowance, checking answers one at a time is insufficient. Let \(P\) describe output probabilities under \(D\), and \(Q\) those under \(D^{\prime}\). Consider \(\varepsilon=0\), so \(e^\varepsilon=1\), and \(\delta=0.1\).</p>
''' + LABS['events'] + r'''
<p>A <strong>singleton event</strong> contains just one answer. Each singleton here has probability difference \(0.1\), so it passes. But \(S=\{a,b\}\) contains two answers. Their probabilities add: \(P(S)=0.3+0.3=0.6\), while \(Q(S)=0.2+0.2=0.4\). The difference \(0.2\) exceeds \(\delta\).</p>
<p>Adding separate singleton bounds would add \(\delta\) twice. Only one allowance applies to the whole event, so the proof must control their combined probability.</p>
''', ['L pp. 2–3'], ['Why singleton checks do not prove approximate DP'], 'Explicitly add the two selected output probabilities and compare their difference with the single allowed delta.')

card('a-random-record-can-leak', 'A small allowance can permit direct disclosure', r'''
<p><strong>HW8 Q2(a)</strong> asks for a \((0,\delta)\)-DP mechanism that reveals a record with constant probability when \(\delta\ge1/(2n)\). Choose \(J\) uniformly from \(\{1,\ldots,n\}\): each index has probability \(1/n\). Independently, with probability \(1/2\), publish \(x_J\); otherwise publish an empty symbol \(\bot\).</p>
<p>Suppose the databases differ at position \(j\). For the proof, give both runs the same random index and release decision. Each run separately still follows the mechanism; actual runs need not share draws. Answers can differ only if \(J=j\) <em>and</em> release is chosen, with probability \((1/n)(1/2)=1/(2n)\).</p>
<p>For any event \(S\), membership can differ only when the answers differ. Thus its probabilities \(P(S),Q(S)\) satisfy, in either direction,</p>
\[P(S)\le Q(S)+\frac1{2n}.\]
<p>Yet some actual record is disclosed with probability \(1/2\). A particular fixed position is selected and disclosed with probability \(1/(2n)\), not \(1/2\). This motivates \(\delta=o(1/n)\): \(n\delta\) should tend to zero as \(n\) grows. For example, \(\delta=1/n^2\) has that property.</p>
''', ['W8 Q2(a), exact construction; L p. 2'], ['Random-record disclosure and the population scale'], 'Give both analytical runs common draws while preserving each marginal mechanism; bound event disagreement by the probability of choosing and releasing the changed position. Distinguish any disclosed record from a fixed target.')

card('additive-privacy-has-a-utility-limit', 'Purely additive privacy also limits accuracy', r'''
<p><strong>HW8 Q2(b)</strong> considers the other side: if \(\varepsilon=0\) and \(\delta<1/(2n)\), can a mechanism accurately estimate every binary database's mean?</p>
<p>A binary database's mean is its fraction of ones. Let \(D_j\) have ones in its first \(j\) positions and zeros elsewhere. Consecutive databases are neighbors. For one event \(S\), write \(P_j(S)=\Pr[M(D_j)\in S]\). Consecutive probabilities differ by at most \(\delta\). Adding these differences cancels the intermediate probabilities, giving</p>
\[\begin{gathered}|P_0(S)-P_n(S)|\le n\delta,\\ n\delta<\frac12.\end{gathered}\]
<p>The true means at the endpoints are zero and one. Choose \(S=\{y:|y|<1/4\}\), answers within \(1/4\) of zero. If \(D_0\) produces \(S\) with probability less than \(3/4\), it has error at least \(1/4\) with probability greater than \(1/4\).</p>
<p>Otherwise \(\Pr[M(D_0)\in S]\ge3/4\). The displayed bound forces \(\Pr[M(D_n)\in S]>1/4\). Every such answer is more than \(3/4\) from the true mean one. Thus at least one endpoint has a constant error with constant probability. This proves the requested \(\Omega(1)\) error statement: the error does not shrink to zero as the database grows.</p>
''', ['W8 Q2(b)'], ['Additive group comparison implies an accuracy obstruction'], 'Chain the n neighboring event bounds; split on the zero-database success probability and use separated intervals at the two endpoint means.')

section('Measure evidence in an answer')

card('probabilities-densities-and-logarithms', 'Read probabilities, densities and logarithms', r'''
<p>For a discrete answer \(y\), let \(p_D(y)=\Pr[M(D)=y]\). Adding these probabilities over an event gives its probability. For continuously distributed answers, a single exact number has probability zero; probabilities instead come from areas under a <strong>density</strong> curve.</p>
<p>For example, the density of a uniform number on \([0,2]\) is \(1/2\) throughout that interval. The probability of landing between \(0.5\) and \(1\) is rectangle width \(0.5\) times height \(1/2\), namely \(1/4\). The notation \(\int_a^b p_D(y)\,dy\) means the area under the density between \(a\) and \(b\). A density value itself is not a probability.</p>
<p>We will compare densities or discrete probabilities by a ratio, then take its <strong>natural logarithm</strong>. For \(r>0\), \(\ln r\) is the exponent that gives \(r\) when applied to \(e\):</p>
\[e^{\ln r}=r,\qquad \ln(e^a)=a.\]
<p>Exponent rules give \(\ln(ab)=\ln a+\ln b\) and \(\ln(a/b)=\ln a-\ln b\). Both exponential and logarithm are increasing, so taking either preserves inequalities. In particular, a ratio exceeds \(e^\varepsilon\) exactly when its logarithm exceeds \(\varepsilon\).</p>
''', ['L privacy-loss and Gaussian prerequisites, pp. 3–4'], ['Densities and logarithms used by privacy loss'], 'Use a uniform-density rectangle to explain integration, and read the logarithm as the inverse of exponentiation before using its product and ratio rules.')

card('sample-before-taking-the-log', 'First draw an answer, then measure its evidence', r'''
<p>Fix an ordered neighboring pair \(D,D^{\prime}\). At an output \(y\), compare its probability or density under the two databases. The logarithm of their ratio is the <strong>privacy loss</strong>.</p>
<section class="statement"><h2>Definition 2 · Privacy loss</h2><p>The lecture writes this function as</p>
\[L_{M(D)\Vert M(D^{\prime})}(y)=\ln\frac{p_D(y)}{p_{D^{\prime}}(y)}.\]
<p>With the pair fixed, we shorten it to \(\ell(y)\). Draw \(Y\sim M(D)\), then set \(L=\ell(Y)\). The lowercase input \(y\) is a particular answer; the sampled answer \(Y\) makes \(L\) random.</p></section>
''' + LABS['loss'] + r'''
<p>Thus \(\ell(1)=\ln3\) and \(\ell(0)=-\ln3\); \(L\) takes these values with probabilities \(3/4\) and \(1/4\). Reversing the databases changes both the ratio and the distribution drawing the answer.</p>
<p>For a discrete answer, a positive numerator and zero denominator mean infinite loss: the answer is impossible under the neighbor. Zero-probability answers under the sampling distribution are never drawn.</p>
''', ['L Definition 2, p. 3; E Q1(c)'], ['Ordered privacy-loss random variable'], 'State the original indexed function and define ell(y) only for the fixed ordered pair; evaluate that function at a sampled Y to obtain L, then calculate both values and their probabilities.', ['def-loss'])

card('a-tail-bound-proves-events', 'Turn a bound on large losses into privacy', r'''
<p>Suppose \(\Pr[L>\varepsilon]\le\delta\) for every ordered neighboring pair. Recall that \(L=\ell(Y)\) for \(Y\sim M(D)\). For each pair, let \(B=\{y:\ell(y)>\varepsilon\}\) and let \(G\) contain the remaining answers. The assumed tail bound says \(P(B)\le\delta\).</p>
<p>For \(y\in G\), exponentiating the loss bound gives \(p_D(y)\le e^\varepsilon p_{D^{\prime}}(y)\). Consider any event \(S\). Its part in \(G\), written \(S\cap G\), and its part in \(B\) are disjoint and together form \(S\). Their probabilities therefore add.</p>
\[\begin{gathered}
P(S)\\
=P(S\cap G)+P(S\cap B)\\
\le e^\varepsilon Q(S\cap G)+\delta\\
\le e^\varepsilon Q(S)+\delta.
\end{gathered}\]
<p>Here \(P\) and \(Q\) are probabilities under the two databases. The first bound adds the pointwise inequality over \(S\cap G\), or integrates it for densities, and uses \(P(B)\le\delta\). The second uses that a subset cannot have greater probability than its containing set. This proves the full approximate-DP inequality.</p>
<p>A bound on \(\Pr[|L|>\varepsilon]\) also suffices: every loss above \(\varepsilon\) has absolute value above \(\varepsilon\). A probability of exceeding a threshold is called a <strong>tail probability</strong>.</p>
''', ['L p. 3, sufficient tail criterion'], ['A loss-tail bound proves every event inequality'], 'Partition S into disjoint good and bad outputs, sum the likelihood bound on the good portion and charge at most delta for the bad portion.')

card('excess-is-not-a-failure-flag', 'The definition bounds excess probability', r'''
<p>The tail argument is a <strong>sufficient condition</strong>: when it holds, privacy follows. It is not a <strong>necessary condition</strong>: some private comparisons do not satisfy that tail bound.</p>
<p>For two possible answers, take \(P=(0.6,0.4)\) and \(Q=(0.5,0.5)\). The first entries are the probabilities of answer one; the second entries are those of answer zero. The only events are empty, each single answer, and both answers. Their probability differences are respectively \(0\), \(0.1\), \(0.1\), and \(0\). Thus this pair satisfies the \((0,0.1)\)-DP comparison.</p>
<p>Nevertheless, the value \(\ell(1)=\ln(0.6/0.5)\) is positive. Under \(P\), that answer occurs with probability \(0.6\), so the random loss satisfies</p>
\[\Pr_P[L>0]=0.6>0.1.\]
<p>The definition counts the <em>excess</em> \(0.6-0.5=0.1\), whereas the sufficient test counts the whole \(0.6\) probability of that answer. This is why \(\delta\) should not be described as a universal switch that labels a run “private” or “failed”. The event inequality is the guarantee; the large-loss argument is one way to establish it.</p>
''', ['L p. 3, non-equivalence qualification'], ['The tail criterion is sufficient but not necessary'], 'Enumerate all four events on a two-answer space and compute the positive-loss mass separately from the excess event probability.')

section('Construct and analyze Gaussian noise')

card('measure-the-whole-change', 'Measure a change in several answers together', r'''
<p>Suppose we publish \(k\) statistics together. A <strong>vector</strong> is a list of numbers; its <strong>coordinates</strong> are the entries. Write \(\mathbf f(D)=(f_1(D),\ldots,f_k(D))\) for the answers and \(\mathbf v=\mathbf f(D)-\mathbf f(D^{\prime})\) for their coordinate-by-coordinate changes.</p>
<section class="statement"><h2>Definition 3 · Euclidean sensitivity</h2>
\[\begin{gathered}\|\mathbf v\|_2=\sqrt{v_1^2+\cdots+v_k^2},\\
\Delta_2=\max_{D\sim D^{\prime}}\|\mathbf v\|_2.
\end{gathered}\]
<p>The norm \(\|\mathbf v\|_2\) is the length obtained by squaring the changes, adding them, and taking a square root. Sensitivity is the largest such length over allowed neighboring databases.</p></section>
<p>For two changes \((3,4)\), the length is \(\sqrt{9+16}=5\), following the familiar right-triangle formula. Now let each statistic be a fraction of students satisfying some condition. One replacement changes each count by at most one, so \(|v_j|\le1/n\). Therefore,</p>
\[\Delta_2\le\sqrt{k/n^2}=\frac{\sqrt{k}}n.\]
<p>This is an upper bound: some query families cannot experience the largest coordinate changes simultaneously. We use a bound valid for the actual queries when choosing noise.</p>
''', ['L Definition 3, pp. 3–4'], ['Vector length and Euclidean sensitivity'], 'Interpret coordinates numerically, bound each squared coordinate change by 1/n², add k bounds and take the nonnegative square root.', ['def-l2'])

card('compare-vector-lengths', 'Compare two ways to measure change', r'''
<p>Gaussian calibration uses Euclidean length; Laplace uses the sum of absolute coordinates, \(\|\mathbf v\|_1=\sum_j|v_j|\). For \(k\) coordinates,</p>
\[\|\mathbf v\|_2\le\|\mathbf v\|_1\le\sqrt{k}\|\mathbf v\|_2.\]
<p>Set \(a_j=|v_j|\ge0\). Expanding \((\sum_j a_j)^2\) gives \(\sum_j a_j^2\) plus nonnegative cross terms \(2a_i a_j\). Taking square roots proves the first inequality.</p>
<p>For the second, sum \((a_i-a_j)^2\) over \(i<j\), counting each distinct pair once. Every \(a_j^2\) appears \(k-1\) times; every pair contributes \(-2a_i a_j\). Expanding \(k\sum_j a_j^2-(\sum_j a_j)^2\) produces exactly those terms. Since each squared difference is nonnegative,</p>
\[\begin{gathered}
0\le\sum_{i<j}(a_i-a_j)^2\\
=k\sum_j a_j^2-\left(\sum_j a_j\right)^2.
\end{gathered}\]
<p>Move the final square to the left and take square roots. Maximizing both inequalities over neighbors gives \(\Delta_2\le\Delta_1\le\sqrt{k}\Delta_2\), where \(\Delta_1\) is the largest one-norm change.</p>
<p>Equal changes \(1/n\) give lengths \(\sqrt{k}/n\) and \(k/n\). With only one changed coordinate, the lengths agree.</p>
''', ['L norm comparison, p. 4'], ['The relation between one-norm and Euclidean sensitivity'], 'Expand the square of a sum; count each square in k-1 distinct pairs and each negative cross term once, identify the resulting difference of squares, then maximize pairwise inequalities.')

card('read-a-bell-density', 'Read a Gaussian distribution as random noise', r'''
<p>A <strong>Gaussian distribution</strong> has a bell-shaped density. Its mean \(\mu\) is the probability-weighted average; its standard deviation \(\sigma>0\) controls spread. Write \(Z\sim\mathcal N(\mu,\sigma^2)\) for a draw from it.</p>
<section class="statement"><h2>Definition 4 · Gaussian distribution</h2>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right).\]
<p>Here \(z\) is a possible value, \(\exp(a)=e^a\), and \(\pi\) is the circle constant. The leading factor makes the total area one.</p></section>
''' + LABS['gaussian-figure'] + r'''
<p>The notation \(\mathbb E\) means expectation, or probability-weighted average. The mean is \(\mathbb E[Z]=\mu\). The <strong>variance</strong> measures average squared distance from it:</p>
\[\mathbb E[(Z-\mu)^2]=\sigma^2.\]
<p>Standard deviation is the square root of variance and has the same units as \(Z\). Increasing it spreads the density out. Probabilities are areas: equally wide intervals receive more probability near the center. In \(\mathcal N(\mu,\sigma^2)\), the second parameter is variance.</p>
''', ['L Definition 4, p. 4'], ['Gaussian density, expectation, variance and standard deviation'], 'Interpret center and spread through weighted average and squared deviation; distinguish the density from interval probability and variance from its square root.', ['def-gaussian'])

card('gaussian-scaling-and-sums', 'How shifting and scaling change noise', r'''
<p>Let \(G\sim\mathcal N(0,1)\), with mean zero and variance one. For \(Z=\mu+\sigma G\), averaging distributes over addition and constant multiplication:</p>
\[\mathbb E[Z]=\mu+\sigma\mathbb E[G]=\mu.\]
<p>Also \(Z-\mu=\sigma G\), so its average squared deviation is \(\sigma^2\mathbb E[G^2]=\sigma^2\). Shifting and scaling preserves the Gaussian shape.</p>
<p>Next take independent noise values \(Y_j\), each with mean zero and variance \(\sigma^2\). Independence means knowing one draw does not change another's distribution. Hold \(Y_i=y_i\) fixed. Averaging \(y_iY_j\) over the other draw gives \(y_i\cdot0=0\). Averaging these zeros over \(Y_i\) therefore gives \(\mathbb E[Y_iY_j]=0\) for \(i\ne j\).</p>
<p>For fixed coefficients \(a_j\), the sum \(W=\sum_j a_jY_j\) has mean zero. Expand \(W^2\): its squared terms average to \(a_j^2\sigma^2\), and its cross terms average to zero. Hence</p>
\[\operatorname{Var}(W)=\sigma^2\sum_j a_j^2.\]
<p>A supplied Gaussian fact adds that \(W\) is Gaussian when the independent \(Y_j\) are Gaussian. The variance calculation alone does not establish that shape.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; Gaussian closure fact'], ['Scaling and adding independent Gaussian variables'], 'Compute shifted mean and squared deviation; hold one independent draw fixed to explain zero cross-term expectation, then average the square expansion and separate Gaussian closure from the variance calculation.')

card('state-the-calibration-precisely', 'Choose the Gaussian noise scale', r'''
<p>Compute \(\mathbf f(D)\), then add one noise value to each coordinate. The lecture calls these values \(Y_1,\ldots,Y_k\); collect them in the vector \(\mathbf Y\).</p>
<section class="statement"><h2>Definition 5 · Gaussian mechanism</h2>
\[M(D)=\mathbf f(D)+\mathbf Y.\]
<p>The noise coordinates \(Y_j\) are independent draws from \(\mathcal N(0,\sigma^2)\). Thus answer \(j\) is \(f_j(D)+Y_j\). For \(\Delta_2>0\), choose standard deviation</p>
\[\sigma=\frac{\Delta_2}{\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<h2>Theorem 2 · Gaussian guarantee</h2><p>If \(0<\varepsilon\le1\) and \(0<\delta<1\), this mechanism is \((\varepsilon,\delta)\)-DP.</p></section>
<p>The second parameter of \(\mathcal N(0,\sigma^2)\) is variance: square the displayed scale to obtain it. The course supplies this exact theorem. Greater sensitivity or smaller privacy parameters require more noise.</p>
<p>If \(\Delta_2=0\), neighboring answers agree; releasing the true answer already satisfies privacy.</p>
<p>We next derive the loss and prove a more conservative scale. This explains the parameter dependence; the sharper constant \(1.25\) remains justified by the supplied theorem.</p>
''', ['L Definition 5 and Theorem 2, p. 4'], ['Precisely calibrated Gaussian mechanism'], 'Retain the source noise coordinates Y_j and identify their coordinatewise addition; state the theorem with its full range and distinguish standard deviation from the distribution’s variance parameter and the later conservative proof.', ['def-gmechanism','thm-gaussian'])

card('expand-the-gaussian-log-ratio', 'Derive the privacy loss without skipping the algebra', r'''
<p>Take neighboring answers differing by \(h\ge0\). Subtract the first answer from both: means \(7\) and \(9\) become \(0\) and \(2\). Shifting both densities and the observed answer together preserves their ratio. If the second mean is smaller, multiply both shifted values by \(-1\).</p>
<p>Call the shifted densities \(p_0\) and \(p_h\). They have means \(0,h\) and variance \(\sigma^2\). For a fixed answer \(y\), use the privacy-loss function \(\ell(y)\) defined earlier. Equal prefactors cancel; dividing exponentials subtracts exponents:</p>
\[\begin{gathered}
\ell(y)=\ln\frac{p_0(y)}{p_h(y)}\\
=\frac{(y-h)^2-y^2}{2\sigma^2}\\
=\frac{y^2-2hy+h^2-y^2}{2\sigma^2}\\
=\frac{h^2}{2\sigma^2}-\frac{hy}{\sigma^2}.
\end{gathered}\]
<p>The logarithm removes the exponential, and the \(y^2\) terms cancel. For \(h>0\), sufficiently negative \(y\) makes the loss arbitrarily large. A far-left interval then satisfies \(p_0(y)>e^\varepsilon p_h(y)\) throughout. Integrating over it violates the pure-DP event bound, as in endterm Q1(c).</p>
<p>Approximate DP permits sufficiently small excess probability. Next we analyze loss at a randomly drawn answer.</p>
''', ['L pp. 4–5; E Q1(c)'], ['Gaussian log-ratio and failure of pure DP'], 'Translate both means together, cancel equal density constants, subtract exponents and expand the square; select a far-tail interval where the likelihood ratio exceeds any finite bound.')

card('keep-the-positive-mean', 'The loss has a positive mean', r'''
<p>In the shifted scalar comparison, the first mechanism's output is its noise \(Y=\sigma G\), where \(G\sim\mathcal N(0,1)\). Substituting it into \(\ell(y)\) gives random loss \(L=\ell(Y)\). Set \(s=h/\sigma\) and \(m=s^2/2\):</p>
\[L=\frac{h^2}{2\sigma^2}-\frac h\sigma G=m-sG.\]
<p>Its mean is \(m\) and standard deviation is \(s\). When \(h>0\), the mean is positive.</p>
''' + LABS['gaussian-loss'] + r'''
<p>For vectors, let \(h_j=f_j(D^{\prime})-f_j(D)\) and \(h^2=\sum_jh_j^2\). Independence makes probabilities of coordinate intervals multiply, so the density of all coordinates together is the product of their densities. Taking the logarithm of the density ratio adds their losses:</p>
\[L=\frac{h^2}{2\sigma^2}-\sum_j\frac{h_jY_j}{\sigma^2}.\]
<p>The Gaussian-sum rule gives variance \(\sum_j(h_j/\sigma^2)^2\sigma^2=s^2\) for the mean-zero sum. Thus the whole loss has the same mean \(m=s^2/2\) and spread \(s\). Reversing the pair changes the signs of \(h_j\), not these two quantities.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; E Q1(c)'], ['Scalar and vector Gaussian loss retain their positive mean'], 'Evaluate the fixed-output function at Y=sigma G; explain the product density through independent coordinate intervals, then sum log-ratios and calculate the centered variance with the original Y_j noise notation.')

card('turn-a-gaussian-tail-into-privacy', 'Bound the chance that the loss is too large', r'''
<p>We need the probability that \(L=m-sG\) exceeds \(\varepsilon\). The course supplies a Gaussian tail theorem:</p>
<section class="statement"><h2>Gaussian tail bound</h2><p>For \(G\sim\mathcal N(0,1)\) and \(u>0\),</p>
\[\Pr[|G|>u]\le2e^{-u^2/2}.\]</section>
<p>Choose \(u=\sqrt{2\ln(2/\delta)}\). Then \(u^2/2=\ln(2/\delta)\), so the right side is \(2e^{-\ln(2/\delta)}=\delta\). Consequently \(|G|\le u\) with probability at least \(1-\delta\).</p>
<p>On that event, \(-sG\le s|G|\le su\), because \(s\ge0\). Therefore</p>
\[L=m-sG\le m+su.\]
<p>If we choose the noise so that \(m+su\le\varepsilon\), loss greater than \(\varepsilon\) is possible only when \(|G|>u\). Its probability is at most \(\delta\). Our earlier event-decomposition proof then establishes approximate DP.</p>
<p>Both \(m=h^2/(2\sigma^2)\) and \(s=h/\sigma\) increase with the nonnegative neighboring change \(h\). Checking the largest permitted change \(h=\Delta_2\) therefore covers every smaller one. This is a sufficient privacy test, not the exact boundary of all possible Gaussian guarantees.</p>
''', ['L Gaussian tail bound, p. 5'], ['A centered Gaussian tail controls the uncentered privacy loss'], 'Substitute the chosen u into the tail theorem; bound m-sG on its complement, then use event containment and the proved loss-tail criterion.', ['gaussian-tail'])

card('prove-a-conservative-scale', 'Verify a noise scale that keeps both loss terms', r'''
<p>Assume \(0<\varepsilon\le1\), \(0<\delta<1\) and \(\Delta_2>0\). Keep \(u=\sqrt{2\ln(2/\delta)}\). We will verify the conservative choice</p>
\[\sigma=\frac{2\Delta_2u}{\varepsilon}.\]
<p>For any \(h\le\Delta_2\), divide by this scale to get \(s=h/\sigma\le\varepsilon/(2u)\). Multiplying by \(u\) bounds the fluctuating contribution: \(su\le\varepsilon/2\).</p>
<p>The mean is \(m=s^2/2\). Squaring the same bound gives</p>
\[m\le\frac{\varepsilon^2}{8u^2}\le\frac{\varepsilon}{8}.\]
<p>The last step uses two facts. Since \(\delta<1\), we have \(u^2>2\ln2\approx1.386>1\). Also \(\varepsilon\le1\) implies \(\varepsilon^2\le\varepsilon\). Dividing by the larger positive denominator and replacing the squared numerator by its upper bound therefore gives the stated inequality.</p>
<p>Adding the two contributions yields \(m+su\le5\varepsilon/8\le\varepsilon\), so the preceding tail argument proves privacy. This explains the proportionality to sensitivity and inverse \(\varepsilon\), and the square-root logarithmic dependence on \(1/\delta\). The smaller scale with \(1.25\) remains justified by the exact supplied theorem, not by this conservative calculation.</p>
''', ['L informal Gaussian proof, pp. 4–5; explicit corrected derivation'], ['A conservative calibration proves privacy without discarding the mean'], 'Bound su and s²/2 separately after substituting sigma; justify each positive-denominator and epsilon inequality before adding the bounds.')

card('translate-noise-into-accuracy', 'Use a tail bound to measure answer error', r'''
<p>Privacy compares outputs on two databases. Accuracy compares a noisy answer with its own true value. For coordinate \(j\), that error is \(|Y_j|\). Since \(Y_j/\sigma\sim\mathcal N(0,1)\), the tail theorem gives</p>
\[\Pr[|Y_j|>r]\le2e^{-r^2/(2\sigma^2)}.\]
<p>Let \(\beta\in(0,1)\) be the tolerated probability of an inaccurate answer. This is a new accuracy parameter, distinct from privacy's \(\delta\). To make the upper bound at most \(\beta\), divide by two, take the increasing logarithm, and multiply by the negative number \(-2\sigma^2\), reversing the inequality:</p>
\[\begin{gathered}
-r^2/(2\sigma^2)\le\ln(\beta/2),\\
r^2\ge2\sigma^2\ln(2/\beta).
\end{gathered}\]
<p>Thus \(r=\sigma\sqrt{2\ln(2/\beta)}\) suffices for one coordinate.</p>
<p>For \(k\) coordinates, a failure means at least one coordinate fails. The <strong>union bound</strong> adds their probabilities; it is an upper bound because outcomes with several failures may be counted repeatedly. Giving each coordinate failure allowance \(\beta/k\) makes the total at most \(\beta\). Substitute \(\beta/k\) into the one-coordinate result:</p>
\[\max_j|Y_j|\le\sigma\sqrt{2\ln(2k/\beta)}\]
<p>with probability at least \(1-\beta\). This last argument does not require independent failures.</p>
''', ['L Gaussian accuracy, pp. 5–6'], ['From one-coordinate Gaussian error to simultaneous accuracy'], 'Solve the exponential tail inequality with its sign reversal, then allocate beta/k per coordinate and sum failure probabilities.')

card('why-many-queries-benefit', 'Compare the mechanisms on the same queries', r'''
<p>For \(k\) normalized counting queries on \(n\) records, our sensitivity bounds permit Laplace scale \(k/(n\varepsilon)\) or Gaussian standard deviation</p>
\[\sigma=\frac{\sqrt{k}}{n\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<p>The lecture reports these rates. An upper bound \(\widetilde O(r)\) is proportional to \(r\), apart from logarithmic factors. A lower bound \(\Omega(r)\) rules out uniformly smaller error in its stated setting.</p>
<p><strong>Local DP / randomized response:</strong> rate \(1/(\varepsilon\sqrt n)\). Each person randomizes before sending data to the curator.</p>
<p><strong>Pure DP / Laplace:</strong> rate \(k/(\varepsilon n)\). <strong>Approximate DP / Gaussian:</strong> rate \(\sqrt{k}/(\varepsilon n)\).</p>
<p><strong>Private multiplicative weights:</strong> with a finite record domain \(\mathcal X\), the reported rate is</p>
\[\left(\frac{\sqrt{\log|\mathcal X|}\,\log k}{\varepsilon n}\right)^{1/2}.\]
<p>Here \(|\mathcal X|\) counts possible records; \(\log\) denotes natural logarithm. This algorithm updates an approximate data distribution. The table reports matching lower rates, suppressing logarithms in the last row. These are supplied comparisons: the lecture omits proofs and full parameter regimes. They are not universal lower bounds for every finite domain.</p>
''', ['L counting-query comparison and table, pp. 5–7'], ['The Gaussian advantage depends on the query geometry and privacy parameters'], 'Substitute the two sensitivity bounds into their respective calibrations and distinguish noise-scale units, confidence bounds and the scope of the lecture comparison.')

section('Analyze several releases together')

card('reuse-and-compose-carefully', 'Transform a private answer without reading the data again', r'''
<p>Suppose \(M(D)\) is already private and we publish its rounded value. Let \(g\) be the fixed rounding rule. For an event \(T\) concerning the rounded answer, collect the original answers that would round into it:</p>
\[S=\{y:g(y)\in T\}.\]
<p>The condition \(g(M(D))\in T\) is exactly the condition \(M(D)\in S\). Write \(Q(S)\) for its probability under \(D^{\prime}\). Applying privacy to \(S\) gives</p>
\[\begin{gathered}
\Pr[g(M(D))\in T]\\
\le e^\varepsilon Q(S)+\delta.
\end{gathered}\]
<p>This <strong>post-processing</strong> preserves the privacy guarantee.</p>
<p>The rule may also make new random choices, independent of the data and original draws. Fix those choices to a particular value \(r\); the rule \(g_r\) is then deterministic, so the argument applies. Average the inequalities over the probabilities of \(r\). Those probabilities are the same in both databases and sum to one, so the additive term remains \(\delta\).</p>
<p>Releasing the saved answer twice preserves its guarantee. Running the mechanism on the database again creates another observation whose combined probabilities need analysis.</p>
''', ['L post-processing, p. 2'], ['Post-processing preserves approximate DP'], 'Map a final event back to its original-output event, apply the same bound, and average fixed-randomness inequalities with identical weights.')

card('condition-on-the-first-answer', 'Explain a later answer after an earlier one', r'''
<p>Let \(Y_1\) and \(Y_2\) be two released answers. Their <strong>joint probability</strong> describes the pair. A <strong>conditional probability</strong>, written \(\Pr[Y_2=b\mid Y_1=a]\), describes the second answer among runs where the first answer was \(a\). The vertical bar is read “given”.</p>
<p>For example, suppose \(40\%\) of runs first produce \(a\), and half of those runs next produce \(b\). Then \(20\%\) produce the pair \((a,b)\). In symbols,</p>
\[\begin{gathered}
\Pr[Y_1=a,Y_2=b]\\
=\Pr[Y_1=a]\cdot
\\\Pr[Y_2=b\mid Y_1=a].
\end{gathered}\]
<p>This multiplication rule follows directly from restricting to the first group and taking the specified fraction inside it. Independence is the special case where the conditional probability of the second answer equals its unconditional probability.</p>
<p>A <strong>transcript</strong> is the sequence of released answers. An algorithm is <strong>adaptive</strong> when its next calculation depends on that earlier sequence. To compare neighboring databases, fix the <em>same</em> earlier transcript in both analyses, so the same next query is chosen. This compares conditional probabilities; actual runs need not have identical histories.</p>
''', ['L adaptive composition, pp. 2, 6'], ['Conditional probability and an adaptive transcript'], 'Interpret the probability of a pair as a fraction of a fraction, then distinguish fixing a common observed history from coupling actual executions.')

card('basic-composition-for-a-sequence', 'Add privacy parameters for repeated data access', r'''
<p>Suppose an analyst makes \(k\) releases using the same database. Each release may depend on previous answers, but for every fixed earlier transcript the next mechanism must satisfy its own DP guarantee.</p>
<section class="statement"><h2>Theorem 1 · Basic composition</h2><p>If release \(i\) is \((\varepsilon_i,\delta_i)\)-DP for every fixed earlier history, the complete sequence is</p>
\[\left(\sum_{i=1}^{k}\varepsilon_i,\ \sum_{i=1}^{k}\delta_i\right)\text{-DP}.\]
<p>Sum the parameters of all data accesses.</p></section>
<p>For example, releases with parameters \((0.2,10^{-6})\) and \((0.3,2\cdot10^{-6})\) have a combined guarantee \((0.5,3\cdot10^{-6})\). Subsequent calculations using only these saved answers preserve this combined guarantee by post-processing.</p>
<p>This supplied theorem includes adaptive choices. The lecture does not prove the general approximate case. Next we explain the probability structure and prove the pure-DP case.</p>
<p>Two individually private outputs may jointly reveal a secret if they reuse hidden randomness. The fixed-history guarantee is therefore essential.</p>
''', ['L Theorem 1, p. 2'], ['Basic adaptive composition and its conditional premise'], 'State the supplied theorem with its necessary fixed-history guarantee, substitute numerical per-step parameters, and distinguish reaccess from post-processing.', ['thm-basic'])

card('why-transcript-losses-add', 'Why transcript losses add', r'''
<p>Write \(p\) for probabilities under \(D\) and \(q\) under \(D^{\prime}\). For a possible transcript \((y_1,y_2)\), the multiplication rule gives</p>
\[\begin{gathered}
p(y_1,y_2)=p(y_1)p(y_2\mid y_1),\\
q(y_1,y_2)=q(y_1)q(y_2\mid y_1).
\end{gathered}\]
<p>Divide the two products. Taking the logarithm turns the product of ratios into a sum:</p>
\[\begin{gathered}
\ln\frac{p(y_1,y_2)}{q(y_1,y_2)}
=\ln\frac{p(y_1)}{q(y_1)}
\\+\ln\frac{p(y_2\mid y_1)}{q(y_2\mid y_1)}.
\end{gathered}\]
<p>Each ratio compares the same history \(y_1\). Continuous releases use densities. Repeating the factorization gives \(L_1+\cdots+L_k\), with \(L_i\) the conditional loss of sampled answer \(i\).</p>
<p>For pure per-step DP, each loss is at most \(\varepsilon_i\). Adding bounds the total by \(\sum_i\varepsilon_i\). Exponentiating and summing over transcript events proves pure composition, without requiring independent answers.</p>
<p>Approximate DP bounds excess event probabilities; it does not imply \(\Pr[L_i>\varepsilon_i]\le\delta_i\). The earlier counterexample shows why this loss-by-loss argument cannot prove approximate composition. For that case we use the supplied theorem.</p>
''', ['L composition interpretation, pp. 2, 6'], ['Conditional transcript losses add'], 'Factor joint probabilities, divide and take logarithms while retaining identical histories; add pure-DP bounds, and explicitly distinguish the unsupported per-step tail claim from the supplied approximate composition theorem.')

card('use-the-advanced-theorem', 'Use the full advanced-composition theorem', r'''
<p>A sharper supplied theorem spends an additional allowance \(\delta^{\prime}\). Following the lecture, let \(\varepsilon,\delta\) be the <em>per-release</em> parameters: each of the \(k\) mechanisms is \((\varepsilon,\delta)\)-DP for every fixed earlier history.</p>
<section class="statement"><h2>Theorem 3 · Advanced composition</h2><p>For \(\varepsilon>0\), \(0\le\delta<1\) and \(0<\delta^{\prime}<1\), the sequence is \((\widetilde\varepsilon,\widetilde\delta)\)-DP, where</p>
\[\begin{aligned}
\widetilde\varepsilon
&=\varepsilon\sqrt{2k\ln(1/\delta^{\prime})}\\
&\quad+k\varepsilon\frac{e^{\varepsilon}-1}{e^{\varepsilon}+1},\\
\widetilde\delta&=k\delta+\delta^{\prime}.
\end{aligned}\]</section>
<p>The tilde marks the resulting parameters for the complete sequence. The first term allows for fluctuations of the accumulated loss. The second is a positive accumulation term. Keeping it matters because the losses are not independent random errors with mean zero.</p>
<p>The per-release allowances contribute \(k\delta\); add \(\delta^{\prime}\) to obtain the total. Choose parameters giving \(\widetilde\delta<1\) for an informative guarantee.</p>
<p>The transcript calculation identifies the quantity this theorem controls. It does not derive this theorem, whose full proof is not supplied in the course. We can nevertheless apply its exact formula and inspect when it improves on the basic bound.</p>
''', ['L Theorem 3, p. 6'], ['Exact advanced composition retains both epsilon terms and all delta contributions'], 'Specify every parameter and fixed-history assumption; distinguish the established loss-sum identity from the supplied probabilistic theorem.', ['thm-advanced'])

card('compare-two-privacy-budgets', 'Calculate both composition bounds', r'''
<p>Take \(k=100\) releases, each with \(\varepsilon=0.02,\delta=10^{-7}\), and choose \(\delta^{\prime}=10^{-5}\). The basic totals are \(\varepsilon_{\mathrm{basic}}=k\varepsilon=2\) and \(\delta_{\mathrm{basic}}=k\delta=10^{-5}\).</p>
<p>The two advanced contributions are</p>
\[\begin{gathered}
0.02\sqrt{200\ln(10^5)}\\
\approx0.9597,\\
2\frac{e^{0.02}-1}{e^{0.02}+1}\approx0.0200.
\end{gathered}\]
<p>Their sum is \(0.9797\); the additive allowance becomes \(10^{-5}+10^{-5}=2\cdot10^{-5}\).</p>
''' + LABS['composition'] + r'''
<p>Compare both at the advanced allowance. The basic inequality still holds there: adding \(\delta^{\prime}\) increases its right side. Choose the bound with the smaller total \(\varepsilon\).</p>
<p>For fixed per-release parameters, the two terms grow as \(\sqrt{k}\) and \(k\). Square-root growth describes the total only while the linear term is small compared with the first.</p>
''', ['L numerical interpretation of Theorem 3, p. 6'], ['Compare complete privacy budgets with the same delta'], 'Substitute each numerical value into both epsilon terms and the full delta expression; compare at a common allowance and retain the linear accumulation term.')

section('Choose an output by its score')

card('choose-an-object-by-its-score', 'Select a good course without releasing every score', r'''
<p>Suppose each student approves any number of courses, and the university wants to publish one popular course name. We will assign probabilities to the possible names.</p>
<section class="statement"><h2>Definition 6 · Selection problem</h2><p>Let \(\mathcal Y\) be a fixed public set of candidates. A score \(q(y;D)\) measures candidate \(y\)'s quality on \(D\). A sensitivity bound \(\Delta\) must satisfy</p>
\[|q(y;D)-q(y;D^{\prime})|\le\Delta\]
<p>for every fixed candidate \(y\) and every neighboring pair.</p></section>
<p>For voting, \(q(y;D)\) is the number of students approving course \(y\). One replacement changes that course's count by at most one, so \(\Delta=1\). A student may change many scores; this bound concerns each fixed candidate.</p>
<p>Always selecting the highest score is unstable near a tie: one changed vote can change the published name with certainty. We will make better scores more likely while keeping all public candidates possible. The candidate set must be fixed independently of the private data; adding or deleting a possible name could itself disclose information.</p>
''', ['L Definition 6 and approval voting, pp. 7–8'], ['A fixed-candidate score sensitivity differs from vector sensitivity'], 'Interpret the selected name and its numeric score, bound one score under replacement, and identify the deterministic tie change and fixed-output-space assumption.', ['def-selection'])

card('normalize-exponential-weights', 'Turn scores into probabilities', r'''
<p>Exponentials turn score differences into weight ratios: \(e^a/e^b=e^{a-b}\).</p>
<section class="statement"><h2>Definition 7 · Exponential mechanism</h2><p>For a finite nonempty candidate set, \(\Delta>0\) and \(\varepsilon\ge0\), assign weights and normalize them:</p>
\[\begin{gathered}
w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)},\\
A_D=\sum_{u\in\mathcal Y}w_D(u),\\
p_D(y)=\frac{w_D(y)}{A_D}.
\end{gathered}\]
<p>Draw from these probabilities; \(u\) runs through the candidates.</p></section>
''' + LABS['weights'] + r'''
<p>The lecture writes \(p_D(y)\propto w_D(y)\), meaning every weight receives the same multiplier \(1/A_D\). The positive weights sum to the <strong>normalizing constant</strong> \(A_D\); dividing by it makes the probabilities sum to \(1\).</p>
<p>At \(\varepsilon=0\), all weights equal one, so all candidates are equally likely. Increasing \(\varepsilon\) favors the larger scores more strongly. The factor \(2\) covers changes in both the weight and its normalizer.</p>
''', ['L Definition 7, p. 8'], ['Normalize exponential score weights'], 'Use positive weights, divide by their total and compute their sum to verify a probability distribution; retain the dependence of both numerator and denominator on D.', ['def-exp'])

card('bound-both-changing-factors', 'Bound the numerator and denominator separately', r'''
<p>Fix neighboring databases and a candidate \(y\). Dividing its normalized probabilities gives two factors:</p>
\[\frac{p_D(y)}{p_{D^{\prime}}(y)}
=\frac{w_D(y)}{w_{D^{\prime}}(y)}
\frac{A_{D^{\prime}}}{A_D}.\]
<p>Subtracting the weight exponents gives</p>
\[\begin{gathered}
\frac{w_D(y)}{w_{D^{\prime}}(y)}\\
=e^{\frac{\varepsilon}{2\Delta}[q(y;D)-q(y;D^{\prime})]}\\
\le e^{\varepsilon/2}.
\end{gathered}\]
<p>The last step uses \(q(y;D)-q(y;D^{\prime})\le\Delta\), with nonnegative multiplier \(\varepsilon/(2\Delta)\).</p>
<p>For the other factor, apply the same bound in the reverse direction to every candidate \(u\): \(w_{D^{\prime}}(u)\le e^{\varepsilon/2}w_D(u)\). Adding these inequalities over the same public candidates yields \(A_{D^{\prime}}\le e^{\varepsilon/2}A_D\). Since \(A_D>0\), division bounds the normalizer ratio too.</p>
<p>Multiplying the two bounds gives \(p_D(y)\le e^\varepsilon p_{D^{\prime}}(y)\). Add over every \(y\) in an event to obtain its DP bound.</p>
<section class="statement"><h2>Theorem 4 · Exponential-mechanism privacy</h2><p>The mechanism is pure \(\varepsilon\)-DP.</p></section>
<p>Each changing factor contributes half the allowed exponent. Assuming the normalizers were equal would omit a necessary part of the proof.</p>
''', ['L Theorem 4 and proof, pp. 8–9'], ['The two-factor exponential-mechanism privacy proof'], 'Bound the weight ratio by score sensitivity, sum the reverse weight bound for the normalizer, multiply, and then sum over events.', ['thm-exp'])

card('continuous-candidate-spaces', 'The same mechanism can select a real number', r'''
<p>A continuous candidate might be a threshold \(y\in[0,1]\). We define a density, since individual real values have probability zero. Keep the weight \(w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)}\) and replace the finite sum by an area:</p>
\[\begin{gathered}
A_D=\int_0^1 w_D(u)\,du,\\
p_D(y)=w_D(y)/A_D.
\end{gathered}\]
<p>Interval probabilities are areas under \(p_D\). Require \(0<A_D<\infty\), so division is possible. The fixed public rule used to measure regions is called the <strong>base measure</strong>; here it is ordinary length.</p>
<p>The same privacy proof works. Score sensitivity bounds each weight ratio. Integrating the reverse weight inequality bounds \(A_{D^{\prime}}/A_D\). Multiplying these bounds gives density ratio at most \(e^\varepsilon\); integrating over an event proves privacy.</p>
<p>The next utility theorem requires a finite candidate count \(k\). It does not apply directly to continuous candidates. Their accuracy also depends on the sizes of high-scoring regions, not merely the best score.</p>
''', ['L continuous exponential mechanism, p. 8'], ['Continuous exponential selection with a fixed base measure'], 'Replace sums by integrals under the same public measuring rule, require a finite positive normalizer, and carry the two factor inequalities through integration.')

card('bound-the-chance-of-a-poor-choice', 'Bound the chance of selecting a poor score', r'''
<p>Return to \(k=|\mathcal Y|\) finite candidates. The lecture calls the highest score \(\mathrm{OPT}(D)=\max_y q(y;D)\). Fix the database and draw candidate \(Y\). Its random score shortfall is</p>
\[R=\mathrm{OPT}(D)-q(Y;D).\]
<p>Assume \(\varepsilon>0\) and \(\Delta>0\). Call a candidate poor when it scores at least \(a>0\) below the best. Its weight is at most \(e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}\). The total \(A_D\) includes a best candidate's weight, so \(A_D\ge e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}\).</p>
<p>To upper-bound the probability \(w_D(y)/A_D\), replace its numerator by that upper bound and its denominator by that positive lower bound. Both replacements can only increase the ratio:</p>
\[\frac{e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}}
{e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}}
=e^{-\varepsilon a/(2\Delta)}.\]
<p>The common optimum cancels when subtracting exponents. There are at most \(k\) poor candidates. Adding their probabilities gives</p>
\[\Pr[R\ge a]\le k e^{-\varepsilon a/(2\Delta)}.\]
<p>Larger allowed shortfalls make this failure bound smaller. The factor \(k\) accounts for all possible poor choices, rather than considering just one of them.</p>
''', ['L Theorem 5 proof, p. 9'], ['Exponential selection has a quantitative shortfall bound'], 'Bound each poor weight above and the normalizer below by a best weight; cancel the shared optimum and sum across at most k poor candidates.')

card('solve-for-a-useful-score-gap', 'Choose the score gap from the desired confidence', r'''
<p>Let \(\beta\in(0,1)\) be the tolerated probability of a poor choice. The lecture calls this accuracy tolerance \(\delta\); we use \(\beta\) to distinguish it from privacy's additive allowance. Solve the preceding bound for a sufficient shortfall \(a\):</p>
\[\begin{aligned}
k e^{-\varepsilon a/(2\Delta)}&\le\beta,\\
-\varepsilon a/(2\Delta)&\le\ln(\beta/k),\\
a&\ge\frac{2\Delta}{\varepsilon}\ln(k/\beta).
\end{aligned}\]
<p>The second line divides by \(k\) and takes the increasing logarithm. The third multiplies by a negative number, reversing the inequality, and uses \(-\ln(\beta/k)=\ln(k/\beta)\).</p>
<section class="statement"><h2>Theorem 5 · Utility guarantee</h2><p>Under the finite-candidate assumptions,</p>
\[\Pr\!\left[R\ge\frac{2\Delta}{\varepsilon}\ln\frac{k}{\beta}\right]\le\beta.\]</section>
<p>For \(k=1000\), \(\Delta=1\), \(\varepsilon=0.5\) and \(\beta=0.01\), the threshold is \(4\ln(100000)\approx46.1\) votes. With probability at least \(99\%\), the chosen course therefore scores fewer than \(46.1\) votes below the best.</p>
<p>The mechanism's privacy guarantee remains <em>pure</em> \(\varepsilon\)-DP; \(\beta\) describes score quality only. The factor \(2\Delta\) belongs in the bound, although one explanatory sentence in the lecture omits it.</p>
''', ['L Theorem 5 and example, p. 9'], ['Solve the exponential-mechanism utility threshold'], 'Solve the exponential inequality with its sign reversal, retain the factor two and distinguish the failure probability for score quality from privacy.', ['thm-utility'])

section('Build a sparse private histogram')

card('publish-only-stable-bins', 'Release counts only for sufficiently stable categories', r'''
<p>A <strong>histogram</strong> lists counts by category; each category is a bin. In endterm Q2(b), the category set can be enormous, while \(n\) records occupy at most \(n\) bins. We want a short list of nonzero estimates.</p>
<p>Publishing every occupied category fails privacy: replacing its sole record can make a category disappear. The mechanism must rarely publish a category supported by only one record.</p>
<section class="statement"><h2>StableHistogram · Endterm construction</h2><p>Let \(c_j\) be bin \(j\)'s count. For \(\varepsilon>0\), \(0<\delta<1\), choose</p>
\[\begin{gathered}b=\frac2\varepsilon,\\
\tau=1+b\ln(2/\delta).\end{gathered}\]
<p>If \(c_j=0\), return zero. Otherwise draw independent Laplace noise \(Z_j\) with density \(p(z)=e^{-|z|/b}/(2b)\). This symmetric distribution has center zero and scale \(b\). Form \(u_j=c_j+Z_j\), then release</p>
\[\widetilde c_j=\begin{cases}u_j,&u_j\ge\tau,\\0,&u_j<\tau.\end{cases}\]</section>
<p>Publish only pairs \((j,\widetilde c_j)\) with nonzero estimates; an omitted pair means zero. At most \(n\) pairs can appear because empty bins never receive noise. We will prove privacy separately for bins whose count stays positive and bins that can appear or disappear.</p>
''', ['E Q2(b.1–b.3); P Laplace distribution'], ['Sparse histogram mechanism and its two privacy cases'], 'Explain counts, Laplace noise, thresholding and sparse representation; distinguish positive-count neighbors from a bin whose existence changes.')

card('protect-a-bin-that-stays-present', 'Protect a bin whose count stays positive', r'''
<p>Fix neighboring databases and a bin with positive counts \(c,c^{\prime}\) in both. One replacement changes this count by at most one, so \(|c-c^{\prime}|\le1\). Before thresholding, its noisy answer has density</p>
\[p_c(y)=\frac1{2b}e^{-|y-c|/b}.\]
<p>Dividing the two densities cancels \(1/(2b)\) and subtracts exponents:</p>
\[\frac{p_c(y)}{p_{c^{\prime}}(y)}
=\exp\!\left(\frac{|y-c^{\prime}|-|y-c|}{b}\right).\]
<p>A direct distance cannot exceed the distance through an intermediate point. This is the triangle inequality: \(|y-c^{\prime}|\le|y-c|+|c-c^{\prime}|\). Subtract \(|y-c|\); the numerator in the exponent is at most \(|c-c^{\prime}|\le1\). Therefore, using \(b=2/\varepsilon\),</p>
\[\begin{gathered}
p_c(y)\le e^{1/b}p_{c^{\prime}}(y)\\
=e^{\varepsilon/2}p_{c^{\prime}}(y).
\end{gathered}\]
<p>Integrating over an event proves an \(\varepsilon/2\)-DP comparison for this pair of counts. The same threshold rule is then applied in both databases, so post-processing preserves the bound.</p>
<p>This proof cannot cover a zero count: the algorithm skips noise there. We must compare that different branch with a singleton count directly.</p>
''', ['E Q2(b.2); P Laplace privacy proof'], ['Positive-count changes cost at most epsilon/2'], 'Cancel density constants, subtract exponents, use the distance inequality and count sensitivity, substitute the noise scale, and apply fixed threshold post-processing.')

card('protect-a-bin-that-can-disappear', 'Make a singleton survive only rarely', r'''
<p>An empty bin returns zero. A singleton returns a nonzero value only if \(1+Z\ge\tau\). For Laplace scale \(b\) and \(r\ge0\), the supplied one-sided tail formula is \(\Pr[Z\ge r]=\tfrac12e^{-r/b}\). Substituting \(r=\tau-1=b\ln(2/\delta)>0\) gives</p>
\[\begin{aligned}
p&=\Pr[Z\ge\tau-1]\\
&=\tfrac12e^{-\ln(2/\delta)}=\delta/4.
\end{aligned}\]
<p>Compare the singleton output with constant zero. They agree except on this survival event. Consequently every event's probability differs by at most \(p\), in either direction. This is a \((0,\delta/4)\)-DP pairwise comparison and also satisfies the looser \((\varepsilon/2,\delta/2)\) bound.</p>
<p>The positive-count comparison satisfies that same looser bound. A record replacement affects at most two bins: one loses a record and another gains it. Their noises are independent, so each comparison remains valid when the other output is fixed. Basic composition adds their bounds to \((\varepsilon,\delta)\).</p>
<p>Unchanged bins have the same independent distributions under both databases, so they contribute no difference. This covers every neighboring pair. The exact \(\delta/4\) singleton bound fits the exam solution's looser allowance.</p>
''', ['E Q2(b.3–b.4)'], ['Singleton survival and the full histogram privacy guarantee'], 'Compute the Laplace tail at the threshold, bound all-event differences by disagreement probability, and compose the two changed-bin comparisons.')

card('account-for-deleted-counts', 'Include the error caused by suppressing a count', r'''
<p>Privacy is established. To analyze accuracy, first suppose all sampled noise values satisfy \(|Z_j|\le r\), for some nonnegative bound \(r\). We will assign a probability to this condition afterward.</p>
<p>A retained positive bin has estimate \(c_j+Z_j\), so its error is at most \(r\). A deleted bin has \(c_j+Z_j<\tau\). Rearranging gives</p>
\[\begin{gathered}c_j<\tau-Z_j\\
\le\tau+|Z_j|\le\tau+r.\end{gathered}\]
<p>Its estimate is zero, so its error is the entire count \(c_j\), bounded by \(\tau+r\). Empty bins remain exact. Thus every bin's error is at most \(\tau+r\).</p>
''' + LABS['histogram'] + r'''
<p>The controls choose particular possible noise values to inspect the calculation; the actual mechanism draws noise randomly. When an estimate is suppressed, its error switches from the noise magnitude to the original count. An accuracy proof that only bounds added noise misses this case.</p>
''', ['E Q2(b.5)'], ['Accuracy includes retained, empty and suppressed bins'], 'Split by the algorithm branches, rearrange the deletion inequality and bound negative noise by its absolute magnitude before taking a uniform bound.')

card('make-all-noises-small-together', 'Make the error bound hold for all bins at once', r'''
<p>At most \(n\) bins receive noise. For Laplace scale \(b\), the two-sided tail is \(\Pr[|Z_j|>r]=e^{-r/b}\). Adding failure probabilities therefore gives</p>
\[\begin{gathered}
\Pr[\text{some }|Z_j|>r]\\
\le n e^{-r/b}.\end{gathered}\]
<p>Set \(r=b\ln(n/\beta)\), where \(\beta\in(0,1)\) is an accuracy-failure allowance. Substitution makes the upper bound \(\beta\). The previous argument now gives simultaneous error at most \(\tau+r\) with probability at least \(1-\beta\).</p>
<p>The exam chooses \(\beta=1/n\), with \(n\ge2\), \(\delta\le1/n\) and \(\varepsilon\le\ln(2/\delta)\). Define \(B=\ln(2/\delta)/\varepsilon\). Then</p>
\[\begin{gathered}
r=\frac{2}{\varepsilon}\ln(n^2),\\
r=\frac{4\ln n}{\varepsilon}\le4B,\\
\tau=1+2B\le3B.
\end{gathered}\]
<p>The first inequality uses \(\ln n\le\ln(2/\delta)\). The second uses \(B\ge1\), which follows from the condition on \(\varepsilon\). Adding gives</p>
\[\max_j|\widetilde c_j-c_j|\le\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>with probability at least \(1-1/n\). The number of all possible categories never appears: empty bins generate no noise and cannot cause an error.</p>
''', ['E Q2(b.5)'], ['Derive the simultaneous histogram error and constant seven'], 'Apply a union bound to at most n noises, solve for r, and use each exam parameter condition explicitly to bound r by 4B and threshold by 3B.')

section('Apply the histogram to private learning')

card('make-a-stable-learner-private', 'Select a repeated learned answer privately', r'''
<p>Endterm Q2(d) uses a <strong>learner</strong>: an algorithm \(A\) that takes training records and returns a prediction rule, called a hypothesis. A population \(\mathcal P\) specifies probabilities for possible records. Here \(A\) is deterministic once its training records are fixed.</p>
<p>The problem calls \(A\) <strong>super-stable</strong> if one fixed rule \(h^\ast\) is returned with probability at least \(3/4\) when the training block contains \(m\) independent samples from \(\mathcal P\). The randomness is in drawing the records; \(h^\ast\) does not change between draws.</p>
<p>Split \(n=tm\) records into \(t\) fixed disjoint blocks \(S_j\), each of size \(m\ge1\), and train \(h_j=A(S_j)\). Treat these rules as category labels. Run StableHistogram on the list of \(t\) labels, and publish the label with largest estimated count. Fix a public tie rule and a default rule for the case where every count is suppressed.</p>
<p>Replacing one original record changes only its own block, hence at most one label. The two label lists are neighboring inputs to StableHistogram, so its \((\varepsilon,\delta)\)-DP guarantee applies. Selecting a winner from its output is post-processing. This proves privacy; super-stability will be used to prove accuracy.</p>
''', ['E Q2(d.1–d.2)'], ['Fixed-block privacy transfer for the super-stable learner'], 'Define the population, deterministic learner and fixed hypothesis, then map one raw-record replacement to at most one histogram-label replacement and apply post-processing.')

card('count-independent-block-votes', 'Show that the desired rule receives many votes', r'''
<p>Now assume the \(n\) records are independent population samples. Because the blocks are disjoint and training is deterministic, the learned rules from different blocks are independent. Let \(I_j\) be one if block \(j\) returns \(h^\ast\), and zero otherwise. Such a zero-or-one variable is called an <strong>indicator</strong>.</p>
<p>Expectation weights each possible value by its probability. The zero contributes nothing, leaving \(\mathbb E[I_j]=\Pr[I_j=1]\ge3/4\). Let \(C=\sum_{j=1}^t I_j\) count the votes for \(h^\ast\). Weighted averages distribute over sums, so \(\mathbb E[C]\ge0.75t\).</p>
<p>We use the supplied <strong>Hoeffding bound</strong>: for a sum of \(t\) independent variables in \([0,1]\), a downward departure of \(at\) from its mean, with \(a>0\), has probability at most \(e^{-2ta^2}\).</p>
<p>If \(C<0.7t\), it has fallen at least \(0.05t\) below its mean. Substitute \(a=0.05\):</p>
\[\begin{gathered}
\Pr[C<0.7t]\le e^{-2t(0.05)^2}\\
=e^{-t/200}.\end{gathered}\]
<p>Outside this failure event, \(h^\ast\) has at least \(0.7t\) votes. All other rules together then have at most \(0.3t\), so no single competitor can exceed that number. This gives a gap for the histogram noise to preserve.</p>
''', ['E Q2(d.2); P Hoeffding bound'], ['Concentrate the number of blocks returning the stable hypothesis'], 'Compute indicator expectations, add them, verify independent bounded variables and substitute a downward mean gap of .05t into the stated Hoeffding theorem.')

card('preserve-the-winning-gap', 'Prove that the correct rule remains the winner', r'''
<p>The histogram input has \(t\) labels, although the original dataset has \(n=tm\) records. The exam assumes \(\delta\le1/n\) and \(\varepsilon\le\ln(2/\delta)\). Since \(t\le n\), we also have \(\delta\le1/t\). For \(t\ge2\), substitute \(t\) for the input-size symbol in the histogram error theorem.</p>
<p>Let \(\eta=7\ln(2/\delta)/\varepsilon\). Except with probability \(1/t\), every count estimate, including suppressed bins, has error at most \(\eta\). On the good vote event, the desired rule's estimate is at least \(0.7t-\eta\); any competitor's is at most \(0.3t+\eta\). A strict win follows when</p>
\[\begin{gathered}
0.7t-\eta>0.3t+\eta,\\
0.4t>2\eta,\qquad t>5\eta.
\end{gathered}\]
<p>Move the competitor's votes and both error allowances to opposite sides to obtain each line. To make vote failure at most \(1/n\), choose \(t\ge200\ln n\), so \(e^{-t/200}\le1/n\).</p>
<p>If the available \(t=n/m\) meets both conditions, the union bound gives success probability at least \(1-1/n-1/t\), without requiring independent failures. The sufficient target is \(t>\max\{200\ln n,5\eta\}\). Up to constant and logarithmic factors this is \(t=\widetilde O(\ln(1/\delta)/\varepsilon)\), as requested by the exam.</p>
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
