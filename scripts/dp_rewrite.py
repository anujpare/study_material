"""Pure differential privacy as a connected argument, with an editorial audit."""
from math import exp

SOURCES = {
    'L': 'Lecture 23–24–25 · Differential Privacy · typed notes, 11 PDF pages',
    'E': '2025 PETS Endterm (Solution) · Q1 and Q2(a,c)',
    'W7': 'Exercise Sheet 7 · Problem 4, sensitivity examples',
    'W8': 'Exercise Sheet 8 · Problem 3 setup, randomized response',
    'CV': 'Chaudhuri and Vinterbo (2013), A Stability-based Validation Procedure for Differentially Private Machine Learning · Lemma 3, PDF p. 16 · https://proceedings.neurips.cc/paper_files/paper/2013/file/e6d8545daa42d5ced125a4bf747b3688-Paper.pdf',
}
BOX_LABELS = {
    'promise': 'The privacy promise to one participant · L p. 3',
    'def-neighbors': 'Definition 1 · Neighboring databases · L p. 3',
    'def-dp': 'Definition 2 · Differential privacy · L p. 4',
    'thm-postprocessing': 'Theorem 1 · Post-processing · L p. 5',
    'thm-composition': 'Theorem 2 · Basic composition · L pp. 5–6',
    'thm-group': 'Theorem 3 · Group privacy · L p. 6',
    'def-sensitivity': r'Definition 3 · \(\ell_1\) sensitivity · L p. 7',
    'def-laplace': 'Definition 4 · Laplace distribution · L p. 7',
    'def-mechanism': 'Definition 5 · Laplace mechanism · L p. 8',
    'thm-laplace': 'Theorem 4 · Privacy of the Laplace mechanism · L pp. 8–9',
    'laplace-tail': 'Laplace tail bound · L p. 10',
}
SOURCE_INTRO = r'''<p>This route develops pure differential privacy from lectures 23–25. The running survey connects the definition to mechanisms, proofs and accuracy. Worked exam applications use Q1 and Q2(a,c) of the actual 2025 endterm; the later approximate-DP and stable-histogram questions belong to the next chapter.</p>
<p>Probability tools are identified where they are invoked. The independent-Laplace-sum lemma is stated in a uniform form using the cited research lemma, so the histogram argument does not depend on an unspecified threshold-dependent constant in the supplied exam solution.</p>'''
SOURCE_CONTEXT = r'''<p>Databases have fixed size and neighboring inputs differ by replacement of one row. Core arguments are visible. Observer uncertainty over possible databases is distinguished from the mechanism's randomness on a fixed database. The source module includes a claim-by-claim reasoning audit for editorial review.</p>'''
SOURCE_ISSUES = [
    r'The informal promise limits the effect of replacing a record; it does not prohibit every inference about a person. The known-record and uncertain-record examples state their assumptions and calculate their conclusions.',
    r'The uncertain-others example uses an explicit prior: the other-count is 4 or 5 with probabilities 0.8 and 0.2, independently of a fair target bit. Those prior probabilities are different from the probability over mechanism coins in the DP definition.',
    r'The typed post-processing proof drops its factor \(e^\varepsilon\) in its final equality. The factor is retained here.',
    r'Adaptive composition requires a DP guarantee for each fixed public history. A shared-mask example shows why private marginals alone are insufficient.',
    r'Sensitivity calculations give a bound for every neighboring pair and an attaining example when claiming equality. The vector mean argument uses the triangle inequality, not linear additivity of a norm.',
    r'The Laplace distribution requires positive scale. If sensitivity is zero, the exact answer is already private and no zero-scale distribution is needed.',
    r'The course uses replacement adjacency. A histogram changes in two bins, so its count-vector sensitivity is 2.',
    r'The scalar Laplace tail and the named Hoeffding inequality have different assumptions. Neither a variance nor a numerical curve is treated as a high-probability proof.',
    r'Histogram unbiasedness and the stated query-accuracy bounds assume predicates fixed independently of the noise. Post-processing privacy also permits adaptive choices from the saved private histogram.',
    r'The histogram tail uses the two-sided consequence of Chaudhuri–Vinterbo Lemma 3. Its standard-Laplace, independence and sample-count assumptions are checked explicitly; the one-term case uses the ordinary Laplace tail.',
    r'Randomized-response concentration applies to every fixed database, even when its report probabilities differ across rows. The lecture’s all-zero worst-case assertion is unnecessary.',
    r'The lecture’s \(2/\sqrt n\) failure probability decreases polynomially. The route instead gives a chosen failure probability \(\beta\) and checks the substitution directly.',
    r'An attack ratio supplies a necessary lower bound on \(\varepsilon\) for the stated neighboring experiment. It does not certify the smallest privacy parameter, and finite empirical rates are not exact probabilities.',
]


def statement(title, body):
    return f'<section class="statement"><h2>{title}</h2>{body}</section>'


def laplace_path(mu=0, scale=1):
    points = []
    for i in range(321):
        x = -8 + i / 20
        density = exp(-abs(x - mu) / scale) / (2 * scale)
        points.append(('M' if i == 0 else 'L') + f'{18+(x+8)*284/16:.2f},{140-120*density:.2f}')
    return ' '.join(points)


def event_lab():
    return r'''<div class="lab dp-lab" data-course-lab="events">
<label class="lab-controls">Choose the event \(S\).
<select data-param="event" aria-label="Which output event to compare"><option value="high">The answer is high</option><option value="low">The answer is low</option><option value="all">Either answer</option><option value="empty">Neither answer</option></select></label>
<noscript><p>The static event is \(S=\{\text{high}\}\).</p></noscript>
<div class="dp-prob-row"><span>\(P_D(S)\)</span><output data-value="p">0.40</output><div class="dp-track"><div data-bar="p" style="width:40%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(P_{D'}(S)\)</span><output data-value="q">0.20</output><div class="dp-track"><div data-bar="q" style="width:20%"></div></div></div>
<p class="lab-readout">The ratio \(P_D(S)/P_{D'}(S)\) is <output data-value="ratio">2.00</output>.</p></div>'''


def histogram_lab():
    return r'''<div class="lab dp-lab" data-course-lab="histogram">
<label class="lab-controls">Replace one row from the first category with a row in:
<select data-param="destination" aria-label="Replacement category"><option value="0">The first category</option><option value="1" selected>The second category</option><option value="2">The third category</option></select></label>
<noscript><p>The static replacement is from \(a\) to \(b\).</p></noscript>
<table class="dp-table"><thead><tr><th>Bin</th><th>\(\mathbf h(D)\)</th><th>\(\mathbf h(D')\)</th><th>Change</th></tr></thead><tbody>
<tr><th>\(a\)</th><td>\(4\)</td><td data-value="count0">3</td><td data-value="change0">−1</td></tr>
<tr><th>\(b\)</th><td>\(3\)</td><td data-value="count1">4</td><td data-value="change1">1</td></tr>
<tr><th>\(c\)</th><td>\(3\)</td><td data-value="count2">3</td><td data-value="change2">0</td></tr>
</tbody></table>
<p class="lab-readout">This pair has total absolute change <output data-value="total">2</output>. The maximum over all allowed replacements is \(\Delta_1=2\).</p></div>'''


def laplace_lab():
    return r'''<div class="lab dp-lab" data-course-lab="laplace">
<div class="lab-controls dp-controls"><label>Center \(\mu\): <output data-value="mu">0.0</output><input type="range" min="-2" max="2" step="1" value="0" data-param="mu" aria-label="Laplace center"></label>
<label>Scale \(b\): <output data-value="b">1.0</output><input type="range" min="0.5" max="3" step="0.5" value="1" data-param="b" aria-label="Laplace scale"></label></div>
<noscript><p>The static distribution has \(\mu=0\) and \(b=1\).</p></noscript>
<p class="dp-plot-label">Density \(p_Z(z)\)</p>
<svg class="dp-plot" viewBox="0 0 320 158" role="img" aria-label="Laplace density centered at zero with scale one"><path class="dp-axis" d="M18 10V140H302"/><path class="dp-curve" data-curve="laplace" d="''' + laplace_path() + r'''"/></svg>
<div class="dp-ticks"><span>\(-8\)</span><span>Output \(z\)</span><span>\(8\)</span></div>
<p class="lab-readout">The mean is <output data-value="mean">0.0</output>; the variance is <output data-value="variance">2.00</output>.</p></div>'''


def likelihood_lab():
    return r'''<div class="lab dp-lab" data-course-lab="likelihood">
<label class="lab-controls">Inspect output \(y\): <output data-value="y">4.0</output><input type="range" min="0" max="9" step="0.5" value="4" data-param="y" aria-label="Output at which to compare densities"></label>
<noscript><p>The static output is \(y=4\).</p></noscript>
<div class="dp-prob-row"><span>\(p_D(y)\), centered at \(4\)</span><output data-value="p">0.5000</output><div class="dp-track"><div data-bar="p" style="width:100%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(p_{D'}(y)\), centered at \(5\)</span><output data-value="q">0.1839</output><div class="dp-track"><div data-bar="q" style="width:36.7879%"></div></div></div>
<p class="dp-caption">Both density bars use the scale from \(0\) to \(0.5\); the noise scale is \(b=1\).</p>
<p class="lab-readout">The density ratio is <output data-value="ratio">2.718</output>, compared with the upper bound \(e\).</p></div>'''


