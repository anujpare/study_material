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
           '<p>Select answers to form event \\(S\\).</p><div class="adpr-choices"><label><input '
           'type="checkbox" data-param="a" value="0" checked>\\(a\\)</label><label><input type="checkbox" '
           'data-param="b" value="1">\\(b\\)</label><label><input type="checkbox" data-param="c" '
           'value="2">\\(c\\)</label><label><input type="checkbox" data-param="d" '
           'value="3">\\(d\\)</label></div>\n'
           '<p class="adpr-readout">\\(P(S)=\\) <output data-value="p">0.30</output>; \\(Q(S)=\\) <output '
           'data-value="q">0.20</output>.<br>\\(P(S)-Q(S)=\\) <output data-value="gap">0.10</output>.</p><p '
           'data-value="verdict">This event meets the proposed bound in both directions.</p></div>',
 'loss': '<div class="adpr-lab" data-course-lab="loss"><div class="adpr-buttons"><button type="button" '
         'data-param="answer" data-answer="1" aria-pressed="true">\\(Y=1\\)</button><button type="button" '
         'data-param="answer" data-answer="0" aria-pressed="false">\\(Y=0\\)</button></div><p>Probability '
         'under \\(P\\): <output data-value="mass">0.75</output>. Ratio: <output '
         'data-value="ratio">3.000</output>. Privacy loss: <output '
         'data-value="loss">1.099</output>.</p></div>',
 'gaussian-loss': '<div class="adpr-lab" data-course-lab="gaussian-loss"><label>Change/noise '
                  '\\(s=h/\\sigma\\): <output data-value="s">0.50</output><input type="range" min="0.1" '
                  'max="2" step="0.05" value="0.5" data-param="s"></label><label>Draw \\(G\\): <output '
                  'data-value="g">0.0</output><input type="range" min="-4" max="4" step="0.1" value="0" '
                  'data-param="g"></label><p>\\(m=\\) <output data-value="mean">0.125</output>; '
                  '\\(L=m-sG=\\) <output data-value="loss">0.125</output>.</p></div>',
 'composition': '<div class="adpr-lab" data-course-lab="composition"><label>Releases \\(k\\): <output '
                'data-value="k">100</output><input type="range" min="1" max="500" step="1" value="100" '
                'data-param="k"></label><label>Per-release \\(\\varepsilon\\): <output '
                'data-value="epsilon">0.020</output><input type="range" min="0.005" max="0.10" step="0.005" '
                'value="0.02" data-param="epsilon"></label><p>Basic cost '
                '\\(\\varepsilon_{\\mathrm{basic}}=\\) <output data-value="basic">2.000</output>; advanced '
                'cost \\(\\widetilde\\varepsilon=\\) <output data-value="advanced">0.980</output>.<br>Total '
                'allowance \\(\\widetilde\\delta=\\) <output '
                'data-value="delta">0.0000200</output>.</p></div>',
 'weights': '<div class="adpr-lab" data-course-lab="weights"><label>Privacy parameter \\(\\varepsilon\\): '
            '<output data-value="epsilon">0.20</output><input type="range" min="0" max="1" step="0.02" '
            'value="0.2" data-param="epsilon"></label><p>Course scores with \\(\\Delta=1\\):</p><div '
            'class="adpr-prob"><span>\\(q(a;D)=40\\)</span><output data-value="a">57.4%</output><div '
            'class="adpr-track"><div data-bar="a"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(b;D)=35\\)</span><output data-value="b">34.8%</output><div '
            'class="adpr-track"><div data-bar="b"></div></div></div><div '
            'class="adpr-prob"><span>\\(q(c;D)=20\\)</span><output data-value="c">7.8%</output><div '
            'class="adpr-track"><div data-bar="c"></div></div></div></div>',
 'histogram': '<div class="adpr-lab" data-course-lab="histogram"><p>Here \\(\\varepsilon=1\\) and '
              '\\(\\delta=0.01\\), so \\(\\tau\\approx11.60\\).</p><label>True count \\(c\\): <output '
              'data-value="count">20</output><input type="range" min="1" max="30" step="1" value="20" '
              'data-param="count"></label><label>Noise \\(z\\): <output data-value="noise">-5</output><input '
              'type="range" min="-20" max="20" step="1" value="-5" data-param="noise"></label><p>\\(c+z=\\) '
              '<output data-value="raw">15.00</output>; \\(\\widetilde c=\\) <output '
              'data-value="release">15.00</output>; \\(|\\widetilde c-c|=\\) <output '
              'data-value="error">5.00</output>.</p></div>',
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
                    '79.85"/></svg><figcaption>Standard Gaussian: \\(\\mu=0\\), '
                    '\\(\\sigma=1\\).</figcaption></figure>'}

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

section('Approximate privacy')

card('compare-randomized-answers', 'Why allow a tiny exception?', r'''
<p><strong>Pure differential privacy protects even extremely unlikely answers.</strong> Suppose a university publishes a noisy medical-survey count. Changing Mira's record might make one particular answer possible when it was previously impossible. If that answer appears, it reveals which of the two records she supplied.</p>
<p>Write \(D=(x_1,\ldots,x_n)\) for the \(n\) survey records and \(M(D)\) for the published answer. The mechanism \(M\) draws random noise, so running it again on the same records can give a different answer. Let \(D'\) replace only Mira's record. Such databases are <strong>neighbors</strong>, written \(D\sim D'\).</p>
<p>An event \(S\) is a set of answers we might observe, such as “the count exceeds ten.” Write \(P(S)\) and \(Q(S)\) for its probabilities on \(D\) and \(D'\). Pure DP requires</p>
\[P(S)\le e^\varepsilon Q(S)\]
<p>for every event and neighboring pair, in both directions. The factor \(e^\varepsilon\), where \(e\approx2.718\), limits how much a probability may grow.</p>
<p>If \(P(S)=2^{-128}\) and \(Q(S)=0\), the inequality fails for every finite \(\varepsilon\): multiplying zero still gives zero. Approximate DP allows a small additive difference to accommodate cases like this.</p>
''', ['L pp. 1–2; pure-DP recap'], ['Fixed inputs and randomized outputs', 'Events and pure differential privacy'], 'Fix each database and vary only the algorithm’s random draws; compare the probability of the same event in the two runs.')

card('allow-a-small-excess', 'What epsilon and delta allow', r'''
<p><strong>Approximate DP allows two kinds of change:</strong> a multiplicative factor \(e^\varepsilon\) and an additional probability allowance \(\delta\). The allowance is small even when the neighboring event has probability zero.</p>
<section class="statement"><h2>Definition 1 · Approximate DP</h2><p>A randomized mechanism \(M:\mathcal X^n\to\mathcal Y\) is \((\varepsilon,\delta)\)-DP when every neighboring pair \(D\sim D'\) and every event \(S\subseteq\mathcal Y\) satisfy</p>
\[\begin{gathered}
\Pr[M(D)\in S]\\
\le e^\varepsilon\Pr[M(D')\in S]+\delta.
\end{gathered}\]
<p>Here \(\mathcal X\) contains possible records, \(\mathcal X^n\) contains databases of \(n\) records, and \(\mathcal Y\) contains answers. We use \(\varepsilon\ge0\) and \(0\le\delta<1\). For continuous answers, events must be measurable, meaning their probabilities are defined.</p></section>
<p>For example, take \(e^\varepsilon=2\) and \(\delta=0.001\). An event with probability \(0.1\) on \(D'\) may have probability at most \(2(0.1)+0.001=0.201\) on \(D\). If it is impossible on \(D'\), its probability on \(D\) must be at most \(0.001\).</p>
<p>The comparison must also work with the databases exchanged. Smaller parameters give stronger protection. Setting \(\delta=0\) returns pure DP. Crucially, one allowance covers the whole event, even when it contains many possible answers.</p>
''', ['L Definition 1, p. 2'], ['Approximate-DP definition', 'Meaning of epsilon and delta'], 'Substitute a zero event probability, reverse the ordered neighboring pair, and set delta to zero to interpret the full quantified inequality.', ['def-approx'])

card('one-event-one-allowance', 'Check whole events', r'''
<p>The mechanism publishes a count range: \(a,b,c\) or \(d\). For \((0,0.1)\)-DP, <strong>every event must have probabilities differing by at most \(0.1\)</strong> on the neighboring databases.</p>
''' + LABS['events'] + r'''
<p>Each individual answer passes: its probabilities differ by \(0.1\).</p>
<p>But the event “either \(a\) or \(b\)” combines two mutually exclusive answers. Their probabilities add:</p>
\[\begin{gathered}P(\{a,b\})=0.6,\\Q(\{a,b\})=0.4.\end{gathered}\]
<p>The difference is now \(0.2\), which exceeds the allowed \(0.1\). The mechanism fails this privacy comparison.</p>
<p>A one-answer event is called a singleton. Checking only singletons misses how their differences accumulate. The whole event receives just one allowance \(\delta\).</p>
''', ['L pp. 2–3'], ['Why singleton checks do not prove approximate DP'], 'Explicitly add the two selected output probabilities and compare their difference with the single allowed delta.')

