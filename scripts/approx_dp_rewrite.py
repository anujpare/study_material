"""Connected approximate-DP chapter, authored independently of the old routes.

Every mathematical step needed by the next card is visible in the card body.
The named Gaussian and composition theorems are identified as supplied results;
the elementary arguments around them do not masquerade as their full proofs.
"""

SOURCES = {
    'L': 'Lecture 26–27–28: Approximate Differential Privacy, typed notes, PDF pages 1–10',
    'E': '2025 PETS Endterm (Solution), Q1(c), Q2(b), Q2(d)',
    'W8': 'Exercise Sheet 8 solution, Problem 2(a)',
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
    r'The random-record example here releases an index and its record with certainty. It is an explicit variant of W8 Q2(a), whose mechanism releases a sampled record only with probability one half.',
    r'The Gaussian derivation retains the positive privacy-loss mean. A separately derived conservative scale is not claimed to prove the sharper \(1.25\) calibration.',
    r'The classic Gaussian theorem is restricted to \(0<\varepsilon\le1\) and \(0<\delta<1\). Zero sensitivity is handled as a data-independent release.',
    r'The counting-query sensitivities on L pp. 3–4 are upper bounds for arbitrary query families. Gaussian standard deviation grows with \(\sqrt{\ln(1/\delta)}\); variance grows with \(\ln(1/\delta)\).',
    r'Advanced composition retains the denominator \(e^{\varepsilon_0}+1\). Its full adaptive theorem is supplied, not inferred from independent mean-zero losses.',
    r'The exponential mechanism uses a fixed public candidate space. Continuous spaces also need a fixed base measure and a finite positive normalizer. The finite-candidate utility theorem retains \(2\Delta\), omitted in one sentence on L p. 9; accuracy failure is called \(\beta\).',
    r'StableHistogram is an endterm application. The exact singleton-survival probability is \(\delta/4\), within the solution’s looser \(\delta/2\) bound. Suppression error is included; the thresholded estimator is not asserted to be unbiased.',
    r'The stable-learning application distinguishes the original \(N\) records from the \(t\) block labels. An explicit Hoeffding bound supplies the course solution’s concentration step, and the winning-gap calculation retains the privacy parameters.',
]

SOURCE_INTRO = r'''<p>This connected chapter covers all thirteen boxed definitions and results in lectures 26–28. Its final seven cards apply the same proof tools to the actual endterm’s stable histogram and stable learner. Both earlier approximate-DP routes now lead here.</p>'''
SOURCE_CONTEXT = r'''<p>Each claim is either derived in visible steps or introduced as a named result with its assumptions. The source issue notes distinguish corrected transcription, deliberate scope choices, and an elementary conservative proof from the sharper supplied Gaussian theorem. Interactive figures evaluate the displayed formulas; they do not estimate privacy by sampling.</p><p>The core selection argument treats finite public candidates. The lecture also allows continuous candidates: integrate the weights instead of summing them, using one fixed public rule for measuring candidate regions, such as ordinary length. This rule is called the base measure. The integrated weight must be finite and positive; the same weight and normalizer inequalities can then be integrated over events. The displayed utility theorem uses a finite candidate count.</p>'''

CARDS = []
REASONING_AUDIT = {}