def accuracy_lab():
    return r'''<div class="lab dp-lab" data-course-lab="accuracy">
<div class="lab-controls dp-controls"><label>Records \(n\): <output data-value="n">1000</output><input type="range" min="100" max="10000" step="100" value="1000" data-param="n" aria-label="Number of survey records"></label>
<label>Privacy \(\varepsilon\): <output data-value="epsilon">1.00</output><input type="range" min="0.25" max="2" step="0.25" value="1" data-param="epsilon" aria-label="Privacy parameter"></label></div>
<noscript><p>The static choices are \(n=1000\) and \(\varepsilon=1\).</p></noscript>
<p>At failure probability \(\beta=0.05\), the count-error radius is <output data-value="count-radius">2.996</output>.</p>
<p class="lab-readout">Dividing by \(n\) gives the fraction-error radius <output data-value="fraction-radius">0.002996</output>.</p></div>'''


def rr_lab():
    return r'''<div class="lab dp-lab" data-course-lab="rr">
<label class="lab-controls">Truthful-report probability \(q\): <output data-value="q">0.75</output><input type="range" min="0.5" max="1" step="0.05" value="0.75" data-param="q" aria-label="Probability of reporting the true bit"></label>
<noscript><p>The static truthful-report probability is \(q=0.75\).</p></noscript>
<div class="dp-prob-row"><span>\(\Pr[Y=1\mid x=1]\)</span><output data-value="one">0.75</output><div class="dp-track"><div data-bar="one" style="width:75%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(\Pr[Y=1\mid x=0]\)</span><output data-value="zero">0.25</output><div class="dp-track"><div data-bar="zero" style="width:25%"></div></div></div>
<p class="lab-readout">The smallest privacy parameter is <output data-value="epsilon">1.099</output>. The probability difference \(2q-1\) is <output data-value="signal">0.50</output>.</p></div>'''


CARDS = []
REASONING_AUDIT = {}