card('a-random-record-can-leak', 'A small delta can still reveal someone', r'''
<p><strong>A privacy allowance must be small relative to the number of people.</strong> HW8 Q2(a) makes this concrete: choose a uniformly random record, then publish it with probability \(1/2\). Otherwise publish nothing, written \(\bot\).</p>
<p>Let \(J\) be the chosen position. Each of the \(n\) positions has probability \(1/n\). Compare databases differing only at position \(j\). For the proof, imagine using the same chosen position and the same release decision in both runs.</p>
<p>The outputs agree unless we choose position \(j\) and publish its record. Since the choices are independent, this happens with probability</p>
\[\begin{gathered}\Pr[J=j\text{ and release}]\\=\frac1n\cdot\frac12=\frac1{2n}.\end{gathered}\]
<p>When the outputs agree, they also agree about membership in any event \(S\). Their event probabilities can therefore differ by at most \(1/(2n)\). In either direction,</p>
\[P(S)\le Q(S)+\frac1{2n}.\]
<p>This is \((0,1/(2n))\)-DP, yet it publishes someone's actual record in half its runs. A specified person is exposed much less often than “someone in the database.”</p>
<p>This motivates choosing \(\delta=o(1/n)\): as \(n\) grows, \(n\delta\) should tend to zero. For example, \(\delta=1/n^2\) does so.</p>
''', ['W8 Q2(a), exact construction; L p. 2'], ['Random-record disclosure and the population scale'], 'Give both analytical runs common draws while preserving each marginal mechanism; bound event disagreement by the probability of choosing and releasing the changed position. Distinguish any disclosed record from a fixed target.')

card('additive-privacy-has-a-utility-limit', 'Two surveys, similar answers', r'''
<p>Could we use \(\varepsilon=0\) and a very small \(\delta\), while still estimating a survey mean accurately? <strong>HW8 Q2(b) shows a conflict when \(\delta<1/(2n)\).</strong></p>
<p>Start with \(n\) zeros and replace them with ones, one at a time. Let \(D_j\) contain \(j\) ones. Each replacement changes the probability of a fixed event \(S\) by at most \(\delta\). Adding the \(n\) changes gives</p>
\[\begin{gathered}|P_0(S)-P_n(S)|\le n\delta,\\n\delta<\frac12.\end{gathered}\]
<p>where \(P_j(S)\) is the chance of \(S\) on \(D_j\). Thus even the all-zero and all-one surveys must produce fairly similar answers.</p>
<p>Let \(S\) mean “the estimate is within \(1/4\) of zero.” If the all-zero survey produces \(S\) with probability below \(3/4\), it already has error at least \(1/4\) with probability above \(1/4\).</p>
<p>Otherwise, \(P_0(S)\ge3/4\). The inequality forces \(P_n(S)>3/4-1/2=1/4\). But the all-one survey has mean one, so every estimate in \(S\) has error greater than \(3/4\) on that survey.</p>
<p>One of the two surveys must therefore have a substantial error with substantial probability. This is the requested \(\Omega(1)\) error: the error cannot shrink to zero as the database grows.</p>
''', ['W8 Q2(b)'], ['Additive group comparison implies an accuracy obstruction'], 'Chain the n neighboring event bounds; split on the zero-database success probability and use separated intervals at the two endpoint means.')

section('Privacy loss')

card('probabilities-densities-and-logarithms', 'How strong is the evidence?', r'''
<p><strong>Compare how likely the same answer is on the two databases.</strong> If an answer is three times as likely on \(D\) as on \(D'\), seeing it gives evidence favoring \(D\). For a discrete answer \(y\), the ratio is \(p_D(y)/p_{D'}(y)\), where \(p_D(y)=\Pr[M(D)=y]\).</p>
<p>Continuous noise needs one adjustment. Each exact real number has probability zero, so we compare <strong>densities</strong>. Area under a density curve gives probability. For instance, uniform noise on \([0,2]\) has density \(1/2\). The interval \([0.5,1]\) has width \(0.5\), giving probability \(0.5(1/2)=1/4\). An integral \(\int_a^b p_D(y)\,dy\) denotes this area from \(a\) to \(b\).</p>
<p>We will take the natural logarithm of the ratio. This makes the privacy threshold easier to read: a ratio bounded by \(e^\varepsilon\) has logarithm bounded by \(\varepsilon\), because</p>
\[\ln(e^a)=a.\]
<p>The logarithm is increasing, so taking it preserves an inequality's direction. Its rules \(\ln(ab)=\ln a+\ln b\) and \(\ln(a/b)=\ln a-\ln b\) also turn products into sums. Those rules will simplify both the Gaussian calculation and repeated releases.</p>
''', ['L privacy-loss and Gaussian prerequisites, pp. 3–4'], ['Densities and logarithms used by privacy loss'], 'Use a uniform-density rectangle to explain integration, and read the logarithm as the inverse of exponentiation before using its product and ratio rules.')

card('sample-before-taking-the-log', 'Privacy loss is random', r'''
<p><strong>Different answers give different evidence.</strong> For neighbors \(D,D'\), take each answer's logarithmic probability ratio, or density ratio for continuous answers.</p>
<section class="statement"><h2>Definition 2 · Privacy loss</h2>
\[L_{M(D)\Vert M(D')}(y)=\ln\frac{p_D(y)}{p_{D'}(y)}.\]
<p>For this fixed pair, write the function more briefly as \(\ell(y)\). Draw an actual answer \(Y\) from \(M(D)\). Its privacy loss is the random value \(L=\ell(Y)\).</p></section>
<p>For example, suppose answer one occurs with probability \(3/4\) on \(D\) and \(1/4\) on \(D'\). Answer zero then has probabilities \(1/4\) and \(3/4\). The losses are \(\ell(1)=\ln3\) and \(\ell(0)=-\ln3\).</p>
''' + LABS['loss'] + r'''
<p>Because we draw from \(D\), the positive loss occurs with probability \(3/4\); the negative loss occurs with probability \(1/4\). A negative value means that the observed answer favors \(D'\).</p>
<p>Swapping databases changes both the ratio and the distribution drawing \(Y\). A positive numerator divided by zero gives infinite loss. Answers of zero sampling probability are never drawn.</p>
''', ['L Definition 2, p. 3; E Q1(c)'], ['Ordered privacy-loss random variable'], 'State the original indexed function and define ell(y) only for the fixed ordered pair; evaluate that function at a sampled Y to obtain L, then calculate both values and their probabilities.', ['def-loss'])

card('a-tail-bound-proves-events', 'Rare large losses imply privacy', r'''
<p><strong>We can prove approximate DP by making large privacy losses rare.</strong> Suppose, for every ordered neighboring pair, an answer drawn from the first database satisfies \(\Pr[L>\varepsilon]\le\delta\).</p>
<p>For one pair, let \(B\) contain the answers whose loss exceeds \(\varepsilon\), and let \(G\) contain all remaining answers. Then \(P(B)\le\delta\). For an answer in \(G\), exponentiating its loss bound gives</p>
\[p_D(y)\le e^\varepsilon p_{D'}(y).\]
<p>Now choose any event \(S\). Its answers fall into two groups: those also in \(G\), and those also in \(B\). The symbol \(\cap\) means “in both sets.” Adding the groups' probabilities gives</p>
\[\begin{gathered}
P(S)\\=P(S\cap G)+P(S\cap B)\\
\le e^\varepsilon Q(S\cap G)+\delta\\
\le e^\varepsilon Q(S)+\delta.
\end{gathered}\]
<p>The first group obeys the ordinary ratio bound; sum it over that group, or integrate for densities. The second group has probability at most \(\delta\), even before restricting to \(S\). Finally, \(S\cap G\) cannot be more likely than all of \(S\).</p>
<p>This proves the definition for every event. Bounding \(\Pr[|L|>\varepsilon]\) also suffices, since it includes every loss above \(\varepsilon\). A probability of crossing such a threshold is called a <strong>tail probability</strong>.</p>
''', ['L p. 3, sufficient tail criterion'], ['A loss-tail bound proves every event inequality'], 'Partition S into disjoint good and bad outputs, sum the likelihood bound on the good portion and charge at most delta for the bad portion.')

