"""Pure differential privacy as a connected argument, with an editorial audit."""
from math import exp

SOURCES = {
    'L': 'Lecture 23–24–25 · Differential Privacy · typed notes, 11 PDF pages',
    'E': '2025 PETS Endterm (Solution) · Q1(a,b,d,e) and Q2(a,c)',
    'W7': 'Exercise Sheet 7 · Q1(c), Q4(a–d), sensitivity and range diameter',
    'W8': 'Exercise Sheet 8 · Q1(i–vi), Q3(a–c), Q4(a–d), pure-DP applications',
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
SOURCE_INTRO = r'''<p>This route develops pure differential privacy from lectures 23–25 in 40 cards. The running survey connects the definition to mechanisms, proofs and accuracy. Worked exam applications use Q1(a,b,d,e) and Q2(a,c) of the actual 2025 endterm; Q1(c), the approximate-DP and stable-histogram questions belong to the next chapter. HW7 Q1(c), Q4(a–d), HW8 Q1(i–vi), Q3(a–c), and Q4(a–d) supply additional applications.</p>
<p>Probability tools are identified where they are invoked. The independent-Laplace-sum lemma is stated in a uniform form using the cited research lemma, so the histogram argument does not depend on an unspecified threshold-dependent constant in the supplied exam solution.</p>'''
SOURCE_CONTEXT = r'''<p>Databases have fixed size and neighboring inputs differ by replacement of one row. Core arguments are visible. Observer uncertainty over possible databases is distinguished from the mechanism's randomness on a fixed database. The source module includes a claim-by-claim reasoning audit for editorial review.</p>'''
SOURCE_ISSUES = [
    r'The informal promise limits the effect of replacing a record; it does not prohibit every inference about a person. The known-record and uncertain-record examples state their assumptions and calculate their conclusions.',
    r'The uncertain-others example uses an explicit prior: the other-count is 4 or 5 with probabilities 0.8 and 0.2, independently of a fair target bit. Those prior probabilities are different from the probability over the mechanism’s random choices in the DP definition.',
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
    r'The actual endterm Q1(b) concerns smoking, lifespan and insurance. The earlier graduation-and-calculus variant has been replaced by that question’s actual scenario.',
    r'HW8 Q1(iii) has a factor-of-two slip: when the initial private output is zero, the proposed denoised output is the raw mean divided by two. It remains deterministic and nonconstant, so the counterexample still works.',
    r'HW8 Q1(v) uses disjoint fixed input blocks. The unchanged block’s probability factor cancels; independence alone would not avoid additive costs for repeated access to the same records.',
    r'HW7 Q4(c) has range diameter at most \(n-1\), attained by the stated Zurich rule. This is a sharp worst-case bound, not an equality for every allocation algorithm. Its sensitivity is at most one; a one-record domain can give zero.',
    r'HW8 Q4(c) calibrates the vector-sum noise with \(\varepsilon_2\), correcting the displayed \(\varepsilon_1\). The private iterative implementation uses fixed tie-breaking and a defined, public post-processing rule for noisy denominators; it never recomputes raw cluster means.',
    r'HW8 Q3(a) uses absolute error, as confirmed in the original PDF. Q3(c) establishes consistency with the reconstruction theorem because its uniformly vanishing error premise is unavailable. A loose reconstruction upper bound or a single guessing strategy is not a proof of optimal attacker performance.',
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
<label class="lab-controls">Truthful probability \(1/2+\gamma\): <output data-value="q">0.75</output><input type="range" min="0.5" max="1" step="0.05" value="0.75" data-param="q" aria-label="Probability of reporting the true bit"></label>
<noscript><p>The static choice is \(\gamma=1/4\), so truthful reporting has probability \(3/4\).</p></noscript>
<div class="dp-prob-row"><span>\(\Pr[y_i=1\mid x_i=1]\)</span><output data-value="one">0.75</output><div class="dp-track"><div data-bar="one" style="width:75%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(\Pr[y_i=1\mid x_i=0]\)</span><output data-value="zero">0.25</output><div class="dp-track"><div data-bar="zero" style="width:25%"></div></div></div>
<p class="lab-readout">The smallest privacy parameter is <output data-value="epsilon">1.099</output>. The probability difference \(2\gamma\) is <output data-value="signal">0.50</output>.</p></div>'''


CARDS = []
REASONING_AUDIT = {}


def card(id, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=id, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = reasoning


card('survey-and-disclosure', 'A revealing exact total', 'What differential privacy protects', r'''
<p>A university wants the fraction of students with a sensitive property. Student \(i\) contributes \(x_i\in\{0,1\}\): \(1\) means the property is present. Database \(D=(x_1,\ldots,x_n)\) contains \(n\) students. Its count and fraction are</p>
\[\begin{gathered}
c(D)=\sum_{i=1}^{n}x_i,\\
p(D)=\frac{c(D)}n.
\end{gathered}\]
<p>The summation sign adds all students’ bits. In the <strong>central model</strong>, a trusted <strong>curator</strong> sees the raw records. An <strong>analyst</strong> sees only the published answer; we must limit what this answer reveals about each student.</p>
<p>Suppose \(n=10\). Call Mira’s bit \(B\), and let \(R\) be the sum of the other nine bits. If the analyst knows \(R=4\), publishing the exact total \(C=R+B\) reveals</p>
\[B=C-4.\]
<p>A total of \(5\) proves Mira’s bit is \(1\). We need a useful estimate that limits such disclosure.</p>
''' + statement('The privacy promise', r'''<p>Replacing one person’s record should cause only a limited change in the probabilities of the published answers.</p>''') + r'''
<p>Privacy constrains output probabilities; accuracy measures the release’s distance from \(p(D)\). We need both.</p>
''', ('L pp. 1–4',), ('central curator and analyst', 'count and fraction', 'exact disclosure', 'privacy and accuracy'), [
    {'claim':'The exact total can disclose Mira’s bit.', 'justification':'The analyst knows R=4 and observes C=R+B, so subtraction gives B=C−4; for C=5 the bit is1.'},
    {'claim':'Privacy and accuracy need separate arguments.', 'justification':'The promise compares output probabilities after a record replacement; accuracy compares a released numerical value with the true fraction.'},
], boxes=('promise',))

card('neighbors-and-events', 'Random answers on a fixed database', 'What differential privacy protects', r'''
''' + statement('Definition 1 · Neighboring databases', r'''<p>Write \(D\sim D'\) when the databases have the same size and differ in at most one row. We use replacement of a row, not addition or removal.</p>''') + r'''
<p>Fix all rows except Mira’s: \(D\) contains \(1\), and \(D'\) contains \(0\). A <strong>mechanism</strong> is the algorithm publishing an answer. If this algorithm draws random values, repeated runs on the <em>same</em> fixed database can give different answers.</p>
<p>A <strong>distribution</strong> specifies the probabilities of those answers. Suppose \(M\) reports “high” with probability \(0.4\) on \(D\), and \(0.2\) on \(D'\); otherwise it reports “low”. An <strong>event</strong> \(S\) is a set of answers, and</p>
\[P_D(S)=\Pr[M(D)\in S]\]
<p>means the probability that the answer belongs to that set.</p>
''' + event_lab() + r'''
<p>“Low” has probabilities \(0.6,0.8\); either answer has probability \(1\), neither \(0\). Privacy must cover every neighboring pair.</p>
''', ('L pp. 3–5',), ('replacement adjacency', 'mechanism randomness', 'distribution', 'event probabilities'), [
    {'claim':'The displayed inputs are neighbors.', 'justification':'Only Mira’s row changes; all other rows and database size are fixed.'},
    {'claim':'The four event probabilities exhaust this example.', 'justification':'The output set has two elements: high, low, both, and neither. Complementing the high probabilities gives low; the full and empty sets have probabilities1 and0.'},
], requires=('survey-and-disclosure',), boxes=('def-neighbors',))

card('the-universal-bound', 'Read the privacy inequality as a limit on changed probabilities', 'What differential privacy protects', r'''
<p>The event “high” was twice as likely on \(D\) as on \(D'\). Differential privacy limits this multiplication factor for <em>every</em> event and neighboring pair.</p>
''' + statement('Definition 2 · Differential privacy', r'''
<p>For \(\varepsilon\ge0\), a randomized mechanism \(M:\mathcal X^n\to\mathcal Y\) is \(\varepsilon\)-DP if, for every \(D\sim D'\) and every measurable event \(S\subseteq\mathcal Y\),</p>
\[\begin{gathered}
\Pr[M(D)\in S]\\
\le e^\varepsilon\Pr[M(D')\in S].
\end{gathered}\]
''') + r'''
<p>Here \(\mathcal X\) contains possible records, \(\mathcal X^n\) contains databases of \(n\) records, and \(\mathcal Y\) contains possible answers. “Measurable” means the event has a defined probability; intervals are examples for real answers.</p>
<p>The exponential \(e^\varepsilon\), with \(e\approx2.718\), is the allowed factor. The natural logarithm reverses it: choosing \(\varepsilon=\ln2\) gives \(e^\varepsilon=2\). Smaller \(\varepsilon\) allows less change. Consequently a \(1/2\)-DP mechanism is also \(1\)-DP, as HW8 Q1(iv) asks.</p>
<p>Swapping \(D,D'\) is also covered. When both probabilities are positive, their ratio must therefore lie between \(e^{-\varepsilon}\) and \(e^\varepsilon\). For the example, the largest ratio is \(2\); the “low” reverse ratio is only \(0.8/0.6=4/3\). A complete proof must cover all other inputs too.</p>
''', ('L pp. 4–5', 'W8 Q1(iv)'), ('full DP definition', 'privacy multiplication factor', 'exponential and logarithm', 'universal comparisons'), [
    {'claim':'Smaller epsilon gives a stronger requirement.', 'justification':'The increasing exponential gives a smaller right-hand multiplier; any inequality meeting the smaller factor also meets a larger one.'},
    {'claim':'Positive probability ratios are bounded in both directions.', 'justification':'Apply the defining inequality to both ordered neighboring pairs and divide only by positive probabilities.'},
], requires=('neighbors-and-events',), boxes=('def-dp',))

card('uncertain-other-records', 'Uncertainty about other students does not prevent an inference', 'What differential privacy protects', r'''
<p>Now the analyst does not know the other-count \(R\). Suppose \(R=4\) with probability \(0.8\), and \(R=5\) with probability \(0.2\). Mira’s bit \(B\) is equally likely to be \(0\) or \(1\), independently of \(R\). Independence means that knowing one choice does not change the probabilities of the other; joint probabilities multiply.</p>
<table class="dp-table"><thead><tr><th>\(R\)</th><th>\(B\)</th><th>\(C\)</th><th>Probability</th></tr></thead><tbody>
<tr><td>\(4\)</td><td>\(0\)</td><td>\(4\)</td><td>\(0.8\cdot0.5=0.4\)</td></tr>
<tr class="dp-selected"><td>\(4\)</td><td>\(1\)</td><td>\(5\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(5\)</td><td>\(0\)</td><td>\(5\)</td><td>\(0.2\cdot0.5=0.1\)</td></tr>
<tr><td>\(5\)</td><td>\(1\)</td><td>\(6\)</td><td>\(0.1\)</td></tr></tbody></table>
<p>After observing \(C=5\), only the highlighted cases remain. Their combined probability is \(0.5\); the case with \(B=1\) contributes \(0.4\). Dividing gives the <strong>conditional probability</strong></p>
\[\begin{gathered}
\Pr[B=1\mid C=5]\\
=\frac{0.4}{0.4+0.1}=0.8.
\end{gathered}\]
<p>The bar means “among cases where \(C=5\)”. The analyst’s belief about Mira changes from \(0.5\) to \(0.8\), even without knowing the other records. These probabilities describe the analyst’s uncertainty about data. The DP definition instead compares random algorithm runs on each fixed database.</p>
''', ('L pp. 3–4 · teaching example with specified prior',), ('independence', 'conditional probability', 'uncertain data versus randomized computation'), [
    {'claim':'The conditional probability becomes0.8.', 'justification':'Independence gives joint probabilities0.4,0.4,0.1,0.1; the observed total5 leaves probability0.4 for B=1 out of total0.5.'},
    {'claim':'This calculation is not itself a DP comparison.', 'justification':'It varies possible records in an observer model; DP fixes each compared database and varies the mechanism’s random choices.'},
], requires=('the-universal-bound',))

card('determinism-and-support', 'A changing deterministic answer cannot satisfy pure DP', 'What differential privacy protects', r'''
<p>A <strong>deterministic</strong> mechanism always gives the same answer on a given input. Suppose it gives \(y\) on \(D\) and a different answer \(y'\) on a neighboring \(D'\). Choose the event \(S=\{y\}\), containing only the first answer. Then</p>
\[\begin{gathered}
\Pr[M(D)\in S]=1,\\
\Pr[M(D')\in S]=0.
\end{gathered}\]
<p>The DP inequality would require \(1\le e^\varepsilon\cdot0=0\), which is false for every finite \(\varepsilon\). Thus a deterministic DP mechanism must agree on every neighboring pair. Any two fixed-size databases can be connected by replacing their rows one at a time, so it must be constant everywhere.</p>
<p><strong>Endterm Q1(a).</strong> “A deterministic mechanism \(M:\mathcal D\to\mathbb R\) is never \(\varepsilon\)-DP for any \(\varepsilon&gt;0\).” This statement is <strong>false</strong>: always publishing \(0\), for example, has identical answer probabilities on every database and is \(0\)-DP.</p>
<p>The same zero-probability argument applies to randomized mechanisms. An event impossible under one neighbor must be impossible under the other. A tiny positive probability still fails when the comparison probability is zero; that is why the multiplicative guarantee protects rare events too.</p>
''', ('L p. 4', 'E Q1(a)'), ('determinism', 'constant mechanism exception', 'impossible-event test'), [
    {'claim':'Deterministic pure-DP mechanisms are constant on the fixed-size domain.', 'justification':'A differing neighbor yields an impossible1≤0 inequality; agreement propagates along one-row replacement paths connecting arbitrary databases.'},
    {'claim':'A constant mechanism refutes the exam statement.', 'justification':'Its distribution is independent of every record, so both sides have equal event probability at epsilon0.'},
], requires=('the-universal-bound',))

card('what-the-guarantee-does-not-hide', 'What record privacy does not hide', 'What differential privacy protects', r'''
<p>DP describes an <strong>algorithm</strong>: it compares its output distributions on alternative databases. One observed answer cannot establish those comparisons. HW7 Q1(c), saying both DP and \(k\)-anonymity are algorithm properties, is false. A table is \(k\)-anonymous when each displayed identifying pattern occurs in at least \(k\) rows. That property describes the table; DP describes the release rule.</p>
<p><strong>Endterm Q1(b).</strong> “You know that Florian smokes. Then, from a medical database you learn that smoking reduces lifespan, and so you increase Florian’s insurance premium. This invasion of Florian’s privacy could have been prevented by using DP to protect the database.”</p>
<p>The answer is <strong>false</strong>. The population relationship can persist when Florian’s record is absent or replaced. Combining it with the already-known fact that he smokes still supports the inference. DP limits the additional effect of <em>his record</em>; it cannot prevent every inference from population information.</p>
''', ('L pp. 3–4', 'W7 Q1(c)', 'E Q1(b)'), ('algorithm-level guarantee', 'population correlations', 'privacy versus utility'), [
    {'claim':'DP is a property of the release algorithm, not a single answer.', 'justification':'Its definition quantifies over distributions on alternative inputs; one observed value does not determine those distributions.'},
    {'claim':'The insurance inference is not ruled out by record-level DP.', 'justification':'The two stated premises can hold without depending on Florian’s record in the analyzed dataset.'},
], requires=('determinism-and-support', 'survey-and-disclosure'))

card('from-points-to-events', 'How probabilities of individual answers prove the event guarantee', 'Tools for proving privacy', r'''
<p>Checking every set of answers separately would be cumbersome. With a discrete output list, write \(p_D(y)=\Pr[M(D)=y]\), the probability of one answer. If each answer satisfies \(p_D(y)\le e^\varepsilon p_{D'}(y)\), adding the inequalities for answers in \(S\) gives</p>
\[\begin{gathered}
P_D(S)=\sum_{y\in S}p_D(y)\\
\le e^\varepsilon\sum_{y\in S}p_{D'}(y)\\
=e^\varepsilon P_{D'}(S).
\end{gathered}\]
<p>For example, the probability of “high or low” is the sum of those two probabilities. Conversely, the event definition includes one-answer sets, so the two tests are equivalent for discrete outputs.</p>
<p>For continuous noise, such as a randomly selected real number, an exact answer can have probability zero. A <strong>density</strong> \(p_D(y)\) instead describes probability per unit width: the area under its curve over an interval is the interval’s probability. The integral sign records this accumulated area:</p>
\[P_D(S)=\int_S p_D(y)\,dy.\]
<p>If one density is everywhere at most \(e^\varepsilon\) times the other, its area over any common region obeys the same bound. This proves event privacy. A density value is not the probability of one exact answer.</p>
''', ('L p. 5',), ('probability mass', 'event sums', 'continuous density', 'integration of inequalities'), [
    {'claim':'Pointwise discrete bounds imply the all-event bound.', 'justification':'Sum the inequalities over answers in the event and pull out the same positive constant.'},
    {'claim':'A pointwise density bound is sufficient for event privacy.', 'justification':'Integrating the bound over the same region compares the two areas, which are the event probabilities.'},
], requires=('the-universal-bound',))

card('postprocessing-proof', 'Transform a saved private answer', 'Tools for proving privacy', r'''
<p>Let \(Y=M(D)\) be a saved \(\varepsilon\)-DP answer. Rounding \(Y\) or drawing a chart uses that answer without accessing raw records.</p>
''' + statement('Theorem 1 · Post-processing', r'''<p>If \(g\) uses only the release, fixed public information and independent fresh random choices, then \(g(M(D))\) is also \(\varepsilon\)-DP.</p>''') + r'''
<p>For deterministic \(g\), define \(T=\{y:g(y)\in S\}\): answers leading to final event \(S\). For rounding, these are the numbers rounding into \(S\). Therefore</p>
\[\begin{gathered}
\Pr[g(M(D))\in S]\\
=\Pr[M(D)\in T]\\
\le e^\varepsilon\Pr[M(D')\in T]\\
=e^\varepsilon\Pr[g(M(D'))\in S].
\end{gathered}\]
<p>For randomized \(g\), fix its random values \(R=r\) and apply this deterministic proof. Then average the inequalities over \(r\). Both databases use the same distribution of \(R\), independent of the release, so the bound survives. This average is a sum for discrete choices or an integral for continuous choices.</p>
<p><strong>HW8 Q1(iii).</strong> Does releasing \((z+\overline x)/2\), where \(z\) is a private mean estimate and \(\overline x=n^{-1}\sum_i x_i\), preserve \(1\)-DP? No: taking \(z=0\) leaves the deterministic nonconstant answer \(\overline x/2\). The extra access to raw data invalidates post-processing.</p>
''', ('L p. 5', 'W8 Q1(iii)'), ('post-processing', 'event before transformation', 'randomized function', 'data access boundary'), [
    {'claim':'Deterministic transformations preserve the privacy factor.', 'justification':'The final event corresponds exactly to the preimage T, to which the original mechanism’s event guarantee applies.'},
    {'claim':'Independent randomized transformations preserve the factor.', 'justification':'Fix each random choice, use the deterministic argument, then average the resulting inequalities with identical choice distributions.'},
    {'claim':'Mixing the private result with the raw mean need not preserve privacy.', 'justification':'A constant initial mechanism is private but the resulting mean/2 varies deterministically with a neighbor, giving the earlier impossible-event witness.'},
], requires=('from-points-to-events', 'determinism-and-support'), boxes=('thm-postprocessing',))

card('composition-proof', 'A second release needs another guarantee', 'Tools for proving privacy', r'''
<p>An analyst may choose the next question after reading earlier answers. Those answers form the <strong>history</strong>; the whole released sequence is the <strong>transcript</strong>.</p>
''' + statement('Theorem 2 · Basic composition', r'''<p>If release \(i\) is \(\varepsilon_i\)-DP for every fixed previous history, the complete transcript is \((\sum_i\varepsilon_i)\)-DP.</p>''') + r'''
<p>For discrete answers, \(p_D(y_1,y_2)\) is their pair probability. Conditional probability divides this by the first-answer probability; multiplying back gives the <strong>chain rule</strong>:</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
=p_D(y_1)p_D(y_2\mid y_1).
\end{gathered}\]
<p>The bar fixes the earlier answer \(y_1\). Comparing the same history, hence the same next question, gives</p>
\[\begin{gathered}
p_D(y_1)\le e^{\varepsilon_1}p_{D'}(y_1),\\
p_D(y_2\mid y_1)\\
\le e^{\varepsilon_2}p_{D'}(y_2\mid y_1).
\end{gathered}\]
<p>Multiply the inequalities and add the exponents:</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
\le e^{\varepsilon_1+\varepsilon_2}p_{D'}(y_1,y_2).
\end{gathered}\]
<p>Summing over transcript events proves DP; impossible prefixes contribute zero. Continuous releases use densities and integrals. Each further release supplies one factor, adding its budget. The fixed-history guarantee is what permits choosing later questions from earlier answers.</p>
''', ('L pp. 5–6',), ('history and transcript', 'conditional probability chain rule', 'adaptive composition'), [
    {'claim':'Two privacy budgets add.', 'justification':'Factor the joint probability, apply each bound at the same history, multiply the factors, and sum over complete transcript events.'},
    {'claim':'Adaptive questions are covered under the stated premise.', 'justification':'The next mechanism must satisfy its guarantee after any fixed previously observed answer; the proof compares exactly that same history on both neighboring databases.'},
], requires=('postprocessing-proof', 'uncertain-other-records'), boxes=('thm-composition',))

card('why-conditional-guarantees-matter', 'Two harmless-looking answers can reveal the bit together', 'Tools for proving privacy', r'''
<p>Why does composition require privacy after fixing the earlier answers? Take a private bit \(x\). Choose a random bit \(R\), equally likely to be \(0\) or \(1\). Publish \(Y_1=R\), followed by \(Y_2=R\oplus x\).</p>
<p>The operation \(\oplus\), called <strong>exclusive-or</strong> or XOR, returns \(0\) when two bits agree and \(1\) when they differ. Thus \(R\) randomly hides whether the second answer equals \(x\) or its opposite.</p>
<table class="dp-table"><thead><tr><th>Private \(x\)</th><th>Possible \((Y_1,Y_2)\), each with probability \(1/2\)</th></tr></thead><tbody>
<tr><th>\(0\)</th><td>\((0,0)\), \((1,1)\)</td></tr>
<tr><th>\(1\)</th><td>\((0,1)\), \((1,0)\)</td></tr></tbody></table>
<p>Either answer viewed alone is equally likely to be \(0\) or \(1\) for both inputs, hence is \(0\)-DP. Together they reveal whether \(x=0\): the event “the answers agree” has probabilities \(1\) and \(0\).</p>
<p>There is no contradiction. After the first answer fixes \(R=r\), the second answer is the deterministic, input-dependent value \(r\oplus x\); its conditional mechanism is not private. By contrast, publishing one saved private value twice, \((Y,Y)\), is simply post-processing and adds no privacy cost.</p>
''', ('L pp. 5–6 · teaching counterexample to an omitted premise',), ('exclusive-or', 'shared random values', 'individual versus joint observations', 'conditional guarantee'), [
    {'claim':'The individual answers are0-DP but their pair is not.', 'justification':'The table gives equal individual bit distributions and a pair event with probabilities1 versus0.'},
    {'claim':'The example violates the composition premise.', 'justification':'Fixing the first answer fixes R, after which the second answer changes deterministically with the private bit.'},
], requires=('composition-proof',))

card('encryption-and-statistical-privacy', 'Encryption and DP protect differently', 'Tools for proving privacy', r'''
<p><strong>HW8 Q1(i–ii).</strong> For \(D\in\{0,1\}^n\), which releases are \(1\)-DP: (i) one-time-pad encryption \(D\oplus\mathbf R\), with \(\mathbf R\) uniform in \(\{0,1\}^n\); (ii) encryption with a fixed key that is semantically secure against polynomial-time adversaries, such as AES?</p>
<p>In (i), XOR is applied separately to each bit. There are \(2^n\) possible masks, all equally likely. For any proposed encrypted output \(\mathbf y\), exactly one mask produces it: \(\mathbf R=D\oplus\mathbf y\). Consequently</p>
\[\Pr[D\oplus\mathbf R=\mathbf y]=2^{-n}\]
<p>for every database. The output distribution is identical on all inputs, so this release is \(0\)-DP and therefore \(1\)-DP. The mask itself is not released.</p>
<p>In (ii), the key decrypts the output to recover \(D\). Computational security protects against efficient inference: work bounded by a fixed power of cryptographic/input size. DP requires its inequality for every event, without that restriction.</p>
<p>Fix neighbors \(D,D'\). Let \(S\) contain all encrypted outputs that decrypt to \(D\) under the fixed key. Correct decryption gives this event probability \(1\) on \(D\) and \(0\) on \(D'\), even if encryption is randomized. Thus (ii) fails pure DP. The event exists whether or not an attacker knows the key.</p>
''', ('W8 Q1(i,ii)', 'L p. 4'), ('one-time pad', 'fixed-key encryption', 'computational versus statistical guarantees'), [
    {'claim':'Fresh unreleased uniform-pad encryption is0-DP.', 'justification':'Each target encrypted string corresponds to exactly one of the2^n equally likely masks for every input.'},
    {'claim':'Correct fixed-key encryption fails pure DP.', 'justification':'Ciphertexts decrypting to the first database form an event with probability1 on that input and0 on a different neighbor, irrespective of efficient recognizability.'},
], requires=('why-conditional-guarantees-matter', 'the-universal-bound'))

card('group-privacy-proof', 'Change several records one at a time', 'Tools for proving privacy', r'''
<p>Suppose the datasets differ in \(r\) rows, rather than one. Replace those rows one at a time, obtaining a sequence</p>
\[D_0\sim D_1\sim\cdots\sim D_r.\]
<p>Here \(D_0=D\) and \(D_r=D'\).</p>
<p>The same event \(S\) is compared throughout. For the first two replacements, DP says</p>
\[\begin{gathered}
P_{D_0}(S)\le e^\varepsilon P_{D_1}(S),\\
P_{D_1}(S)\le e^\varepsilon P_{D_2}(S).
\end{gathered}\]
<p>Substitute the second upper bound into the first. The result is \(P_{D_0}(S)\le e^{2\varepsilon}P_{D_2}(S)\). Each further replacement contributes one more factor.</p>
''' + statement('Theorem 3 · Group privacy', r'''<p>If \(M\) is \(\varepsilon\)-DP and \(D,D'\) differ in at most \(r\) rows, then for every event \(S\),</p>
\[P_D(S)\le e^{r\varepsilon}P_{D'}(S).\]''') + r'''
<p>This proof uses <em>one</em> release algorithm on increasingly different inputs. Composition uses several release algorithms on the same neighboring pair. Their factors multiply for different reasons.</p>
<p>If \(\varepsilon=0\), the group bound is \(P_D(S)\le P_{D'}(S)\); reversing the inputs gives equality. Therefore every \(0\)-DP mechanism has the same output distribution on all fixed-size databases, although its output can still be random.</p>
''', ('L p. 6',), ('neighboring chain', 'group privacy', 'zero-DP output distribution'), [
    {'claim':'The group multiplier is exp(r epsilon).', 'justification':'Replace r records successively and substitute each next event bound into the preceding inequality.'},
    {'claim':'Zero-DP makes the output distribution input-independent.', 'justification':'At epsilon0 the group inequality and its reverse imply equality for every event on every connected input pair.'},
], requires=('composition-proof',), boxes=('thm-group',))

card('privacy-and-accuracy-cannot-be-arbitrary', 'Which privacy parameters permit useful accuracy?', 'Tools for proving privacy', r'''
<p>Consider the all-zero database \(D_0\) and all-one database \(D_1\), both of size \(n\). Their fractions are \(0\) and \(1\). Suppose an algorithm estimates either fraction within \(1/4\), with probability at least \(3/4\).</p>
<p>Choose \(S=[-1/4,1/4]\), the answers accurate for \(D_0\). Its probability there is at least \(3/4\). Every answer in this interval is at least \(3/4\) away from the true fraction \(1\) on \(D_1\), so it is an inaccurate answer there. The assumed failure probability is at most \(1/4\), giving</p>
\[\begin{gathered}
P_{D_0}(S)\ge\frac34,\\
P_{D_1}(S)\le\frac14.
\end{gathered}\]
<p>The datasets differ in \(n\) records. Group privacy must therefore allow</p>
\[\frac34\le e^{n\varepsilon}\frac14.\]
<p>Multiplying by \(4\) gives \(3\le e^{n\varepsilon}\). The natural logarithm reverses the exponential and preserves the inequality, so \(\ln3\le n\varepsilon\). Dividing by positive \(n\) yields</p>
\[\varepsilon\ge\frac{\ln3}{n}.\]
<p>This is a necessary condition for the stated accuracy on both datasets. It does not forbid smaller-\(\varepsilon\) mechanisms: a constant mechanism exists, but cannot provide that accuracy.</p>
''', ('L pp. 4,6 · teaching accuracy argument',), ('success and failure events', 'privacy–accuracy lower bound', 'necessary condition'), [
    {'claim':'The same event has probability at least3/4 on one database and at most1/4 on the other.', 'justification':'It is exactly a success interval for mean0 and lies entirely outside the permitted error around mean1.'},
    {'claim':'The accuracy requirement needs epsilon≥ln3/n.', 'justification':'Apply group privacy for n replacements, multiply by4, take the increasing logarithm, and divide by n.'},
], requires=('group-privacy-proof',))

card('sensitivity-as-a-worst-case-change', 'Measure one record’s largest effect', 'Construct a private release', r'''
<p>We protect answer \(f(D)\) by adding a random amount, called <strong>noise</strong>. To choose its size, measure the largest change caused by replacing one record: the query’s <strong>sensitivity</strong>.</p>
<p>For a scalar answer, meaning a single number, write</p>
\[\begin{gathered}
\Delta_1(f)\\
=\sup_{D\sim D'}|f(D)-f(D')|.
\end{gathered}\]
<p>The vertical bars give absolute size, ignoring the sign. The supremum is the smallest upper bound valid for every neighboring pair; it is a maximum when some pair reaches it.</p>
<p>For the bit count \(c(D)=\sum_i x_i\), neighbors differ only in row \(j\). All unchanged summands cancel, leaving</p>
\[c(D)-c(D')=x_j-x_j'.\]
<p>Two bits differ by at most \(1\), so the change is at most \(1\). Replacing a \(0\) by a \(1\) reaches \(1\); hence \(\Delta_1(c)=1\).</p>
<p>The fraction divides the count by the same fixed \(n\) on both inputs:</p>
\[\begin{gathered}
|p(D)-p(D')|\\
=\frac{|c(D)-c(D')|}{n}.
\end{gathered}\]
<p>Its sensitivity is therefore \(1/n\). Exact sensitivity needs both a bound for all neighbors and an example attaining it.</p>
''', ('L p. 7',), ('noise', 'scalar global sensitivity', 'maximum change', 'attaining example'), [
    {'claim':'Bit-count sensitivity equals1.', 'justification':'Cancel the unchanged rows, bound the absolute difference between two bits by1, and attain it by changing0 to1.'},
    {'claim':'Fraction sensitivity equals1/n.', 'justification':'Both inputs have the same size, so their count difference and its attaining example are scaled by1/n.'},
], requires=('privacy-and-accuracy-cannot-be-arbitrary',))

card('histogram-change', 'Measure every changed histogram entry', 'Construct a private release', r'''
<p>A <strong>histogram</strong> counts records by category. Its answer \(\mathbf h(D)=(4,3,3)\) is a <strong>vector</strong>: a list with one entry, or coordinate, per category. Moving an \(a\)-record to category \(b\) gives \((3,4,3)\).</p>
''' + histogram_lab() + r'''
<p>The signed changes cancel. Their absolute sizes instead add: \(|-1|+|1|+|0|=2\).</p>
''' + statement(r'Definition 3 · \(\ell_1\) sensitivity', r'''
<p>For a vector query \(\mathbf f:\mathcal X^n\to\mathbb R^k\), where \(k\) is its number of entries,</p>
\[\begin{gathered}
\|\mathbf v\|_1=\sum_{j=1}^{k}|v_j|,\\
\Delta_1(\mathbf f)\\
=\sup_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_1.
\end{gathered}\]
<p>The notation \(\|\mathbf v\|_1\), the \(\ell_1\) norm, adds the absolute entries of \(\mathbf v\).</p>''') + r'''
<p>Replacing a record changes at most two counts, by one each. Moving between distinct categories reaches that bound: sensitivity is \(2\). Dividing all counts by \(n\) gives sensitivity \(2/n\). Endterm Q2(a) uses this count-histogram result.</p>
''', ('L p. 7', 'E Q2(a)'), ('histogram', 'vector and coordinates', 'l1 norm', 'vector sensitivity'), [
    {'claim':'Histogram sensitivity is2.', 'justification':'Every replacement changes at most two bins by one; a cross-category replacement attains the sum of absolute changes2.'},
    {'claim':'The vector sensitivity definition measures total absolute change.', 'justification':'Apply the l1 sum to the coordinate differences and maximize over allowed neighboring replacements.'},
], requires=('sensitivity-as-a-worst-case-change',), boxes=('def-sensitivity',))

card('query-and-domain-both-matter', 'Sensitivity depends on the query and domain', 'Construct a private release', r'''
<p><strong>HW7 Q4(a,b).</strong> Find sensitivity and range diameter for (a) the vector mean when each \(\|\mathbf x_i\|_1\le1\); (b) the median of an odd number \(n=2r+1\) of values in \([0,1]\). The <strong>range diameter</strong> compares any two possible answers, even when many records change.</p>
<p>For the mean \(\mathbf f(D)=n^{-1}\sum_i\mathbf x_i\), a replacement leaves only \((\mathbf x_j-\mathbf x_j')/n\). In each coordinate, \(|a-b|\le|a|+|b|\); adding those inequalities gives</p>
\[\begin{gathered}
\|\mathbf f(D)-\mathbf f(D')\|_1\\
\le\frac{\|\mathbf x_j\|_1+\|\mathbf x_j'\|_1}{n}
\le\frac2n.
\end{gathered}\]
<p>Replacing \((1,0,\ldots)\) by \((-1,0,\ldots)\) attains \(2/n\). The same triangle inequality bounds a mean’s norm by the average record norm, hence \(1\). Applying it again bounds two means’ distance by \(1+1=2\). Datasets consisting entirely of these opposite vectors attain that diameter.</p>
<p>For the median, start with \(r+1\) zeros and \(r\) ones. The middle sorted value is \(0\). Replacing one zero by one changes the middle value to \(1\). All medians remain in \([0,1]\), so both sensitivity and range diameter equal \(1\).</p>
<p>Without a norm bound on the records, the mean has unbounded sensitivity.</p>
''', ('W7 Q4(a,b)',), ('vector mean', 'triangle inequality', 'range diameter', 'median sensitivity'), [
    {'claim':'The bounded vector mean has sensitivity2/n and diameter2.', 'justification':'The coordinate triangle inequality bounds a replacement by2/n and any mean norm by1; opposite unit vectors attain both corresponding bounds.'},
    {'claim':'Median sensitivity and diameter are1.', 'justification':'A one-record majority change switches the median from0 to1, while every possible median remains in[0,1].'},
], requires=('histogram-change',))

card('decision-distance-and-paths', 'Large ranges can have small sensitivity', 'Construct a private release', r'''
<p><strong>HW7 Q4(c).</strong> A deterministic nonconstant rule \(A(D)\) allocates seats from canton records. Let \(f(D)\) count the fewest replacements changing that allocation. Find its sensitivity and range diameter.</p>
<p>If neighbors have different allocations, both distances equal \(1\). Otherwise they measure distance to the same set of differently allocated datasets. Starting from either neighbor adds at most one replacement to a path from the other. Hence</p>
\[|f(D)-f(D')|\le1.\]
<p>Nonconstancy gives \(1\le f(D)\le n\), hence diameter at most \(n-1\). To attain it, allocate every seat to Zurich whenever anyone lives there, otherwise to Geneva. All-Zurich data have distance \(n\); all-Geneva data have distance \(1\). Other rules can have smaller diameters.</p>
<p><strong>HW7 Q4(d).</strong> A <strong>graph</strong> has points (vertices) joined by edges. A path follows edges; its length counts them. Records here are edges. The query returns the shortest-path length from vertex \(1\) to \(2\), or \(\infty\) without a path. Replacing an edge on their only connecting path by an irrelevant edge can disconnect them. This finite-to-infinite change makes both sensitivity and range diameter unbounded.</p>
''', ('W7 Q4(c,d)',), ('distance to decision change', 'neighbor path argument', 'range diameter bound', 'unbounded graph query'), [
    {'claim':'Distance to a changed allocation has sensitivity at most1.', 'justification':'Neighbors with different allocations both have distance1; neighbors with the same allocation have distances to the same target set that differ by at most the one extra replacement.'},
    {'claim':'Its range diameter is at most n−1 and the bound can be attained.', 'justification':'Distances lie between1 and n; the stated nonconstant Zurich rule produces both endpoints.'},
    {'claim':'The shortest-path query has no finite sensitivity bound.', 'justification':'A replacement can remove the only connecting edge and change a finite path length to infinity.'},
], requires=('query-and-domain-both-matter',))

card('laplace-distribution', 'Laplace noise: center and scale', 'Construct a private release', r'''
<p>The <strong>Laplace distribution</strong> describes real-valued noise. Uppercase \(Z\) denotes the random variable; lowercase \(z\) is a possible value where we inspect its density.</p>
''' + statement('Definition 4 · Laplace distribution', r'''
<p>For center \(\mu\in\mathbb R\) and scale \(b&gt;0\), writing \(Z\sim\operatorname{Lap}(\mu,b)\) means that \(Z\) has density</p>
\[p_Z(z)=\frac1{2b}e^{-|z-\mu|/b}.\]
<p>Its supplied mean is \(\mathbb E[Z]=\mu\): this <strong>expectation</strong> is the probability-weighted average. Its variance \(\operatorname{Var}(Z)=2b^2\) averages squared distances from that mean.</p>
''') + r'''
''' + laplace_lab() + r'''
<p>Absolute distance \(|z-\mu|\) makes the curve symmetric. Increasing \(b\) spreads the noise and lowers its peak \(1/(2b)\). Substituting \(2b\) into the variance formula quadruples it. The exponential is positive everywhere, but privacy still needs a bound on the density ratio.</p>
''', ('L pp. 7–8',), ('Laplace density', 'sample versus possible value', 'expectation', 'variance and scale'), [
    {'claim':'The curve is symmetric and positive at every finite value.', 'justification':'Its density depends only on absolute distance, and both its exponential and positive normalizer are positive.'},
    {'claim':'Doubling scale quadruples variance.', 'justification':'Substitution of2b into the supplied identity2b² gives8b², four times the original variance.'},
], requires=('from-points-to-events', 'histogram-change'), boxes=('def-laplace',))

card('laplace-mechanism', 'Calibrate noise to sensitivity', 'Construct a private release', r'''
<p>Let \(\mathbf f(D)\in\mathbb R^k\) be the list of \(k\) answers we want to publish. Suppose its sensitivity \(\Delta_1\) is finite and positive. For a chosen privacy parameter \(\varepsilon&gt;0\), set one public scale \(b=\Delta_1/\varepsilon\).</p>
''' + statement('Definition 5 · Laplace mechanism', r'''
<p>Compute the true answers, draw a separate centered Laplace noise for each coordinate, and release their sum:</p>
\[\begin{gathered}
\mathbf M(D)=\mathbf f(D)+\mathbf Z,\\
\mathbf Z=(Z_1,\ldots,Z_k),\\
Z_j\sim\operatorname{Lap}(0,b),\\
b=\Delta_1/\varepsilon.
\end{gathered}\]
<p>The noise draws are independent: learning some drawn noises does not change the distribution of the others.</p>''') + r'''
<p>For a count, sensitivity \(1\) gives \(b=1/\varepsilon\). A fraction uses \(b=1/(\varepsilon n)\). A count histogram uses \(b=2/\varepsilon\) in each bin, answering endterm Q2(a): its constant \(C\) is \(2\).</p>
<p>The noise is centered at zero, while the <em>output</em> is centered at the true answer: adding \(f(D)\) shifts every possible noise value by that amount. The next proof will show why this scale keeps the density ratio below \(e^\varepsilon\).</p>
<p>If \(\Delta_1=0\), all neighboring answers already agree, so the exact release is \(0\)-DP. We do not use a zero-scale Laplace distribution.</p>
''', ('L pp. 7–9', 'E Q2(a)'), ('Laplace mechanism', 'independent coordinate noise', 'calibration', 'noise versus output distribution'), [
    {'claim':'The specified count, fraction and histogram scales follow from their sensitivities.', 'justification':'Substitute1,1/n,2 into the common positive calibration Delta1/epsilon.'},
    {'claim':'Zero sensitivity allows exact private release.', 'justification':'Agreement on neighbors propagates along row replacements, making the query constant on the fixed-size domain.'},
], requires=('laplace-distribution', 'histogram-change'), boxes=('def-mechanism',))

card('scalar-laplace-proof', 'Compare the same output in both worlds', 'Construct a private release', r'''
<p>For neighbors, write \(a=f(D)\), \(a'=f(D')\). The same output \(y\) requires noises \(y-a\) and \(y-a'\), respectively. Thus</p>
\[\begin{gathered}
p_D(y)=\frac1{2b}e^{-|y-a|/b},\\
p_{D'}(y)=\frac1{2b}e^{-|y-a'|/b}.
\end{gathered}\]
<p>Division cancels \(1/(2b)\). Dividing exponentials subtracts their exponents, giving</p>
\[\frac{p_D(y)}{p_{D'}(y)}
=e^{(|y-a'|-|y-a|)/b}.\]
<p>We know \(y-a'=(y-a)+(a-a')\). Absolute values satisfy the triangle inequality, \(|u+v|\le|u|+|v|\), so</p>
\[\begin{gathered}
|y-a'|-|y-a|\\
\le|a-a'|\le\Delta_1.
\end{gathered}\]
<p>The last step is the sensitivity bound. Divide by positive \(b\) and apply the increasing exponential: the density ratio is at most \(e^{\Delta_1/b}=e^\varepsilon\).</p>
''' + likelihood_lab() + r'''
<p>For every neighboring pair, integrating this bound over any event proves DP.</p>
''', ('L pp. 8–9',), ('shifted densities', 'exponent subtraction', 'triangle inequality', 'scalar privacy proof'), [
    {'claim':'The density ratio is the exponential of the difference of distances divided by b.', 'justification':'Write the shifted densities, cancel their equal normalizers, and subtract the exponents upon division.'},
    {'claim':'The ratio is at most exp(epsilon).', 'justification':'Use y−a′=(y−a)+(a−a′), the absolute-value triangle inequality, sensitivity, and b=Delta1/epsilon; integrate the universal pointwise inequality for event privacy.'},
], requires=('laplace-mechanism',))

card('vector-laplace-proof', 'Multiply the coordinate density bounds', 'Construct a private release', r'''
<p>For a list of answers, write \(\mathbf a=\mathbf f(D)\) and \(\mathbf a'=\mathbf f(D')\). Let \(p_{D,j}(y_j)\) be the density of output coordinate \(j\). Independence means that the joint density multiplies the coordinate densities: for two coordinates it is \(p_{D,1}(y_1)p_{D,2}(y_2)\).</p>
<p>The symbol \(\prod\) denotes this multiplication across all \(k\) coordinates. Applying the scalar result to each factor gives</p>
\[\begin{gathered}
\frac{p_D(\mathbf y)}{p_{D'}(\mathbf y)}
=\prod_{j=1}^{k}\frac{p_{D,j}(y_j)}{p_{D',j}(y_j)}\\
\le\prod_{j=1}^{k}e^{|a_j-a_j'|/b}.
\end{gathered}\]
<p>Multiplying exponentials adds their exponents. The sum of absolute coordinate changes is exactly the \(\ell_1\) norm, so</p>
\[\begin{gathered}
\prod_{j=1}^{k}e^{|a_j-a_j'|/b}
=e^{\|\mathbf a-\mathbf a'\|_1/b}\\
\le e^{\Delta_1/b}=e^\varepsilon.
\end{gathered}\]
''' + statement('Theorem 4 · Privacy of the Laplace mechanism', r'''<p>Independent Laplace noises with common scale \(\Delta_1/\varepsilon\) make the entire released vector \(\varepsilon\)-DP.</p>''') + r'''
<p>Sensitivity bounds the total coordinate change, so the whole vector uses one \(\varepsilon\). Integrating the joint-density inequality over any output region gives the event guarantee.</p>
''', ('L pp. 8–9',), ('independent joint density', 'product notation', 'sum of coordinate changes', 'vector Laplace theorem'), [
    {'claim':'The joint density ratio factors into coordinate ratios.', 'justification':'The mechanism samples noises independently and shifts each by a fixed answer coordinate, preserving independence.'},
    {'claim':'One vector sensitivity budget controls the whole release.', 'justification':'The scalar exponents add to the l1 change, which is at most Delta1, producing exponent Delta1/b=epsilon.'},
], requires=('scalar-laplace-proof',), boxes=('thm-laplace',))

card('disjoint-blocks-share-a-budget', 'One record belongs to one fixed block', 'Use the privacy theorem', r'''
<p><strong>HW8 Q1(v).</strong> Split the records at \(\lfloor n/2\rfloor\), the integer part of \(n/2\). Add independent \(\operatorname{Lap}(0,1)\) noises to the two bit sums and publish their sum. Is this \(1\)-DP?</p>
<p>Call the noisy block answers \(V_0,V_1\). Each block sum has sensitivity \(1\), so each release is \(1\)-DP with the stated scale. But a replacement in the full database affects only one of these <em>fixed, disjoint</em> groups.</p>
<p>Suppose the changed row lies in group \(0\). For a possible output pair \((v_0,v_1)\), independent draws give a product density. Group \(1\) has exactly the same data in both worlds, so its factors cancel:</p>
\[\begin{gathered}
\frac{p_D(v_0,v_1)}{p_{D'}(v_0,v_1)}\\
=\frac{p_{D,0}(v_0)p_1(v_1)}
{p_{D',0}(v_0)p_1(v_1)}
\le e.
\end{gathered}\]
<p>If the change lies in group \(1\), the roles reverse. Therefore the pair is \(1\)-DP, and releasing \(V_0+V_1\) preserves it by post-processing.</p>
<p>This is often called <strong>parallel composition</strong>. For fixed disjoint blocks with budgets \(\varepsilon_j\), the joint budget is at most \(\max_j\varepsilon_j\): only the changed block contributes a ratio. Independence alone is not the reason; repeated independent queries on the <em>same</em> records generally add their budgets.</p>
''', ('W8 Q1(v)',), ('fixed disjoint partition', 'parallel composition', 'unchanged-factor cancellation'), [
    {'claim':'The two-block noisy sum is1-DP.', 'justification':'Only one block changes under replacement; the unchanged positive Laplace density cancels from the joint ratio, leaving one factor at most e. Summation is post-processing.'},
    {'claim':'The relevant general budget is the maximum over fixed disjoint blocks.', 'justification':'A replaced row contributes to just one block, whose bound is no larger than the maximum budget.'},
], requires=('vector-laplace-proof', 'composition-proof', 'postprocessing-proof'))

card('clipping-is-not-positive-noise', 'Change the answer or change the noise?', 'Use the privacy theorem', r'''
<p><strong>Endterm Q1(d).</strong> To avoid a negative count, a curator publishes \(f(D)+|Z|\), where \(Z\sim\operatorname{Lap}(0,1/\varepsilon)\). Is this private by post-processing?</p>
<p>No. Compare neighboring counts \(0\) and \(1\), using event \(S=[0,1)\). The first input produces this event when \(|Z|&lt;1\), with positive probability. The second never does. This positive-versus-zero comparison violates pure DP.</p>
<p>Instead save \(Y=f(D)+Z\) and publish \(g(Y)=\max\{0,Y\}\). This transforms the private answer without further raw-data access, so post-processing applies.</p>
<p>Clipping also cannot increase error for a nonnegative true count. When \(Y&lt;0\), the old error is \(f(D)-Y\) and the new error is \(f(D)\le f(D)-Y\). When \(Y\ge0\), nothing changes.</p>
<p><strong>HW8 Q1(vi).</strong> Uniform noise on \([-1,1]\) has constant density \(1/2\). For a mean of \(1\), negative outputs are impossible. Changing one \(1\) to \(0\) gives mean \(1-1/n\). Noises in \([-1,-1+1/n)\) now give negative outputs. This interval has width \(1/n\), hence probability \(1/(2n)&gt;0\). Thus uniform noise also fails pure DP.</p>
''', ('E Q1(d)', 'W8 Q1(vi)', 'L p. 5'), ('post-processing boundary', 'impossible-event counterexample', 'clipping', 'finite-support noise'), [
    {'claim':'Positive Laplace noise and bounded uniform noise fail pure DP.', 'justification':'Each has a neighboring pair and an output interval possible under only one input; for uniform noise the constant density1/2 times interval width1/n explicitly gives the positive probability1/(2n).'},
    {'claim':'Clipping the saved noisy count preserves privacy and does not increase error.', 'justification':'It is a function only of the private release; checking negative and nonnegative Y proves the separate absolute-error comparison.'},
], requires=('vector-laplace-proof', 'postprocessing-proof'))

card('laplace-accuracy', 'How large can the error be?', 'Accuracy of private answers', r'''
<p>For \(f(D)+Z\), the error is \(Z\). A <strong>tail probability</strong> measures how often its magnitude exceeds a threshold. The failure allowance \(\beta\in(0,1)\) concerns accuracy; \(\varepsilon\) concerns privacy.</p>
''' + statement('Laplace tail bound', r'''<p>For \(Z\sim\operatorname{Lap}(0,b)\) and \(t\ge0\),</p>
\[\Pr[|Z|\ge t]=e^{-t/b}.\]
<p>This is a supplied property of the Laplace distribution.</p>''') + r'''
<p>Choose the threshold so this probability equals \(\beta\). Taking logarithms of \(e^{-t/b}=\beta\) gives \(-t/b=\ln\beta\). Multiply by \(-b\), and use \(-\ln\beta=\ln(1/\beta)\), to get \(t=b\ln(1/\beta)\).</p>
<p>A private fraction uses \(b=1/(\varepsilon n)\). Its error is therefore at most</p>
\[\alpha=\frac{\ln(1/\beta)}{\varepsilon n}\]
<p>with probability at least \(1-\beta\).</p>
''' + accuracy_lab() + r'''
<p>At fixed \(\varepsilon,\beta\), dividing count noise by \(n\) decreases fraction error. Choosing \(\beta=1/n\) makes success tend to \(1\), the lecture’s “high probability”, with error bound \(\ln n/(\varepsilon n)\).</p>
''', ('L pp. 9–10',), ('tail probability', 'accuracy failure allowance', 'error radius', 'high-probability meaning'), [
    {'claim':'The fraction radius is ln(1/beta)/(epsilon n).', 'justification':'Solve the supplied tail equation for t, then substitute the fraction mechanism’s scale1/(epsilon n).'},
    {'claim':'The beta=1/n choice yields high probability as n grows.', 'justification':'The failure probability1/n tends to0 and substitution gives logarithmic radius ln(n)/(epsilon n).'},
], requires=('vector-laplace-proof',), boxes=('laplace-tail',))

card('many-queries-one-budget', 'Bound all query errors together', 'Accuracy of private answers', r'''
<p>Each of \(k\) questions asks for a fraction. Its <strong>predicate</strong> \(\phi_j\) returns \(1\) when a record has property \(j\), otherwise \(0\). Its answer is</p>
\[f_j(D)=\frac1n\sum_{i=1}^{n}\phi_j(x_i).\]
<p>A replacement changes each answer by at most \(1/n\), hence the vector by at most \(k/n\) in total absolute size. Independent Laplace noises of scale \(b=k/(\varepsilon n)\) therefore give \(\varepsilon\)-DP. A sensitivity upper bound suffices.</p>
<p>For accuracy, allow each noise to exceed \(t=b\ln(k/\beta)\) with probability \(\beta/k\), as the tail formula verifies. The <strong>union bound</strong> says the probability that any failure occurs is at most the sum of the individual failure probabilities:</p>
\[\begin{gathered}
\Pr[\text{any failure}]\\
\le\sum_{j=1}^{k}\frac\beta k=\beta.
\end{gathered}\]
<p>Thus all errors are at most \(k\ln(k/\beta)/(\varepsilon n)\) together, with probability at least \(1-\beta\). No error independence is required.</p>
<p>Alternatively, give each answer budget \(\varepsilon/k\). The same scale results, and composition totals \(\varepsilon\). This also permits questions chosen from previous private answers, provided the sensitivity bound holds at every fixed history.</p>
''', ('L pp. 9–10', 'E Q2(c.5)'), ('predicate query', 'vector sensitivity upper bound', 'union bound', 'adaptive query budgets'), [
    {'claim':'Scale k/(epsilon n) suffices for k fraction queries.', 'justification':'Each coordinate changes by at most1/n; summing gives sensitivity at most k/n, which the Laplace theorem calibrates.'},
    {'claim':'The stated common radius controls all answers.', 'justification':'Its per-coordinate tail is beta/k; the union bound sums k failures to at most beta.'},
], requires=('laplace-accuracy', 'composition-proof'))

card('private-cluster-counts', 'Analyze cluster counts as one histogram', 'Apply sensitivity and composition', r'''
<p><strong>HW8 Q4(a,b).</strong> Lloyd’s \(k\)-means divides vectors \(\mathbf x_i\) into \(k\) groups, called clusters. Each point joins its nearest center; the points’ average becomes the new center. Let \(S_j\) contain the <em>indices</em> assigned to center \(j\). Privately release all \(|S_j|\) with budget \(\varepsilon_1\), first with \(\widetilde O(k/\varepsilon_1)\) error, then with \(\widetilde O(1/\varepsilon_1)\) error.</p>
<p>“Nearest” means smallest sum of squared coordinate differences. Bars in \(|S_j|\) count records. Fix the centers and a public rule for equal distances; unchanged records keep their clusters.</p>
<p>For part (a), one count has sensitivity \(1\). Giving each of \(k\) counts budget \(\varepsilon_1/k\) uses noise scale \(k/\varepsilon_1\). Composition gives total budget \(\varepsilon_1\), and the union-bound radius is</p>
\[\alpha_a=\frac{k}{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>For part (b), treat the counts as one vector. A replacement can remove one record from its old cluster and add one to its new cluster; the total absolute change is at most \(2\). The vector Laplace mechanism therefore uses scale \(2/\varepsilon_1\), giving</p>
\[\alpha_b=\frac{2}{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>Choose \(\beta=1/n\) for success tending to \(1\). The upper-bound notation \(\widetilde O\) omits constant and logarithmic factors.</p>
''', ('W8 Q4(a,b)',), ('k-means assignments', 'fixed-history cluster counts', 'coordinate versus joint sensitivity', 'explicit accuracy radii'), [
    {'claim':'Splitting the budget across k counts gives scale k/epsilon1.', 'justification':'Each count has sensitivity1, gets budget epsilon1/k, and basic composition totals epsilon1.'},
    {'claim':'Joint analysis improves the scale to2/epsilon1.', 'justification':'At fixed centers a replacement changes at most two counts by one; vector sensitivity is at most2, and the same union-bound calculation gives its error radius.'},
], requires=('many-queries-one-budget', 'histogram-change'))

card('private-cluster-updates', 'Update centers using private counts and sums', 'Apply sensitivity and composition', r'''
<p><strong>HW8 Q4(c).</strong> Each record obeys \(\|\mathbf x_i\|_1\le1\). Release all cluster sums \(\mathbf s_j=\sum_{i\in S_j}\mathbf x_i\) with budget \(\varepsilon_2\), using as little Laplace noise as the sensitivity argument requires.</p>
<p>Put the \(k\) sums, each with \(d\) coordinates, into one vector of \(kd\) entries. If a replacement moves between clusters, it removes \(\mathbf x\) from one sum and adds \(\mathbf x'\) to another. The total change is at most</p>
\[\|\mathbf x\|_1+\|\mathbf x'\|_1\le2.\]
<p>If it stays in one cluster, the triangle inequality gives \(\|\mathbf x-\mathbf x'\|_1\le2\) too. Thus independent noise of scale \(2/\varepsilon_2\) in every entry suffices.</p>
<p><strong>HW8 Q4(d).</strong> Start with centers chosen independently of the records. Each iteration’s counts and sums cost \(\varepsilon_1+\varepsilon_2\). Divide each noisy sum by its noisy count, replacing a denominator below \(1\) by \(1\). These centers use only the private releases, so the update is post-processing.</p>
<p>Fixing the initialization and previous private answers fixes the current centers. The sensitivity argument therefore applies at each history. For \(T\) iterations, adaptive composition gives</p>
\[\varepsilon_{\mathrm{total}}
=T(\varepsilon_1+\varepsilon_2).\]
''', ('W8 Q4(c,d)',), ('cluster vector sums', 'sum sensitivity', 'private center post-processing', 'adaptive repeated updates'), [
    {'claim':'The joint cluster-sum sensitivity is at most2.', 'justification':'A replacement either removes and adds two vectors of norm at most1 in different blocks, or changes one block by their difference, bounded by the triangle inequality.'},
    {'claim':'T private iterations have budget T(epsilon1+epsilon2).', 'justification':'Initialization is independent of the records. Fixing it and past private releases fixes the centers; counts and sums then compose within an iteration, center updates use only these releases, and adaptive composition adds the iteration budgets.'},
], requires=('private-cluster-counts', 'query-and-domain-both-matter', 'postprocessing-proof'))

card('saved-histogram-answers', 'Reuse one private histogram', 'Reuse a private histogram', r'''
<p>Endterm Q2(c) uses one histogram for many queries. Let \(h_j(D)\) count records in category \(j\in\{1,\ldots,d\}\). Add independent noises and release</p>
\[\begin{gathered}
\widetilde{\mathbf h}=\mathbf h(D)+\mathbf Z,\\
Z_j\sim\operatorname{Lap}(0,2/\varepsilon).
\end{gathered}\]
<p>The tilde marks the noisy histogram. Its sensitivity is \(2\), so this entire saved vector is \(\varepsilon\)-DP.</p>
<p>A fixed predicate \(\phi\) selects categories \(A=\{j:\phi(j)=1\}\). The true fraction \(p_A\) and estimate \(\widehat p_A\), marked with a hat, are</p>
\[\begin{gathered}
p_A=\frac1n\sum_{j\in A}h_j(D),\\
\widehat p_A=\frac1n\sum_{j\in A}\widetilde h_j.
\end{gathered}\]
<p>Each selected record contributes once. Reading only the saved histogram makes this post-processing, proving Q2(c.1) without further privacy cost.</p>
<p>For Q2(c.2), subtract the true fraction:</p>
\[\widehat p_A-p_A=\frac1n\sum_{j\in A}Z_j.\]
<p>Expectations add: a sum’s probability-weighted average equals the sum of its averages. Every \(Z_j\) has mean zero, so \(\mathbb E[\widehat p_A]=p_A\). This is <strong>unbiasedness</strong>: correct on average across runs. The set \(A\) must be chosen independently of the noise.</p>
''', ('E Q2(c.1–2)', 'L pp. 7–9'), ('histogram reuse', 'predicate category set', 'linearity of expectation', 'unbiasedness'), [
    {'claim':'Every saved-histogram estimate inherits epsilon-DP.', 'justification':'The histogram’s sensitivity2 calibrates the independent noises, and each estimate reads only that private release.'},
    {'claim':'A predicate fixed independently of the noise gives an unbiased estimate.', 'justification':'Subtract the true histogram sum, then take the expectation of the fixed selected sum of zero-mean noises.'},
], requires=('vector-laplace-proof', 'many-queries-one-budget', 'postprocessing-proof'))

card('sums-of-laplace-noise', 'Bound a sum of Laplace noises', 'Reuse a private histogram', r'''
<p>Selecting \(m=|A|\) bins gives error \(n^{-1}\sum_{j\in A}Z_j\). Mean-zero noises can cancel, but we need a bound on large errors. For endterm Q2(c.3), use this explicit concentration result.</p>
''' + statement('Supplied probability tool · Laplace sums', r'''<p>For \(m\ge2\) independent \(U_i\sim\operatorname{Lap}(0,1)\) and \(s\ge0\),</p>
\[\begin{gathered}
\Pr\!\left[\sum_{i=1}^{m}U_i\ge s\right]\\
\le4e^{-s/\sqrt m}.
\end{gathered}\]
<p>This is Chaudhuri–Vinterbo Lemma 3; its general proof is not derived here.</p>''') + r'''
<p>Our scale is \(b=2/\varepsilon\). Dividing by \(b\) gives independent scale-one variables: set \(U_i=Z_i/b\), \(s=t/b\). Symmetry gives the same negative-tail bound. Adding the two tails yields</p>
\[\begin{gathered}
\Pr\!\left[\left|\sum_{i=1}^{m}Z_i\right|\ge t\right]\\
\le8e^{-t/(b\sqrt m)}.
\end{gathered}\]
<p>Choose \(t=b\sqrt m\ln(8/\beta)\). Substitution gives \(8e^{-\ln(8/\beta)}=\beta\). Dividing by \(n\), the fraction error is at most</p>
\[\frac{2\sqrt m}{\varepsilon n}\ln\frac8\beta\]
<p>with probability at least \(1-\beta\). With one selected bin, the ordinary Laplace bound is stronger; with none, the error is zero.</p>
''', ('E Q2(c.3)', 'CV Lemma 3, PDF p. 16'), ('concentration theorem', 'scaling random variables', 'two-sided tail', 'histogram-query error'), [
    {'claim':'The scaled two-sided bound follows from the supplied standard-Laplace theorem.', 'justification':'Normalize each independent noise by its common scale, substitute t/b, then add upper and symmetric lower tails.'},
    {'claim':'The displayed fraction radius has failure probability at most beta.', 'justification':'Substitute the proposed sum threshold into the bound to obtain beta exactly, then divide the noise sum and threshold by n.'},
], requires=('saved-histogram-answers', 'laplace-accuracy'))

card('many-histogram-queries', 'When does histogram reuse improve accuracy?', 'Reuse a private histogram', r'''
<p><strong>Endterm Q2(c.4–5).</strong> Bound the maximum error of \(k\) fixed queries on one private histogram, then compare direct Laplace answers. Each query selects at most \(d\) categories.</p>
<p>Give each query failure allowance \(\beta/k\). The preceding sum bound, replacing its selected-bin count by the larger \(d\), gives a common radius</p>
\[\alpha_{\mathrm{hist}}
=\frac{2\sqrt d}{\varepsilon n}
\ln\!\left(\frac{8k}{\beta}\right).\]
<p>Each query fails with probability at most \(\beta/k\). The union bound totals at most \(\beta\), making every error at most \(\alpha_{\mathrm{hist}}\) together. Shared noises make answers dependent, but this bound requires no independence.</p>
<p>The direct method gave</p>
\[\alpha_{\mathrm{direct}}
=\frac{k}{\varepsilon n}\ln\!\left(\frac{k}{\beta}\right).\]
<p>Ignoring constants and logarithmic factors, as Q2(c.5) permits, the ratio of error bounds is \(\sqrt d/k\). Histogram reuse is asymptotically better when this ratio tends to zero. Squaring gives \(d/k^2\to0\), written \(d=o(k^2)\): “little-o” means this vanishing ratio.</p>
<p>Choose \(\beta=1/n\) for success tending to \(1\). The exam’s \(\widetilde O\) suppresses logarithmic factors shown in our radii. Queries remain fixed independently of the noise.</p>
''', ('E Q2(c.4–5)', 'L pp. 9–10'), ('simultaneous query accuracy', 'correlated estimates', 'asymptotic comparison', 'little-o notation'), [
    {'claim':'The common histogram radius controls all k fixed queries.', 'justification':'Use a per-query failure allowance beta/k and at most d selected bins, then add the k failure probabilities.'},
    {'claim':'Ignoring logarithms and constants, the histogram bound is smaller when d=o(k²).', 'justification':'Divide the leading sqrt(d) factor by k and require this nonnegative ratio, equivalently its square d/k², to tend to zero.'},
], requires=('sums-of-laplace-noise', 'many-queries-one-budget'))

card('choosing-queries-after-the-noise', 'Choosing positive noise creates bias', 'Reuse a private histogram', r'''
<p>Post-processing permits questions chosen after seeing the private histogram. But unbiasedness assumed a fixed set of selected bins. Choosing that set from the noises can change the average error.</p>
<p>Suppose \(d\ge2\) and every record belongs to category \(1\). Select the other bins with positive released counts:</p>
\[A=\{j\ge2:\widetilde h_j&gt;0\}.\]
<p>Those bins have true count zero, so the true selected fraction is \(p_A=0\). Their released counts are just \(Z_j\), giving estimate</p>
\[\widehat p_A
=\frac1n\sum_{j=2}^{d}\max\{0,Z_j\}.\]
<p>Each summand is nonnegative. Whenever \(Z_2&gt;0\), an event of probability \(1/2\), the estimate is positive. Its mean is therefore positive, although the true fraction is zero. Selection has kept positive errors and discarded negative errors, preventing their average cancellation.</p>
<p>The chosen set and estimate use only the private histogram, so both remain \(\varepsilon\)-DP. The earlier accuracy proof fails because the selected error is no longer a fixed sum of zero-mean noises.</p>
''', ('E Q2(c.2–4) · teaching boundary example', 'L p. 5'), ('adaptive predicate selection', 'selection bias', 'post-processing versus unbiasedness'), [
    {'claim':'Selecting positive empty-bin noises produces positive bias.', 'justification':'The true answer is always0, whereas the estimate is a finite nonnegative sum with a positive-probability strictly positive summand.'},
    {'claim':'The adaptive selection still preserves privacy.', 'justification':'Both selection and estimation are functions only of the already private histogram, so the post-processing theorem applies.'},
], requires=('many-histogram-queries', 'saved-histogram-answers', 'postprocessing-proof'))

card('local-randomized-response', 'Protect each report before collection', 'Privacy before collection', r'''
<p>What if students do not trust the collector with their raw bits? In the <strong>local model</strong>, each student randomizes the report before sending it. The collector receives only that report.</p>
<p><strong>Randomized response</strong> uses the lecture’s parameter \(\gamma\in[0,1/2]\). Student \(i\) sends report \(y_i=x_i\) with probability \(1/2+\gamma\), and the opposite bit \(1-x_i\) with probability \(1/2-\gamma\). Thus \(\gamma\) is the amount by which truthful reporting exceeds probability \(1/2\). Students randomize independently.</p>
''' + rr_lab() + r'''
<p>A report of \(1\) can mean either a truthful \(1\) or a changed \(0\), as the two probabilities show. With \(\gamma=0\), both inputs give equally likely reports. With \(\gamma=1/2\), reporting is always truthful and fails finite pure DP. We next quantify privacy between these endpoints.</p>
''', ('L pp. 1–2,6–7', 'W8 Q3 setup'), ('local model', 'randomized-response probabilities', 'lecture gamma parameter', 'endpoint behavior'), [
    {'claim':'The report1 probabilities are1/2+gamma for true1 and1/2−gamma for true0.', 'justification':'Report1 is the truthful branch for input1 and the opposite branch for input0; gamma directly measures the excess truthful probability above1/2.'},
    {'claim':'The two endpoint choices remove all signal or reveal the input.', 'justification':'At gamma0 the conditional distributions coincide; at gamma1/2 they are deterministic different bits.'},
], requires=('the-universal-bound', 'uncertain-other-records'))

card('randomized-response-privacy', 'One changed row changes one factor', 'Privacy before collection', r'''
<p>Take \(0\le\gamma&lt;1/2\), so both reports have positive probability. The released vector is \(M(D)=(y_1,\ldots,y_n)\). Fix a possible observed vector \(\mathbf b=(b_1,\ldots,b_n)\), and let neighbors differ only in row \(j\).</p>
<p>Independent reporting makes the vector’s probability a product. For every unchanged student, the probability of reporting \(b_i\) is identical in both worlds and cancels. Only the changed row remains:</p>
\[\frac{\Pr[M(D)=\mathbf b]}
{\Pr[M(D')=\mathbf b]}
=\frac{\Pr[y_j=b_j\mid x_j]}
{\Pr[y_j=b_j\mid x_j']}.\]
<p>For one input, \(b_j\) is truthful; for the other, it is the opposite report. The largest ratio therefore puts truthful reporting in the numerator:</p>
\[\frac{1/2+\gamma}{1/2-\gamma}.\]
<p>The reverse ratio is no larger, because the numerator above is at least the denominator. The exact privacy parameter is</p>
\[\varepsilon_{\mathrm{RR}}
=\ln\!\left(\frac{1/2+\gamma}{1/2-\gamma}\right).\]
<p>Exponentiating gives the bound; summing over events proves DP. A truthful report attains the largest ratio, so no smaller parameter works. There is no factor \(n\): one replacement changes only one student’s distribution. Statistics using only the reports inherit privacy by post-processing.</p>
''', ('L pp. 6–7',), ('independent report probability product', 'unchanged-factor cancellation', 'exact local privacy parameter'), [
    {'claim':'The complete report vector is epsilonRR-DP.', 'justification':'Factor independent report probabilities, cancel unchanged rows, bound the sole differing ratio, then sum the pointwise inequality over events.'},
    {'claim':'The displayed epsilon is tight and has no n multiplier.', 'justification':'The changed student reporting the first input attains(1/2+gamma)/(1/2−gamma); only this factor changes under replacement.'},
], requires=('local-randomized-response', 'from-points-to-events', 'postprocessing-proof'))

card('debias-randomized-response', 'Remove the known reporting bias', 'Privacy before collection', r'''
<p>The collector wants the true fraction \(p=n^{-1}\sum_i x_i\), but observes the report average \(\overline y=n^{-1}\sum_i y_i\). Reporting changes zeros into ones and ones into zeros. To correct this effect, first calculate the average report we expect.</p>
<p>A bit’s expectation equals its probability of being \(1\): the zero outcome contributes nothing to the weighted average. Both possible inputs therefore satisfy</p>
\[\begin{gathered}
\mathbb E[y_i]=(1/2-\gamma)+2\gamma x_i.
\end{gathered}\]
<p>For \(x_i=0\), this gives \(1/2-\gamma\); for \(x_i=1\), it gives \(1/2+\gamma\). Averaging the expectations over the fixed records gives</p>
\[\begin{gathered}
\mathbb E[\overline y]=(1/2-\gamma)+2\gamma p.
\end{gathered}\]
<p>For \(\gamma&gt;0\), subtract the known offset \(1/2-\gamma\) and divide by the positive factor \(2\gamma\):</p>
\[\widehat p=\frac{\overline y-1/2+\gamma}{2\gamma}.\]
<p>Taking expectation and substituting the preceding mean gives</p>
\[\mathbb E[\widehat p]
=\frac{2\gamma p}{2\gamma}=p.\]
<p>Thus the estimate is unbiased. With \(\gamma=1/4\), it becomes \(2\overline y-1/2\). At \(\gamma=0\), division fails because the reports contain no information about \(p\).</p>
''', ('L pp. 1–2',), ('expectation of a bit', 'linearity', 'known bias', 'unbiased estimator'), [
    {'claim':'The report expectation equals1/2−gamma+2gamma x_i.', 'justification':'A bit’s expectation equals its report1 probability; substituting both input values reproduces the protocol probabilities.'},
    {'claim':'Subtracting the offset and dividing by2gamma removes bias.', 'justification':'Average the already verified per-record expectations, undo the offset and scale, then explicitly substitute that mean into the estimator expectation.'},
], requires=('randomized-response-privacy', 'laplace-distribution'))

card('randomized-response-accuracy', 'Bound the debiased estimate’s error', 'Privacy before collection', r'''
<p>Being correct on average does not bound the error in one run. The supplied <strong>Hoeffding inequality</strong> controls how far an average is likely to lie from its expectation.</p>
<p>For independent \(y_i\in[0,1]\), their average \(\overline y\), and \(t\ge0\), it states</p>
\[\begin{gathered}
\Pr[|\overline y-\mathbb E[\overline y]|\ge t]\\
\le2e^{-2nt^2}.
\end{gathered}\]
<p>Our reports are independent bits on every fixed database, so the assumptions hold. Their probabilities need not be identical.</p>
<p>Recall \(\gamma&gt;0\). Subtract \(p\) from our estimate and combine the terms over denominator \(2\gamma\). Since \(\mathbb E[\overline y]=1/2-\gamma+2\gamma p\),</p>
\[\widehat p-p
=\frac{\overline y-\mathbb E[\overline y]}{2\gamma}.\]
<p>To make the tail bound equal \(\beta\), divide \(2e^{-2nt^2}=\beta\) by \(2\), then take logarithms:</p>
\[\begin{gathered}
-2nt^2=\ln(\beta/2),\\
t^2=\frac{\ln(2/\beta)}{2n}.
\end{gathered}\]
<p>Take the nonnegative square root and divide by \(2\gamma\). With probability at least \(1-\beta\),</p>
\[\begin{gathered}
|\widehat p-p|\le\alpha_{\mathrm{RR}},\\
\alpha_{\mathrm{RR}}=
\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}.
\end{gathered}\]
<p>A smaller \(\gamma\) hides each bit more effectively, but this division increases the estimation error bound.</p>
''', ('L pp. 2,10',), ('Hoeffding assumptions', 'concentration', 'centered estimation error', 'explicit tail inversion'), [
    {'claim':'Hoeffding applies for every fixed dataset.', 'justification':'The report variables are independent and bounded in[0,1]; the theorem does not require identical report probabilities.'},
    {'claim':'The displayed radius has failure probability at most beta.', 'justification':'Subtract the true fraction and combine over2gamma to expose the centered report average; invert the exponential tail by logarithms and a nonnegative square root, then divide the threshold by2gamma.'},
], requires=('debias-randomized-response', 'laplace-accuracy'))

card('compare-equal-privacy', 'Compare central and local accuracy', 'Privacy before collection', r'''
<p>Take randomized response with \(\gamma=1/4\): truthful probability \(3/4\), opposite probability \(1/4\), and privacy parameter \(\varepsilon=\ln3\). Compare central Laplace noise at the same \(\varepsilon\). Require success probability \(0.95\), or \(\beta=0.05\), for both.</p>
<p>For the central fraction estimate, substitute these values into the Laplace radius:</p>
\[\alpha_{\mathrm{central}}
=\frac{\ln20}{(\ln3)n}
\approx\frac{2.727}{n}.\]
<p>For randomized response, \(2\gamma=1/2\), so the Hoeffding radius becomes</p>
\[\begin{gathered}
\alpha_{\mathrm{RR}}=2\sqrt{\frac{\ln40}{2n}}\\
=\sqrt{\frac{2\ln40}{n}}
\approx\frac{2.716}{\sqrt n}.
\end{gathered}\]
<p>With \(n=10\,000\), the bounds are about \(0.000273\) and \(0.0272\). The central method has a much smaller bound in this comparison.</p>
<p>The central curator sees raw bits and adds noise once to their total. Locally, the collector sees independently randomized reports; estimating the fraction must correct their bias and average their fluctuations.</p>
<p>These are sufficient error bounds for the two specified algorithms. The calculation does not prove that every possible local algorithm must have exactly the randomized-response error.</p>
''', ('L pp. 1–2,7,9–10',), ('matched parameter comparison', 'central versus local observations', 'bound versus optimality'), [
    {'claim':'The comparison uses identical privacy and failure parameters.', 'justification':'Both algorithms use epsilon=ln3 and beta=.05; substitution into their established radii gives the displayed coefficients and examples.'},
    {'claim':'The calculation is not a universal local lower bound.', 'justification':'It compares two proved sufficient bounds without invoking any impossibility result over other local algorithms.'},
], requires=('randomized-response-accuracy', 'laplace-accuracy'))

card('how-many-students-are-needed', 'How many participants are needed?', 'Privacy before collection', r'''
<p>Suppose we want fraction error at most \(\alpha&gt;0\), with failure probability at most \(\beta\). Require our radius to be at most \(\alpha\). Multiply by positive \(2\gamma\), then square the nonnegative sides:</p>
\[\begin{gathered}
\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}
\le\alpha,\\
\frac{\ln(2/\beta)}{2n}
\le4\gamma^2\alpha^2.
\end{gathered}\]
<p>Multiplying by \(2n\) and dividing by \(8\gamma^2\alpha^2\) gives the sufficient participant count</p>
\[n\ge\frac{\ln(2/\beta)}{8\gamma^2\alpha^2}.\]
<p>This explains the lecture’s \(\widetilde O(1/(\gamma^2\alpha^2))\) dependence. At fixed \(\beta,\gamma\), halving error multiplies this count by four. The central radius instead needs \(n\ge\ln(1/\beta)/(\varepsilon\alpha)\), which only doubles.</p>
<p>To choose \(\gamma\) for a desired \(\varepsilon\), exponentiate the proved privacy formula and multiply by its positive denominator. Collecting the \(\gamma\)-terms gives</p>
\[\begin{gathered}
e^\varepsilon(1/2-\gamma)=1/2+\gamma,\\
\gamma(e^\varepsilon+1)=(e^\varepsilon-1)/2,\\
\gamma=\frac{e^\varepsilon-1}{2(e^\varepsilon+1)}.
\end{gathered}\]
<p>Thus \(\gamma\) determines the reporting rule, while \(\varepsilon\) states its privacy guarantee; they are not the same parameter.</p>
''', ('L pp. 2,7,9–10',), ('sample-size requirement', 'error versus population size', 'gamma and epsilon relation'), [
    {'claim':'The stated randomized-response participant count suffices.', 'justification':'Multiply the positive-factor error inequality by2gamma, square its nonnegative sides, then multiply by2n and divide by8gamma²alpha².'},
    {'claim':'The exact gamma–epsilon conversion is as displayed.', 'justification':'Exponentiate the exact report-ratio expression, cross-multiply its positive denominator, collect gamma(e^epsilon+1), and divide by that factor.'},
], requires=('compare-equal-privacy',))

card('randomized-reports-and-subset-queries', 'An inaccurate subset', 'Apply the local guarantee', r'''
<p><strong>HW8 Q3(a).</strong> Publish randomized database \(D'=(x_1',\ldots,x_n')\) with \(\gamma=1/4\), so each report is truthful with probability \(3/4\). Show that, with probability tending to \(1\), some predicate \(\phi:[n]\to\{0,1\}\) has raw query error bounded below by a positive constant:</p>
\[\begin{gathered}
e(\phi)\\
=\frac1n\left|\sum_i\phi(i)(x_i-x_i')\right|.
\end{gathered}\]
<p>Here \([n]=\{1,\ldots,n\}\); the predicate selects <em>positions</em>. Let \(\phi\) select the \(m\ge n/2\) zero positions \(B\). This proves existence, without assuming attacker knowledge. If ones are the majority, count their erroneous zero reports instead; those also occur with probability \(1/4\).</p>
<p>The true selected sum is zero. Each selected report is \(1\) with probability \(1/4\), so</p>
\[\begin{gathered}
e(\phi)=\frac1n\sum_{i\in B}x_i',\\
\mathbb E[e(\phi)]=\frac{m}{4n}.
\end{gathered}\]
<p>Apply Hoeffding to all \(n\) bounded variables, setting unselected terms to zero. A deviation of \(m/(8n)\) has probability at most</p>
\[2e^{-m^2/(32n)}\le2e^{-n/128}.\]
<p>Otherwise \(e(\phi)\ge m/(8n)\ge1/16\). Failure tends to zero, proving \(\Omega(1)\): at least a fixed positive constant.</p>
''', ('W8 Q3(a)', 'L p. 10'), ('position predicate', 'existence of an inaccurate subset', 'Hoeffding application', 'constant-error lower bound'), [
    {'claim':'The chosen subset has expected normalized error m/(4n).', 'justification':'Its true bits are zero and each of its m reports independently equals1 with probability1/4.'},
    {'claim':'Its error is at least1/16 with high probability.', 'justification':'Hoeffding with threshold m/(8n) gives failure2exp(−m²/(32n)); m≥n/2 bounds failure by2exp(−n/128) and the remaining error from below by1/16.'},
], requires=('randomized-response-accuracy', 'local-randomized-response'))

card('randomized-reports-and-reconstruction', 'Three quarters is not almost all', 'Apply the local guarantee', r'''
<p><strong>HW8 Q3(b).</strong> Show expected recovery of \(3/4\) of the original entries.</p>
<p>Guess each reported \(x_i'\). Let \(I_i\) be its correctness <strong>indicator</strong>: \(1\) for a correct guess, otherwise \(0\). Truthful reporting has probability \(3/4\), so \(\mathbb E[I_i]=3/4\). Expectations add, making the expected recovered fraction</p>
\[\begin{gathered}
\mathbb E\!\left[\frac1n\sum_i I_i\right]\\
=\frac1n\sum_i\frac34=\frac34.
\end{gathered}\]
<p><strong>HW8 Q3(c).</strong> Is this consistent with Theorem 1 of Dinur and Nissim? Yes. Given error at most \(E\) for <em>every</em> normalized subset query, it obtains a reconstruction with at most \(4En\) mistakes. To make the mistaken fraction tend to zero, this guarantee needs \(E\to0\).</p>
<p>The preceding card finds a subset error at least \(1/16\), with probability tending to one. Uniformly vanishing error is therefore unavailable. “Blatant non-privacy” means recovering all but a fraction tending to zero; expected error fraction \(1/4\) does not establish it.</p>
<p>This shows consistency. Our simple strategy does not bound what every possible attacker could recover.</p>
''', ('W8 Q3(b,c)', 'Lecture 20–22 · Theorem 1, recalled for this question'), ('indicator expectation', 'expected recovery fraction', 'uniform query error', 'blatant nonprivacy boundary'), [
    {'claim':'Guessing the reported bits recovers a3/4 fraction in expectation.', 'justification':'Each correctness indicator has mean3/4; average their expectations without requiring a claim that every run has that fraction.'},
    {'claim':'This does not contradict the all-subsets reconstruction theorem.', 'justification':'Its vanishing-error premise is unavailable because the previous result produces a constant-error query; the guessing calculation also does not claim optimality.'},
], requires=('randomized-reports-and-subset-queries',))

card('what-an-attack-ratio-proves', 'What does an attack ratio prove?', 'Apply the definition to an attack', r'''
<p><strong>Endterm Q1(e).</strong> A membership-inference attack against a model trained by \(M\) has a true-positive/false-positive ratio of \(10\). Does this rule out \(\varepsilon=\ln9\)?</p>
<p>The attack guesses which training case produced a release. Fix neighbors \(D,D'\), and event \(S\): the attack guesses \(D\). Write</p>
\[\begin{gathered}
\mathrm{TPR}=P_D(S),\\
\mathrm{FPR}=P_{D'}(S).
\end{gathered}\]
<p>A true positive guesses \(D\) when \(D\) was used; a false positive makes that guess when \(D'\) was used. The attack uses only the release and independent randomness, so post-processing requires</p>
\[\mathrm{TPR}\le e^\varepsilon\mathrm{FPR}.\]
<p>For positive probabilities, divide by \(\mathrm{FPR}\) and take the increasing logarithm:</p>
\[\ln\!\left(\frac{\mathrm{TPR}}{\mathrm{FPR}}\right)
\le\varepsilon.\]
<p>An exact ratio of \(10\) therefore requires \(\varepsilon\ge\ln10&gt;\ln9\), so the exam statement is <strong>true</strong>.</p>
<p>This does not prove \(\ln10\)-DP: one event and pair give a necessary lower bound; a guarantee covers every event and pair. Finite-trial frequencies estimate these probabilities, so an empirical ratio needs a separate statistical analysis.</p>
''', ('E Q1(e)', 'L p. 4'), ('membership-inference event', 'true and false positives', 'necessary privacy lower bound', 'exact versus empirical probabilities'), [
    {'claim':'An exact ratio10 rules out ln9-DP in the neighboring comparison.', 'justification':'Apply post-processing/event DP, divide by the positive false-positive probability, and take logarithms to obtain epsilon≥ln10>ln9.'},
    {'claim':'The attack does not certify ln10-DP or an exact empirical privacy parameter.', 'justification':'It checks only one pair/event, and finite-trial frequencies are estimates rather than the defining probabilities.'},
], requires=('the-universal-bound', 'postprocessing-proof'))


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