def card(ident, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=ident, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[ident] = [dict(claim=claim, justification=justification)
                            for claim, justification in reasoning]


card('allow-a-small-excess', 'Keep the comparison; allow a small excess', 'The relaxed guarantee', r'''
<p>Suppose a university releases a randomized summary of student records. Write \(D\sim D^{\prime}\) when the databases contain the same number \(n\) of records and differ in at most one student’s record. An event \(S\) is any collection of published answers an observer could recognize.</p>
<p>Pure DP forbids an event that is possible under \(D\) but impossible under \(D^{\prime}\), however tiny its probability. We will permit a bounded excess while still comparing the <em>same event</em> in both worlds.</p>
<section class="statement"><h2>Definition 1 · Approximate DP</h2><p>A randomized mechanism \(M:\mathcal X^n\to\mathcal Y\) takes a list of \(n\) records from the record set \(\mathcal X\) and publishes an answer in \(\mathcal Y\). It is \((\varepsilon,\delta)\)-DP when, for every \(D\sim D^{\prime}\) and every measurable \(S\subseteq\mathcal Y\),</p>
\[\begin{gathered}\Pr[M(D)\in S]\\\le e^\varepsilon\Pr[M(D^{\prime})\in S]+\delta.\end{gathered}\]
<p>Here \(\varepsilon\ge0\) and \(0\le\delta<1\). The probabilities come from the mechanism’s randomness.</p></section>
<p>If the neighboring probability is zero, the first probability may be at most \(\delta\). Setting \(\delta=0\) recovers pure DP. Because the definition covers every ordered neighboring pair, it also applies after exchanging the two databases. The next question is how to control this excess for every event at once.</p>
''', ['L pp. 1–2'], ['Fixed-size replacement adjacency', 'Events and approximate DP'], [
    ('The definition permits a rare previously impossible event.', 'Substitute a zero neighboring event probability into the event inequality.'),
    ('The guarantee applies in both directions.', 'The universal quantifier ranges over ordered neighboring pairs; replacement adjacency is symmetric.'),
], boxes=['def-approx'])

card('one-event-one-allowance', 'Several small differences can form one large difference', 'The relaxed guarantee', r'''
<p>Checking individual answers is insufficient: an observer can combine them into one event. Consider two possible output distributions, \(P\) under \(D\) and \(Q\) under \(D^{\prime}\), with proposed parameters \(\varepsilon=0\) and \(\delta=0.1\).</p>
<div class="adpr-lab" data-course-lab="events">
<table><thead><tr><th>Answer</th><th>\(P\)</th><th>\(Q\)</th></tr></thead><tbody>
<tr><td>\(a\)</td><td>\(0.3\)</td><td>\(0.2\)</td></tr><tr><td>\(b\)</td><td>\(0.3\)</td><td>\(0.2\)</td></tr><tr><td>\(c\)</td><td>\(0.2\)</td><td>\(0.3\)</td></tr><tr><td>\(d\)</td><td>\(0.2\)</td><td>\(0.3\)</td></tr></tbody></table>
<p>Choose \(S\). With \(\varepsilon=0\), test both directions using \(|P(S)-Q(S)|\le0.1\).</p><div class="adpr-choices"><label><input type="checkbox" data-param="a" value="0" checked>\(a\)</label><label><input type="checkbox" data-param="b" value="1">\(b\)</label><label><input type="checkbox" data-param="c" value="2">\(c\)</label><label><input type="checkbox" data-param="d" value="3">\(d\)</label></div>
<p class="adpr-readout">\(P(S)=\) <output data-value="p">0.30</output>; \(Q(S)=\) <output data-value="q">0.20</output>.<br>\(P(S)-Q(S)=\) <output data-value="gap">0.10</output>.</p><p data-value="verdict">Both directions meet the proposed bound.</p></div>
<p>Every singleton passes. But choosing \(S=\{a,b\}\) gives \(P(S)=0.6\) and \(Q(S)=0.4\), so the excess is \(0.2>\delta\). This neighboring pair fails the definition.</p>
<p>Adding singleton inequalities would add a new \(\delta\) for each answer. The definition grants only one \(\delta\) for the entire event. Our proof method must account for the combined probability of problematic answers.</p>
''', ['L pp. 2–3'], ['Event quantifier', 'Why pointwise additive bounds do not suffice'], [
    ('All singleton inequalities can pass while DP fails.', 'Enumerate the four singleton differences, then sum the probabilities of a and b into one event.'),
    ('The interactive readout proves only the selected event test.', 'It computes event probabilities exactly from the fixed four-entry distributions; it never infers global DP from one passing event.'),
], requires=['allow-a-small-excess'])

card('a-random-record-can-leak', 'A small allowance can still permit disclosure', 'The relaxed guarantee', r'''
<p>How small should \(\delta\) be? Consider a deliberately revealing mechanism. It chooses an index \(J\) uniformly from \(\{1,\ldots,n\}\), then publishes \((J,x_J)\): the index and its true record.</p>
<p>Let neighboring databases differ only at index \(j\). Imagine running both mechanisms with the same random index \(J\). Their outputs agree whenever \(J\ne j\); disagreement is possible only with probability \(1/n\).</p>
<p>For any event \(S\), the first output can belong to \(S\) while the second does not only on a disagreement. Consequently,</p>
\[\begin{gathered}\Pr[M(D)\in S]\\\le\Pr[M(D^{\prime})\in S]+\frac1n.\end{gathered}\]
<p>The same argument works in reverse. This mechanism is therefore \((0,1/n)\)-DP, although every execution reveals someone’s record.</p>
<p>This example motivates choosing \(\delta\) much smaller than \(1/n\). The lecture writes \(\delta=o(1/n)\), meaning \(n\delta\to0\) as \(n\) grows. It is a design goal that excludes this guarantee, not a claim that every mechanism advertised with \(\delta=1/n\) leaks. A more private mechanism also satisfies looser parameter bounds.</p>
''', ['L p. 2', 'W8 Q2(a), adapted example'], ['Coupling an index choice', 'Population-scale meaning of delta'], [
    ('Random indexed disclosure is (0,1/n)-DP.', 'Couple the two runs with the same uniform index. The indicators of any event can differ only when the changed index is selected.'),
    ('A loose advertised delta does not prove a mechanism leaks.', 'If an event inequality holds for one delta it also holds for any larger delta.'),
], requires=['one-event-one-allowance'])

card('sample-before-taking-the-log', 'First sample an answer; then measure its evidence', 'A usable proof method', r'''
<p>To identify answers that favor one database, write \(p_D(y)\) and \(p_{D^{\prime}}(y)\) for their probabilities. Their ratio tells us how much more likely the observed answer \(y\) is under \(D\).</p>
<section class="statement"><h2>Definition 2 · Privacy loss</h2><p>First draw \(Y\sim M(D)\). Then evaluate</p>
\[L=\ln\frac{p_D(Y)}{p_{D^{\prime}}(Y)}.\]</section>
<p>The natural logarithm \(\ln r\) is the exponent satisfying \(e^{\ln r}=r\). Thus \(L>\varepsilon\) means the answer’s likelihood ratio exceeds \(e^\varepsilon\). For continuous answers, use probability <em>densities</em> in this ratio, not the zero probability of a single point.</p>
<div class="adpr-lab" data-course-lab="loss"><p>Here \(P(1)=3/4\) and \(Q(1)=1/4\). Inspect each possible sampled answer.</p><div class="adpr-buttons"><button type="button" data-param="answer" data-answer="1" aria-pressed="true">\(Y=1\)</button><button type="button" data-param="answer" data-answer="0" aria-pressed="false">\(Y=0\)</button></div><p>Under \(P\), this answer has probability <output data-value="mass">0.75</output>; its ratio is <output data-value="ratio">3.000</output> and its log-ratio is <output data-value="loss">1.099</output>.</p></div>
<p>So \(L=\ln3\) with probability \(3/4\), and \(L=-\ln3\) with probability \(1/4\). The sampling distribution is part of the definition. If the numerator is positive and the denominator zero, the loss is \(+\infty\).</p>
''', ['L p. 3', 'E Q1(c)'], ['Ordered privacy loss', 'Probability law versus likelihood ratio'], [
    ('The privacy loss is random even with fixed neighboring databases.', 'The output Y is drawn from the numerator distribution before its deterministic log-ratio is evaluated.'),
    ('The binary loss takes the stated values with unequal masses.', 'For answer 1 divide 3/4 by 1/4; for answer 0 divide 1/4 by 3/4; retain the numerator probabilities as sampling masses.'),
], requires=['a-random-record-can-leak'], boxes=['def-loss'])

card('a-tail-bound-proves-events', 'Convert a bound on bad answers into every event bound', 'A usable proof method', r'''
<p>Suppose every ordered neighboring pair satisfies \(\Pr[L>\varepsilon]\le\delta\), with \(Y\) sampled under \(D\). Let \(B\) contain answers with loss above \(\varepsilon\), and let \(G\) contain the remaining answers.</p>
<p>On \(G\), exponentiating the loss bound gives \(p_D(y)\le e^\varepsilon p_{D^{\prime}}(y)\). Sum this inequality over the good part of any event \(S\); for densities, integrate instead. The bad part has probability at most \(\delta\). Writing \(P\) and \(Q\) for the two output laws,</p>
\[\begin{aligned}P(S)&=P(S\cap G)\\&\quad+P(S\cap B)\\&\le e^\varepsilon Q(S\cap G)+\delta\\&\le e^\varepsilon Q(S)+\delta.\end{aligned}\]
<p>This proves approximate DP. Bounding \(\Pr[|L|>\varepsilon]\) also suffices because \(\{L>\varepsilon\}\subseteq\{|L|>\varepsilon\}\).</p>
<p>The criterion is sufficient, not necessary. For \(P=(0.6,0.4)\), \(Q=(0.5,0.5)\), every event differs by at most \(0.1\), so the pair satisfies \((0,0.1)\)-DP. Yet \(\Pr_P[L>0]=0.6\). The definition bounds the <em>excess probability</em> of an event; this proof bounds the entire probability of its bad answers.</p>
''', ['L p. 3, Eq. (2)'], ['Good/bad event decomposition', 'Sufficient versus necessary condition'], [
    ('The one-sided loss-tail condition implies approximate DP.', 'Split any event into G and B, use the likelihood-ratio bound on G, and charge at most delta for B.'),
    ('The tail criterion is not necessary.', 'On a two-point space the only nontrivial events are the singletons; both differences are 0.1, while the positive-loss singleton has P mass 0.6.'),
], requires=['sample-before-taking-the-log'])

card('measure-the-whole-change', 'Measure how far one student can move the answer', 'Constructing Gaussian noise', r'''
<p>Suppose the university releases \(k\) statistics together. Write their answer vector as \(\mathbf f(D)=(f_1(D),\ldots,f_k(D))\). We need a single number bounding the change of this entire vector when one record changes.</p>
<section class="statement"><h2>Definition 3 · Euclidean sensitivity</h2><p>For each neighboring pair, let \(\mathbf v=\mathbf f(D)-\mathbf f(D^{\prime})\) be its change vector. Then</p>
\[\begin{gathered}\Delta_2=\max_{D\sim D^{\prime}}\|\mathbf v\|_2,\\\|\mathbf v\|_2=\sqrt{\sum_{j=1}^k v_j^2}.\end{gathered}\]
<p>The norm squares each coordinate change, adds these squares, and takes the square root.</p></section>
<p>For example, let each \(f_j\) be the fraction of students satisfying some condition. A replacement changes each count by at most one, so each fraction changes by at most \(1/n\). Therefore,</p>
\[\Delta_2\le\sqrt{k(1/n)^2}=\frac{\sqrt{k}}n.\]
<p>The corresponding sum of absolute changes is at most \(k/n\), giving the bound \(\Delta_1\le k/n\) used by the Laplace mechanism. These are upper bounds: restrictions on the queries can make the actual sensitivities smaller. We will see why Gaussian noise depends on the square-root expression.</p>
''', ['L pp. 3–4'], ['Vector-valued query', 'Euclidean sensitivity', 'Counting-query bounds'], [
    ('Normalized k-query sensitivity is at most sqrt(k)/n.', 'Bound each coordinate change by 1/n, square it, sum k bounds, and take a square root.'),
    ('The corresponding L1 bound is k/n.', 'Sum the k absolute coordinate bounds; do not assert every query family attains it.'),
], requires=['a-tail-bound-proves-events'], boxes=['def-l2'])

card('read-a-bell-density', 'Read the Gaussian formula as a noise distribution', 'Constructing Gaussian noise', r'''
<p>We need noise concentrated near zero, with a controllable scale. A Gaussian distribution has a bell-shaped density: probabilities are areas beneath its curve.</p>
<section class="statement"><h2>Definition 4 · Gaussian distribution</h2><p>Writing \(Z\sim\mathcal N(\mu,\sigma^2)\), with \(\sigma>0\), means that the density at \(z\in\mathbb R\) is</p>
\[\frac1{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right).\]</section>
<p>The mean \(\mu\) locates the center. The standard deviation \(\sigma\) measures spread; its square \(\sigma^2\) is the variance, the expected squared distance from the mean. The prefactor makes the total area one.</p>
<figure class="adpr-figure"><svg viewBox="0 0 300 92" role="img" aria-label="Symmetric Gaussian density centered at its mean"><path class="adpr-axis" d="M10 80H290 M150 80V8"/><path class="adpr-curve" d="M10.0 79.85 L14.0 79.78 L18.0 79.70 L22.0 79.58 L26.0 79.43 L30.0 79.22 L34.0 78.96 L38.0 78.61 L42.0 78.17 L46.0 77.62 L50.0 76.92 L54.0 76.07 L58.0 75.03 L62.0 73.78 L66.0 72.28 L70.0 70.53 L74.0 68.49 L78.0 66.15 L82.0 63.50 L86.0 60.54 L90.0 57.27 L94.0 53.73 L98.0 49.93 L102.0 45.93 L106.0 41.77 L110.0 37.54 L114.0 33.31 L118.0 29.17 L122.0 25.21 L126.0 21.53 L130.0 18.23 L134.0 15.38 L138.0 13.08 L142.0 11.39 L146.0 10.35 L150.0 10.00 L154.0 10.35 L158.0 11.39 L162.0 13.08 L166.0 15.38 L170.0 18.23 L174.0 21.53 L178.0 25.21 L182.0 29.17 L186.0 33.31 L190.0 37.54 L194.0 41.77 L198.0 45.93 L202.0 49.93 L206.0 53.73 L210.0 57.27 L214.0 60.54 L218.0 63.50 L222.0 66.15 L226.0 68.49 L230.0 70.53 L234.0 72.28 L238.0 73.78 L242.0 75.03 L246.0 76.07 L250.0 76.92 L254.0 77.62 L258.0 78.17 L262.0 78.61 L266.0 78.96 L270.0 79.22 L274.0 79.43 L278.0 79.58 L282.0 79.70 L286.0 79.78 L290.0 79.85"/></svg><figcaption>This standard Gaussian density peaks at \(z=\mu=0\). The vertical scale is enlarged; probabilities are areas beneath the density, not its height at one point.</figcaption></figure>
<p>For noise we choose \(\mu=0\). If \(G\sim\mathcal N(0,1)\), then \(Z=\sigma G\) has distribution \(\mathcal N(0,\sigma^2)\): multiplying every horizontal distance by \(\sigma\) stretches the bell. Equivalently, substituting \(g=z/\sigma\) in the density supplies both the exponent and the factor \(1/\sigma\).</p>
''', ['L p. 4'], ['Density, mean, variance and standard deviation', 'Standardizing Gaussian noise'], [
    ('Scaling a standard Gaussian produces the stated noise distribution.', 'The change of variable g=z/sigma divides the density by sigma and replaces g squared by z squared/sigma squared.'),
    ('The displayed prefactor and mean/variance are properties of the defined Gaussian family.', 'The card explicitly presents these as the distribution’s definition and standard parameters; it does not claim their integrals were derived.'),
], requires=['measure-the-whole-change'], boxes=['def-gaussian'])

card('state-the-calibration-precisely', 'Choose noise from a theorem with stated conditions', 'Constructing Gaussian noise', r'''
<p>We can now specify the mechanism. Compute the private answer vector, then add a fresh Gaussian noise coordinate to each entry.</p>
<section class="statement"><h2>Definition 5 · Gaussian mechanism</h2>
\[M(D)=\mathbf f(D)+\mathbf Z.\]
<p>Draw the coordinates independently, each with \(Z_j\sim\mathcal N(0,\sigma^2)\), where</p>
\[\sigma=\frac{\Delta_2}{\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<h2>Theorem 2 · Privacy guarantee</h2><p>If \(\Delta_2>0\), \(0<\varepsilon\le1\), and \(0<\delta<1\), this mechanism is \((\varepsilon,\delta)\)-DP.</p></section>
<p>This is the course’s supplied calibration theorem. Its square is the variance, so using the displayed expression as the variance would choose the wrong noise. If \(\Delta_2=0\), neighboring answers agree and releasing the answer directly is private.</p>
<p>The formula says that a larger possible change requires proportionally larger noise, whereas smaller \(\varepsilon\) or \(\delta\) requires more noise. The next four cards explain the privacy-loss argument and prove a slightly more conservative scale. That elementary proof explains the dependence on the parameters; the sharper constant \(1.25\) belongs to this supplied theorem.</p>
''', ['L p. 4; proof discussion pp. 4–5'], ['Independent vector noise', 'Classic Gaussian calibration', 'Theorem assumptions'], [
    ('The classic scale yields approximate DP in the stated parameter range.', 'Apply supplied Lecture Theorem 2 exactly, with independent Gaussian coordinates and Euclidean sensitivity.'),
    ('Zero sensitivity needs no noise.', 'Every neighboring pair has identical deterministic query outputs, so every event has equal probability.'),
    ('Parameter changes affect noise in the stated direction.', 'Inspect positive multiplicative factors: Delta2 is proportional, epsilon is in the denominator, and decreasing delta increases the logarithm.'),
], requires=['read-a-bell-density'], boxes=['def-gmechanism', 'thm-gaussian'])

card('expand-the-gaussian-log-ratio', 'Derive the privacy loss before bounding it', 'Why Gaussian privacy works', r'''
<p>Start with one statistic. Subtract the first database’s true answer from both possible releases. This common translation leaves likelihood ratios unchanged, so the two output laws become \(\mathcal N(0,\sigma^2)\) and \(\mathcal N(h,\sigma^2)\), where \(h\) is the neighboring change. By reflecting the axis if necessary, take \(h\ge0\).</p>
<p>At an observed value \(y\), the two density prefactors are equal and cancel. Dividing exponentials subtracts their exponents, and taking \(\ln\) removes the exponential:</p>
\[\begin{gathered}\ell(y)=\ln\frac{p_0(y)}{p_h(y)}\\=\frac{(y-h)^2-y^2}{2\sigma^2}\\=\frac{y^2-2hy+h^2-y^2}{2\sigma^2}\\=\frac{h^2}{2\sigma^2}-\frac{hy}{\sigma^2}.\end{gathered}\]
<p>The quadratic terms cancel, leaving a straight line in \(y\). For \(h>0\), choose a sufficiently negative tail \(S\) so that \(\ell(y)>\varepsilon\) throughout it. Then \(p_0(y)>e^\varepsilon p_h(y)\) on this positive-probability tail. Integrating gives \(P_0(S)>e^\varepsilon P_h(S)\), violating pure DP. Approximate DP can still hold if this excess probability is sufficiently small.</p>
''', ['L pp. 4–5', 'E Q1(c)'], ['Density-ratio algebra', 'Why Gaussian noise requires relaxation'], [
    ('The Gaussian privacy loss is affine in the output.', 'Cancel the common normalization, subtract exponents, expand (y-h)^2, and cancel y^2.'),
    ('A nonzero Gaussian shift rules out finite pure DP.', 'The affine loss is unbounded on a tail with positive Gaussian mass, so a tail event violates any fixed likelihood-ratio bound.'),
], requires=['state-the-calibration-precisely'])

card('keep-the-positive-mean', 'The loss fluctuates around a positive mean', 'Why Gaussian privacy works', r'''
<p>Now sample the answer from the first database: \(Y=\sigma G\), where \(G\sim\mathcal N(0,1)\). Substituting it into the line we derived gives</p>
\[L=\frac{h^2}{2\sigma^2}-\frac h\sigma G.\]
<p>Write \(s=h/\sigma\) and \(m=s^2/2\), so \(L=m-sG\).</p>
<p>Thus the loss has mean \(m\) and standard deviation \(s\). The mean is positive, not zero. Increasing noise reduces both its average size and its fluctuations.</p>
<div class="adpr-lab" data-course-lab="gaussian-loss"><label>Relative change \(s=h/\sigma\): <output data-value="s">0.50</output><input type="range" min="0.1" max="2" step="0.05" value="0.5" data-param="s"></label><label>Possible draw \(G\): <output data-value="g">0.0</output><input type="range" min="-4" max="4" step="0.1" value="0" data-param="g"></label><p>\(m=\) <output data-value="mean">0.125</output>; \(L=m-sG=\) <output data-value="loss">0.125</output>.</p></div>
<p>The vector case uses the same calculation with \(h=\|\mathbf f(D^{\prime})-\mathbf f(D)\|_2\). Writing \(h_j\) for each coordinate change, the log density ratio is</p>
\[L=\frac{h^2}{2\sigma^2}-\sum_j\frac{h_jZ_j}{\sigma^2}.\]
<p>A Gaussian closure rule says that a linear combination of independent centered Gaussian variables is Gaussian, with variance equal to the sum of squared coefficients times their variances. Here that variance is \(\sum_jh_j^2/\sigma^2=h^2/\sigma^2=s^2\). So the same loss distribution applies to vectors.</p>
''', ['L pp. 4–5', 'E Q1(c)'], ['Nonzero Gaussian privacy-loss mean', 'Reduction from vectors to one Gaussian loss'], [
    ('The scalar loss has mean s^2/2 and standard deviation s.', 'Substitute Y=sigma G into the derived affine loss and use E[G]=0 and Var(G)=1.'),
    ('Euclidean sensitivity controls the vector loss.', 'Expand independent Gaussian log densities coordinatewise and apply the explicitly stated Gaussian linear-combination rule; the summed variance is h squared/sigma squared.'),
], requires=['expand-the-gaussian-log-ratio'])

card('turn-a-gaussian-tail-into-privacy', 'Keep the loss threshold above its mean', 'Why Gaussian privacy works', r'''
<p>We need to bound the chance that \(L=m-sG\) exceeds \(\varepsilon\). The course supplies the following probability bound.</p>
<section class="statement"><h2>Gaussian tail bound</h2><p>For \(G\sim\mathcal N(0,1)\) and \(u>0\),</p>
\[\Pr[|G|>u]\le2e^{-u^2/2}.\]</section>
<p>Choose \(u=\sqrt{2\ln(2/\delta)}\). Substitution makes the right side \(2e^{-\ln(2/\delta)}=\delta\). Since \(|L-m|=s|G|\), all but probability \(\delta\) lies within distance \(su\) of the mean.</p>
<p>Consequently, a sufficient condition for privacy is</p>
\[\underbrace{m+su}_{\text{upper good loss}}\le\varepsilon.\]
<p>Indeed, whenever \(|G|\le u\), we have \(L\le m+su\le\varepsilon\). Therefore \(\{L>\varepsilon\}\subseteq\{|G|>u\}\), and our good/bad-event proof gives DP.</p>
<p>Both \(m=h^2/(2\sigma^2)\) and \(s=h/\sigma\) increase with \(h\ge0\). It therefore suffices to check this condition at the largest permitted shift \(h=\Delta_2\). This is a sufficient test, not the exact boundary of Gaussian privacy.</p>
''', ['L p. 5'], ['Gaussian tail theorem', 'Explicit privacy-loss tail implication'], [
    ('The chosen u has two-sided Gaussian tail at most delta.', 'Substitute u squared=2 ln(2/delta) into the supplied bound.'),
    ('m+s u <= epsilon proves privacy.', 'On |G|<=u the loss is at most the threshold; the bad-loss event is contained in the Gaussian tail, so apply the previous event proof.'),
    ('Checking sensitivity suffices for all neighbors.', 'Both nonnegative terms in m+s u are monotone in the norm h of the neighboring query change.'),
], requires=['keep-the-positive-mean'], boxes=['gaussian-tail'])

card('prove-a-conservative-scale', 'Derive one noise scale that passes the test', 'Why Gaussian privacy works', r'''
<p>We can now choose a noise scale and verify it, without discarding the mean. Assume \(0<\varepsilon\le1\), \(0<\delta<1\), and \(\Delta_2>0\). Keep \(u=\sqrt{2\ln(2/\delta)}\), and choose</p>
\[\sigma=\frac{2\Delta_2u}{\varepsilon}.\]
<p>For any neighbor shift \(h\le\Delta_2\), dividing by this scale gives \(s=h/\sigma\le\varepsilon/(2u)\). Hence the fluctuation term obeys \(su\le\varepsilon/2\).</p>
<p>For the mean term, square the same bound. Because \(\delta<1\) implies \(u^2=2\ln(2/\delta)>1\), and \(\varepsilon\le1\),</p>
\[m=\frac{s^2}{2}\le\frac{\varepsilon^2}{8u^2}\le\frac\varepsilon8.\]
<p>Adding the two contributions gives \(m+su\le5\varepsilon/8\le\varepsilon\). The previous card’s sufficient condition now proves \((\varepsilon,\delta)\)-DP.</p>
<p>This argument explains why noise scales as \(\Delta_2\sqrt{\ln(1/\delta)}/\varepsilon\): sensitivity controls the shift, a tail bound controls rare losses, and \(\varepsilon\) limits their size. Its constant is conservative. For the smaller classic scale containing \(1.25\), use the supplied Gaussian theorem; this simpler tail test need not certify that scale.</p>
''', ['L pp. 4–5, rigorous completion of the informal argument'], ['Conservative Gaussian proof', 'Separating an exact theorem from a weaker sufficient proof'], [
    ('The selected scale satisfies m+s u <= epsilon.', 'Bound s by epsilon/(2u), bound s u by epsilon/2, and use u squared>1 and epsilon<=1 to bound s squared/2 by epsilon/8.'),
    ('This proof does not establish the classic 1.25 constant.', 'Its explicitly derived scale is larger; the classical calibration is separately invoked as Lecture Theorem 2.'),
], requires=['turn-a-gaussian-tail-into-privacy'])

card('translate-noise-into-accuracy', 'Use the same tail bound for a different question', 'Accuracy and many answers', r'''
<p>Privacy asks how two neighboring output laws compare. Accuracy asks how far one noisy answer lies from its own true value. For a coordinate, the error is \(|Z_j|\), where \(Z_j/\sigma\sim\mathcal N(0,1)\).</p>
<p>Let \(\beta\in(0,1)\) be an accuracy failure probability. We use a different letter from privacy’s \(\delta\). The tail theorem gives</p>
\[\Pr[|Z_j|>r]\le2e^{-r^2/(2\sigma^2)}.\]
<p>To make the right side at most \(\beta\), divide by \(2\), take logarithms, and reverse the inequality when multiplying by a negative number:</p>
\[\begin{aligned}-\frac{r^2}{2\sigma^2}&\le\ln(\beta/2),\\r^2&\ge2\sigma^2\ln(2/\beta).\end{aligned}\]
<p>Thus \(r=\sigma\sqrt{2\ln(2/\beta)}\) bounds one coordinate’s error with probability at least \(1-\beta\).</p>
<p>For all \(k\) coordinates together, the probability of at least one failure is at most the sum of the \(k\) failure probabilities. Assigning each coordinate probability \(\beta/k\) therefore gives</p>
\[\max_j|Z_j|\le\sigma\sqrt{2\ln(2k/\beta)}\]
<p>with probability at least \(1-\beta\). This last step is the union bound; it does not need independence.</p>
''', ['L p. 5'], ['Accuracy failure versus privacy delta', 'Tail inversion', 'Union bound'], [
    ('The one-coordinate radius has failure at most beta.', 'Invert the supplied tail inequality with the displayed logarithm and sign reversal.'),
    ('The simultaneous radius has failure at most beta.', 'Apply the one-coordinate bound with beta/k and add k failure probabilities.'),
], requires=['prove-a-conservative-scale'])

card('why-many-queries-benefit', 'Connect the noise advantage to the sensitivity calculation', 'Accuracy and many answers', r'''
<p>Return to \(k\) normalized counting queries on \(n\) students. We proved \(\Delta_2\le\sqrt{k}/n\). Substituting this bound into the classic Gaussian calibration gives a sufficient per-coordinate standard deviation</p>
\[\sigma=\frac{\sqrt{k}}{n\varepsilon}\sqrt{2\ln(1.25/\delta)}.\]
<p>For comparison, the vector Laplace mechanism uses scale \(b=\Delta_1/\varepsilon\), for which the general bound was \(\Delta_1\le k/n\). Using that bound gives \(b=k/(n\varepsilon)\).</p>
<p>The sensitivity contribution therefore grows as \(\sqrt{k}\) for Gaussian noise and as \(k\) for this Laplace calibration. Gaussian noise pays the additional factor involving \(\delta\). To compare actual accuracy at a chosen confidence level, substitute these scales into their respective tail formulas; standard deviation and Laplace scale are not themselves identical error guarantees.</p>
<p>For example, with \(k=100\), \(n=10{,}000\), \(\varepsilon=1\), and \(\delta=10^{-6}\), the Gaussian scale is approximately \(0.00530\), while the Laplace scale is \(0.0100\). These values follow directly from the two displayed calibrations. Restricting the query family may lower either sensitivity, so the actual neighboring change should always be checked first.</p>
''', ['L pp. 3–5'], ['Substitution into mechanism scales', 'Conditional Gaussian advantage'], [
    ('The Gaussian counting-query scale is the displayed expression.', 'Substitute the previously established Euclidean sensitivity upper bound into Theorem 2.'),
    ('The numerical scales are approximately .00530 and .0100.', 'Evaluate sqrt(100)/(10000) times sqrt(2 ln(1.25e6)), and 100/10000, at epsilon 1.'),
    ('The comparison is not a universal optimality claim.', 'It compares the two supplied calibrations using general sensitivity bounds and explicitly separates their accuracy-tail factors.'),
], requires=['translate-noise-into-accuracy'])

card('reuse-and-compose-carefully', 'Distinguish reusing an answer from asking again', 'Composing releases', r'''
<p>After releasing \(M(D)\), suppose we round it using a fixed function \(g\). For any event \(T\) about the rounded answer, define \(S=\{y:g(y)\in T\}\). The event \(g(M(D))\in T\) is exactly \(M(D)\in S\), so the original DP inequality applies unchanged. This proves deterministic post-processing.</p>
<p>Randomized post-processing also preserves privacy when its extra randomness is independent of the database: condition on that randomness, apply the same argument, then average the inequalities.</p>
<p>A fresh access to the records needs a new privacy guarantee. The course supplies the following general composition result.</p>
<section class="statement"><h2>Theorem 1 · Basic composition</h2><p>If release \(i\) is \((\varepsilon_i,\delta_i)\)-DP for every fixed earlier transcript, the complete sequence of \(k\) releases is</p>
\[\left(\sum_{i=1}^k\varepsilon_i,\ \sum_{i=1}^k\delta_i\right)\text{-DP}.\]</section>
<p>The next query may depend on previous answers; the conditional guarantee must still hold for each history. Merely knowing the marginal privacy of outputs that share hidden randomness is insufficient. We will examine why transcript probabilities lead to composition, then state the sharper theorem.</p>
''', ['L p. 2'], ['Post-processing event preimage', 'Conditional adaptive composition'], [
    ('Data-independent post-processing preserves the parameters.', 'Translate the final event through g; for random g condition on its independent coins and average the resulting event inequalities.'),
    ('The sequential parameters add under conditional guarantees.', 'Invoke supplied Lecture Theorem 1 with each fixed-history mechanism satisfying its stated parameters; do not infer it from marginal guarantees.'),
], requires=['why-many-queries-benefit'], boxes=['thm-basic'])

card('why-transcript-losses-add', 'Products of conditional probabilities become sums of loss', 'Composing releases', r'''
<p>Consider a transcript of two answers \(Y_1,Y_2\). The second algorithm may depend on the first answer. We want the likelihood ratio of the complete pair.</p>
<p>Write \(p\) for probabilities under \(D\) and \(q\) under \(D^{\prime}\). The probability rule for a pair multiplies the first probability by the second conditional probability:</p>
\[\begin{gathered}p(y_1,y_2)\\=p(y_1)\,p(y_2\mid y_1).\end{gathered}\]
<p>Apply this rule under both databases, divide, and use \(\ln(ab)=\ln a+\ln b\):</p>
\[\begin{gathered}\ln\frac{p(y_1,y_2)}{q(y_1,y_2)}\\
=\ln\frac{p(y_1)}{q(y_1)}\\
\quad+\ln\frac{p(y_2\mid y_1)}{q(y_2\mid y_1)}.\end{gathered}\]
<p>Both conditional probabilities use the <em>same observed history</em> \(y_1\). Repeating this factorization gives total loss \(L_1+\cdots+L_k\). It requires no independence between released answers.</p>
<p>Under pure per-step DP, each conditional loss is at most its \(\varepsilon_i\), so their sum is at most \(\sum_i\varepsilon_i\). Approximate DP can have unbounded losses, as Gaussian noise showed. Thus summing finite worst-case losses does not prove approximate composition.</p>
''', ['L pp. 2, 6'], ['Transcript chain rule', 'Conditional versus independent releases'], [
    ('Transcript privacy losses add.', 'Factor each joint probability into conditional probabilities, divide matching factors, and apply the logarithm product identity.'),
    ('Pure composition follows directly from per-step loss bounds.', 'Apply each conditional pure-DP ratio bound at the common history, then sum the logarithms.'),
    ('The same worst-case-loss argument does not prove approximate composition.', 'Gaussian loss is unbounded despite approximate DP, so finite per-step worst-case bounds do not follow from the premise.'),
], requires=['reuse-and-compose-carefully'])

card('use-the-advanced-theorem', 'Spend an extra allowance to bound the accumulated loss', 'Composing releases', r'''
<p>Basic composition charges every release its full privacy parameter. A stronger theorem controls the accumulated loss more carefully, in exchange for an additional allowance \(\delta^{\prime}\).</p>
<section class="statement"><h2>Theorem 3 · Advanced composition</h2><p>Suppose each of \(k\) mechanisms is \((\varepsilon_0,\delta_0)\)-DP conditional on every earlier history. For \(\varepsilon_0>0\), \(0\le\delta_0<1\), and \(0<\delta^{\prime}<1\), their sequence is \((\widetilde\varepsilon,\widetilde\delta)\)-DP, where</p>
\[\begin{aligned}\widetilde\varepsilon
&=\varepsilon_0\sqrt{2k\ln(1/\delta^{\prime})}\\
&\quad+k\varepsilon_0\frac{e^{\varepsilon_0}-1}{e^{\varepsilon_0}+1},\\
\widetilde\delta&=k\delta_0+\delta^{\prime}.\end{aligned}\]</section>
<p>The first term is a fluctuation allowance; the second is a positive accumulation term. Keeping the second term matters: losses do not behave like independent mean-zero noise, and the theorem also covers adaptive choices.</p>
<p>This is a supplied course theorem, not a consequence of the chain rule alone. The chain rule explains which random quantity the theorem controls. Its additional probability allowance is added to the existing \(k\delta_0\); it does not replace that contribution. For an informative approximate-DP guarantee, choose parameters with \(\widetilde\delta<1\).</p>
''', ['L p. 6'], ['Advanced composition with exact drift coefficient', 'Additional delta allowance'], [
    ('The displayed parameters guarantee adaptive composition.', 'Apply supplied Lecture Theorem 3 with a uniform per-history pair, retaining its exact denominator exp(epsilon0)+1.'),
    ('The chain rule alone does not prove the advanced theorem.', 'Factorization gives the sum of losses but no concentration or expectation bound; the theorem supplies those nontrivial controls.'),
], requires=['why-transcript-losses-add'], boxes=['thm-advanced'])

card('compare-two-privacy-budgets', 'Calculate both bounds before choosing one', 'Composing releases', r'''
<p>Take \(\varepsilon_0=0.02\), \(k=100\), \(\delta_0=10^{-7}\), and extra allowance \(\delta^{\prime}=10^{-5}\). Basic composition gives \(\varepsilon=100(0.02)=2\) and \(\delta=10^{-5}\).</p>
<p>For advanced composition, substitution gives a fluctuation term about \(0.9597\) and an accumulation term about \(0.0200\), hence \(\widetilde\varepsilon\approx0.9797\). Its total additive allowance is \(100(10^{-7})+10^{-5}=2\cdot10^{-5}\).</p>
<div class="adpr-lab" data-course-lab="composition"><label>Releases \(k\): <output data-value="k">100</output><input type="range" min="1" max="500" step="1" value="100" data-param="k"></label><label>Per-release \(\varepsilon_0\): <output data-value="epsilon">0.020</output><input type="range" min="0.005" max="0.10" step="0.005" value="0.02" data-param="epsilon"></label><p>With the same fixed \(\delta_0,\delta^{\prime}\), basic \(\varepsilon=\) <output data-value="basic">2.000</output>, advanced \(\widetilde\varepsilon=\) <output data-value="advanced">0.980</output>.<br>Advanced \(\widetilde\delta=\) <output data-value="delta">0.0000200</output>.</p></div>
<p>For a fair comparison at the larger \(\widetilde\delta\), the basic guarantee also remains valid: enlarging the right side of the DP inequality cannot invalidate it. Choose the smaller of the two \(\varepsilon\) bounds at that allowance.</p>
<p>Advanced composition need not win for every setting. Its first term grows as \(\sqrt{k}\), but its positive second term grows as \(k\) when \(\varepsilon_0\) stays fixed. Calling the whole bound “square-root growth” would omit that second contribution.</p>
''', ['L p. 6'], ['Evaluating an advanced bound', 'Comparing guarantees at the same delta'], [
    ('The default advanced epsilon is approximately .9797.', 'Evaluate .02 sqrt(200 ln 100000)+2(exp(.02)-1)/(exp(.02)+1); the two terms are .959705 and .0199993.'),
    ('Both epsilon bounds may be compared at the larger delta.', 'A mechanism satisfying a smaller additive allowance also satisfies a larger one by monotonicity of the event inequality.'),
    ('The complete bound is not always proportional to sqrt(k).', 'Its exact second term is k times a fixed positive quantity when epsilon0 is fixed.'),
], requires=['use-the-advanced-theorem'])

card('choose-an-object-by-its-score', 'Sometimes we want one good choice, not every statistic', 'Private selection', r'''
<p>Suppose students approve courses and the university wants to announce one popular course. The desired answer is a course name. We need probabilities over names, rather than a noisy numeric vector.</p>
<section class="statement"><h2>Definition 6 · Selection problem</h2><p>Let \(\mathcal Y\) be a fixed public set of candidates. A score \(q(y;D)\in\mathbb R\) measures how good candidate \(y\) is on database \(D\). Require a uniform bound \(\Delta\) such that, for every candidate and every neighboring pair,</p>
\[|q(y;D)-q(y;D^{\prime})|\le\Delta.\]</section>
<p>For approval voting, let \(q(y;D)\) count students approving course \(y\). Replacing one student changes any <em>fixed course’s</em> count by at most one, so \(\Delta=1\). The same student may change many course counts, but the definition controls one candidate’s score at a time.</p>
<p>Always selecting the highest score can abruptly change the announced name when one vote changes. Instead, we will make higher scores more likely while keeping every public candidate possible. Fixing the candidate set matters: privately adding or removing a possible name could itself disclose a record.</p>
''', ['L pp. 7–8'], ['Fixed-candidate score sensitivity', 'Approval voting'], [
    ('Approval-vote score sensitivity is one.', 'For one fixed candidate, the replaced record contributes either zero or one before and after the replacement.'),
    ('Deterministic maximization can disclose a change.', 'A one-vote change can switch a tied or near-tied winner, creating an output event of probability one versus zero.'),
], requires=['compare-two-privacy-budgets'], boxes=['def-selection'])

card('normalize-exponential-weights', 'Turn scores into probabilities that add to one', 'Private selection', r'''
<p>We want two properties: larger scores should get larger probabilities, and a bounded score change should cause only a bounded probability ratio. Exponentials help because \(e^a/e^b=e^{a-b}\).</p>
<section class="statement"><h2>Definition 7 · Exponential mechanism</h2><p>For finite nonempty \(\mathcal Y\), \(\Delta>0\), and \(\varepsilon\ge0\), define</p>
\[\begin{gathered}w_D(y)=e^{\varepsilon q(y;D)/(2\Delta)},\\A_D=\sum_{u\in\mathcal Y}w_D(u),\\p_D(y)=\frac{w_D(y)}{A_D}.\end{gathered}\]
<p>Sample the announced candidate \(Y\) from \(p_D\).</p></section>
<p>The positive normalizer \(A_D\) makes the probabilities sum to one. The candidate \(u\) merely indexes the denominator’s sum.</p>
<div class="adpr-lab" data-course-lab="weights"><label>Privacy parameter \(\varepsilon\): <output data-value="epsilon">0.20</output><input type="range" min="0" max="1" step="0.02" value="0.2" data-param="epsilon"></label><p>For \(\Delta=1\), compare three course scores.</p><div class="adpr-prob"><span>\(q(a;D)=40\)</span><output data-value="a">57.4%</output><div class="adpr-track"><div data-bar="a"></div></div></div><div class="adpr-prob"><span>\(q(b;D)=35\)</span><output data-value="b">34.8%</output><div class="adpr-track"><div data-bar="b"></div></div></div><div class="adpr-prob"><span>\(q(c;D)=20\)</span><output data-value="c">7.8%</output><div class="adpr-track"><div data-bar="c"></div></div></div></div>
<p>At \(\varepsilon=0\), all weights equal one, so selection is uniform. Increasing \(\varepsilon\) increases the weight ratio between better and worse candidates.</p>
''', ['L p. 8'], ['Exponential weight normalization', 'Fixed output measure'], [
    ('The weights define a probability distribution.', 'Every weight is positive, the finite sum is positive, and summing w/A gives A/A=1.'),
    ('Zero epsilon produces uniform selection.', 'All exponents become zero, each weight becomes one, and the normalizer is the candidate count.'),
    ('The interactive probabilities use the defined mechanism.', 'Compute all three exponentiated scores with a common constant subtracted for numerical stability, then divide by their sum.'),
], requires=['choose-an-object-by-its-score'], boxes=['def-exp'])

card('bound-both-changing-factors', 'The normalizer changes too', 'Private selection', r'''
<p>To prove privacy, fix neighboring databases and one candidate \(y\). Dividing its two normalized probabilities exposes two factors:</p>
\[\frac{p_D(y)}{p_{D^{\prime}}(y)}=\frac{w_D(y)}{w_{D^{\prime}}(y)}\frac{A_{D^{\prime}}}{A_D}.\]
<p>Score sensitivity bounds the first one. Subtracting the exponents gives</p>
\[\begin{gathered}\frac{w_D(y)}{w_{D^{\prime}}(y)}\\=e^{\frac{\varepsilon}{2\Delta}[q(y;D)-q(y;D^{\prime})]}\\\le e^{\varepsilon/2}.\end{gathered}\]
<p>For the second factor, apply the same bound in the reverse direction to every candidate \(u\): \(w_{D^{\prime}}(u)\le e^{\varepsilon/2}w_D(u)\). Add those inequalities. Because both databases use the same public candidates, this gives \(A_{D^{\prime}}\le e^{\varepsilon/2}A_D\).</p>
<p>Multiplying the two bounds gives \(p_D(y)\le e^\varepsilon p_{D^{\prime}}(y)\). Summing over any event proves the DP event inequality.</p>
<section class="statement"><h2>Theorem 4 · Exponential privacy</h2><p>The exponential mechanism is pure \(\varepsilon\)-DP under the preceding fixed-space and score-sensitivity assumptions.</p></section>
<p>The denominator \(2\Delta\) allocates half of the exponent bound to the candidate’s weight and half to the changing normalizer. Treating the normalizers as equal would lose this part of the proof.</p>
''', ['L pp. 8–9'], ['Weight ratio and normalizer ratio', 'Pure DP event proof'], [
    ('Each factor in the probability ratio is at most exp(epsilon/2).', 'Use the absolute score-sensitivity bound for the candidate ratio, and sum its reverse-direction version to bound the normalizer ratio.'),
    ('The pointwise multiplicative bound proves pure DP.', 'Sum or integrate p_D(y)<=exp(epsilon)p_Dprime(y) over any event; there is no additive allowance to multiply.'),
], requires=['normalize-exponential-weights'], boxes=['thm-exp'])

card('bound-the-chance-of-a-poor-choice', 'Compare a poor candidate with the best weight', 'Private selection', r'''
<p>Privacy alone would allow uniform selection. To measure usefulness, let \(k=|\mathcal Y|\) and define \(\mathrm{OPT}=\max_y q(y;D)\), the best attainable score on the fixed database. The random shortfall \(R=\mathrm{OPT}-q(Y;D)\) is the score lost by our choice. Assume \(\varepsilon>0\) and \(\Delta>0\).</p>
<p>Call a candidate poor if its score is at least \(a>0\) below the best. Its weight is at most \(e^{\varepsilon(\mathrm{OPT}-a)/(2\Delta)}\). Meanwhile, the denominator \(A_D\) includes a best candidate’s weight, so \(A_D\ge e^{\varepsilon\mathrm{OPT}/(2\Delta)}\).</p>
<p>Dividing these two bounds cancels the shared optimum term:</p>
\[\begin{aligned}p_D(y)&\le\frac{e^{\varepsilon(\mathrm{OPT}-a)/(2\Delta)}}{e^{\varepsilon\mathrm{OPT}/(2\Delta)}}\\&=e^{-\varepsilon a/(2\Delta)}.\end{aligned}\]
<p>There are at most \(k\) poor candidates. Adding their probabilities gives</p>
\[\Pr[R\ge a]\le k e^{-\varepsilon a/(2\Delta)}.\]
<p>The exponential decay rewards a larger allowed score gap; the factor \(k\) accounts for all possible poor choices. This step explains why candidate count will enter the final accuracy guarantee through a logarithm.</p>
''', ['L p. 9'], ['Bounding a candidate using the best weight', 'Summing bad-outcome probabilities'], [
    ('Each poor candidate has probability at most exp(-epsilon a/(2Delta)).', 'Bound its numerator by the low-score threshold and the denominator below by a best weight, then cancel exponents.'),
    ('Total poor-selection probability is at most k times that bound.', 'Poor-candidate events are disjoint and there are at most k; sum the individual bounds.'),
], requires=['bound-both-changing-factors'])

card('solve-for-a-useful-score-gap', 'Choose the score gap from the desired confidence', 'Private selection', r'''
<p>Let \(\beta\in(0,1)\) be the tolerated probability of selecting a poor course. We now solve the previous bound for the gap \(a\), keeping the direction of each inequality:</p>
\[\begin{aligned}k e^{-\varepsilon a/(2\Delta)}&\le\beta,\\-\frac{\varepsilon a}{2\Delta}&\le\ln(\beta/k),\\a&\ge\frac{2\Delta}{\varepsilon}\ln(k/\beta).\end{aligned}\]
<p>The second line divides by \(k\) and takes the increasing logarithm. The third multiplies by \(-2\Delta/\varepsilon\), which reverses the inequality.</p>
<section class="statement"><h2>Theorem 5 · Utility guarantee</h2><p>For \(k\) fixed public candidates, \(\Delta>0\), \(\varepsilon>0\), and \(0<\beta<1\), the score shortfall \(R=\mathrm{OPT}-q(Y;D)\) satisfies</p>
\[\Pr\!\left[R\ge\frac{2\Delta}{\varepsilon}\ln\frac{k}{\beta}\right]\le\beta.\]</section>
<p>For \(k=1000\), \(\varepsilon=0.5\), \(\Delta=1\), and \(\beta=0.01\), the threshold is \(4\ln(100000)\approx46.1\) votes. Thus, except with probability at most \(0.01\), the chosen score loses fewer than \(46.1\) votes relative to the best.</p>
<p>This \(\beta\) concerns answer quality. The mechanism’s privacy is still pure DP: no privacy \(\delta\) was spent. The lecture uses the letter \(\delta\) for this accuracy failure, which we distinguish here.</p>
''', ['L p. 9'], ['Solving exponential utility inequality', 'Accuracy versus privacy probabilities'], [
    ('The utility threshold is 2Delta/epsilon times ln(k/beta).', 'Divide the bad-choice probability bound by k, take logarithms, multiply by a negative quantity and reverse the inequality.'),
    ('The voting example is approximately 46.1 votes.', 'Substitute 2Delta/epsilon=4 and k/beta=100000 into the derived expression.'),
], requires=['bound-the-chance-of-a-poor-choice'], boxes=['thm-utility'])

card('publish-only-stable-bins', 'Use the additive allowance to release a sparse histogram', 'Endterm application', r'''
<p>The endterm asks for a histogram over a potentially enormous category set. If \(n\) records occupy at most \(n\) categories, explicitly releasing noise for every empty category would destroy that useful sparsity.</p>
<p>Simply releasing every occupied category is not private: a category occupied once may disappear after one replacement. The approximate guarantee lets us make the release of such a fragile category sufficiently unlikely.</p>
<section class="statement"><h2>StableHistogram · Endterm construction</h2><p>Let \(c_j\) be category \(j\)’s count. For \(\varepsilon>0\), \(0<\delta<1\), set</p>
\[\begin{gathered}b=\frac2\varepsilon,\\\tau=1+b\ln(2/\delta).\end{gathered}\]
<p>If \(c_j=0\), output zero without adding noise. Otherwise draw independent \(Z_j\sim\operatorname{Lap}(0,b)\), meaning centered Laplace noise with scale \(b\). Form \(u_j=c_j+Z_j\), and release</p>
\[\widehat c_j=\begin{cases}u_j,&u_j\ge\tau,\\0,&u_j<\tau.\end{cases}\]</section>
<p>Publish only nonzero pairs \((j,\widehat c_j)\); absent pairs mean zero. The output has at most \(n\) entries because empty categories can never become nonzero. We next prove why the chosen scale and threshold protect both ordinary count changes and a newly appearing category.</p>
''', ['E Q2(b.1–b.3)'], ['Sparse output representation', 'Stable histogram algorithm'], [
    ('Publishing all occupied labels can violate privacy.', 'A singleton category is always present before a replacement and absent afterward, giving an event with probabilities one and zero.'),
    ('StableHistogram has at most n nonzero entries.', 'Only originally occupied categories receive noise, and at most n categories can be occupied by n records.'),
], requires=['solve-for-a-useful-score-gap'])

card('protect-a-bin-that-stays-present', 'An ordinary count change uses half the privacy parameter', 'Endterm application', r'''
<p>Fix neighboring databases. First consider a category whose two counts \(c,c^{\prime}\) are both positive. A replacement changes this count by at most one. Before thresholding, the release centered at \(c\) has Laplace density</p>
\[p_c(y)=\frac1{2b}e^{-|y-c|/b}.\]
<p>The common density prefactor cancels, leaving</p>
\[\frac{p_c(y)}{p_{c^{\prime}}(y)}=\exp\!\left(\frac{|y-c^{\prime}|-|y-c|}{b}\right).\]
<p>The triangle inequality gives \(|y-c^{\prime}|\le|y-c|+|c-c^{\prime}|\). Subtracting \(|y-c|\) therefore bounds the exponent’s numerator by \(|c-c^{\prime}|\le1\). Since \(b=2/\varepsilon\),</p>
\[\begin{gathered}p_c(y)\le e^{1/b}p_{c^{\prime}}(y)\\=e^{\varepsilon/2}p_{c^{\prime}}(y).\end{gathered}\]
<p>Integrating over any event proves \(\varepsilon/2\)-DP for this pair of positive counts. The fixed rule “replace values below \(\tau\) by zero” is post-processing, so it preserves the same guarantee.</p>
<p>This argument cannot cover a zero count: the algorithm deliberately skips noise there. We must compare that different branch with a singleton count directly. That comparison is where the additive allowance enters.</p>
''', ['E Q2(b.2)', 'P Laplace-mechanism proof'], ['Laplace density ratio', 'Thresholding as post-processing'], [
    ('A positive-to-positive bin change is epsilon/2-DP.', 'Cancel Laplace density constants, apply the triangle inequality to bound the exponent numerator by one, and substitute b=2/epsilon.'),
    ('Thresholding preserves that pairwise guarantee.', 'The same fixed threshold map is used in both worlds, so apply the proved post-processing event-preimage argument.'),
], requires=['publish-only-stable-bins'])

card('protect-a-bin-that-can-disappear', 'The threshold makes a singleton survive rarely', 'Endterm application', r'''
<p>An empty bin releases zero; a singleton survives only when \(Z\ge\tau-1\). For \(Z\sim\operatorname{Lap}(0,b)\), \(b>0\), the supplied tail formula is \(\Pr[Z\ge r]=\tfrac12e^{-r/b}\) for \(r\ge0\). Since \(\tau-1>0\),</p>
\[\begin{aligned}p&=\Pr[Z\ge\tau-1]\\&=\tfrac12e^{-(\tau-1)/b}\\&=\tfrac12e^{-\ln(2/\delta)}=\frac\delta4.\end{aligned}\]
<p>Compare the singleton’s release with the empty bin’s constant zero. They disagree only when the singleton survives, with probability \(p\). Every event’s membership indicators can differ only then, so its probabilities differ by at most \(p\), in either direction.</p>
<p>So this bin pair is \((0,\delta/4)\)-DP, and hence also satisfies the looser \((\varepsilon/2,\delta/2)\) bound. The positive-count case satisfies that same looser bound.</p>
<p>A replacement changes at most two bins: one loses a record, one gains it. Independent noises preserve their guarantees conditional on the other’s output, so composition gives \((\varepsilon,\delta)\). Unchanged bins have identical independent distributions and add no cost. This proves every neighboring comparison for the sparse histogram.</p>
''', ['E Q2(b.3–b.4)'], ['Singleton survival probability', 'Pairwise event bound and two-bin composition'], [
    ('A singleton survives with exact probability delta/4.', 'Use the one-sided positive Laplace tail at tau-1=b ln(2/delta).'),
    ('The zero/singleton pair satisfies all-event additive privacy.', 'Couple the empty-bin release to constant zero; event indicators disagree only on singleton survival, bounding every event difference in both directions.'),
    ('The complete histogram is (epsilon,delta)-DP.', 'A replacement changes at most two bins; independent bin noises permit composition of their common looser pairwise parameters, and unchanged bins have zero pairwise loss.'),
], requires=['protect-a-bin-that-stays-present'])

card('account-for-deleted-counts', 'A deleted count has a different error from a retained one', 'Endterm application', r'''
<p>Privacy is proved. For accuracy, suppose every sampled noise satisfies \(|Z_j|\le r\). We first determine what this deterministic condition would imply.</p>
<p>If a positive bin survives, its estimate is \(c_j+Z_j\), so its error is \(|Z_j|\le r\). If it is deleted, the threshold condition says \(c_j+Z_j<\tau\). Rearranging gives</p>
\[\begin{aligned}c_j&<\tau-Z_j\\&\le\tau+|Z_j|\\&\le\tau+r.\end{aligned}\]
<p>The estimate is now zero, so its error is the entire true count \(c_j\), bounded by \(\tau+r\). Empty bins remain exact. Thus every bin’s error is at most \(\tau+r\).</p>
<div class="adpr-lab" data-course-lab="histogram"><p>Inspect a possible noise realization with \(\varepsilon=1\), \(\delta=0.01\), and \(\tau\approx11.60\).</p><label>True count \(c\): <output data-value="count">20</output><input type="range" min="1" max="30" step="1" value="20" data-param="count"></label><label>Chosen noise \(z\): <output data-value="noise">-5</output><input type="range" min="-20" max="20" step="1" value="-5" data-param="noise"></label><p>\(c+z=\) <output data-value="raw">15.00</output>; \(\widehat c=\) <output data-value="release">15.00</output>; \(|\widehat c-c|=\) <output data-value="error">5.00</output>.</p></div>
<p>The mechanism samples noise; the controls inspect particular possible draws. When the estimate drops to zero, its error switches from noise magnitude to the original count. An accuracy proof that bounds only noise misses this deletion case.</p>
''', ['E Q2(b.5)'], ['Retained versus suppressed error', 'Deterministic implication before probability'], [
    ('Noise bounded by r implies histogram error at most tau+r.', 'Split empty, retained, and deleted bins; rearrange the deletion inequality to bound the deleted true count.'),
    ('The interactive error follows the exact algorithm.', 'Compute c+z, apply the fixed threshold, then compute absolute difference from c, without claiming the chosen draw is a random sample.'),
], requires=['protect-a-bin-that-can-disappear'])

card('make-all-noises-small-together', 'Turn the error implication into a probability guarantee', 'Endterm application', r'''
<p>There are at most \(n\) sampled Laplace noises. The supplied two-sided tail formula, for scale \(b>0\) and \(r\ge0\), is \(\Pr[|Z_j|>r]=e^{-r/b}\). By adding their failure probabilities,</p>
\[\begin{gathered}\Pr[\text{some }|Z_j|>r]\\\le n e^{-r/b}.\end{gathered}\]
<p>Setting \(r=b\ln(n/\beta)\) makes this upper bound \(n e^{-\ln(n/\beta)}=\beta\). The preceding card therefore proves simultaneous histogram error at most \(\tau+r\), with probability at least \(1-\beta\).</p>
<p>The exam sets \(\beta=1/n\), with \(n\ge2\), \(\delta\le1/n\), and \(\varepsilon\le\ln(2/\delta)\). Define \(B=\ln(2/\delta)/\varepsilon\). Then</p>
\[\begin{aligned}r&=\frac{4\ln n}{\varepsilon}\le4B,\\\tau&=1+2B\le3B.\end{aligned}\]
<p>The first inequality uses \(\ln n\le\ln(2/\delta)\). The second uses \(B\ge1\), which follows from the condition on \(\varepsilon\). Adding them gives</p>
\[\max_j|\widehat c_j-c_j|\le\frac{7\ln(2/\delta)}{\varepsilon}\]
<p>with probability at least \(1-1/n\). The potentially enormous number of categories never enters the union bound because empty categories receive no noise.</p>
''', ['E Q2(b.5)'], ['Union bound over occupied bins', 'Deriving the exam constant seven'], [
    ('The general simultaneous failure probability is at most beta.', 'There are at most n noises; substitute r=b ln(n/beta) into their summed exact tails.'),
    ('The exam error bound has constant seven.', 'With beta=1/n get r=4 ln n/epsilon<=4B; epsilon<=ln(2/delta) gives B>=1 and tau=1+2B<=3B.'),
], requires=['account-for-deleted-counts'])

card('make-a-stable-learner-private', 'A histogram can privately select a repeated learned answer', 'Endterm application', r'''
<p>Fix a population \(\mathcal P\). A deterministic learner \(A\) is <strong>super-stable</strong> here if it returns one fixed hypothesis \(h^\ast\) on \(m\) independent samples with probability at least \(3/4\). Only the sampled block is random. A hypothesis is a prediction rule; we use it as a histogram label.</p>
<p>Split \(N=tm\) records into \(t\) fixed disjoint blocks \(S_j\), each of size \(m\). Train \(h_j=A(S_j)\) separately for each block \(j\in\{1,\ldots,t\}\).</p>
<p>Run StableHistogram on this list of \(t\) hypothesis labels, then announce the label with the largest released count. Use a fixed public tie-breaking rule and a fixed default hypothesis if every count is suppressed.</p>
<p>Replacing one record changes only its own block, hence at most one label \(h_j\). The two label lists are therefore neighboring inputs to StableHistogram. Its \((\varepsilon,\delta)\)-DP event inequality applies directly. Choosing a maximum from the saved private histogram is post-processing, so the announced hypothesis has the same guarantee.</p>
<p>Super-stability is needed for accuracy, which we prove next.</p>
''', ['E Q2(d.1–d.2)'], ['Fixed-block adjacency transfer', 'Private aggregation of stable learner outputs'], [
    ('One raw-record change affects at most one hypothesis label.', 'The partition is fixed and disjoint, and the learner is deterministic on each block.'),
    ('The private learning output is (epsilon,delta)-DP.', 'Map neighboring original datasets to neighboring label lists, apply StableHistogram privacy, and then apply post-processing to the public maximum/default rule.'),
], requires=['make-all-noises-small-together'])

card('preserve-the-winning-gap', 'Prove that the frequent hypothesis remains the winner', 'Endterm application', r'''
<p>The \(N=tm\) records are independent samples from \(\mathcal P\). Let \(C\) count blocks returning \(h^\ast\). Their zero-or-one indicators are independent because the blocks are disjoint. Each indicator has mean \(\Pr[h_j=h^\ast]\ge0.75\); adding these means gives \(\mathbb E[C]\ge0.75t\).</p>
<p>Reaching \(C<0.7t\) requires a drop of at least \(0.05t\) below its mean. Hoeffding bounds a drop \(at\) for sums of independent \([0,1]\) variables by \(e^{-2ta^2}\). With \(a=0.05\),</p>
\[\Pr[C<0.7t]\le e^{-t/200}.\]
<p>Otherwise, \(h^\ast\) has count at least \(0.7t\). All other labels together have at most \(0.3t\), so each competitor does too.</p>
<p>The exam assumes \(\delta\le1/N\) and \(\varepsilon\le\ln(2/\delta)\). Since \(t\le N\), also \(\delta\le1/t\). For \(t\ge2\), our histogram theorem bounds every error by \(\eta=7\ln(2/\delta)/\varepsilon\), except with probability \(1/t\). The correct label wins if</p>
\[\begin{aligned}0.7t-\eta&>0.3t+\eta,\\0.4t&>2\eta,\qquad t>5\eta.\end{aligned}\]
<p>If the available \(t=N/m\) satisfies \(t\ge200\ln N\) and \(t>5\eta\), then \(e^{-t/200}\le1/N\). Adding failure bounds gives success at least \(1-1/N-1/t\). Along feasible choices with growing \(N\), the first condition forces \(t\) to grow, so success tends to one.</p>
''', ['E Q2(d.2)', 'P Hoeffding bound'], ['Concentration of stable outputs', 'Simultaneous winning-gap argument'], [
    ('The target count exceeds .7t except with probability exp(-t/200).', 'Independent Bernoulli block indicators have mean at least .75; apply the stated Hoeffding bound to a downward deviation of .05t.'),
    ('Every competitor has count at most .3t on that event.', 'All nontarget labels jointly account for at most the remaining .3t blocks, so no individual competitor can exceed that total.'),
    ('t>5 eta makes the target remain the strict noisy winner.', 'Subtract eta from the target lower bound, add eta to each competitor upper bound, and solve .7t-eta>.3t+eta.'),
    ('Combined success is at least 1-1/N-1/t and tends to one when the block conditions are feasible.', 'The available t=N/m must satisfy t>=200 ln N and t>5 eta. The first bound controls concentration failure by 1/N and forces t to grow; the histogram theorem gives failure 1/t. Use the union bound without assuming the two events are independent.'),
], requires=['make-a-stable-learner-private'])


# Every old fragment from both former approximate-DP routes has a destination.
ALIASES = {
    'why-relax': 'allow-a-small-excess',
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
    'winning-gap': 'preserve-the-winning-gap',
}