def card(id, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=id, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = reasoning


card('survey-and-disclosure', 'An accurate total can disclose one student’s answer.', 'What the definition protects', r'''
<p>A university wants the fraction of students with a sensitive property. Student \(i\) contributes a bit \(x_i\in\{0,1\}\), where \(1\) means the property is present. For the database \(D=(x_1,\ldots,x_n)\), the desired fraction is</p>
\[\begin{gathered}
p(D)=\frac{c(D)}n,\\
c(D)=\sum_{i=1}^{n}x_i.
\end{gathered}\]
<p>Consider \(n=10\) and call Mira’s bit \(B\). If the other nine bits sum to \(R=4\), the exact total is \(C=R+B=4+B\). An observer who knows \(R=4\) can subtract: \(B=C-4\). Thus an answer intended to describe the class can reveal Mira’s bit exactly.</p>
''' + statement('The privacy promise', r'''<p>We want changing one person’s row to have only a limited effect on the probabilities of the published answers.</p>''') + r'''
<p>There are two goals to establish separately: the published answer should remain informative about \(p(D)\), while its distribution should change little when Mira changes her row. Differential privacy formalizes the second goal. We will then build a mechanism and calculate its accuracy.</p>
''', ('L pp. 2–4',), ('survey statistic', 'exact-count disclosure', 'privacy versus accuracy'),
[
 {'claim':'Knowing the other-count and the exact total reveals the target bit.', 'justification':'The model fixes R=4 and C=R+B; subtracting the known value gives B=C−4. No uncertainty claim is assumed.'},
 {'claim':'Privacy and accuracy are different obligations.', 'justification':'The route defines privacy through neighboring output laws and later bounds error relative to p(D); neither condition is used as a substitute for the other.'},
], boxes=('promise',))

card('neighbors-and-events', 'Randomness gives each fixed database a distribution of answers.', 'What the definition protects', r'''
''' + statement('Definition 1 · Neighboring databases', r'''<p>Write \(D\sim D'\) when the databases have the same size and differ in at most one row. We use replacement, not addition or removal.</p>''') + r'''
<p>Fix all nine other rows. Let \(D\) contain Mira’s bit \(1\), and \(D'\) contain her bit \(0\). Their totals are \(5\) and \(4\). A randomized mechanism \(M\) can produce several answers on the same input because it uses fresh random coins.</p>
<p>Suppose, for illustration, that it answers “high” with probabilities \(0.4\) and \(0.2\) in these two worlds; the remaining probabilities belong to “low”. An <strong>event</strong> \(S\) is a set of outputs. Define \(P_D(S)=\Pr[M(D)\in S]\).</p>
''' + event_lab() + r'''
<p>The database is fixed inside each probability; only the coins vary. The four events in the menu above exhaust this two-output example. These two distributions alone do not describe the mechanism on every other database.</p>
''', ('L pp. 3–5',), ('replacement adjacency', 'output distribution', 'event probabilities'),
[
 {'claim':'The two illustrated inputs are neighbors.', 'justification':'All nine other rows are fixed and only Mira’s bit changes; their totals therefore differ by exactly one.'},
 {'claim':'Event probabilities follow from the output law.', 'justification':'High has masses 0.4/0.2, low has complementary masses 0.6/0.8, the full event has probability1 and the empty event has probability0.'},
], requires=('survey-and-disclosure',), boxes=('def-neighbors',))

card('the-universal-bound', 'Differential privacy bounds every neighboring comparison.', 'What the definition protects', r'''
<p>The event “high” was twice as likely under \(D\). We need a rule that limits such differences for every event and every possible replacement, including an unfavorable database we did not expect to see.</p>
''' + statement('Definition 2 · Differential privacy', r'''
<p>For \(\varepsilon\ge0\), a randomized mechanism \(M:\mathcal X^n\to\mathcal Y\) is \(\varepsilon\)-DP if, for every \(D\sim D'\) and every measurable output event \(S\subseteq\mathcal Y\),</p>
\[\begin{gathered}\Pr[M(D)\in S]\\
\le e^\varepsilon\Pr[M(D')\in S].\end{gathered}\]
''') + r'''
<p>Here \(\mathcal X\) is the space of one person’s possible rows, and \(\mathcal Y\) is the output space. The probability is over \(M\)'s coins. For real-valued outputs, intervals and unions of intervals are examples of measurable events.</p>
<p>Because the quantifier also includes the ordered pair \((D',D)\), the reverse inequality is required. When both event probabilities are positive, their ratio must lie between \(e^{-\varepsilon}\) and \(e^\varepsilon\).</p>
<p>A smaller \(\varepsilon\) allows a smaller multiplicative change. For example, \(\varepsilon=\ln2\) permits a factor of \(2\). The illustrated pair meets that factor for all four events; a complete DP proof must still cover every neighboring pair.</p>
''', ('L pp. 4–5',), ('full DP definition', 'ordered pairs', 'privacy parameter'),
[
 {'claim':'The bound is two-sided.', 'justification':'Swap D and D′ in the universal definition and divide only when probabilities are positive.'},
 {'claim':'The toy pair satisfies the factor2 test.', 'justification':'High has forward ratio2; low has reverse ratio4/3; the full event has ratio1 and the empty event satisfies0≤0. No claim is made about other pairs.'},
], requires=('neighbors-and-events',), boxes=('def-dp',))

card('uncertain-other-records', 'Uncertain other answers do not remove the need for a privacy proof.', 'What the definition protects', r'''
<p>Now suppose the observer does <em>not</em> know the other-count \(R\). Give that uncertainty a precise model: \(R=4\) with probability \(0.8\), and \(R=5\) with probability \(0.2\). Mira’s bit \(B\) is fair and independent of \(R\). Before seeing the total, \(\Pr[B=1]=0.5\).</p>
<p>Independence means that each row of this table has probability \(\Pr[R=r]\Pr[B=b]\).</p>
<table class="dp-table"><thead><tr><th>\(R\)</th><th>\(B\)</th><th>\(C=R+B\)</th><th>Probability</th></tr></thead><tbody>
<tr><td>\(4\)</td><td>\(0\)</td><td>\(4\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(4\)</td><td>\(1\)</td><td>\(5\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(5\)</td><td>\(0\)</td><td>\(5\)</td><td>\(0.1\)</td></tr>
<tr><td>\(5\)</td><td>\(1\)</td><td>\(6\)</td><td>\(0.1\)</td></tr>
</tbody></table>
<p>If the exact total is \(C=5\), only the highlighted cases remain. Their total probability is \(0.5\), and probability \(0.4\) belongs to \(B=1\). Conditioning therefore gives</p>
\[\begin{gathered}
\Pr[B=1\mid C=5]\\
=\frac{0.4}{0.4+0.1}=0.8.
\end{gathered}\]
<p>The observer updates from \(0.5\) to \(0.8\), despite uncertainty about others. These are probabilities over possible databases in the observer’s model. DP instead holds each database fixed and varies the mechanism’s coins.</p>
''', ('L pp. 3–4 · explicit illustrative prior',), ('conditional probability', 'observer uncertainty', 'mechanism randomness'),
[
 {'claim':'The posterior is0.8 rather than the prior0.5.', 'justification':'The four independent joint cases have masses0.4,0.4,0.1,0.1; C=5 occurs in the middle two, so the conditional mass for B=1 is0.4/(0.4+0.1).', 'assumptions':'R has the stated two-point law and B is an independent fair bit.'},
 {'claim':'This does not compute a DP probability.', 'justification':'Its randomness lies in the prior over R and B; the DP definition fixes D before sampling M’s independent coins.'},
], requires=('the-universal-bound',))

card('determinism-and-support', 'Deterministic pure-DP mechanisms are constant.', 'What the definition protects', r'''
<p>DP tests exact counts without assuming an observer's prior knowledge. Suppose a deterministic mechanism gives different outputs \(y,y'\) on neighbors \(D,D'\). Choose \(S=\{y\}\). Determinism gives</p>
\[\begin{gathered}
\Pr[M(D)\in S]=1,\\
\Pr[M(D')\in S]=0.
\end{gathered}\]
<p>The required inequality \(1\le e^\varepsilon\cdot0\) is false for finite \(\varepsilon\). Neighboring inputs must therefore agree. Replacing rows one at a time connects any two databases, so the deterministic output must be constant.</p>
<p>Conversely, a constant mechanism has the same output law everywhere and is \(0\)-DP, resolving endterm Q1(a).</p>
<p>The same argument covers randomized outputs: an event impossible under one neighbor must be impossible under the other. Merely making it rare is insufficient.</p>
<p>For Q1(b), a constant mechanism can repeat the public rule “All programme graduates passed calculus.” Knowing Mira graduated then implies she passed calculus. The mechanism never depends on \(D\), yet these two premises permit a personal inference.</p>
''', ('L p. 4', 'E Q1(a,b)'), ('deterministic impossibility', 'common support', 'limits of the promise'),
[
 {'claim':'A deterministic DP mechanism is constant on the database domain.', 'justification':'A differing neighboring pair yields the event1-versus0; equality on neighbors extends along the explicit row-replacement path connecting any two databases.'},
 {'claim':'Pure DP forbids events possible in just one neighboring world.', 'justification':'A zero right-hand probability forces the nonnegative left-hand probability to equal zero; symmetry handles either direction.'},
 {'claim':'DP does not rule out every personal inference.', 'justification':'A constant release of the public rule that all programme graduates passed calculus is0-DP. Combining that exact rule with the independent known premise that Mira graduated implies that she passed calculus.'},
], requires=('the-universal-bound', 'uncertain-other-records'))

card('from-points-to-events', 'A bound at each output gives a bound for every event.', 'What the definition protects', r'''
<p>Checking every set \(S\) separately would be tedious. For a discrete output space, define the probability mass \(p_D(y)=\Pr[M(D)=y]\). Suppose we prove \(p_D(y)\le e^\varepsilon p_{D'}(y)\) for every \(y\). Summing those inequalities over \(S\) gives</p>
\[\begin{gathered}
P_D(S)=\sum_{y\in S}p_D(y)\\
\le e^\varepsilon\sum_{y\in S}p_{D'}(y).
\end{gathered}\]
<p>The last sum is \(\Pr[M(D')\in S]\). Conversely, the event definition includes singleton sets, so these two tests are equivalent for discrete outputs.</p>
<p>For continuous noise, one exact output usually has probability zero. We instead use a <strong>density</strong> \(p_D(y)\): its area over a region is that region’s probability. The integral sign denotes this continuous sum:</p>
\[P_D(S)=\int_S p_D(y)\,dy.\]
<p>A density bound \(p_D(y)\le e^\varepsilon p_{D'}(y)\) can be integrated over \(S\), producing the same event inequality. We will use this sufficient test for the Laplace mechanism. A density value itself is not the probability of one exact answer.</p>
''', ('L p. 5',), ('pointwise probability proof', 'density and area', 'integration of inequalities'),
[
 {'claim':'Discrete pointwise bounds imply all-event DP.', 'justification':'Sum the pointwise inequalities over the selected outputs; the same constant factor pulls outside the sum.'},
 {'claim':'Pointwise density bounds suffice for continuous DP.', 'justification':'Integrate the inequality over the same measurable region on both sides; densities define the corresponding event probabilities.'},
], requires=('the-universal-bound',))

card('postprocessing-proof', 'A saved private answer can be transformed without rereading the data.', 'Use a private answer', r'''
<p>Suppose \(M\) is already \(\varepsilon\)-DP. We would like to round its answer, draw a chart, or replace a negative noisy count by zero. Each operation can use the released value and fixed public information, without reading \(D\) again.</p>
''' + statement('Theorem 1 · Post-processing', r'''<p>If \(g\) uses only the release and independent fresh randomness, then \(g(M(D))\) is also \(\varepsilon\)-DP.</p>''') + r'''
<p>First fix a deterministic \(g\) and a final event \(S\). Define \(T=\{y:g(y)\in S\}\), the original answers that produce an output in \(S\). These are the same event written before and after the transformation:</p>
\[\begin{gathered}
\Pr[g(M(D))\in S]\\
=\Pr[M(D)\in T]\\
\le e^\varepsilon\Pr[M(D')\in T]\\
=e^\varepsilon\Pr[g(M(D'))\in S].
\end{gathered}\]
<p>If \(g\) uses fresh coins \(R\), fix \(R=r\). The resulting function \(g_r\) is deterministic, so the inequality holds for each \(r\). Averaging with the same weights \(\Pr[R=r]\) on both sides preserves it, because the fresh coins are independent of \(D\) and the original release.</p>
''', ('L p. 5',), ('post-processing', 'preimage event', 'randomized transformation'),
[
 {'claim':'The deterministic transformation preserves epsilon.', 'justification':'The final event is exactly the preimage T under g; apply M’s event guarantee to T and translate back, retaining e^epsilon.'},
 {'claim':'Independent randomized post-processing also preserves epsilon.', 'justification':'Condition on each fresh seed, apply the deterministic argument, then average the inequalities with identical seed weights in both worlds.'},
], requires=('from-points-to-events',), boxes=('thm-postprocessing',))

card('composition-proof', 'A new private release spends an additional privacy budget.', 'Use a private answer', r'''
<p>Now suppose the analyst asks a second question after seeing the first answer. This is a new access to \(D\), so post-processing alone does not apply.</p>
''' + statement('Theorem 2 · Basic composition', r'''<p>If release \(i\), for every fixed previous history, is \(\varepsilon_i\)-DP, the complete transcript is \((\sum_i\varepsilon_i)\)-DP.</p>''') + r'''
<p>For two discrete releases, fix the transcript \((y_1,y_2)\). The probability chain rule says</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
=p_D(y_1)\,p_D(y_2\mid y_1).
\end{gathered}\]
<p>The first factor obeys the \(\varepsilon_1\) bound. With the same public history \(y_1\) fixed, the second factor obeys the \(\varepsilon_2\) bound by assumption. Multiplying gives</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
\le e^{\varepsilon_1+\varepsilon_2}
p_{D'}(y_1,y_2).
\end{gathered}\]
<p>Possible first outputs have positive probability in both worlds by the previous support argument. Impossible prefixes contribute zero. Summing over transcript events proves DP; for continuous outputs, the same density calculation is integrated. Repeating the conditional argument proves the stated sum for any number of releases.</p>
''', ('L pp. 5–6',), ('basic composition', 'chain rule', 'adaptive histories'),
[
 {'claim':'The two release budgets add.', 'justification':'The joint probability factors into a first-output probability and a second-output conditional probability; each factor has its own DP bound at the same fixed history. Multiplying exponentials adds their exponents, then summing gives all events.'},
 {'claim':'Adaptive choice is permitted under the theorem’s assumption.', 'justification':'At a particular transcript the previous public history is fixed, so the chosen next algorithm has the required per-history guarantee; the proof uses that conditional guarantee, not a marginal one.'},
], requires=('postprocessing-proof', 'determinism-and-support'), boxes=('thm-composition',))

card('why-conditional-guarantees-matter', 'Private marginals are not enough when releases share a hidden mask.', 'Use a private answer', r'''
<p>Consider a single private bit \(x\). Choose a fair mask \(R\), publish \(Y_1=R\), then publish \(Y_2=R\oplus x\), where \(\oplus\) means exclusive-or.</p>
<p>Each output viewed alone is a fair bit for either value of \(x\), hence is \(0\)-DP. But the pair has the following possible values:</p>
<table class="dp-table"><thead><tr><th>Input</th><th>Transcript, each with probability \(1/2\)</th></tr></thead><tbody><tr><th>\(x=0\)</th><td>\((0,0)\), \((1,1)\)</td></tr><tr><th>\(x=1\)</th><td>\((0,1)\), \((1,0)\)</td></tr></tbody></table>
<p>The event \(S=\{(y_1,y_2):y_1=y_2\}\) has probability \(1\) for \(x=0\) and \(0\) for \(x=1\). The joint release therefore fails finite pure DP.</p>
<p>There is no contradiction with composition. Once \(Y_1=r\) is fixed, the second output equals \(r\oplus x\) deterministically. Its conditional mechanism is not \(0\)-DP. That is precisely the hypothesis the example violates.</p>
<p>By contrast, publishing one private answer twice gives \((Y,Y)=g(Y)\). It reads no new data and is post-processing. Fresh private queries and repeated use of one saved answer are therefore different operations.</p>
''', ('L pp. 5–6 · theorem assumptions',), ('shared-randomness counterexample', 'marginal versus conditional privacy', 'reuse'),
[
 {'claim':'Both marginals are0-DP but the pair is not.', 'justification':'The four mask cases show fair marginals and disjoint equal-versus-unequal transcript events, yielding a1-versus0 witness.'},
 {'claim':'Composition is not contradicted.', 'justification':'Conditioning on the first mask reveals a deterministic second channel r XOR x, which fails the required per-history privacy premise.'},
 {'claim':'Duplicating one saved release adds no budget.', 'justification':'The duplication map is the deterministic function g(y)=(y,y), so Theorem1 applies.'},
], requires=('composition-proof',))

card('group-privacy-proof', 'Several changed rows form a chain of neighboring comparisons.', 'Use a private answer', r'''
<p>The definition compares one replaced row. To compare databases differing in \(r\) rows, replace those rows one at a time. This constructs</p>
\[\begin{gathered}
D_0\sim D_1\sim\cdots\sim D_r,\\
D_0=D,\qquad D_r=D'.
\end{gathered}\]
<p>Fix one event \(S\) throughout the chain. Applying the same \(\varepsilon\)-DP inequality to its first two links gives</p>
\[\begin{gathered}
P_{D_0}(S)\le e^\varepsilon P_{D_1}(S),\\
P_{D_1}(S)\le e^\varepsilon P_{D_2}(S).
\end{gathered}\]
<p>Substituting the second bound into the first gives \(P_{D_0}(S)\le e^{2\varepsilon}P_{D_2}(S)\). Repeating this substitution supplies one factor for each changed row.</p>
''' + statement('Theorem 3 · Group privacy', r'''
<p>If \(M\) is \(\varepsilon\)-DP and \(D,D'\) differ in at most \(r\) rows, then</p>
\[P_D(S)\le e^{r\varepsilon}P_{D'}(S)\]
<p>for every event \(S\).</p>''') + r'''
<p>This theorem uses one mechanism on databases that are farther apart. Composition instead combines several mechanisms on the same neighboring pair. The two arguments multiply probability bounds for different reasons. Group privacy also shows that \(\varepsilon=0\) forces the same output law on all fixed-size databases, since all can be joined by such a chain.</p>
''', ('L p. 6',), ('group privacy', 'neighbor chain', 'zero privacy parameter'),
[
 {'claim':'Changing r rows gives factor exp(r epsilon).', 'justification':'Construct r neighboring substitutions and repeatedly insert the next event-probability bound into the preceding inequality.'},
 {'claim':'Zero-DP has an input-independent output distribution.', 'justification':'For epsilon0 the chain gives P_D(S)≤P_D′(S), and the reverse chain gives equality for every event.'},
], requires=('composition-proof',), boxes=('thm-group',))

card('privacy-and-accuracy-cannot-be-arbitrary', 'An extremely small privacy parameter limits uniform accuracy.', 'Use a private answer', r'''
<p>Group privacy lets us test whether an accuracy promise is even compatible with a proposed \(\varepsilon\). Let \(D_0\) contain \(n\) zeros and \(D_1\) contain \(n\) ones. Their true fractions are \(0\) and \(1\), and they differ in \(n\) rows.</p>
<p>Suppose \(M\) estimates either fraction within \(1/4\), with probability at least \(3/4\). Consider the event \(S=[-1/4,1/4]\). Accuracy on \(D_0\) implies \(P_{D_0}(S)\ge3/4\). On \(D_1\), an output in \(S\) has error at least \(3/4\), so it belongs to the failure event and \(P_{D_1}(S)\le1/4\).</p>
<p>Applying group privacy to this same event gives</p>
\[\frac34\le e^{n\varepsilon}\frac14.\]
<p>Multiply by \(4\), then take the increasing natural logarithm:</p>
\[3\le e^{n\varepsilon}
\quad\Longrightarrow\quad
\varepsilon\ge\frac{\ln3}{n}.\]
<p>This is a necessary condition for the stated accuracy on both databases. It does not forbid tiny-\(\varepsilon\) mechanisms: a constant mechanism exists, but fails this accuracy requirement. We now need a construction whose actual error we can calculate.</p>
''', ('L p. 4 · interpreting epsilon', 'L p. 6 · group privacy'), ('privacy–accuracy lower bound', 'disjoint success events'),
[
 {'claim':'The two accuracy assumptions imply probabilities at least3/4 and at most1/4 for the same event.', 'justification':'S is the success interval at mean0, but every point in S is more than1/4 away from mean1.'},
 {'claim':'Such accuracy requires epsilon≥ln3/n.', 'justification':'Apply the n-row group bound, multiply both sides by4, use monotonicity of logarithm and divide by the positive n.'},
], requires=('group-privacy-proof',))

card('sensitivity-as-a-worst-case-change', 'Noise must cover the largest change caused by one row.', 'Construct a private release', r'''
<p>To estimate a statistic \(f(D)\), we will add noise to its true value. The relevant scale should depend on how much one replaced row can move that value. A function that changes by one is different from one that can change by a million.</p>
''' + statement('Definition 3 · Sensitivity', r'''
<p>For a vector-valued query \(\mathbf f:\mathcal X^n\to\mathbb R^k\), its \(\ell_1\) sensitivity is</p>
\[\begin{gathered}
\Delta_1\\
=\sup_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_1,\\
\|\mathbf v\|_1=\sum_{j=1}^{k}|v_j|.
\end{gathered}\]
<p>The supremum is the least bound valid for every pair; it is the lecture’s maximum whenever a pair attains it. The norm adds absolute coordinate changes.</p>''') + r'''
<p>For a scalar, there is only one absolute difference. In a bit count \(c(D)=\sum_i x_i\), all unchanged rows cancel, leaving \(x_j-x_j'\). Its magnitude is at most \(1\), and replacing \(0\) by \(1\) attains that value. Therefore \(\Delta_1(c)=1\).</p>
<p>For the fraction \(p(D)=c(D)/n\), the same difference is divided by the fixed positive \(n\), giving \(\Delta_1(p)=1/n\). Each equality has both a universal upper bound and an attaining example.</p>
''', ('L p. 7',), ('global sensitivity', 'absolute coordinate changes', 'count and fraction'),
[
 {'claim':'Count sensitivity equals1.', 'justification':'Unchanged summands cancel; a bit replacement has magnitude at most1, and a0-to1 replacement attains it.'},
 {'claim':'Fraction sensitivity equals1/n.', 'justification':'Both neighboring databases have the same fixed size, so the count difference is scaled by1/n.'},
], requires=('privacy-and-accuracy-cannot-be-arbitrary',), boxes=('def-sensitivity',))

card('query-and-domain-both-matter', 'The data domain and the query both determine sensitivity.', 'Construct a private release', r'''
<p>We cannot assume that every statistic has sensitivity \(1/n\). Consider the vector mean in HW7: each row is now \(\mathbf x_i\in\mathbb R^d\), constrained by \(\|\mathbf x_i\|_1\le1\), and \(\mathbf f(D)=n^{-1}\sum_i\mathbf x_i\).</p>
<p>If row \(j\) changes, the other vectors cancel. The triangle inequality bounds the remaining difference:</p>
\[\begin{gathered}
\|\mathbf f(D)-\mathbf f(D')\|_1\\
=\frac{\|\mathbf x_j-\mathbf x_j'\|_1}{n}\\
\le\frac{\|\mathbf x_j\|_1+\|\mathbf x_j'\|_1}{n}
\le\frac2n.
\end{gathered}\]
<p>Opposite vectors \(\mathbf u,-\mathbf u\), with \(\|\mathbf u\|_1=1\), attain \(2/n\). If rows were unrestricted real vectors, their difference could be arbitrarily large, so no finite sensitivity bound would follow.</p>
<p>Even bounded scalar data can behave differently. For the median of \(n=2r+1\) values in \([0,1]\), start with \(r+1\) zeros and \(r\) ones. Replacing one zero by one changes the median from \(0\) to \(1\). Since every median remains in \([0,1]\), no larger change is possible. Its sensitivity is therefore \(1\), regardless of \(n\).</p>
''', ('W7 Q4(a,b)',), ('bounded vector mean', 'sensitivity witnesses', 'median sensitivity'),
[
 {'claim':'The bounded vector mean has sensitivity2/n.', 'justification':'Cancel unchanged rows, use the norm triangle inequality and both unit-ball bounds, then attain equality with opposite unit vectors.'},
 {'claim':'An unrestricted mean has unbounded sensitivity.', 'justification':'Replace a row by vectors of arbitrarily large norm while every other row remains fixed.'},
 {'claim':'The bounded median has sensitivity1.', 'justification':'A single replacement switches the majority in the explicit odd-sized binary dataset; the range[0,1] also provides the matching upper bound.'},
], requires=('sensitivity-as-a-worst-case-change',))

card('histogram-change', 'A replacement changes two histogram bins.', 'Construct a private release', r'''
<p>The histogram \(\mathbf h(D)\) counts rows in categories \(\{a,b,c\}\). Replacing category \(a\) by \(b\) subtracts one from the first bin and adds one to the second.</p>
''' + histogram_lab() + r'''
<p>The signed changes add to zero because size stays fixed. Sensitivity adds <em>absolute</em> values:</p>
\[|-1|+|1|+|0|=2.\]
<p>Any replacement affects at most its old and new categories, by one each. Thus the change is at most \(2\) for every neighboring pair; moving between distinct categories attains \(2\). This proves \(\Delta_1(\mathbf h)=2\), the constant required in endterm Q2(a).</p>
<p>A same-category replacement changes this pair by zero, but the maximum still includes cross-category replacements. Dividing every count by the same \(n\) gives fraction-histogram sensitivity \(2/n\).</p>
''', ('L p. 7', 'E Q2(a)'), ('histogram sensitivity', 'pairwise versus worst-case change'),
[
 {'claim':'The count histogram has sensitivity2.', 'justification':'At most two bins change by one, yielding an upper bound2; changing categories supplies the matching witness.'},
 {'claim':'A same-category replacement does not lower global sensitivity.', 'justification':'It gives pairwise change0, while the definition still maximizes over cross-category replacements.'},
], requires=('sensitivity-as-a-worst-case-change',), boxes=())

card('laplace-distribution', 'Laplace noise has a center and a scale.', 'Construct a private release', r'''
<p>The Laplace distribution supplies symmetric noise around a chosen center.</p>
''' + statement('Definition 4 · Laplace distribution', r'''
<p>For center \(\mu\in\mathbb R\) and scale \(b>0\), \(Z\sim\operatorname{Lap}(\mu,b)\) has density</p>
\[p_Z(z)=\frac1{2b}e^{-|z-\mu|/b}.\]
<p>Here \(\mathbb E[Z]\) is the mean, the probability-weighted average; \(\operatorname{Var}(Z)\) is the average squared distance from it. The lecture gives</p>
\[\begin{gathered}
\mathbb E[Z]=\mu,\\
\operatorname{Var}(Z)=2b^2.
\end{gathered}\]''') + r'''
''' + laplace_lab() + r'''
<p>The distance \(|z-\mu|\) makes the curve symmetric: equal positive and negative offsets cancel in the mean. The density is positive at every finite \(z\), since exponentials are positive. Increasing \(b\) slows the decay and lowers the peak through \(1/(2b)\).</p>
<p>Substituting \(2b\) in the variance formula multiplies it by \(4\). Positive density alone does not prove DP; we must bound the ratio of shifted densities.</p>
''', ('L pp. 7–8',), ('Laplace density', 'scale and center', 'supplied moment identities'),
[
 {'claim':'The law is symmetric and positive everywhere.', 'justification':'Its density depends only on absolute distance from mu, and its exponential and normalization factor are positive for b>0.'},
 {'claim':'Mean and variance have the stated values.', 'justification':'These are the Laplace moment identities supplied with Definition4 in L p.7, applied only under the verified assumption Z~Lap(mu,b), b>0. Symmetry additionally explains the centered mean.'},
 {'claim':'Doubling scale quadruples variance.', 'justification':'Substitute2b into2b² to obtain8b², four times the original2b².'},
], requires=('from-points-to-events', 'histogram-change'), boxes=('def-laplace',))

card('laplace-mechanism', 'Calibrate the noise to sensitivity and the privacy budget.', 'Construct a private release', r'''
<p>Let \(\mathbf f(D)\in\mathbb R^k\) be the answer we want to release, with finite sensitivity \(\Delta_1>0\). Fix a privacy parameter \(\varepsilon>0\). We choose one public scale \(b=\Delta_1/\varepsilon\), valid across all databases.</p>
''' + statement('Definition 5 · Laplace mechanism', r'''
<p>Sample the noise coordinates independently and release</p>
\[\begin{gathered}
\mathbf M(D)=\mathbf f(D)+\mathbf Z,\\
\mathbf Z=(Z_1,\ldots,Z_k),\\
Z_j\sim\operatorname{Lap}(0,b),\\
b=\Delta_1/\varepsilon.
\end{gathered}\]''') + r'''
<p>“Independently” means that learning any subset of the sampled noises leaves the distribution of the others unchanged. For a count, \(\Delta_1=1\), so \(b=1/\varepsilon\). For a fraction, \(\Delta_1=1/n\), so \(b=1/(\varepsilon n)\). For a histogram of counts, sensitivity \(2\) gives \(b=2/\varepsilon\) in each bin.</p>
<p>The distribution describes the noise, not the output: adding \(\mathbf f(D)\) shifts its center to the true answer. We next prove that the density ratio is at most \(e^{\Delta_1/b}=e^\varepsilon\), which explains this calibration.</p>
<p>If \(\Delta_1=0\), every neighboring answer agrees. The exact release is already \(0\)-DP; we do not need a Laplace distribution with zero scale.</p>
''', ('L pp. 7–9', 'E Q2(a)'), ('Laplace mechanism', 'common public scale', 'independent coordinate noise'),
[
 {'claim':'The scales for counts, fractions and histograms are1/epsilon,1/(epsilon n),2/epsilon.', 'justification':'Substitute the sensitivities proved on earlier cards into the mechanism’s defined calibration.'},
 {'claim':'Zero sensitivity permits exact release.', 'justification':'Neighboring answers agree; replacement paths make the deterministic query constant on the fixed-size domain, so its output law is identical on every input.'},
], requires=('laplace-distribution', 'histogram-change'), boxes=('def-mechanism',))

card('scalar-laplace-proof', 'Shifted Laplace densities have a bounded ratio.', 'Construct a private release', r'''
<p>Write \(a=f(D)\) and \(a'=f(D')\). The same output \(y\) requires noises \(y-a\) and \(y-a'\). Dividing their densities cancels the common factor \(1/(2b)\):</p>
\[\frac{p_D(y)}{p_{D'}(y)}
=\exp\!\left(\frac{|y-a'|-|y-a|}{b}\right).\]
<p>Since \(y-a'=(y-a)+(a-a')\), the ordinary triangle inequality gives</p>
\[\begin{gathered}
|y-a'|\\
\le|y-a|+|a-a'|.
\end{gathered}\]
<p>Subtract \(|y-a|\), divide by positive \(b\), then use the increasing exponential. The density ratio is at most \(e^{|a-a'|/b}\). Sensitivity bounds \(|a-a'|\le\Delta_1\), so the ratio is at most \(e^{\Delta_1/b}=e^\varepsilon\).</p>
''' + likelihood_lab() + r'''
<p>Here \(a=4\), \(a'=5\), \(b=1\). The bound holds for every \(y\) and neighboring pair, so integrating over any event proves DP.</p>
''', ('L pp. 8–9',), ('density-ratio cancellation', 'triangle inequality', 'scalar Laplace proof'),
[
 {'claim':'The density ratio has the displayed exponent difference.', 'justification':'Both densities have the same positive normalizer; dividing exponentials subtracts their exponents.'},
 {'claim':'The ratio is bounded by exp(Delta1/b).', 'justification':'Apply the triangle inequality to y−a′=(y−a)+(a−a′), subtract the shared distance, divide by b>0, apply monotonicity of exp, and use the sensitivity bound.'},
 {'claim':'The pointwise calculation proves DP.', 'justification':'It holds for every y and neighboring pair, so the earlier integration argument gives every-event privacy.'},
], requires=('laplace-mechanism', 'from-points-to-events'))

card('vector-laplace-proof', 'The vector proof uses the sum of changes.', 'Construct a private release', r'''
<p>The scalar proof also explains the use of an \(\ell_1\) sensitivity for a vector. Fix neighbors and write \(\mathbf a=\mathbf f(D)\), \(\mathbf a'=\mathbf f(D')\). Let \(p_{D,j}\) denote the output density in coordinate \(j\).</p>
<p>Independence of the sampled noises makes the joint density a product. Therefore</p>
\[\begin{gathered}
\frac{p_D(\mathbf y)}{p_{D'}(\mathbf y)}
=\prod_{j=1}^{k}
\frac{p_{D,j}(y_j)}{p_{D',j}(y_j)}\\
\le\prod_{j=1}^{k}e^{|a_j-a_j'|/b}.
\end{gathered}\]
<p>The inequality applies the previous scalar distance argument to each coordinate. Multiplying exponentials adds their exponents:</p>
\[\begin{gathered}
\prod_{j=1}^{k}e^{|a_j-a_j'|/b}
=e^{\|\mathbf a-\mathbf a'\|_1/b}\\
\le e^{\Delta_1/b}=e^\varepsilon.
\end{gathered}\]
''' + statement('Theorem 4 · Laplace privacy', r'''<p>The Laplace mechanism with independent noises of scale \(\Delta_1/\varepsilon\) is \(\varepsilon\)-DP.</p>''') + r'''
<p>The sensitivity bound controls the sum across coordinates, rather than charging the full budget separately to every coordinate. As in the scalar case, integrating this joint-density bound over any output region proves the event definition.</p>
''', ('L pp. 8–9',), ('joint density product', 'vector sensitivity', 'Laplace privacy theorem'),
[
 {'claim':'The joint density ratio factors.', 'justification':'The mechanism samples its coordinate noises independently; shifting their centers preserves independence.'},
 {'claim':'The product costs Delta1/b rather than k epsilon.', 'justification':'Bound coordinate j by exp(|a_j−a′_j|/b), multiply, convert the product to the exponential of the sum of absolute changes, and use the global l1 bound.'},
], requires=('scalar-laplace-proof',), boxes=('thm-laplace',))

card('clipping-is-not-positive-noise', 'Changing the released answer differs from changing the noise.', 'Use and assess the mechanism', r'''
<p>The Laplace mechanism can produce a negative noisy count. Endterm Q1(d) proposes replacing the noise \(Z\) by \(|Z|\), releasing \(f(D)+|Z|\). Is this a safe post-processing step?</p>
<p>Take neighbors with counts \(f(D)=0\) and \(f(D')=1\). Under \(D\), the output lies in \(S=[0,1)\) whenever \(|Z|<1\). That event has positive probability: the Laplace density is positive throughout \((-1,1)\). Under \(D'\), the output is always at least \(1\), so the same event has probability zero.</p>
<p>This positive-versus-zero event contradicts pure DP for every finite parameter. The operation has used the true count separately from the noise; it was not a function of the saved noisy answer alone.</p>
<p>A valid repair starts with \(Y=f(D)+Z\) and publishes \(g(Y)=\max\{0,Y\}\). It satisfies DP by post-processing. It cannot increase absolute error for a nonnegative true count: if \(Y<0\), the old error is \(f(D)-Y\), while</p>
\[\begin{gathered}
|0-f(D)|=f(D)\\
\le f(D)-Y.
\end{gathered}\]
<p>If \(Y\ge0\), the output is unchanged. Privacy and this error comparison each have their own justification.</p>
''', ('E Q1(d)', 'L p. 5'), ('support counterexample', 'clipping', 'post-processing boundary'),
[
 {'claim':'Adding absolute Laplace noise fails pure DP.', 'justification':'For true counts0 and1, S=[0,1) has positive probability only in the first world.'},
 {'claim':'Clipping the whole noisy answer preserves privacy and does not increase error.', 'justification':'It is a deterministic function of the saved release; for Y<0 and a nonnegative true count, the displayed inequality compares errors, while Y≥0 is unchanged.'},
], requires=('vector-laplace-proof', 'postprocessing-proof'))

card('laplace-accuracy', 'A tail bound gives a precise error guarantee.', 'Use and assess the mechanism', r'''
<p>Privacy is proved. To measure usefulness, let \(\beta\in(0,1)\) be our allowed probability of an error larger than a chosen radius. The lecture supplies the exact centered-Laplace tail:</p>
''' + statement('Laplace tail bound', r'''
<p>For \(Z\sim\operatorname{Lap}(0,b)\) and \(t\ge0\),</p>
\[\Pr[|Z|\ge t]=e^{-t/b}.\]''') + r'''
<p>To make this probability \(\beta\), take logarithms of \(e^{-t/b}=\beta\). This gives \(-t/b=\ln\beta\), hence \(t=b\ln(1/\beta)\).</p>
<p>For a fraction, sensitivity gives \(b=1/(\varepsilon n)\). Thus, with probability at least \(1-\beta\), the released fraction has absolute error at most</p>
\[\alpha=\frac{\ln(1/\beta)}{\varepsilon n}.\]
''' + accuracy_lab() + r'''
<p>This explains how randomness can permit both privacy and usefulness. Noise hides the influence of a count change of one. After dividing by \(n\), its error in the fraction decreases as \(1/n\), while the proved privacy parameter stays fixed. Increasing the population does not require making the individual privacy comparison weaker.</p>
''', ('L pp. 9–10',), ('Laplace tail', 'confidence radius', 'why privacy can retain utility'),
[
 {'claim':'The radius b ln(1/beta) fails with probability beta.', 'justification':'Apply the supplied Laplace tail with its checked distribution and positive scale, take logarithms to choose the radius, and substitute it back.'},
 {'claim':'Fraction error decreases as1/n at fixed epsilon and beta.', 'justification':'The fraction has sensitivity1/n, so b=1/(epsilon n); the displayed tail radius contains that same factor.'},
], requires=('vector-laplace-proof',), boxes=('laplace-tail',))

card('many-queries-one-budget', 'Several queries share one privacy budget.', 'Use and assess the mechanism', r'''
<p>Consider \(k\) fixed fraction queries. Query \(j\) uses a predicate \(\phi_j:\mathcal X\to\{0,1\}\): a function that tests whether a row has a chosen property. Its true answer is</p>
\[f_j(D)=\frac1n\sum_{i=1}^{n}\phi_j(x_i).\]
<p>Replacing one row changes each answer by at most \(1/n\), so summing absolute coordinate changes gives vector sensitivity at most \(k/n\). The Laplace proof needs only \(\Delta_1/b\le\varepsilon\); the common scale \(b=k/(\varepsilon n)\) therefore suffices even if the exact sensitivity is smaller.</p>
<p>We also want all answers to be accurate together. Give each noise \(Z_j\) an error allowance \(t=b\ln(k/\beta)\). The Laplace tail gives</p>
\[\Pr[|Z_j|\ge t]=\frac{\beta}{k}.\]
<p>The union bound says that the probability of at least one failure is at most the sum of its individual probabilities. Therefore</p>
\[\begin{gathered}
\Pr[\text{any failure}]\\
\le\sum_{j=1}^{k}\frac{\beta}{k}=\beta.
\end{gathered}\]
<p>Independence is not needed for this last bound. It was needed earlier for the vector mechanism's privacy proof. Splitting a total budget into \(k\) equal budgets \(\varepsilon/k\) gives the same noise scale by composition.</p>
''', ('L pp. 9–10', 'E Q2(c.5)'), ('query-vector sensitivity', 'union bound', 'total budget'),
[
 {'claim':'The vector sensitivity is at most k/n.', 'justification':'For every neighboring pair, each of the k normalized predicate answers changes by at most1/n; summing their absolute changes gives at mostk/n. Equality is not asserted.'},
 {'claim':'Scale k/(epsilon n) is sufficient.', 'justification':'The proven density ratio is at most exp(Delta1/b), and Delta1≤k/n makes Delta1/b≤epsilon for the chosen positive b.'},
 {'claim':'All k errors lie within the stated radius with probability at least1−beta.', 'justification':'Substitution in the exact Laplace tail gives beta/k for each coordinate. The union bound adds those k failure probabilities.'},
], requires=('laplace-accuracy', 'composition-proof'))

card('saved-histogram-answers', 'One private histogram can answer many predicates.', 'Use and assess the mechanism', r'''
<p>The endterm's alternative uses a finite data universe \(\mathcal X=\{1,\ldots,d\}\). Let \(h_j(D)\) count records equal to \(j\). Release a noisy histogram with independent noise coordinates:</p>
\[\begin{gathered}
\widetilde{\mathbf h}=\mathbf h(D)+\mathbf Z,\\
Z_j\sim\operatorname{Lap}(0,2/\varepsilon).
\end{gathered}\]
<p>We proved that replacing a row gives histogram sensitivity \(2\). The Laplace theorem therefore makes this entire saved vector \(\varepsilon\)-DP.</p>
<p>Fix a public predicate \(\phi\), independently of the noise, and write \(A=\{j:\phi(j)=1\}\) for its matching categories. Every matching record is counted once in \(\sum_{j\in A}h_j(D)\). Its true fraction \(p_A\) and estimated fraction are consequently</p>
\[\begin{gathered}
p_A=\frac1n\sum_{j\in A}h_j(D),\\
\widehat p_A=\frac1n\sum_{j\in A}\widetilde h_j.
\end{gathered}\]
<p>The estimate uses only the saved vector, so it spends no further privacy budget. Subtracting these equations leaves \(\widehat p_A-p_A=n^{-1}\sum_{j\in A}Z_j\). Each noise has mean zero; taking expectations of this fixed sum therefore gives \(\mathbb E[\widehat p_A]=p_A\). This establishes unbiasedness, but a separate tail argument is needed to bound a particular answer's error.</p>
''', ('E Q2(a,c.1–2)', 'L pp. 7–9'), ('histogram post-processing', 'predicate query', 'unbiasedness'),
[
 {'claim':'The saved histogram is epsilon-DP.', 'justification':'Replacement sensitivity is2, the noises are independent centered Laplace variables of scale2/epsilon, and these meet the Laplace theorem assumptions.'},
 {'claim':'The predicate estimate is unbiased.', 'justification':'Each matching record appears once in the selected-bin sum. Subtraction cancels the true histogram, and linearity of expectation plus zero noise means makes the error mean zero.', 'assumptions':'The selected predicate is fixed independently of the noise; the database is fixed.'},
 {'claim':'Computing further estimates adds no privacy budget.', 'justification':'Each estimate is a function of the already released histogram and a public predicate, so the post-processing theorem applies.'},
], requires=('histogram-change', 'many-queries-one-budget', 'postprocessing-proof'))

card('sums-of-laplace-noise', 'A probability theorem controls the sum of histogram noise.', 'Use and assess the mechanism', r'''
<p>A predicate selecting \(m=|A|\) bins has error \(n^{-1}\sum_{j\in A}Z_j\). To control this sum, we invoke the following probability theorem; it is not a consequence of unbiasedness alone.</p>
''' + statement('Probability tool · independent Laplace sums', r'''
<p>For \(m\ge2\) independent \(U_i\sim\operatorname{Lap}(0,1)\), Chaudhuri–Vinterbo Lemma 3 gives, for \(s\ge0\),</p>
\[\begin{gathered}
\Pr\!\left[\sum_{i=1}^{m}U_i\ge s\right]\\
\le4e^{-s/\sqrt m}.
\end{gathered}\]
''') + r'''
<p>Here the histogram noises are independent and have the common law \(\operatorname{Lap}(0,b)\), where \(b=2/\varepsilon\). Thus \(U_i=Z_i/b\) meets the theorem's assumptions. Symmetry gives the same bound for the negative tail. Adding the two tails and substituting \(s=t/b\) yields</p>
\[\begin{gathered}
\Pr\!\left[\left|\sum_{i=1}^{m}Z_i\right|\ge t\right]\\
\le8e^{-t/(b\sqrt m)}.
\end{gathered}\]
<p>Choose \(t=b\sqrt m\ln(8/\beta)\). The right side becomes \(8e^{-\ln(8/\beta)}=\beta\), so dividing \(t\) by \(n\) gives a fraction-error bound. When \(m=1\), the ordinary Laplace tail is stronger than this bound; when \(m=0\), the error is zero.</p>
''', ('E Q2(c.3)', 'CV Lemma 3, PDF p. 16'), ('independent Laplace sum theorem', 'scaling and symmetry', 'histogram query error'),
[
 {'claim':'The stated two-sided scaled tail follows from the cited lemma.', 'justification':'Divide independent common-scale noises by b to obtain independent standard Laplace variables. Apply the lemma to the upper tail and symmetry to the lower tail, then add them. For one term the ordinary tail is stronger; the empty sum is zero.'},
 {'claim':'The error radius is b sqrt(m) ln(8/beta)/n.', 'justification':'Substitute the proposed sum radius into8 exp(−t/(b sqrt(m))) to obtain beta exactly; the fraction divides the noise sum by n.'},
], requires=('saved-histogram-answers', 'laplace-accuracy'))

card('many-histogram-queries', 'Many predicates can share one histogram.', 'Use and assess the mechanism', r'''
<p>Fix \(k\) public predicates before sampling the noise. Each selects at most \(d\) bins. The preceding sum bound, with failure allowance \(\beta/k\), gives the common radius</p>
\[\begin{gathered}
\alpha_{\mathrm{hist}}
=\frac{2\sqrt d}{\varepsilon n}
\ln\!\left(\frac{8k}{\beta}\right)
\end{gathered}\]
<p>Each query exceeds this radius with probability at most \(\beta/k\). The union bound gives simultaneous success probability at least \(1-\beta\), even though shared noise correlates the answers.</p>
<p>Direct answers instead had radius</p>
\[\alpha_{\mathrm{direct}}
=\frac{k}{\varepsilon n}
\ln\!\left(\frac{k}{\beta}\right).\]
<p>Up to constants and logarithms, the error ratio is \(\sqrt d/k\). Asymptotically better means this tends to zero: squaring gives \(d/k^2\to0\), written \(d=o(k^2)\).</p>
<p>The fixed-predicate assumption matters. With all data in bin \(1\) and \(d\ge2\), select bins \(j\ge2\) with positive released counts. The true fraction is zero. The estimate is nonnegative; \(Z_2>0\), an event of probability \(1/2\), makes it positive. Its mean is therefore positive. Selection uses the saved histogram alone, preserving DP, but unbiasedness fails.</p>
''', ('E Q2(c.4–5)', 'L p. 10'), ('shared-histogram accuracy', 'correlated queries', 'method comparison'),
[
 {'claim':'All fixed queries satisfy the histogram radius together.', 'justification':'Each selects m≤d bins; substituting the larger common radius in the previous tail gives failure at most beta/k. The union bound then gives total failure at most beta without requiring independent answers.'},
 {'claim':'Up to constants and logarithms, histogram error is asymptotically smaller when d=o(k²).', 'justification':'Divide its leading sqrt(d) factor by the direct method’s k factor. Asymptotically smaller means this nonnegative ratio tends to zero; squaring is equivalent to d/k² tending to zero, which defines d=o(k²). The exact radii retain the omitted constants and logarithms.'},
 {'claim':'Adaptive saved-histogram analysis can retain privacy without the same unbiasedness proof.', 'justification':'Put every record in bin1 and select j≥2 exactly when its noisy count is positive. For this fixed database the true selected fraction is0, while the estimate is nonnegative and positive with positive probability, so it has positive mean. The selection reads only the saved private histogram, preserving post-processing privacy.'},
], requires=('sums-of-laplace-noise', 'many-queries-one-budget'))

card('local-randomized-response', 'Privatize the report before sending it.', 'Privatize before collecting', r'''
<p>To protect a bit from the collector itself, its owner randomizes before sending it. This is the <strong>local model</strong>.</p>
<p>In randomized response, choose \(q\in[1/2,1]\). Student \(i\) sends \(Y_i=x_i\) with probability \(q\), and the opposite bit with probability \(1-q\). Each student uses independent coins.</p>
''' + rr_lab() + r'''
<p>The bars compare report \(Y=1\) under the two inputs. A report of \(0\) has complementary probabilities. The next proof checks both reports and the complete transcript.</p>
<p>At \(q=1/2\), the report is fair for either input, so it contains no distinguishing signal. At \(q=1\), the report equals the input: the event \(Y=1\) has probabilities \(1\) and \(0\), violating finite pure DP.</p>
''', ('L pp. 1–2,6–7', 'W8 Q3 setup'), ('local trust model', 'randomized-response channel', 'truth probability'),
[
 {'claim':'Randomization happens before the collector sees the private bit.', 'justification':'The stated local protocol sends only Y_i; the collector observes no raw x_i channel.'},
 {'claim':'The conditional report probabilities are q and1−q.', 'justification':'For input1 a report1 is the truthful branch; for input0 it is the flipped branch. The report0 probabilities are their complements.'},
 {'claim':'The endpoints trade all signal for full disclosure.', 'justification':'At q=.5 both input-conditioned laws are identical fair bits. At q=1 the event report1 is1 versus0, which fails finite DP.'},
], requires=('many-histogram-queries', 'determinism-and-support'))

card('randomized-response-privacy', 'One changed row determines the transcript ratio.', 'Privatize before collecting', r'''
<p>For \(1/2\le q<1\), both reports have positive probability. The collector sees \(\mathbf Y=(Y_1,\ldots,Y_n)\). Neighbors \(D,D'\) differ only in row \(j\).</p>
<p>For a fixed transcript \(\mathbf y\), independence makes its probability a product of report probabilities. All factors except the \(j\)th are identical and cancel:</p>
\[\begin{gathered}
\frac{\Pr[\mathbf Y=\mathbf y\mid D]}
{\Pr[\mathbf Y=\mathbf y\mid D']}\\
=\frac{\Pr[Y_j=y_j\mid x_j]}
{\Pr[Y_j=y_j\mid x_j']}.
\end{gathered}\]
<p>If the row changes, the remaining ratio is either \(q/(1-q)\) or its reciprocal. Because \(q\ge1-q\), both are at most \(q/(1-q)\). Consequently</p>
\[\varepsilon_{\mathrm{RR}}
=\ln\!\left(\frac q{1-q}\right)\]
<p>is a valid privacy parameter: exponentiating it gives exactly the pointwise ratio bound. Summing over transcript events proves DP. A report agreeing with the first input attains that ratio, so no smaller parameter works.</p>
<p>There is no factor \(n\): one replaced row changes only one independent factor. Any estimate computed from the transcript inherits the same guarantee by post-processing.</p>
''', ('L p. 6',), ('local transcript privacy', 'cancelling identical factors', 'exact privacy parameter'),
[
 {'claim':'The whole report vector is epsilonRR-DP.', 'justification':'Factor each transcript probability using independent coins, cancel every unchanged row, bound the sole remaining ratio by q/(1−q), and sum the pointwise bound over all transcript events.'},
 {'claim':'The displayed epsilon is the smallest valid value.', 'justification':'For a changed bit, the event that its report agrees with the first input has ratio q/(1−q), attaining the upper bound. At q=.5 this ratio is1 and epsilon is0.'},
 {'claim':'No n multiplier is needed.', 'justification':'Replacement adjacency changes exactly one product factor; all other reports have identical input-conditioned distributions.'},
], requires=('local-randomized-response', 'from-points-to-events', 'postprocessing-proof'))

card('debias-randomized-response', 'Subtract the known bias before estimating the population.', 'Privatize before collecting', r'''
<p>The average report \(\overline Y=n^{-1}\sum_iY_i\) is not generally the fraction \(p=n^{-1}\sum_ix_i\). Even a student with \(x_i=0\) reports \(1\) with probability \(1-q\).</p>
<p>For a bit, its expectation equals its probability of being \(1\). Checking the cases \(x_i=0\) and \(x_i=1\) gives</p>
\[\begin{gathered}
\mathbb E[Y_i]\\
=(1-q)+(2q-1)x_i.
\end{gathered}\]
<p>The first case gives \(1-q\); the second gives \(q\), as required by the protocol. Set \(a=2q-1\). Averaging the equation over the fixed database gives</p>
\[\mathbb E[\overline Y]=(1-q)+ap.\]
<p>For \(q>1/2\), we have \(a>0\). Subtract the known offset and divide by the positive signal factor:</p>
\[\widehat p=\frac{\overline Y-(1-q)}a.\]
<p>Expectation is linear, so \(\mathbb E[\widehat p]=p\). This is an unbiased estimate of the fixed database's fraction, with probability taken only over report coins. At \(q=1/2\), \(a=0\): the division is undefined, and the report law is identical for both inputs, explaining why this signal cannot recover the fraction.</p>
''', ('L pp. 1–2',), ('randomized-response expectation', 'debiasing', 'unbiased estimator'),
[
 {'claim':'The report expectation has the given affine expression.', 'justification':'Substitute x_i=0 and1; the expression becomes the two protocol probabilities1−q and q. A bit’s expectation equals its success probability.'},
 {'claim':'The debiased estimate is unbiased.', 'justification':'Average the per-report expectations, subtract the constant1−q, and divide by a=2q−1>0; linearity then leaves p.'},
 {'claim':'The formula fails at q=.5 for a substantive reason.', 'justification':'Its signal coefficient a is zero, matching the already proved identical report laws for both input bits.'},
], requires=('randomized-response-privacy',))

card('randomized-response-accuracy', 'A concentration theorem turns the debiased estimate into a guarantee.', 'Privatize before collecting', r'''
<p>To control a particular estimate, use the lecture's Hoeffding inequality: independent variables \(Y_i\in[0,1]\) satisfy, for \(t\ge0\),</p>
\[\begin{gathered}
\Pr[|\overline Y-\mathbb E\overline Y|\ge t]\\
\le2e^{-2nt^2}.
\end{gathered}\]
<p>The assumptions hold: the database is fixed, each report is a bit, and participants use independent coins. Their report probabilities may differ; identical distributions are not required.</p>
<p>Subtracting \(p\) from the debiasing equation and using \(\mathbb E\overline Y=(1-q)+ap\) gives</p>
\[\widehat p-p
=\frac{\overline Y-\mathbb E\overline Y}{a}.\]
<p>To make the Hoeffding failure bound equal \(\beta\), solve \(2e^{-2nt^2}=\beta\). Taking logarithms gives \(2nt^2=\ln(2/\beta)\), and the nonnegative square root determines \(t\). Dividing by \(a>0\), we obtain</p>
\[\alpha_{\mathrm{RR}}
=\frac1{2q-1}
\sqrt{\frac{\ln(2/\beta)}{2n}}.\]
<p>Thus \(|\widehat p-p|\le\alpha_{\mathrm{RR}}\) with probability at least \(1-\beta\). This argument applies to every fixed input database; no special all-zero database or unexplained “worst case” is needed.</p>
''', ('L pp. 2,10',), ('Hoeffding assumptions', 'accuracy after debiasing', 'fixed-data probability'),
[
 {'claim':'Hoeffding applies to these reports.', 'justification':'Each Y_i is in[0,1] and the independent report coins give independence with the database fixed; the stated theorem does not require equal report distributions.'},
 {'claim':'The fraction radius is alphaRR.', 'justification':'Subtract the expectation equation from the estimator to expose the centered report average divided by a>0. Solve the supplied exponential tail for beta and divide the resulting t by a.'},
], requires=('debias-randomized-response', 'laplace-accuracy'))

card('compare-equal-privacy', 'Compare central and local accuracy at the same privacy parameter.', 'Privatize before collecting', r'''
<p>Take \(q=3/4\), so randomized response has \(a=1/2\) and privacy parameter \(\varepsilon=\ln3\). Use that same \(\varepsilon\) for the central Laplace mechanism, and set \(\beta=0.05\) for both.</p>
<p>Substituting these values into the two proved error bounds gives</p>
\[\begin{gathered}
\alpha_{\mathrm{central}}
=\frac{\ln20}{(\ln3)n}
\\\approx\frac{2.727}{n},\\
\alpha_{\mathrm{RR}}
=\sqrt{\frac{2\ln40}{n}}
\\\approx\frac{2.716}{\sqrt n}.
\end{gathered}\]
<p>For \(n=10\,000\), the respective fraction-error radii are about \(0.000273\) and \(0.0272\), each with success probability at least \(0.95\). These are bounds for these two mechanisms, not a proof that every possible local protocol has exactly this error.</p>
<p>The trust difference explains what is being compared. In the central protocol, the curator sees raw bits and protects only the published noisy fraction. In randomized response, even the collector sees only the private reports. The latter guarantee covers a more exposed transcript; its accuracy calculation includes both the reports' variation and division by the signal factor \(a\).</p>
''', ('L pp. 1–2,7,9–10',), ('matched-privacy comparison', 'central versus local trust', 'bounds versus lower bounds'),
[
 {'claim':'The numerical radii are a fair parameter comparison.', 'justification':'Both mechanisms use epsilon=ln3 and beta=.05. Substituting q=.75 gives a=.5, and direct arithmetic gives the displayed coefficients and n=10000 radii.'},
 {'claim':'The result does not establish a universal local lower bound.', 'justification':'Both expressions were derived as sufficient confidence radii for particular mechanisms; no impossibility theorem over all local protocols was invoked.'},
 {'claim':'Central and local privacy protect different observable transcripts.', 'justification':'The specified central protocol sends raw bits to its curator, whereas the local protocol sends only Y_i and proves DP for the entire report vector.'},
], requires=('randomized-response-accuracy', 'laplace-accuracy'))

card('what-an-attack-ratio-proves', 'An attack can refute a claimed privacy parameter.', 'Privatize before collecting', r'''
<p>Endterm Q1(e) tests the direction of the DP inequality. Fix a neighboring pair \(D,D'\), and let an attack output \(1\) when it guesses the release came from \(D\). This defines one output event \(S\): the attack guesses \(D\).</p>
<p>Write \(\mathrm{TPR}=P_D(S)\) for its true-positive probability and \(\mathrm{FPR}=P_{D'}(S)\) for its false-positive probability. The attack uses only the release and, if randomized, independent fresh coins. Post-processing gives its guess the same DP guarantee, so</p>
\[\mathrm{TPR}\le e^\varepsilon\mathrm{FPR}.\]
<p>When both probabilities are positive, divide by \(\mathrm{FPR}\) and take logarithms, both order-preserving operations here:</p>
\[\ln\!\left(\frac{\mathrm{TPR}}{\mathrm{FPR}}\right)
\le\varepsilon.\]
<p>Thus an exact ratio of \(10\) requires \(\varepsilon\ge\ln10\). It rules out a claim of \(\ln9\)-DP because \(\ln9<\ln10\).</p>
<p>It does not prove \(\ln10\)-DP. We checked one event on one neighboring pair; another comparison could require a larger value. A DP upper bound must cover every event and pair. Also, measured frequencies from finitely many trials are estimates of these probabilities, so treating them as exact would require an additional statistical argument.</p>
''', ('E Q1(e)', 'L p. 4'), ('attack event', 'necessary epsilon lower bound', 'universal quantifier'),
[
 {'claim':'A ratio10 rules out ln9-DP.', 'justification':'Apply the DP definition to the attack event, divide by the positive FPR, and take the increasing logarithm to get epsilon≥ln10>ln9.'},
 {'claim':'The attack does not certify ln10-DP.', 'justification':'Its calculation concerns one selected pair and event, whereas a privacy upper bound universally quantifies over both.'},
 {'claim':'Empirical rates are not automatically exact DP witnesses.', 'justification':'Finite-trial frequencies are random estimators of the probabilities in the defining inequality; a further error analysis would be needed to bound their ratio reliably.'},
], requires=('compare-equal-privacy', 'the-universal-bound', 'postprocessing-proof'))


ALIASES = {
    'a-useful-survey': 'survey-and-disclosure',
    'two-neighboring-worlds': 'neighbors-and-events',
    'a-distribution-of-answers': 'neighbors-and-events',
    'what-an-event-means': 'neighbors-and-events',
    'read-the-definition': 'the-universal-bound',
    'epsilon-is-a-factor': 'the-universal-bound',
    'rare-is-not-impossible': 'determinism-and-support',
    'use-the-saved-answer': 'postprocessing-proof',
    'translate-the-event': 'postprocessing-proof',
    'fresh-answers-compose': 'composition-proof',
    'more-people-change': 'group-privacy-proof',
    'one-persons-influence': 'sensitivity-as-a-worst-case-change',
    'histogram-sensitivity': 'histogram-change',
    'meet-laplace-noise': 'laplace-distribution',
    'calibrate-the-noise': 'laplace-mechanism',
    'which-noise-produced-it': 'scalar-laplace-proof',
    'why-the-bound-holds': 'vector-laplace-proof',
    'an-unsafe-repair': 'clipping-is-not-positive-noise',
    'how-wrong-can-it-be': 'laplace-accuracy',
    'more-questions-more-influence': 'many-queries-one-budget',
    'all-errors-at-once': 'many-queries-one-budget',
    'reuse-one-histogram': 'saved-histogram-answers',
    'protect-before-collecting': 'local-randomized-response',
    'randomized-response-guarantee': 'randomized-response-privacy',
    'recover-the-population-fraction': 'debias-randomized-response',
    'the-cost-of-local-noise': 'randomized-response-accuracy',
    'compare-the-trust-models': 'compare-equal-privacy',
    'design-the-release': 'many-histogram-queries',
}