card('excess-is-not-a-failure-flag', 'Delta does not label failed runs', r'''
<p><strong>The tail test is a way to prove approximate DP; it is not the definition.</strong> It may count more probability than the definition needs.</p>
<p>Consider two possible answers, one and zero. Their probabilities are \(P=(0.6,0.4)\) and \(Q=(0.5,0.5)\). For each individual answer, the difference is \(0.1\). The event containing both answers has probability one on both databases, and the empty event has probability zero.</p>
<p>These are all four possible events. Their differences are at most \(0.1\), so this pair satisfies the \((0,0.1)\)-DP comparison in both directions.</p>
<p>However, answer one has positive loss \(\ln(0.6/0.5)\). It occurs on the first database with probability \(0.6\), so</p>
\[\Pr_P[L>0]=0.6>0.1.\]
<p>The tail test counts that answer's entire probability, \(0.6\). The definition only needs to cover its excess over the neighboring probability, \(0.6-0.5=0.1\).</p>
<p>Therefore, approximate DP does not imply that the probability of loss above \(\varepsilon\) is at most \(\delta\). Nor does \(\delta\) universally identify a fraction of runs where privacy “fails.” We can still use the stronger tail test when it is convenient, as we will for Gaussian noise.</p>
''', ['L p. 3, non-equivalence qualification'], ['The tail criterion is sufficient but not necessary'], 'Enumerate all four events on a two-answer space and compute the positive-loss mass separately from the excess event probability.')

section('Gaussian noise')

card('measure-the-whole-change', 'One record changes several answers', r'''
<p>Suppose the university publishes \(k\) survey statistics together. Their answers form a vector \(\mathbf f(D)=(f_1(D),\ldots,f_k(D))\): a list containing one number per question.</p>
<p>Replacing Mira's record changes this list by \(\mathbf v=\mathbf f(D)-\mathbf f(D')\), subtracting corresponding entries. <strong>Gaussian noise uses the length of this change.</strong> For two entries, this is the familiar right-triangle length; for more entries, we add all the squared changes.</p>
<section class="statement"><h2>Definition 3 · Euclidean sensitivity</h2>
\[\|\mathbf v\|_2=\sqrt{v_1^2+\cdots+v_k^2}.\]
<p>The sensitivity is the largest possible length when one record changes:</p>
\[\Delta_2=\max_{D\sim D'}\|\mathbf v\|_2.\]
</section>
<p>For changes \((3,4)\), the length is \(\sqrt{9+16}=5\). In our survey, suppose each statistic is a fraction. One replacement changes each fraction by at most \(1/n\). Each square is therefore at most \(1/n^2\); adding \(k\) squares and taking the square root gives</p>
\[\Delta_2\le\frac{\sqrt k}{n}.\]
<p>Some question sets cannot achieve all maximum changes together, so this is an upper bound. An upper bound is enough to choose a safe noise scale.</p>
''', ['L Definition 3, pp. 3–4'], ['Vector length and Euclidean sensitivity'], 'Interpret coordinates numerically, bound each squared coordinate change by 1/n², add k bounds and take the nonnegative square root.', ['def-l2'])

card('compare-vector-lengths', 'Compare the two sensitivities', r'''
<p>Laplace noise uses the total absolute change, \(\|\mathbf v\|_1=\sum_j|v_j|\). Gaussian noise uses Euclidean length, \(\|\mathbf v\|_2\). <strong>Many small changes can have a much smaller Euclidean length than their total.</strong></p>
<p>If all \(k\) entries change by \(1/n\), the lengths are \(k/n\) and \(\sqrt k/n\). Generally,</p>
\[\|\mathbf v\|_2\le\|\mathbf v\|_1\le\sqrt k\|\mathbf v\|_2.\]
<p>Write \(a_j=|v_j|\). Expanding \((\sum_j a_j)^2\) gives \(\sum_j a_j^2\) plus nonnegative cross terms. Taking square roots proves the first inequality.</p>
<p>For the second, every squared difference \((a_i-a_j)^2\) is nonnegative. Adding over distinct pairs and expanding gives</p>
\[\begin{gathered}
0\le\sum_{i<j}(a_i-a_j)^2\\
=k\sum_j a_j^2-\left(\sum_j a_j\right)^2.
\end{gathered}\]
<p>Each square appears in \(k-1\) pairs, and each cross term appears once, explaining the equality. Move the last term to the left and take square roots to obtain the second bound.</p>
<p>Maximizing over neighbors gives \(\Delta_2\le\Delta_1\le\sqrt k\Delta_2\). With only one changed entry the lengths agree; the gain comes from changes across many entries.</p>
''', ['L norm comparison, p. 4'], ['The relation between one-norm and Euclidean sensitivity'], 'Expand the square of a sum; count each square in k-1 distinct pairs and each negative cross term once, identify the resulting difference of squares, then maximize pairwise inequalities.')

card('read-a-bell-density', 'Gaussian center and spread', r'''
<p><strong>Gaussian noise usually stays near its center.</strong> Its parameters describe the center and the spread.</p>
<section class="statement"><h2>Definition 4 · Gaussian distribution</h2><p>The notation \(Z\sim\mathcal N(\mu,\sigma^2)\) describes noise centered at \(\mu\), with standard deviation \(\sigma>0\). Its density at a possible value \(z\) is</p>
\[p(z)=\frac1{\sigma\sqrt{2\pi}}
\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right),\]
<p>Here \(\exp(a)=e^a\). The leading factor makes the total area under the curve equal one.</p></section>
''' + LABS['gaussian-figure'] + r'''
<p>The center \(\mu=\mathbb E[Z]\) is the <strong>expectation</strong>: the probability-weighted average. Averaging the squared distances from this center gives</p>
\[\mathbb E[(Z-\mu)^2]=\sigma^2.\]
<p>This is the <strong>variance</strong>. Its square root \(\sigma\), the standard deviation, has the same units as the noise.</p>
<p>A larger \(\sigma\) widens the curve and lowers its peak. Remember that \(\mathcal N(0,4)\) has standard deviation \(2\): the second parameter is its square.</p>
''', ['L Definition 4, p. 4'], ['Gaussian density, expectation, variance and standard deviation'], 'Interpret center and spread through weighted average and squared deviation; distinguish the density from interval probability and variance from its square root.', ['def-gaussian'])

card('gaussian-scaling-and-sums', 'How Gaussian noises combine', r'''
<p><strong>Multiplying noise by a number multiplies its standard deviation by that number's magnitude.</strong> Start with \(G\sim\mathcal N(0,1)\). To obtain mean \(\mu\) and standard deviation \(\sigma>0\), use \(Z=\mu+\sigma G\).</p>
<p>The mean is \(\mathbb E[Z]=\mu+\sigma\mathbb E[G]=\mu\). Also, \(Z-\mu=\sigma G\), so the average squared distance is \(\sigma^2\mathbb E[G^2]=\sigma^2\). Shifting and scaling preserves the Gaussian shape.</p>
<p>We will also add independent Gaussian noises \(Y_j\), each with mean zero and variance \(\sigma^2\). Independence means that knowing one draw does not change the probabilities of another. Multiply them by fixed numbers \(a_j\) and add:</p>
\[W=\sum_j a_jY_j.\]
<p>The mean of this sum is zero. To find its variance, expand \(W^2\). Each square contributes \(a_j^2\sigma^2\) after averaging. Each cross term contributes zero: for a fixed \(Y_i\), the independent \(Y_j\) still averages to zero. Therefore</p>
\[\operatorname{Var}(W)=\sigma^2\sum_j a_j^2.\]
<p>A further, supplied Gaussian fact says that this sum is itself Gaussian. The calculation establishes its spread; that fact establishes its shape. Together they let us analyze several noisy answers at once.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; Gaussian closure fact'], ['Scaling and adding independent Gaussian variables'], 'Compute shifted mean and squared deviation; hold one independent draw fixed to explain zero cross-term expectation, then average the square expansion and separate Gaussian closure from the variance calculation.')

card('state-the-calibration-precisely', 'Choosing the noise scale', r'''
<p><strong>One person's maximum effect determines the noise scale.</strong> For the answer vector \(\mathbf f(D)\), this effect is measured by \(\Delta_2\). The lecture's Gaussian mechanism adds an independent noise value \(Y_j\) to each answer.</p>
<section class="statement"><h2>Definition 5 · Gaussian mechanism</h2><p>Release \(M(D)=\mathbf f(D)+\mathbf Y\), where each \(Y_j\sim\mathcal N(0,\sigma^2)\). For \(\Delta_2>0\), choose</p>
\[\sigma=\frac{\Delta_2}{\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<h2>Theorem 2 · Gaussian privacy</h2><p>For \(0<\varepsilon\le1\) and \(0<\delta<1\), this mechanism is \((\varepsilon,\delta)\)-DP.</p></section>
<p>Doubling sensitivity doubles the required standard deviation. Reducing \(\varepsilon\) requires more noise. Reducing \(\delta\) also requires more noise, but only through the square root of a logarithm. The variance used in the distribution is the square of the displayed formula.</p>
<p>This exact calibration is a supplied theorem. We will calculate the privacy loss and prove a slightly larger noise scale. That explains the parameters' roles, but does not establish the sharper constant \(1.25\).</p>
<p>If \(\Delta_2=0\), no single replacement changes the answer. Replacing rows successively connects any two databases, so the answer is constant and can be released without noise.</p>
''', ['L Definition 5 and Theorem 2, p. 4'], ['Precisely calibrated Gaussian mechanism'], 'Retain the source noise coordinates Y_j and identify their coordinatewise addition; state the theorem with its full range and distinguish standard deviation from the distribution’s variance parameter and the later conservative proof.', ['def-gmechanism','thm-gaussian'])

card('expand-the-gaussian-log-ratio', 'Why Gaussian needs approximate DP', r'''
<p><strong>Extreme Gaussian answers can strongly favor one database.</strong> Consider neighboring true answers zero and \(h>0\). Subtracting the first true answer from all values lets us analyze any starting point this way, without changing density ratios.</p>
<p>Let \(p_0\) and \(p_h\) be the Gaussian densities centered at zero and \(h\), both with variance \(\sigma^2\). Their leading factors cancel. Dividing exponentials subtracts their exponents, and the logarithm removes the exponential:</p>
\[\ell(y)=\ln\frac{p_0(y)}{p_h(y)}
=\frac{(y-h)^2-y^2}{2\sigma^2}.\]
<p>Expand the square as \((y-h)^2=y^2-2hy+h^2\). The two \(y^2\) terms cancel, leaving</p>
\[\ell(y)=\frac{h^2}{2\sigma^2}-\frac{hy}{\sigma^2}.\]
<p>Now let the observed answer \(y\) become very negative. Since \(h>0\), the second term becomes very positive. The loss can therefore exceed any finite \(\varepsilon\).</p>
<p>A sufficiently far-left interval has density ratio above \(e^\varepsilon\) throughout. Integrating gives an excessive event-probability ratio too.</p>
<p>This answers endterm Q1(c): a nonzero neighboring change gives unbounded loss. Approximate DP remains possible because extreme answers are rare.</p>
''', ['L pp. 4–5; E Q1(c)'], ['Gaussian log-ratio and failure of pure DP'], 'Choose a neighboring scalar pair with means zero and h>0, explain translation, cancel density constants, expand the square and identify a far-left interval whose probability ratio exceeds every finite bound.')

card('keep-the-positive-mean', 'Mean and spread of the loss', r'''
<p>Substitute the output \(Y=\sigma G\), with \(G\sim\mathcal N(0,1)\), into the loss formula. Set \(s=h/\sigma\) and \(m=s^2/2\) to obtain</p>
\[L=m-sG.\]
<p><strong>The loss has mean \(m\), not zero:</strong> \(G\) averages to zero. Scaling \(G\) gives standard deviation \(s\).</p>
''' + LABS['gaussian-loss'] + r'''
<p>For several answers, let \(h_j=f_j(D')-f_j(D)\) and \(h^2=\sum_j h_j^2\). Independent noise makes the joint density a product. Taking the logarithm turns the product ratio into a sum of the scalar losses:</p>
\[L=\frac{h^2}{2\sigma^2}-\sum_j\frac{h_jY_j}{\sigma^2}.\]
<p>The centered sum has variance \(\sum_j(h_j/\sigma^2)^2\sigma^2=h^2/\sigma^2\). The Gaussian-sum rule therefore gives the same loss distribution: mean \(s^2/2\) and standard deviation \(s=h/\sigma\).</p>
<p>Exchanging databases reverses the \(h_j\) signs but leaves their squared sum unchanged, so both comparisons have the same mean and spread.</p>
''', ['L Gaussian-loss derivation, pp. 4–5; E Q1(c)'], ['Scalar and vector Gaussian loss retain their positive mean'], 'Substitute Y=sigma G into the scalar loss, read off its mean and spread, then use independent coordinate densities and the Gaussian-sum variance rule to derive the vector mean and spread.')

card('turn-a-gaussian-tail-into-privacy', 'Make the large losses rare', r'''
<p><strong>We need enough noise that the loss usually stays below \(\varepsilon\).</strong> We already know its form, \(L=m-sG\). The remaining task is to bound how far the Gaussian draw \(G\) can take it from its positive mean \(m\).</p>
<section class="statement"><h2>Gaussian tail bound</h2><p>For \(G\sim\mathcal N(0,1)\) and \(u>0\), the supplied probability bound is</p>
\[\Pr[|G|>u]\le2e^{-u^2/2}.\]</section>
<p>Choose \(u=\sqrt{2\ln(2/\delta)}\). Substitution makes the upper bound \(2e^{-\ln(2/\delta)}=\delta\). Thus \(|G|\le u\) with probability at least \(1-\delta\).</p>
<p>Whenever this happens, \(-G\le|G|\), so</p>
\[\begin{gathered}L=m-sG\\\le m+s|G|\le m+su.\end{gathered}\]
<p>If we choose the noise so that \(m+su\le\varepsilon\), a loss above \(\varepsilon\) can occur only in the remaining probability of at most \(\delta\). Our earlier event-splitting argument then proves approximate DP.</p>
<p>For neighboring answer distance \(h\), we have \(m=h^2/(2\sigma^2)\) and \(s=h/\sigma\). Both increase with \(h\). We can therefore check the largest permitted distance, \(h=\Delta_2\), to cover every neighboring pair.</p>
''', ['L Gaussian tail bound, p. 5'], ['A centered Gaussian tail controls the uncentered privacy loss'], 'Substitute the chosen u into the tail theorem; bound m-sG on its complement, then use event containment and the proved loss-tail criterion.', ['gaussian-tail'])

card('prove-a-conservative-scale', 'Check one noise scale', r'''
<p>To make \(m+su\le\varepsilon\), we can give at most half the budget to the fluctuation \(su\), leaving room for the mean. Retain \(u=\sqrt{2\ln(2/\delta)}\), with \(0<\varepsilon\le1\), \(0<\delta<1\), and \(\Delta_2>0\). Choose</p>
\[\sigma=\frac{2\Delta_2u}{\varepsilon}.\]
<p>Every neighboring distance satisfies \(h\le\Delta_2\). Dividing by the chosen noise scale gives</p>
\[s=\frac h\sigma\le\frac{\varepsilon}{2u},
\qquad su\le\frac\varepsilon2.\]
<p>Next check the mean. Squaring the bound on \(s\) and dividing by two gives</p>
\[m=\frac{s^2}{2}\le\frac{\varepsilon^2}{8u^2}
\le\frac\varepsilon8.\]
<p>For the last inequality, \(\delta<1\) implies \(u^2>2\ln2>1\), and \(\varepsilon\le1\) implies \(\varepsilon^2\le\varepsilon\). Adding the mean and fluctuation bounds now gives \(m+su\le5\varepsilon/8\le\varepsilon\).</p>
<p><strong>This proves approximate privacy for this noise scale, without discarding the positive mean.</strong> It explains the factor \(\Delta_2/\varepsilon\) and the square-root dependence on \(\ln(1/\delta)\). The lecture's smaller scale with \(1.25\) uses a sharper supplied theorem; this calculation does not establish that exact constant.</p>
''', ['L informal Gaussian proof, pp. 4–5; explicit corrected derivation'], ['A conservative calibration proves privacy without discarding the mean'], 'Bound su and s²/2 separately after substituting sigma; justify each positive-denominator and epsilon inequality before adding the bounds.')

card('translate-noise-into-accuracy', 'How far can the published answers be wrong?', r'''
<p><strong>Privacy chooses the noise; accuracy tells us what that noise costs.</strong> The published answer \(f_j(D)+Y_j\) differs from its true value by \(Y_j\). Since \(Y_j/\sigma\) is standard Gaussian,</p>
\[\Pr[|Y_j|>r]\le2e^{-r^2/(2\sigma^2)}.\]
<p>Here \(r\) is the tolerated error. Let \(\beta\in(0,1)\) be the allowed chance of exceeding it. This accuracy parameter is separate from the privacy allowance \(\delta\).</p>
<p>To make the displayed bound at most \(\beta\), divide by two and take logarithms. Multiplying by the negative number \(-2\sigma^2\) reverses the inequality, giving</p>
\[r^2\ge2\sigma^2\ln(2/\beta).\]
<p>Taking the nonnegative square root yields \(r=\sigma\sqrt{2\ln(2/\beta)}\) as a sufficient error radius for one answer.</p>
<p>For all \(k\) answers to be accurate together, allow failure probability \(\beta/k\) per answer. The <strong>union bound</strong> says the chance that any answer fails is at most the sum, \(k(\beta/k)=\beta\). It needs no independence: counting some overlapping failures twice only enlarges the bound.</p>
<p>Replacing \(\beta\) by \(\beta/k\) gives, with probability at least \(1-\beta\),</p>
\[\max_j|Y_j|\le\sigma\sqrt{2\ln(2k/\beta)}.\]
''', ['L Gaussian accuracy, pp. 5–6'], ['From one-coordinate Gaussian error to simultaneous accuracy'], 'Solve the exponential tail inequality with its sign reversal, then allocate beta/k per coordinate and sum failure probabilities.')

card('why-many-queries-benefit', 'When Gaussian noise helps', r'''
<p><strong>Gaussian noise can help with many answers.</strong> For \(k\) survey fractions, sensitivity bounds are \(k/n\) and \(\sqrt k/n\). Laplace scale is \(k/(\varepsilon n)\); Gaussian standard deviation is</p>
\[\sigma=\frac{\sqrt k}{\varepsilon n}
\sqrt{2\ln(1.25/\delta)}.\]
<p>Ignoring logarithmic factors, the lecture compares these error rates for small \(\varepsilon\):</p>
<table class="dp-table"><thead><tr><th>Protection and mechanism</th><th>Error rate</th></tr></thead><tbody>
<tr><td>Local DP: randomized response</td><td>\(1/(\varepsilon\sqrt n)\)</td></tr>
<tr><td>Pure central DP: Laplace</td><td>\(k/(\varepsilon n)\)</td></tr>
<tr><td>Approximate central DP: Gaussian</td><td>\(\sqrt k/(\varepsilon n)\)</td></tr></tbody></table>
<p>Local DP protects reports before collection; central DP trusts the record holder. Gaussian noise grows with \(\sqrt k\), but its \(\delta\) factor can outweigh that gain for few questions.</p>
<p>For a finite record domain \(\mathcal X\), the lecture also states the private multiplicative weights rate</p>
\[\left(\frac{\sqrt{\log|\mathcal X|}\,\log k}
{\varepsilon n}\right)^{1/2}.\]
<p>This method updates an approximate data distribution; its construction is omitted. \(\widetilde O\) hides logarithms. The supplied \(\Omega\) lower bounds rule out smaller errors only in their applicable regimes.</p>
''', ['L counting-query comparison and table, pp. 5–7'], ['The Gaussian advantage depends on the query geometry and privacy parameters'], 'Substitute the two sensitivity bounds into their respective calibrations and distinguish noise-scale units, confidence bounds and the scope of the lecture comparison.')

section('Repeated releases')

card('reuse-and-compose-carefully', 'Reuse a saved private answer', r'''
<p><strong>Calculations using only a private answer keep its guarantee.</strong> Rounding a published noisy count, without reading the records again, is an example of <strong>post-processing</strong>.</p>
<p>Let \(g\) be the rounding rule. Choose an event \(T\) about its result. Which original answers would lead to \(T\)? Exactly the set</p>
\[S=\{y:g(y)\in T\}.\]
<p>The original and rounded events describe the same runs. Their probabilities are \(P(S)\) on \(D\) and \(Q(S)\) on \(D'\). The original guarantee gives</p>
\[P(S)\le e^\varepsilon Q(S)+\delta,\]
<p>which is also the required bound for the rounded event.</p>
<p>The rule may also use fresh independent randomness. Fix its choices first and apply the argument. Averaging keeps the same bound: choice probabilities are identical on both databases and sum to one.</p>
<p>Printing one saved answer twice is therefore harmless post-processing. Running the mechanism again is different: it consults the records again and produces another observation. We must account for the two answers together.</p>
''', ['L post-processing, p. 2'], ['Post-processing preserves approximate DP'], 'Map a final event back to its original-output event, apply the same bound, and average fixed-randomness inequalities with identical weights.')

card('condition-on-the-first-answer', 'Fix the earlier answer', r'''
<p>Suppose the analyst asks about a student group only when the first noisy count is high. <strong>To compare this follow-up fairly, fix the same first answer on both neighboring databases.</strong> Otherwise the analyst might be asking two different questions.</p>
<p>Call the first and second answers \(Y_1,Y_2\). The notation \(\Pr[Y_2=b\mid Y_1=a]\) means the chance of answer \(b\) among runs whose first answer was \(a\). This is a <strong>conditional probability</strong>.</p>
<p>For example, suppose \(40\%\) of runs first produce \(a\), and half of those then produce \(b\). Both answers occur together in \(0.4(0.5)=0.2\), or \(20\%\), of runs. Generally,</p>
\[\begin{gathered}
\Pr[Y_1=a,Y_2=b]\\
=\Pr[Y_1=a]\\\cdot\Pr[Y_2=b\mid Y_1=a].
\end{gathered}\]
<p>If the first answer does not change the probabilities of the second, the answers are independent. We do not assume that here.</p>
<p>The sequence of released answers is called the <strong>transcript</strong>. Choosing questions from previous answers is called adaptive choice. Fixing an earlier answer is a step in the analysis: it makes the same follow-up rule operate on both databases. It does not claim that two actual random runs will produce the same first answer.</p>
''', ['L adaptive composition, pp. 2, 6'], ['Conditional probability and an adaptive transcript'], 'Interpret the probability of a pair as a fraction of a fraction, then distinguish fixing a common observed history from coupling actual executions.')

card('basic-composition-for-a-sequence', 'Adding repeated-release costs', r'''
<p><strong>Each new access to the records needs a privacy guarantee.</strong> For an adaptive follow-up, that guarantee must hold after any possible earlier answers have been fixed. Checking the second answer alone would miss information revealed by its relationship with the first.</p>
<section class="statement"><h2>Theorem 1 · Basic composition</h2><p>Suppose release \(i\) is \((\varepsilon_i,\delta_i)\)-DP for every fixed earlier history. Then the transcript of all \(k\) releases is</p>
\[\left(\sum_{i=1}^{k}\varepsilon_i,
\sum_{i=1}^{k}\delta_i\right)\text{-DP}.\]</section>
<p>The summation signs add the individual costs. For example, a first release with parameters \((0.2,10^{-6})\) and a follow-up with \((0.3,2\cdot10^{-6})\) together give</p>
\[(0.5,3\cdot10^{-6})\text{-DP}.\]
<p>The follow-up can be selected using the first answer, provided its guarantee holds for every fixed first answer. Further calculations using only the two saved answers then preserve the combined parameters by post-processing.</p>
<p>The lecture supplies this general approximate-DP theorem without proof. The next calculation explains the role of the transcript and proves the pure-DP version. It also shows which quantity advanced composition analyzes more carefully.</p>
''', ['L Theorem 1, p. 2'], ['Basic adaptive composition and its conditional premise'], 'State the supplied theorem with its necessary fixed-history guarantee, substitute numerical per-step parameters, and distinguish reaccess from post-processing.', ['thm-basic'])

card('why-transcript-losses-add', 'Why privacy losses add', r'''
<p><strong>Two answers combine their evidence.</strong> For transcript \((y_1,y_2)\), write \(p,q\) for probabilities on the neighbors. Conditional probability gives</p>
\[p(y_1,y_2)=p(y_1)p(y_2\mid y_1),\]
<p>and the same factorization holds for \(q\). Divide these expressions. Taking the logarithm turns the product of two ratios into a sum:</p>
\[\begin{gathered}
\ln\frac{p(y_1,y_2)}{q(y_1,y_2)}\\
=\ln\frac{p(y_1)}{q(y_1)}
+\ln\frac{p(y_2\mid y_1)}{q(y_2\mid y_1)}.
\end{gathered}\]
<p>The second term compares answers after the same first answer \(y_1\), so the analyst asks the same follow-up question. Repeating this argument gives total loss \(L_1+\cdots+L_k\), where each \(L_i\) is conditional on the earlier answers. Densities give the same calculation for continuous outputs.</p>
<p>For pure DP, each term is at most \(\varepsilon_i\). Their sum is at most \(\sum_i\varepsilon_i\). Exponentiating gives the probability-ratio bound; summing over events proves pure basic composition.</p>
<p>Approximate DP does not imply \(\Pr[L_i>\varepsilon_i]\le\delta_i\), as our binary example showed. The identity holds for positive probabilities, but approximate composition still needs the supplied theorem.</p>
''', ['L composition interpretation, pp. 2, 6'], ['Conditional transcript losses add'], 'Factor joint probabilities, divide and take logarithms while retaining identical histories; add pure-DP bounds, and explicitly distinguish the unsupported per-step tail claim from the supplied approximate composition theorem.')

card('use-the-advanced-theorem', 'Advanced composition', r'''
<p><strong>Adding every worst-case cost can overestimate the total.</strong> Advanced composition can reduce the transcript's \(\varepsilon\), using an extra allowance \(\delta'\).</p>
<section class="statement"><h2>Theorem 3 · Advanced composition</h2><p>Suppose each of \(k\) releases is \((\varepsilon,\delta)\)-DP for every fixed earlier history. For \(\varepsilon>0\), \(0\le\delta<1\) and \(0<\delta'<1\), the transcript is \((\widetilde\varepsilon,\widetilde\delta)\)-DP, where</p>
\[\begin{aligned}
\widetilde\varepsilon
&=\varepsilon\sqrt{2k\ln(1/\delta')}\\
&\quad+k\varepsilon\frac{e^\varepsilon-1}{e^\varepsilon+1},\\
\widetilde\delta&=k\delta+\delta'.
\end{aligned}\]</section>
<p>The untilded parameters describe one release; the tilded parameters describe all releases together. The first term in \(\widetilde\varepsilon\) grows with \(\sqrt k\). The second grows with \(k\), so it must also be included. Privacy losses need not have mean zero or be independent; we cannot simply assume that they cancel.</p>
<p>Choose \(k\delta+\delta'<1\) for an informative allowance. This theorem also covers adaptively chosen questions. Its full probability argument is supplied by the lecture; the preceding card proved the loss-sum identity, not this stronger bound.</p>
<p>The second term can erase the improvement. Compare both bounds at the desired total allowance.</p>
''', ['L Theorem 3, p. 6'], ['Exact advanced composition retains both epsilon terms and all delta contributions'], 'Specify every parameter and fixed-history assumption; distinguish the established loss-sum identity from the supplied probabilistic theorem.', ['thm-advanced'])

card('compare-two-privacy-budgets', 'Compare composition budgets', r'''
<p>Consider \(100\) releases, each with \(\varepsilon=0.02\) and \(\delta=10^{-7}\). Basic composition gives \((2,10^{-5})\)-DP. For advanced composition, choose an extra allowance \(\delta'=10^{-5}\).</p>
<p>Its square-root term is</p>
\[\begin{gathered}0.02\sqrt{200\ln(10^5)}\\\approx0.9597.\end{gathered}\]
<p>The second term is</p>
\[2\frac{e^{0.02}-1}{e^{0.02}+1}\approx0.0200.\]
<p>Adding gives \(\widetilde\varepsilon\approx0.9797\). Also, \(\widetilde\delta=k\delta+\delta'=2\cdot10^{-5}\).</p>
''' + LABS['composition'] + r'''
<p><strong>Here the total \(\varepsilon\) roughly halves while \(\delta\) doubles.</strong> At the same larger allowance, basic composition is also valid, with \(\varepsilon=2\). Advanced composition gives the smaller value.</p>
<p>Increase the per-release cost to see the linear term become important. Square-root growth describes the total only while that term remains smaller.</p>
''', ['L numerical interpretation of Theorem 3, p. 6'], ['Compare complete privacy budgets with the same delta'], 'Substitute each numerical value into both epsilon terms and the full delta expression; compare at a common allowance and retain the linear accumulation term.')

section('Private selection')

card('choose-an-object-by-its-score', 'Choose a course privately', r'''
<p><strong>Sometimes we need to choose a name.</strong> Students approve any number of courses, and the university wants to announce a popular one. We cannot add noise to a name; instead, we randomize which course wins.</p>
<p>Write \(q(y;D)\) for course \(y\)'s approval count on database \(D\). The aim is to select a course whose score is close to the highest.</p>
<section class="statement"><h2>Definition 6 · Selection problem</h2><p>Specify a fixed public set of candidates \(\mathcal Y\), their scores \(q(y;D)\), and a sensitivity bound \(\Delta\). Every candidate and neighboring pair must satisfy</p>
\[|q(y;D)-q(y;D')|\le\Delta.\]</section>
<p>Replacing one student's approvals changes any fixed course's score by at most one, so \(\Delta=1\). The student may change many courses' scores at once, but this bound concerns one fixed candidate.</p>
<p>Always choosing the highest score is unsafe near a tie: one changed vote can determine the published name with certainty. We will give higher-scoring courses larger selection probabilities.</p>
<p>The candidate set must be fixed publicly. Otherwise, a candidate becoming possible to select could itself disclose that someone listed it in a private record.</p>
''', ['L Definition 6 and approval voting, pp. 7–8'], ['A fixed-candidate score sensitivity differs from vector sensitivity'], 'Interpret the selected name and its numeric score, bound one score under replacement, and identify the deterministic tie change and fixed-output-space assumption.', ['def-selection'])

card('normalize-exponential-weights', 'Scores set probabilities', r'''
<p><strong>Give popular courses more weight, then choose randomly.</strong> Dividing each weight by the total gives probabilities that sum to one.</p>
<section class="statement"><h2>Definition 7 · Exponential mechanism</h2><p>For a finite nonempty candidate set, \(\Delta>0\) and \(\varepsilon\ge0\), define</p>
\[w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)}.\]
<p>Add the weights, then divide:</p>
\[\begin{gathered}A_D=\sum_{u\in\mathcal Y}w_D(u),\\p_D(y)=\frac{w_D(y)}{A_D}.\end{gathered}\]
<p>Select candidate \(y\) with probability \(p_D(y)\).</p></section>
''' + LABS['weights'] + r'''
<p>The total \(A_D\) is the normalizing constant. The lecture writes \(p_D(y)\propto w_D(y)\): every weight receives the same multiplier \(1/A_D\).</p>
<p>At \(\varepsilon=0\), all weights equal one, making every candidate equally likely. Increasing \(\varepsilon\) favors higher scores more strongly.</p>
<p>One record can change a candidate's weight and the total weight. Bounding both effects explains the factor two in the exponent.</p>
''', ['L Definition 7, p. 8'], ['Normalize exponential score weights'], 'Use positive weights, divide by their total and compute their sum to verify a probability distribution; retain the dependence of both numerator and denominator on D.', ['def-exp'])

card('bound-both-changing-factors', 'Why private selection works', r'''
<p>A candidate's probability is its weight divided by all candidates' total weight. <strong>Both quantities may change when one record changes.</strong> For neighbors \(D,D'\), the ratio splits into</p>
\[\frac{p_D(y)}{p_{D'}(y)}
=\frac{w_D(y)}{w_{D'}(y)}\frac{A_{D'}}{A_D}.\]
<p>First consider its own weight. Dividing the exponentials subtracts their exponents. Since the score increases by at most \(\Delta\),</p>
\[\begin{gathered}
\frac{w_D(y)}{w_{D'}(y)}\\
=e^{\varepsilon[q(y;D)-q(y;D')]/(2\Delta)}\\
\le e^{\varepsilon/2}.
\end{gathered}\]
<p>For the other factor, apply the same bound in the reverse direction to every candidate: \(w_{D'}(u)\le e^{\varepsilon/2}w_D(u)\). Add these inequalities over the fixed candidate set. This gives \(A_{D'}\le e^{\varepsilon/2}A_D\), so \(A_{D'}/A_D\le e^{\varepsilon/2}\).</p>
<p>Multiplying the two bounds gives \(e^{\varepsilon/2}e^{\varepsilon/2}=e^\varepsilon\). Summing the bounded answer probabilities over any event proves:</p>
<section class="statement"><h2>Theorem 4 · Selection privacy</h2><p>The exponential mechanism is pure \(\varepsilon\)-DP.</p></section>
<p>The factor two reserves half the exponent for each effect. The mechanism appears in the approximate-DP lectures, but this guarantee needs no additive allowance \(\delta\).</p>
''', ['L Theorem 4 and proof, pp. 8–9'], ['The two-factor exponential-mechanism privacy proof'], 'Bound the weight ratio by score sensitivity, sum the reverse weight bound for the normalizer, multiply, and then sum over events.', ['thm-exp'])

card('continuous-candidate-spaces', 'Choosing a real-valued candidate', r'''
<p>A candidate could be a threshold \(y\in[0,1]\), scored by \(q(y;D)\). <strong>For continuous candidates, probability comes from area.</strong></p>
<p>Keep the weight \(w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)}\). To obtain a density, divide by the total area under the weight function:</p>
\[\begin{gathered}A_D=\int_0^1 w_D(u)\,du,\\p_D(y)=\frac{w_D(y)}{A_D}.\end{gathered}\]
<p>We need \(0<A_D<\infty\); otherwise the division would not define a probability distribution. The interval and the rule used to measure area must be fixed publicly. That rule is called the <strong>base measure</strong>; here it is ordinary interval length.</p>
<p>Sensitivity still bounds each weight ratio. Integrating the reverse inequalities bounds the total-area ratio. Their product bounds the density ratio by \(e^\varepsilon\); integration over an event proves privacy.</p>
<p>An isolated best threshold has probability zero, and few nearby thresholds may score well. The next accuracy theorem assumes finitely many candidates; it does not automatically cover continuous sets.</p>
''', ['L continuous exponential mechanism, p. 8'], ['Continuous exponential selection with a fixed base measure'], 'Replace sums by integrals under the same public measuring rule, require a finite positive normalizer, and carry the two factor inequalities through integration.')

card('bound-the-chance-of-a-poor-choice', 'Avoiding a poor choice', r'''
<p><strong>A course far below the best score receives exponentially less weight.</strong> Return to a finite set of \(k=|\mathcal Y|\) courses. Let \(\mathrm{OPT}(D)=\max_y q(y;D)\) be the highest score. If the selected course is \(Y\), its score shortfall is</p>
\[R=\mathrm{OPT}(D)-q(Y;D).\]
<p>Choose a tolerated shortfall \(a>0\), and assume \(\varepsilon>0\). A poor candidate has score at most \(\mathrm{OPT}(D)-a\). Its weight is therefore at most \(e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}\).</p>
<p>The total weight \(A_D\) includes at least one best candidate, whose weight is \(e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}\). Use the upper bound on the poor candidate's weight and this lower bound on the total. Its selection probability is at most</p>
\[\begin{gathered}
\frac{e^{\varepsilon(\mathrm{OPT}(D)-a)/(2\Delta)}}
{e^{\varepsilon\mathrm{OPT}(D)/(2\Delta)}}\\
=e^{-\varepsilon a/(2\Delta)}.
\end{gathered}\]
<p>The common optimum cancels when the exponents subtract. There are at most \(k\) poor candidates. Adding their probabilities gives</p>
\[\Pr[R\ge a]\le k e^{-\varepsilon a/(2\Delta)}.\]
<p>We can now choose how large \(a\) must be to make the probability of such a poor choice acceptably small.</p>
''', ['L Theorem 5 proof, p. 9'], ['Exponential selection has a quantitative shortfall bound'], 'Bound each poor weight above and the normalizer below by a best weight; cancel the shared optimum and sum across at most k poor candidates.')

card('solve-for-a-useful-score-gap', 'Guarantee the selected score', r'''
<p>Suppose we want a poor choice to occur with probability at most \(\beta\), where \(0<\beta<1\). The lecture calls this accuracy parameter \(\delta\); we use \(\beta\) to distinguish it from the privacy allowance.</p>
<p>Start from \(k e^{-\varepsilon a/(2\Delta)}\le\beta\). Divide by \(k\) and take logarithms:</p>
\[-\frac{\varepsilon a}{2\Delta}\le\ln(\beta/k).\]
<p>Multiplying by \(-2\Delta/\varepsilon\) reverses the inequality. Since \(-\ln(\beta/k)=\ln(k/\beta)\), it suffices to choose</p>
\[a=\frac{2\Delta}{\varepsilon}\ln(k/\beta).\]
<section class="statement"><h2>Theorem 5 · Selection quality</h2><p>For \(k\) candidates and \(\varepsilon,\Delta>0\), the exponential mechanism satisfies</p>
\[\Pr\!\left[R\ge\frac{2\Delta}{\varepsilon}\ln\frac{k}{\beta}\right]\le\beta.\]</section>
<p>For \(1000\) courses, \(\Delta=1\), \(\varepsilon=0.5\) and \(\beta=0.01\), the threshold is \(4\ln(100000)\approx46.1\) votes. With probability at least \(99\%\), the selected course is less than \(46.1\) votes below the best.</p>
<p><strong>The number of candidates enters only through a logarithm.</strong> This helps when choosing among many courses. Privacy remains pure \(\varepsilon\)-DP; \(\beta\) describes selection quality. The factor \(2\Delta\) is essential, despite its omission in one explanatory line of the lecture.</p>
''', ['L Theorem 5 and example, p. 9'], ['Solve the exponential-mechanism utility threshold'], 'Solve the exponential inequality with its sign reversal, retain the factor two and distinguish the failure probability for score quality from privacy.', ['thm-utility'])

section('Sparse histograms')

card('publish-only-stable-bins', 'A sparse private histogram', r'''
<p><strong>A huge category set need not require a huge publication.</strong> A histogram counts how many records fall in each category. With \(n\) records, at most \(n\) categories have positive counts, even if the category set has size \(2^n\).</p>
<p>However, simply publishing occupied categories can expose one person's category. Endterm Q2(b) avoids this by adding noise and suppressing small counts.</p>
<section class="statement"><h2>StableHistogram</h2><p>For \(\varepsilon>0\), \(0<\delta<1\), set noise scale \(b=2/\varepsilon\) and threshold</p>
\[\tau=1+b\ln(2/\delta).\]
<p>An empty bin stays zero. For each positive count \(c_j\), independently draw \(Z_j\sim\operatorname{Lap}(0,b)\) and form \(u_j=c_j+Z_j\). Publish</p>
\[\widetilde c_j=\begin{cases}
u_j,&u_j\ge\tau,\\
0,&u_j<\tau.
\end{cases}\]</section>
<p>Laplace noise has symmetric density \(e^{-|z|/b}/(2b)\), so positive and negative noise are equally likely. The released histogram lists only the nonzero pairs \((j,\widetilde c_j)\). Any omitted category means zero, so the list preserves the whole histogram while storing at most \(n\) pairs.</p>
<p>Privacy needs two cases: a bin that stays occupied, and a singleton that disappears. The threshold handles the second case.</p>
''', ['E Q2(b.1–b.3); P Laplace distribution'], ['Sparse histogram mechanism and its two privacy cases'], 'Explain counts, Laplace noise, thresholding and sparse representation; distinguish positive-count neighbors from a bin whose existence changes.')

card('protect-a-bin-that-stays-present', 'A bin stays occupied', r'''
<p>Suppose one record replacement changes a category count from \(c\) to \(c'\), with both counts positive. <strong>Both inputs receive Laplace noise, so the usual noise comparison applies.</strong> Also, \(|c-c'|\le1\).</p>
<p>Before thresholding, the noisy count has density</p>
\[p_c(y)=\frac1{2b}e^{-|y-c|/b}.\]
<p>The common leading factors cancel in the ratio, giving</p>
\[\frac{p_c(y)}{p_{c'}(y)}
=\exp\!\left(\frac{|y-c'|-|y-c|}{b}\right).\]
<p>To bound the exponent, write \(y-c'=(y-c)+(c-c')\). The triangle inequality says</p>
\[|y-c'|\le|y-c|+|c-c'|.\]
<p>Subtracting \(|y-c|\) shows that the exponent's numerator is at most \(1\). Since \(b=2/\varepsilon\), the density ratio is at most \(e^{1/b}=e^{\varepsilon/2}\). Integrating over any event proves the \(\varepsilon/2\) privacy comparison.</p>
<p>Thresholding afterward uses only the noisy count, so post-processing preserves the bound. This proves Q2(b.2).</p>
<p>The reasoning would fail if one count were zero: that input gets no noise and returns zero with certainty. We must analyze that case separately, rather than treating an empty bin as another noisy count.</p>
''', ['E Q2(b.2); P Laplace privacy proof'], ['Positive-count changes cost at most epsilon/2'], 'Cancel density constants, subtract exponents, use the distance inequality and count sensitivity, substitute the noise scale, and apply fixed threshold post-processing.')

card('protect-a-bin-that-can-disappear', 'A singleton can disappear', r'''
<p>If one record replacement empties a bin, that bin previously had count one. <strong>The two outputs agree unless the noisy singleton passes the threshold.</strong> The empty input always returns zero; the singleton is published only if \(1+Z\ge\tau\).</p>
<p>For Laplace scale \(b\) and \(r\ge0\), the supplied one-sided tail is \(\Pr[Z\ge r]=\tfrac12e^{-r/b}\). Since \(\tau-1=b\ln(2/\delta)\), the publication probability is</p>
\[\begin{gathered}
p=\Pr[Z\ge\tau-1]\\
=\tfrac12e^{-\ln(2/\delta)}=\delta/4.
\end{gathered}\]
<p>Except for that probability, both inputs publish zero. Every event's probability therefore differs by at most \(\delta/4\), in either direction. This is a \((0,\delta/4)\) comparison, which is stronger than the exam's required \((\varepsilon/2,\delta/2)\) bound.</p>
<p>The preceding positive-count case also satisfies that weaker bound. A record replacement affects at most two bins: it removes one record from a category and adds one to another. The bin noises are independent, so each comparison still holds after fixing the other bin's output. Basic composition adds the two costs to \((\varepsilon,\delta)\).</p>
<p>Unchanged bins have identical independent distributions, adding no cost. This proves Q2(b.3–4).</p>
''', ['E Q2(b.3–b.4)'], ['Singleton survival and the full histogram privacy guarantee'], 'Compute the Laplace tail at the threshold, bound all-event differences by disagreement probability, and compose the two changed-bin comparisons.')

card('account-for-deleted-counts', 'The error from suppression', r'''
<p><strong>A discarded count has error even when its added noise was small.</strong> To analyze accuracy, suppose every noise draw satisfies \(|Z_j|\le r\).</p>
<p>If a noisy count is retained, its error is just \(|Z_j|\), at most \(r\). If it is suppressed, its published value is zero and its error is the entire true count \(c_j\).</p>
<p>Suppression occurs when \(c_j+Z_j<\tau\). Subtracting the noise and bounding its magnitude gives</p>
\[\begin{gathered}c_j<\tau-Z_j\\\le\tau+|Z_j|\le\tau+r.\end{gathered}\]
<p>Thus even a discarded count has error below \(\tau+r\). Empty bins remain exact. The same bound covers every branch of the mechanism.</p>
''' + LABS['histogram'] + r'''

<p>Suppression changes which noisy values survive, so zero-mean noise no longer establishes unbiasedness. For Q2(b.5), we instead bound all absolute errors with high probability.</p>
''', ['E Q2(b.5)'], ['Accuracy includes retained, empty and suppressed bins'], 'Split by the algorithm branches, rearrange the deletion inequality and bound negative noise by its absolute magnitude before taking a uniform bound.')

card('make-all-noises-small-together', 'One error bound for all bins', r'''
<p><strong>Only occupied bins can have a large noise draw.</strong> There are at most \(n\) of them. The Laplace tail \(\Pr[|Z_j|>r]=e^{-r/b}\) and the union bound give</p>
\[\begin{gathered}\Pr[\text{some }|Z_j|>r]\\\le ne^{-r/b}.\end{gathered}\]
<p>Choose \(r=b\ln(n/\beta)\), where \(\beta\) is the allowed accuracy-failure probability. Substitution makes the upper bound \(\beta\). With probability at least \(1-\beta\), the preceding card then bounds every count's error by \(\tau+r\).</p>
<p>For Q2(b.5), use \(\beta=1/n\), \(n\ge2\), \(\delta\le1/n\) and \(\varepsilon\le\ln(2/\delta)\). To keep the calculation readable, abbreviate \(B=\ln(2/\delta)/\varepsilon\). Then</p>
\[r=\frac4\varepsilon\ln n\le4B.\]
<p>This uses \(\ln n\le\ln(2/\delta)\). The other assumption gives \(B\ge1\), so \(\tau=1+2B\le3B\). Adding noise and suppression errors yields</p>
\[\max_j|\widetilde c_j-c_j|
\le\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>with probability at least \(1-1/n\). The number of all possible categories does not appear: empty bins receive no noise and have no error.</p>
''', ['E Q2(b.5)'], ['Derive the simultaneous histogram error and constant seven'], 'Apply a union bound to at most n noises, solve for r, and use each exam parameter condition explicitly to bound r by 4B and threshold by 3B.')

section('Private learning')

card('make-a-stable-learner-private', 'Let the training blocks vote', r'''
<p><strong>If many training blocks produce the same prediction rule, a private vote can recover that rule.</strong> This is the idea behind endterm Q2(d).</p>
<p>A learner \(A\) turns training records into a prediction rule, or hypothesis. It is <strong>super-stable</strong> if one fixed rule \(h^\ast\) appears with probability at least \(3/4\) when training on \(m\) independent samples from population distribution \(\mathcal P\). The learner is deterministic; only the sampled records are random.</p>
<p>Divide \(n=tm\) records into \(t\) fixed, disjoint blocks \(S_j\), each of size \(m\). Train on every block to obtain \(h_j=A(S_j)\). Treat these \(t\) rules as category labels and run StableHistogram on them. Publish the label with the largest noisy count, using public rules for ties or an entirely suppressed histogram.</p>
<p>Replacing one record affects only one block, hence at most one hypothesis label. The two label lists are neighboring inputs, so the histogram's \((\varepsilon,\delta)\)-DP guarantee applies.</p>
<p>Choosing the largest released count is post-processing, proving Q2(d.1). Privacy needs the fixed partition; super-stability will ensure useful results.</p>
''', ['E Q2(d.1–d.2)'], ['Fixed-block privacy transfer for the super-stable learner'], 'Define the population, deterministic learner and fixed hypothesis, then map one raw-record replacement to at most one histogram-label replacement and apply post-processing.')

card('count-independent-block-votes', 'Why one rule wins the vote', r'''
<p><strong>Super-stability makes each block a likely vote for the same rule \(h^\ast\).</strong> Assume all original records are independent population samples. The fixed disjoint blocks are then independent, as are the deterministic rules learned from them.</p>
<p>Let \(I_j=1\) when block \(j\) returns \(h^\ast\), and zero otherwise. This indicator's average value is its chance of being one, at least \(3/4\). The total vote count \(C=\sum_{j=1}^t I_j\) therefore has mean \(\mathbb E[C]\ge0.75t\), because expectations add.</p>
<p>We need more than an average. The supplied <strong>Hoeffding bound</strong> says that a sum of \(t\) independent variables in \([0,1]\) falls at least \(at\) below its mean with probability at most \(e^{-2ta^2}\), for \(a>0\).</p>
<p>If \(C<0.7t\), it is at least \(0.05t\) below its mean. Substitute \(a=0.05\):</p>
\[\begin{gathered}\Pr[C<0.7t]\le e^{-2t(0.05)^2}\\=e^{-t/200}.\end{gathered}\]
<p>Outside this unlikely event, \(h^\ast\) has at least \(70\%\) of all votes. Every other rule together has at most \(30\%\), so no individual competitor has more than \(30\%\).</p>
<p>We have a lead of at least \(0.4t\) votes. The last step is to check that histogram noise and suppression cannot erase this lead.</p>
''', ['E Q2(d.2); P Hoeffding bound'], ['Concentrate the number of blocks returning the stable hypothesis'], 'Compute indicator expectations, add them, verify independent bounded variables and substitute a downward mean gap of .05t into the stated Hoeffding theorem.')

card('preserve-the-winning-gap', 'Keep the winner after noise', r'''
<p><strong>The winning lead must exceed errors on both competing counts.</strong> There are \(n=tm\) original records, but the histogram receives only \(t\) labels. Apply its accuracy bound at size \(t\), not \(n\).</p>
<p>Since \(t\le n\), the exam assumption \(\delta\le1/n\) implies \(\delta\le1/t\). For \(t\ge2\) and \(\varepsilon\le\ln(2/\delta)\), every count error is at most</p>
\[\eta=\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>except with probability \(1/t\). This includes suppressed counts. When the vote bound also holds, the desired rule's estimate is at least \(0.7t-\eta\), and every competitor's is at most \(0.3t+\eta\).</p>
<p>For a strict win, require</p>
\[0.7t-\eta>0.3t+\eta.\]
<p>Subtract \(0.3t\) and add \(\eta\) to get \(0.4t>2\eta\), or \(t>5\eta\). Also, \(t\ge200\ln n\) makes the vote-failure bound \(e^{-t/200}\le1/n\).</p>
<p>If the available \(t=n/m\) satisfies both conditions, the union bound gives success probability at least \(1-1/n-1/t\). A sufficient choice is \(t>\max\{200\ln n,5\eta\}\). This has the requested \(\widetilde O(\ln(1/\delta)/\varepsilon)\) dependence, with logarithmic factors hidden. It is feasible only when that many training blocks are available.</p>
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
