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
SOURCE_INTRO = r'''<p>This chapter develops differential privacy through one sensitive university survey. Its forty cards follow the survey from an exact-count disclosure to private numerical releases, repeated questions, histogram reuse and protection before data collection. The mathematical scope follows lectures 23–25, with the relevant HW7, HW8 and 2025 endterm questions worked at the points where their required tools are available.</p>'''
SOURCE_CONTEXT = r'''<p>The original records have fixed size; neighboring databases replace at most one row. The chapter makes each proof's compared inputs and observations explicit, and distinguishes privacy from accuracy and analyst uncertainty from algorithm randomness. All required explanations are visible in the reading sequence. The references below identify the source statements, teaching additions and corrected source slips.</p>'''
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
<label class="lab-controls">Compare an observation \(S\).
<select data-param="event" aria-label="Which output event to compare"><option value="high">High was published</option><option value="low">Low was published</option><option value="all">High or low was published</option><option value="empty">No possible answer</option></select></label>
<noscript><p>Without controls, this example compares the high-answer event \(S=\{\text{high}\}\).</p></noscript>
<div class="dp-prob-row"><span>\(P_D(S)\)</span><output data-value="p">0.40</output><div class="dp-track"><div data-bar="p" style="width:40%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(P_{D'}(S)\)</span><output data-value="q">0.20</output><div class="dp-track"><div data-bar="q" style="width:20%"></div></div></div>
<p class="lab-readout">For this observation, \(P_D(S)/P_{D'}(S)\) equals <output data-value="ratio">2.00</output>.</p></div>'''


def histogram_lab():
    return r'''<div class="lab dp-lab" data-course-lab="histogram">
<label class="lab-controls">Move a record from category one into:
<select data-param="destination" aria-label="Replacement category"><option value="0">The first category</option><option value="1" selected>The second category</option><option value="2">The third category</option></select></label>
<noscript><p>The displayed example moves one record from \(a\) to \(b\).</p></noscript>
<table class="dp-table"><thead><tr><th>Bin</th><th>\(\mathbf h(D)\)</th><th>\(\mathbf h(D')\)</th><th>Change</th></tr></thead><tbody>
<tr><th>\(a\)</th><td>\(4\)</td><td data-value="count0">3</td><td data-value="change0">−1</td></tr>
<tr><th>\(b\)</th><td>\(3\)</td><td data-value="count1">4</td><td data-value="change1">1</td></tr>
<tr><th>\(c\)</th><td>\(3\)</td><td data-value="count2">3</td><td data-value="change2">0</td></tr>
</tbody></table>
<p class="lab-readout">Adding this pair’s absolute coordinate changes gives <output data-value="total">2</output>. No replacement can exceed \(\Delta_1=2\).</p></div>'''


def laplace_lab():
    return r'''<div class="lab dp-lab" data-course-lab="laplace">
<div class="lab-controls dp-controls"><label>Center \(\mu\): <output data-value="mu">0.0</output><input type="range" min="-2" max="2" step="1" value="0" data-param="mu" aria-label="Laplace center"></label>
<label>Scale \(b\): <output data-value="b">1.0</output><input type="range" min="0.5" max="3" step="0.5" value="1" data-param="b" aria-label="Laplace scale"></label></div>
<noscript><p>The initial curve uses center \(\mu=0\) and scale \(b=1\).</p></noscript>
<p class="dp-plot-label">Density \(p_Z(z)\)</p>
<svg class="dp-plot" viewBox="0 0 320 158" role="img" aria-label="Laplace density centered at zero with scale one"><path class="dp-axis" d="M18 10V140H302"/><path class="dp-curve" data-curve="laplace" d="''' + laplace_path() + r'''"/></svg>
<div class="dp-ticks"><span>\(-8\)</span><span>Output \(z\)</span><span>\(8\)</span></div>
<p class="lab-readout">This distribution has mean <output data-value="mean">0.0</output>; its variance is <output data-value="variance">2.00</output>.</p></div>'''


def likelihood_lab():
    return r'''<div class="lab dp-lab" data-course-lab="likelihood">
<label class="lab-controls">Compare densities at output \(y\): <output data-value="y">4.0</output><input type="range" min="0" max="9" step="0.5" value="4" data-param="y" aria-label="Output at which to compare densities"></label>
<noscript><p>The initial comparison evaluates the densities at \(y=4\).</p></noscript>
<div class="dp-prob-row"><span>\(p_D(y)\), centered at \(4\)</span><output data-value="p">0.5000</output><div class="dp-track"><div data-bar="p" style="width:100%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(p_{D'}(y)\), centered at \(5\)</span><output data-value="q">0.1839</output><div class="dp-track"><div data-bar="q" style="width:36.7879%"></div></div></div>
<p class="dp-caption">The bars share a density scale of \(0\) to \(0.5\), with noise scale \(b=1\).</p>
<p class="lab-readout">At this output, the density ratio is <output data-value="ratio">2.718</output>; the proof bounds it by \(e\).</p></div>'''


def accuracy_lab():
    return r'''<div class="lab dp-lab" data-course-lab="accuracy">
<div class="lab-controls dp-controls"><label>Records \(n\): <output data-value="n">1000</output><input type="range" min="100" max="10000" step="100" value="1000" data-param="n" aria-label="Number of survey records"></label>
<label>Privacy \(\varepsilon\): <output data-value="epsilon">1.00</output><input type="range" min="0.25" max="2" step="0.25" value="1" data-param="epsilon" aria-label="Privacy parameter"></label></div>
<noscript><p>The initial survey has \(n=1000\) records and uses \(\varepsilon=1\).</p></noscript>
<p>Allowing accuracy failure \(\beta=0.05\) gives count-error radius <output data-value="count-radius">2.996</output>.</p>
<p class="lab-readout">The corresponding fraction-error radius, after division by \(n\), is <output data-value="fraction-radius">0.002996</output>.</p></div>'''


def rr_lab():
    return r'''<div class="lab dp-lab" data-course-lab="rr">
<label class="lab-controls">Truthful probability \(1/2+\gamma\): <output data-value="q">0.75</output><input type="range" min="0.5" max="1" step="0.05" value="0.75" data-param="q" aria-label="Probability of reporting the true bit"></label>
<noscript><p>Initially \(\gamma=1/4\), giving probability \(3/4\) to a truthful report.</p></noscript>
<div class="dp-prob-row"><span>\(\Pr[y_i=1\mid x_i=1]\)</span><output data-value="one">0.75</output><div class="dp-track"><div data-bar="one" style="width:75%"></div></div></div>
<div class="dp-prob-row dp-second"><span>\(\Pr[y_i=1\mid x_i=0]\)</span><output data-value="zero">0.25</output><div class="dp-track"><div data-bar="zero" style="width:25%"></div></div></div>
<p class="lab-readout">These reporting probabilities require privacy parameter at least <output data-value="epsilon">1.099</output>. Their difference \(2\gamma\) is <output data-value="signal">0.50</output>.</p></div>'''


CARDS = []
REASONING_AUDIT = {}


def card(id, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=id, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = reasoning


card('survey-and-disclosure', 'An exact count exposes Mira', 'What differential privacy protects', r'''
<p>A university wants to count students with a sensitive medical condition. Student \(i\) reports \(x_i=1\) if they have it and \(x_i=0\) otherwise. The database \(D=(x_1,\ldots,x_n)\) holds \(n\) reports, whose sum is</p>
\[c(D)=\sum_{i=1}^{n}x_i.\]
<p>The summation sign adds one report per student. The university, called the curator, sees these original records; the analyst receives only the published answer. This central model trusts the curator and asks what its publication reveals.</p>
<p>Consider ten students. If the analyst knows that four of the other nine have the condition, a published total of five reveals Mira's answer. Writing her unknown report as \(B\), the analyst learns \(4+B=5\), hence \(B=1\). An aggregate answer has disclosed an individual record.</p>
<p>Differential privacy addresses this influence of one person's data through the following promise.</p>
<section class="statement"><h2>The privacy promise</h2><p>Replacing one person's record should change the probabilities of the published answers only by a limited amount.</p></section>
<p>We will use randomized answers and test whether their probability changes satisfy this promise.</p>
''', ('L pp. 1–4',), ('central curator and analyst', 'exact survey count', 'known-record disclosure', 'record-influence promise'), [{'claim': 'An exact population total can reveal Mira’s individual report.', 'justification': 'The analyst knows four positive reports among the other nine. A published total of five leaves the equation4+B=5, so B=1.'}, {'claim': 'Randomization must satisfy a neighboring-output comparison.', 'justification': 'The privacy promise limits how replacing one record changes publication probabilities; merely making an answer random does not establish that limit.'}], boxes=('promise',))

card('neighbors-and-events', 'Compare two possible reports', 'What differential privacy protects', r'''
<p>Keep the other nine reports fixed. Mira reports one in \(D\) and zero in \(D'\), giving counts five and four.</p>
<section class="statement"><h2>Definition 1 · Neighboring databases</h2><p>Write \(D\sim D'\) when databases have the same size and differ in at most one row. We use record replacement to form neighbors.</p></section>
<p>The publication algorithm, or mechanism \(M\), estimates whether the count reaches five. It reports high with probability \(0.4\) on \(D\) and \(0.2\) on \(D'\). Otherwise it returns low, with probabilities \(1-0.4=0.6\) and \(1-0.2=0.8\). These lists describe its output distributions. On a fixed input, the random choice determines the answer.</p>
<p>Changing Mira's report makes high twice as likely. To describe any observation, an event \(S\) names a chosen set of answers, such as \(\{\text{high}\}\). We write</p>
\[P_D(S)=\Pr[M(D)\in S]\]
<p>for the probability that the answer on \(D\) belongs to that set.</p>
''' + event_lab() + r'''
''', ('L pp. 3–5',), ('replacement adjacency', 'mechanism randomness', 'distribution', 'event probabilities'), [
    {'claim':'The displayed inputs are neighbors.', 'justification':'Only Mira’s row changes; all other rows and database size are fixed.'},
    {'claim':'The four event probabilities exhaust this example.', 'justification':'The output set has two elements: high, low, both, and neither. Complementing the high probabilities gives low; the full and empty sets have probabilities1 and0.'},
], requires=('survey-and-disclosure',), boxes=('def-neighbors',))

card('the-universal-bound', 'The privacy comparison', 'What differential privacy protects', r'''
<p>The factor of two for high concerns one observation. Protecting every student requires a bound for every event and neighboring pair. The parameter \(\varepsilon\) specifies the allowed factor \(e^\varepsilon\).</p>
<section class="statement"><h2>Definition 2 · Differential privacy</h2><p>For \(\varepsilon\ge0\), a randomized mechanism \(M:\mathcal X^n\to\mathcal Y\) is \(\varepsilon\)-DP if every \(D\sim D'\) and measurable event \(S\subseteq\mathcal Y\) satisfy</p>
\[\begin{gathered}
\Pr[M(D)\in S]\\
\le e^\varepsilon\Pr[M(D')\in S].
\end{gathered}\]
<p>Here \(\mathcal X\) contains records, \(\mathcal X^n\) databases of size \(n\), and \(\mathcal Y\) answers. Measurable events have defined probabilities, as intervals do for real answers.</p></section>
<p>The constant \(e\approx2.718\) is the exponential's base. The natural logarithm reverses it: \(\varepsilon=\ln2\) gives factor two. Smaller \(\varepsilon\) allows less change, so a \(1/2\)-DP mechanism is also \(1\)-DP, answering HW8 Q1(iv).</p>
<p>Exchanging the databases is required too; otherwise a probability could collapse while satisfying the one-directional upper bound. Dividing each inequality by its positive comparison probability bounds the ratio and its reciprocal, placing the ratio between \(e^{-\varepsilon}\) and \(e^\varepsilon\). Our reverse low ratio is \(0.8/0.6=4/3<2\); proving the mechanism private also requires every other neighboring pair.</p>
''', ('L pp. 4–5', 'W8 Q1(iv)'), ('full DP definition', 'privacy multiplication factor', 'exponential and logarithm', 'universal comparisons'), [
    {'claim':'Smaller epsilon gives a stronger requirement.', 'justification':'The increasing exponential gives a smaller right-hand multiplier; any inequality meeting the smaller factor also meets a larger one.'},
    {'claim':'Positive probability ratios are bounded in both directions.', 'justification':'Apply the defining inequality to both ordered neighboring pairs and divide only by positive probabilities.'},
], requires=('neighbors-and-events',), boxes=('def-dp',))

card('uncertain-other-records', 'Learning with incomplete knowledge', 'What differential privacy protects', r'''
<p>Even without knowing the other records exactly, the analyst may learn about Mira from the total.</p>
<p>Write \(R\) for the other nine students' total. Suppose \(R=4\) has probability \(0.8\), and \(R=5\) probability \(0.2\). Mira's report \(B\) is initially equally likely to be zero or one, regardless of \(R\). This independence lets us multiply probabilities for the four possibilities of \(C=R+B\).</p>
<table class="dp-table"><thead><tr><th>\(R\)</th><th>\(B\)</th><th>\(C\)</th><th>Probability</th></tr></thead><tbody>
<tr><td>\(4\)</td><td>\(0\)</td><td>\(4\)</td><td>\(0.8\cdot0.5=0.4\)</td></tr>
<tr class="dp-selected"><td>\(4\)</td><td>\(1\)</td><td>\(5\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(5\)</td><td>\(0\)</td><td>\(5\)</td><td>\(0.2\cdot0.5=0.1\)</td></tr>
<tr><td>\(5\)</td><td>\(1\)</td><td>\(6\)</td><td>\(0.1\)</td></tr></tbody></table>
<p>Observing five leaves only the highlighted cases. Of their total probability \(0.4+0.1\), the part \(0.4\) belongs to \(B=1\). Dividing within the observed cases gives the conditional probability</p>
\[\begin{gathered}
\Pr[B=1\mid C=5]\\
=\frac{0.4}{0.4+0.1}=0.8.
\end{gathered}\]
<p>The bar means “given that”. The analyst's belief changed from \(0.5\) to \(0.8\). These probabilities describe uncertain records; DP instead fixes each database and varies the mechanism's random choices.</p>
''', ('L pp. 3–4 · teaching example with specified prior',), ('independence', 'conditional probability', 'uncertain data versus randomized computation'), [
    {'claim':'The conditional probability becomes0.8.', 'justification':'Independence gives joint probabilities0.4,0.4,0.1,0.1; the observed total5 leaves probability0.4 for B=1 out of total0.5.'},
    {'claim':'This calculation is not itself a DP comparison.', 'justification':'It varies possible records in an observer model; DP fixes each compared database and varies the mechanism’s random choices.'},
], requires=('the-universal-bound',))

card('determinism-and-support', 'Why exact answers disclose', 'What differential privacy protects', r'''
<p>Could a carefully chosen deterministic approximation avoid randomization? Such a mechanism always returns the same answer on a fixed input. If neighbors produce different answers \(y,y'\), the event \(S=\{y\}\) separates them:</p>
\[\begin{gathered}
\Pr[M(D)\in S]=1,\\
\Pr[M(D')\in S]=0.
\end{gathered}\]
<p>No finite parameter makes \(1\le e^\varepsilon\cdot0\) true. A deterministic private mechanism must therefore agree on neighbors. Replacing rows successively connects any two fixed-size databases, forcing the same answer everywhere.</p>
<p><strong>Endterm Q1(a)</strong> claims deterministic mechanisms can never be DP. This is false: always returning zero is \(0\)-DP, though it cannot estimate every count accurately.</p>
<p>The argument also applies to randomized mechanisms. An event with positive probability on one neighbor and zero on another violates pure DP, however rare it is. Randomization must prevent these revealing events as well as control ratios between positive probabilities.</p>
''', ('L p. 4', 'E Q1(a)'), ('determinism', 'constant mechanism exception', 'impossible-event test'), [
    {'claim':'Deterministic pure-DP mechanisms are constant on the fixed-size domain.', 'justification':'A differing neighbor yields an impossible1≤0 inequality; agreement propagates along one-row replacement paths connecting arbitrary databases.'},
    {'claim':'A constant mechanism refutes the exam statement.', 'justification':'Its distribution is independent of every record, so both sides have equal event probability at epsilon0.'},
], requires=('the-universal-bound',))

card('what-the-guarantee-does-not-hide', 'The limits of record privacy', 'What differential privacy protects', r'''
<p>DP limits evidence contributed by a person's record. It cannot erase prior knowledge or prevent learning a population pattern that remains true when that record changes.</p>
<p>In <strong>endterm Q1(b)</strong>, an insurer already knows that Florian smokes. It learns from a medical database that smoking reduces lifespan and raises his premium. Would using DP necessarily prevent this inference?</p>
<p>No. Other patients can support the smoking–lifespan relationship even if Florian's record is replaced. Combining that population result with the already-known fact about him can therefore support the same decision. His record need not cause the inference.</p>
<p>This also clarifies <strong>HW7 Q1(c)</strong>. DP describes a publication algorithm because its guarantee compares what could be released on different databases. One observed table cannot establish those comparisons. By contrast, \(k\)-anonymity asks whether each displayed identifying pattern occurs in at least \(k\) rows, a property of that table. The claim that both notions are properties of algorithms is false.</p>
''', ('L pp. 3–4', 'W7 Q1(c)', 'E Q1(b)'), ('algorithm-level guarantee', 'population correlations', 'privacy versus utility'), [
    {'claim':'DP is a property of the release algorithm, not a single answer.', 'justification':'Its definition quantifies over distributions on alternative inputs; one observed value does not determine those distributions.'},
    {'claim':'The insurance inference is not ruled out by record-level DP.', 'justification':'The two stated premises can hold without depending on Florian’s record in the analyzed dataset.'},
], requires=('determinism-and-support', 'survey-and-disclosure'))

card('from-points-to-events', 'From answers to events', 'Tools for proving privacy', r'''
<p>We need not check every event separately if we can bound the probability of an arbitrary answer. For discrete outputs, write \(p_D(y)=\Pr[M(D)=y]\). An event's probability adds its answer probabilities, so a bound \(p_D(y)\le e^\varepsilon p_{D'}(y)\) for all \(y\) gives</p>
\[\begin{aligned}
P_D(S)&=\sum_{y\in S}p_D(y)\\
&\le e^\varepsilon\sum_{y\in S}p_{D'}(y)\\
&=e^\varepsilon P_{D'}(S).
\end{aligned}\]
<p>The common factor comes outside the sum. Conversely, events include one-answer sets, making the two tests equivalent for discrete outputs.</p>
<p>For continuous real-valued noise, an exact number can have probability zero while an interval has positive probability. A density describes these probabilities through area under its curve. The integral sign records the area over an event:</p>
\[P_D(S)=\int_S p_D(y)\,dy.\]
<p>If one density is everywhere at most \(e^\varepsilon\) times the other, accumulating their areas over the same region preserves the inequality. This proves event privacy. We will therefore compare density ratios, while remembering that density height itself is not an exact-output probability.</p>
''', ('L p. 5',), ('probability mass', 'event sums', 'continuous density', 'integration of inequalities'), [
    {'claim':'Pointwise discrete bounds imply the all-event bound.', 'justification':'Sum the inequalities over answers in the event and pull out the same positive constant.'},
    {'claim':'A pointwise density bound is sufficient for event privacy.', 'justification':'Integrating the bound over the same region compares the two areas, which are the event probabilities.'},
], requires=('the-universal-bound',))

card('postprocessing-proof', 'Round a saved private answer', 'Tools for proving privacy', r'''
<p>Rounding a private noisy count uses the released answer without returning to the records.</p>
<section class="statement"><h2>Theorem 1 · Post-processing</h2><p>If \(M\) is \(\varepsilon\)-DP, then \(g(M(D))\) remains \(\varepsilon\)-DP when \(g\) uses only the release, fixed public information, and independent fresh random choices.</p></section>
<p>For deterministic \(g\), a final event \(S\) corresponds to original answers \(T=\{y:g(y)\in S\}\). The two events describe exactly the same runs, giving</p>
\[\begin{gathered}
\Pr[g(M(D))\in S]\\
=\Pr[M(D)\in T]\\
\le e^\varepsilon\Pr[M(D')\in T]\\
=e^\varepsilon\Pr[g(M(D'))\in S].
\end{gathered}\]
<p>If \(g\) randomizes, fixing its choices gives a deterministic rule. Averaging those bounds over identical, data-independent choice probabilities preserves the inequality.</p>
<p><strong>HW8 Q1(iii)</strong> instead averages private estimate \(z\) with raw mean \(\overline x=n^{-1}\sum_i x_i\). The private algorithm \(z=0\) makes the proposed release \(\overline x/2\), a deterministic nonconstant answer that fails DP. Reading the raw mean violates the theorem's data-access condition.</p>
''', ('L p. 5', 'W8 Q1(iii)'), ('post-processing', 'event before transformation', 'randomized function', 'data access boundary'), [
    {'claim':'Deterministic transformations preserve the privacy factor.', 'justification':'The final event corresponds exactly to the preimage T, to which the original mechanism’s event guarantee applies.'},
    {'claim':'Independent randomized transformations preserve the factor.', 'justification':'Fix each random choice, use the deterministic argument, then average the resulting inequalities with identical choice distributions.'},
    {'claim':'Mixing the private result with the raw mean need not preserve privacy.', 'justification':'A constant initial mechanism is private but the resulting mean/2 varies deterministically with a neighbor, giving the earlier impossible-event witness.'},
], requires=('from-points-to-events', 'determinism-and-support'), boxes=('thm-postprocessing',))

card('composition-proof', 'Answer a follow-up question', 'Tools for proving privacy', r'''
<p>Rounding a saved answer needs no new record access, but answering a follow-up question does. The analyst may choose that question from an earlier result; this is called adaptive choice.</p>
<section class="statement"><h2>Theorem 2 · Basic composition</h2><p>If release \(i\) is \(\varepsilon_i\)-DP for every fixed sequence of earlier answers, the complete sequence is \((\sum_i\varepsilon_i)\)-DP.</p></section>
<p>For two discrete answers, a pair's probability equals the first-answer probability times the second's probability among runs with that first answer:</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
=p_D(y_1)p_D(y_2\mid y_1).
\end{gathered}\]
<p>This conditional-probability chain rule fixes history \(y_1\), hence the follow-up question. Comparing the same history on both neighbors bounds the two factors by \(e^{\varepsilon_1}\) and \(e^{\varepsilon_2}\). Multiplication adds their exponents:</p>
\[\begin{gathered}
p_D(y_1,y_2)\\
\le e^{\varepsilon_1+\varepsilon_2}p_{D'}(y_1,y_2).
\end{gathered}\]
<p>Summing over pairs in any event proves the joint guarantee. Impossible earlier answers contribute zero probability; continuous answers use densities and integrals. Each further release contributes a conditional factor. The full answer sequence is the transcript.</p>
''', ('L pp. 5–6',), ('history and transcript', 'conditional probability chain rule', 'adaptive composition'), [
    {'claim':'Two privacy budgets add.', 'justification':'Factor the joint probability, apply each bound at the same history, multiply the factors, and sum over complete transcript events.'},
    {'claim':'Adaptive questions are covered under the stated premise.', 'justification':'The next mechanism must satisfy its guarantee after any fixed previously observed answer; the proof compares exactly that same history on both neighboring databases.'},
], requires=('postprocessing-proof', 'uncertain-other-records'), boxes=('thm-composition',))

card('why-conditional-guarantees-matter', 'The relationship can reveal a bit', 'Tools for proving privacy', r'''
<p>The conditional requirement protects against disclosure through the relationship between answers. Consider a private bit \(x\). Choose \(R\) uniformly from \(\{0,1\}\), so each value has probability \(1/2\), and publish \(Y_1=R\).</p>
<p>For the second answer, publish \(Y_2=R\oplus x\). Exclusive-or \(\oplus\) returns zero when its bits agree and one when they differ. Thus the second answer repeats \(R\) when \(x=0\) and reverses it when \(x=1\).</p>
<table class="dp-table"><thead><tr><th>Private input</th><th>Possible answer pairs, each with probability \(1/2\)</th></tr></thead><tbody>
<tr><th>\(x=0\)</th><td>\((0,0)\), \((1,1)\)</td></tr>
<tr><th>\(x=1\)</th><td>\((0,1)\), \((1,0)\)</td></tr></tbody></table>
<p>Looking down either answer position alone gives equally likely zeros and ones for both inputs. Each individual distribution is therefore \(0\)-DP. But the pair reveals the bit: agreement occurs with probability one for \(x=0\) and zero for \(x=1\).</p>
<p>After the first answer is observed, \(R\) is known. The second answer then determines \(x\), so its conditional mechanism fails the composition premise. This differs from printing a saved private answer twice: repeating that value is a function of one release and is covered by post-processing.</p>
''', ('L pp. 5–6 · teaching counterexample to an omitted premise',), ('exclusive-or', 'shared random values', 'individual versus joint observations', 'conditional guarantee'), [
    {'claim':'The individual answers are0-DP but their pair is not.', 'justification':'The table gives equal individual bit distributions and a pair event with probabilities1 versus0.'},
    {'claim':'The example violates the composition premise.', 'justification':'Fixing the first answer fixes R, after which the second answer changes deterministically with the private bit.'},
], requires=('composition-proof',))

card('encryption-and-statistical-privacy', 'Test encrypted releases', 'Tools for proving privacy', r'''
<p>The previous example exposed its random mask. <strong>HW8 Q1(i)</strong> instead encrypts the binary database with a fresh mask \(\mathbf R\), chosen uniformly among \(2^n\) binary strings, and applies XOR separately at each position to release \(D\oplus\mathbf R\).</p>
<p>Exactly one mask produces a proposed output \(\mathbf y\): \(\mathbf R=D\oplus\mathbf y\). Equal mask probabilities therefore give</p>
\[\Pr[D\oplus\mathbf R=\mathbf y]=2^{-n}.\]
<p>This probability does not depend on the input. The output is consequently \(0\)-DP and also \(1\)-DP, provided the mask remains unreleased.</p>
<p><strong>HW8 Q1(ii)</strong> considers fixed-key encryption, such as a secure use of AES, that hides information from efficient attackers. Efficiency restricts work to a fixed power of the input or security size; DP restricts no such work.</p>
<p>Fix neighbors \(D,D'\). The set of encrypted strings decrypting to \(D\) under that key has probability one when encrypting \(D\), and zero when encrypting \(D'\). Correct decryption ensures this even for randomized encryption. Thus pure DP fails, whether or not an attacker can recognize the event efficiently.</p>
''', ('W8 Q1(i,ii)', 'L p. 4'), ('one-time pad', 'fixed-key encryption', 'computational versus statistical guarantees'), [
    {'claim':'Fresh unreleased uniform-pad encryption is0-DP.', 'justification':'Each target encrypted string corresponds to exactly one of the2^n equally likely masks for every input.'},
    {'claim':'Correct fixed-key encryption fails pure DP.', 'justification':'Ciphertexts decrypting to the first database form an event with probability1 on that input and0 on a different neighbor, irrespective of efficient recognizability.'},
], requires=('why-conditional-guarantees-matter', 'the-universal-bound'))

card('group-privacy-proof', 'Replace several records', 'Tools for proving privacy', r'''
<p>Suppose two surveys differ in \(r\) students. Replace their records one at a time to obtain</p>
\[D_0\sim D_1\sim\cdots\sim D_r,\]
<p>where \(D_0=D\) and \(D_r=D'\). For a fixed event, privacy gives \(P_{D_0}(S)\le e^\varepsilon P_{D_1}(S)\). The next replacement bounds \(P_{D_1}(S)\) by \(e^\varepsilon P_{D_2}(S)\). Substitution produces factor \(e^{2\varepsilon}\), and every further replacement supplies another factor.</p>
<section class="statement"><h2>Theorem 3 · Group privacy</h2><p>If \(M\) is \(\varepsilon\)-DP and its inputs differ in at most \(r\) rows, every event satisfies</p>
\[P_D(S)\le e^{r\varepsilon}P_{D'}(S).\]</section>
<p>Here one mechanism receives increasingly different inputs. Composition instead adds releases while comparing the same neighbors.</p>
<p>At \(\varepsilon=0\), group privacy gives \(P_D(S)\le P_{D'}(S)\). Exchanging inputs gives the reverse inequality, forcing equality for every event on every database. A \(0\)-DP mechanism may still randomize, but its output distribution cannot depend on which database it received.</p>
''', ('L p. 6',), ('neighboring chain', 'group privacy', 'zero-DP output distribution'), [
    {'claim':'The group multiplier is exp(r epsilon).', 'justification':'Replace r records successively and substitute each next event bound into the preceding inequality.'},
    {'claim':'Zero-DP makes the output distribution input-independent.', 'justification':'At epsilon0 the group inequality and its reverse imply equality for every event on every connected input pair.'},
], requires=('composition-proof',), boxes=('thm-group',))

card('privacy-and-accuracy-cannot-be-arbitrary', 'An unavoidable accuracy cost', 'Tools for proving privacy', r'''
<p>The survey fraction is \(p(D)=c(D)/n\). Can a strongly private mechanism estimate it accurately on every database? Compare the all-zero database \(D_0\), with fraction zero, and all-one database \(D_1\), with fraction one.</p>
<p>Suppose each estimate is within \(1/4\) of the truth with probability at least \(3/4\). Answers in \(S=[-1/4,1/4]\) are accurate for \(D_0\), giving \(P_{D_0}(S)\ge3/4\). They are at least \(3/4\) from one, so they are failures for \(D_1\), giving \(P_{D_1}(S)\le1/4\).</p>
<p>The inputs differ in \(n\) rows. Substituting these probabilities into group privacy requires</p>
\[\frac34\le e^{n\varepsilon}\frac14.\]
<p>Multiplication by four gives \(3\le e^{n\varepsilon}\). The increasing natural logarithm removes the exponential; dividing by positive \(n\) then gives</p>
\[\varepsilon\ge\frac{\ln3}{n}.\]
<p>This is necessary for the stated accuracy on both databases. Smaller privacy parameters remain possible, but some input must lose that accuracy. We therefore need a noise construction whose accuracy is sufficient for the survey's actual purpose.</p>
''', ('L pp. 4,6 · teaching accuracy argument',), ('success and failure events', 'privacy–accuracy lower bound', 'necessary condition'), [
    {'claim':'The same event has probability at least3/4 on one database and at most1/4 on the other.', 'justification':'It is exactly a success interval for mean0 and lies entirely outside the permitted error around mean1.'},
    {'claim':'The accuracy requirement needs epsilon≥ln3/n.', 'justification':'Apply group privacy for n replacements, multiply by4, take the increasing logarithm, and divide by n.'},
], requires=('group-privacy-proof',))

card('sensitivity-as-a-worst-case-change', 'Measure one record’s influence', 'Construct a private release', r'''
<p>We will publish a query answer plus a random numerical error, called noise. Its size must account for how far the correct answer moves when one student changes a report. A total and a fraction need different scales.</p>
<p>For a query \(f\) returning one number, sensitivity is</p>
\[\begin{gathered}
\Delta_1(f)\\
=\sup_{D\sim D'}|f(D)-f(D')|.
\end{gathered}\]
<p>Absolute value ignores the sign. The supremum is the smallest bound valid for every neighboring pair; it is a maximum when a pair attains it.</p>
<p>For the survey count, neighbors differ at one position \(j\). Subtraction cancels the unchanged reports:</p>
\[c(D)-c(D')=x_j-x_j'.\]
<p>Two bits differ by at most one, and replacing zero with one attains this difference. Thus \(\Delta_1(c)=1\).</p>
<p>The fraction divides both counts by the same fixed \(n\), so its change is \(|c(D)-c(D')|/n\). Consequently its sensitivity is \(1/n\). A large survey can tolerate less noise in its fraction because one person's influence on that fraction is smaller.</p>
''', ('L p. 7',), ('noise', 'scalar global sensitivity', 'maximum change', 'attaining example'), [
    {'claim':'Bit-count sensitivity equals1.', 'justification':'Cancel the unchanged rows, bound the absolute difference between two bits by1, and attain it by changing0 to1.'},
    {'claim':'Fraction sensitivity equals1/n.', 'justification':'Both inputs have the same size, so their count difference and its attaining example are scaled by1/n.'},
], requires=('privacy-and-accuracy-cannot-be-arbitrary',))

card('histogram-change', 'Measure histogram changes', 'Construct a private release', r'''
<p>Category counts form a histogram vector \(\mathbf h(D)=(4,3,3)\): a list with one coordinate per category. Moving an \(a\)-record to category \(b\) removes one from the first count and adds one to the second.</p>
''' + histogram_lab() + r'''
<p>The signed changes cancel, but both published counts moved. Absolute sizes measure their movement: \(|-1|+|1|+|0|=2\).</p>
<section class="statement"><h2>Definition 3 · One-norm sensitivity</h2><p>For a \(k\)-coordinate vector, \(\|\mathbf v\|_1=\sum_{j=1}^k|v_j|\) is its \(\ell_1\) norm. A query \(\mathbf f:\mathcal X^n\to\mathbb R^k\) has sensitivity</p>
\[\begin{gathered}
\Delta_1(\mathbf f)\\
=\sup_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_1.
\end{gathered}\]</section>
<p>Every replacement changes at most two counts by one each. Our example attains two, so this is the count-histogram sensitivity required in endterm Q2(a). Dividing all counts by \(n\) gives sensitivity \(2/n\) for category fractions.</p>
''', ('L p. 7', 'E Q2(a)'), ('histogram', 'vector and coordinates', 'l1 norm', 'vector sensitivity'), [
    {'claim':'Histogram sensitivity is2.', 'justification':'Every replacement changes at most two bins by one; a cross-category replacement attains the sum of absolute changes2.'},
    {'claim':'The vector sensitivity definition measures total absolute change.', 'justification':'Apply the l1 sum to the coordinate differences and maximize over allowed neighboring replacements.'},
], requires=('sensitivity-as-a-worst-case-change',), boxes=('def-sensitivity',))

card('query-and-domain-both-matter', 'Compare a mean and a median', 'Construct a private release', r'''
<p><strong>HW7 Q4(a,b)</strong> compares a vector mean with a median. It also asks for the <strong>range diameter</strong>: the largest distance between any two possible answers, even when many records change.</p>
<p>In part (a), records are vectors satisfying \(\|\mathbf x_i\|_1\le1\), and the query averages each coordinate: \(\mathbf f(D)=n^{-1}\sum_i\mathbf x_i\). After replacing row \(j\), cancellation leaves \((\mathbf x_j-\mathbf x_j')/n\). The coordinate inequality \(|a-b|\le|a|+|b|\), added across coordinates, gives</p>
\[\begin{gathered}
\|\mathbf f(D)-\mathbf f(D')\|_1\\
\le\frac{\|\mathbf x_j\|_1+\|\mathbf x_j'\|_1}{n}\le\frac2n.
\end{gathered}\]
<p>Opposite records \((1,0,\ldots)\) and \((-1,0,\ldots)\) attain \(2/n\). Repeated use of the triangle inequality gives \(\|\mathbf f(D)\|_1\le n^{-1}\sum_i\|\mathbf x_i\|_1\), at most one. Two means therefore differ by at most two. Databases made entirely of the opposite records attain this diameter.</p>
<p>For part (b), the median is the middle value after sorting \(n=2r+1\) numbers in \([0,1]\). A dataset with \(r+1\) zeros and \(r\) ones has median zero. Replacing one zero with one moves the median to one. All medians remain in \([0,1]\), so both sensitivity and diameter are one.</p>
''', ('W7 Q4(a,b)',), ('vector mean', 'triangle inequality', 'range diameter', 'median sensitivity'), [
    {'claim':'The bounded vector mean has sensitivity2/n and diameter2.', 'justification':'The coordinate triangle inequality bounds a replacement by2/n and any mean norm by1; opposite unit vectors attain both corresponding bounds.'},
    {'claim':'Median sensitivity and diameter are1.', 'justification':'A one-record majority change switches the median from0 to1, while every possible median remains in[0,1].'},
], requires=('histogram-change',))

card('decision-distance-and-paths', 'Sensitivity and answer range', 'Construct a private release', r'''
<p><strong>HW7 Q4(c)</strong> compares neighboring change with total range. A deterministic, nonconstant rule \(A(D)\) allocates parliamentary seats from canton records. The query \(f(D)\) counts the fewest residence changes that alter this allocation.</p>
<p>If neighbors receive different allocations, both answers equal one. Otherwise, a route from either database to a different allocation can start from its neighbor by adding one replacement. Applying this argument in both directions gives</p>
\[|f(D)-f(D')|\le1.\]
<p>Yet answers lie between one and \(n\), so diameter can reach \(n-1\). Allocate all seats to Zurich whenever anyone lives there, otherwise to Geneva: all-Zurich data require \(n\) replacements, all-Geneva data one. Other rules can have smaller diameters.</p>
<p>Part (d) instead has unbounded sensitivity. Its graph edges join vertices; a path follows edges, and its length counts them. The query returns the shortest path from vertex one to two, or \(\infty\) if none exists. Replacing an edge on their only connecting path with an irrelevant edge changes a finite answer to \(\infty\). Both sensitivity and range diameter are therefore unbounded.</p>
''', ('W7 Q4(c,d)',), ('distance to decision change', 'neighbor path argument', 'range diameter bound', 'unbounded graph query'), [
    {'claim':'Distance to a changed allocation has sensitivity at most1.', 'justification':'Neighbors with different allocations both have distance1; neighbors with the same allocation have distances to the same target set that differ by at most the one extra replacement.'},
    {'claim':'Its range diameter is at most n−1 and the bound can be attained.', 'justification':'Distances lie between1 and n; the stated nonconstant Zurich rule produces both endpoints.'},
    {'claim':'The shortest-path query has no finite sensitivity bound.', 'justification':'A replacement can remove the only connecting edge and change a finite path length to infinity.'},
], requires=('query-and-domain-both-matter',))

card('laplace-distribution', 'Choose Laplace noise', 'Construct a private release', r'''
<p>Neighboring survey counts differ by at most one. We want noise that tolerates such a shift without making an output much more likely. Laplace noise uses an exponential of absolute distance from its center.</p>
<section class="statement"><h2>Definition 4 · Laplace distribution</h2><p>A draw \(Z\sim\operatorname{Lap}(\mu,b)\), with \(\mu\in\mathbb R\) and \(b>0\), has density</p>
\[p_Z(z)=\frac1{2b}e^{-|z-\mu|/b}.\]
<p>Here \(z\) is a possible value of random \(Z\). The expectation \(\mathbb E[Z]=\mu\) is its probability-weighted average. The variance, its average squared distance from that mean, is \(2b^2\).</p></section>
<p>Equal distances from \(\mu\) receive equal density. Increasing scale \(b\) slows the exponential decrease, spreading the noise while lowering peak \(1/(2b)\).</p>
''' + laplace_lab() + r'''
<p>Doubling the scale changes variance to \(2(2b)^2=8b^2\), four times its original value. Privacy will set a lower bound on the scale, and that choice will determine the error.</p>
''', ('L pp. 7–8',), ('Laplace density', 'sample versus possible value', 'expectation', 'variance and scale'), [
    {'claim':'The curve is symmetric and positive at every finite value.', 'justification':'Its density depends only on absolute distance, and both its exponential and positive normalizer are positive.'},
    {'claim':'Doubling scale quadruples variance.', 'justification':'Substitution of2b into the supplied identity2b² gives8b², four times the original variance.'},
], requires=('from-points-to-events', 'histogram-change'), boxes=('def-laplace',))

card('laplace-mechanism', 'Calibrate the noise', 'Construct a private release', r'''
<p>To construct the release, suppose \(\mathbf f(D)\) contains \(k\) numerical answers, with finite positive sensitivity \(\Delta_1\). A requested privacy level \(\varepsilon>0\) determines the scale \(b=\Delta_1/\varepsilon\).</p>
<section class="statement"><h2>Definition 5 · Laplace mechanism</h2><p>Adding one noise \(Y_j\) per coordinate gives</p>
\[\begin{gathered}
M(D)=\mathbf f(D)+\mathbf Y,\\
\mathbf Y=(Y_1,\ldots,Y_k),\\
Y_j\sim\operatorname{Lap}(0,\Delta_1/\varepsilon).
\end{gathered}\]
<p>The draws are independent: learning the other noises leaves each draw's distribution unchanged. Coordinate \(j\) of the release is its true answer plus \(Y_j\).</p></section>
<p>For the survey count, \(\Delta_1=1\) gives scale \(1/\varepsilon\). For its fraction, \(\Delta_1=1/n\) gives \(1/(\varepsilon n)\). A count histogram uses scale \(2/\varepsilon\) in each category, so the constant requested in endterm Q2(a) is \(C=2\).</p>
<p>Adding the true answer shifts the centered noise distribution. We must show that a neighboring shift changes its density by at most factor \(e^\varepsilon\).</p>
<p>If sensitivity is zero, every neighboring answer already agrees, and successive replacements make the query constant throughout the domain. The exact answer is then private; there is no need to define Laplace noise with zero scale.</p>
''', ('L pp. 7–9', 'E Q2(a)'), ('Laplace mechanism', 'independent coordinate noise', 'calibration', 'noise versus output distribution'), [
    {'claim':'The specified count, fraction and histogram scales follow from their sensitivities.', 'justification':'Substitute1,1/n,2 into the common positive calibration Delta1/epsilon.'},
    {'claim':'Zero sensitivity allows exact private release.', 'justification':'Agreement on neighbors propagates along row replacements, making the query constant on the fixed-size domain.'},
], requires=('laplace-distribution', 'histogram-change'), boxes=('def-mechanism',))

card('scalar-laplace-proof', 'Bound a shifted density', 'Construct a private release', r'''
<p>For neighboring answers \(a=f(D)\) and \(a'=f(D')\), the same output \(y\) requires noise \(y-a\) or \(y-a'\). Thus the first output density is</p>
\[p_D(y)=\frac1{2b}e^{-|y-a|/b},\]
<p>and the second replaces \(a\) by \(a'\). Dividing cancels the common leading factor and subtracts exponents:</p>
\[\frac{p_D(y)}{p_{D'}(y)}
=e^{(|y-a'|-|y-a|)/b}.\]
<p>Since \(y-a'=(y-a)+(a-a')\), the triangle inequality gives \(|y-a'|\le|y-a|+|a-a'|\). Subtraction bounds the exponent's numerator by \(|a-a'|\le\Delta_1\). The ratio is consequently at most \(e^{\Delta_1/b}=e^\varepsilon\).</p>
''' + likelihood_lab() + r'''
<p>This holds for every output and neighboring pair. Integrating the density inequality over any event proves the DP probability bound.</p>
''', ('L pp. 8–9',), ('shifted densities', 'exponent subtraction', 'triangle inequality', 'scalar privacy proof'), [
    {'claim':'At this output, the density ratio is the exponential of the difference of distances divided by b.', 'justification':'Write the shifted densities, cancel their equal normalizers, and subtract the exponents upon division.'},
    {'claim':'The ratio is at most exp(epsilon).', 'justification':'Use y−a′=(y−a)+(a−a′), the absolute-value triangle inequality, sensitivity, and b=Delta1/epsilon; integrate the universal pointwise inequality for event privacy.'},
], requires=('laplace-mechanism',))

card('vector-laplace-proof', 'Protect the whole vector', 'Construct a private release', r'''
<p>A histogram exposes all its coordinates together. Independent noises make the density of an output vector \(\mathbf y\) a product of coordinate densities. Here \(\prod\) denotes multiplication over coordinates.</p>
<p>Write \(\mathbf a=\mathbf f(D)\) and \(\mathbf a'=\mathbf f(D')\), and let \(p_{D,j}(y_j)\) be coordinate \(j\)'s density. Applying the scalar result to each factor gives</p>
\[\begin{gathered}
\frac{p_D(\mathbf y)}{p_{D'}(\mathbf y)}\\
=\prod_{j=1}^k\frac{p_{D,j}(y_j)}{p_{D',j}(y_j)}\\
\le\prod_{j=1}^k e^{|a_j-a_j'|/b}.
\end{gathered}\]
<p>Multiplication of exponentials adds the absolute changes in their exponents. That sum is the one-norm, so</p>
\[\begin{gathered}
\prod_{j=1}^k e^{|a_j-a_j'|/b}\\
=e^{\|\mathbf a-\mathbf a'\|_1/b}\\
\le e^{\Delta_1/b}=e^\varepsilon.
\end{gathered}\]
<section class="statement"><h2>Theorem 4 · Laplace privacy</h2><p>The Laplace mechanism with independent coordinate noises of scale \(\Delta_1/\varepsilon\) is \(\varepsilon\)-DP.</p></section>
<p>Integrating the joint-density inequality proves every event bound. The whole vector uses one budget because sensitivity already measures its total coordinate movement.</p>
''', ('L pp. 8–9',), ('independent joint density', 'product notation', 'sum of coordinate changes', 'vector Laplace theorem'), [
    {'claim':'The joint density ratio factors into coordinate ratios.', 'justification':'The mechanism samples noises independently and shifts each by a fixed answer coordinate, preserving independence.'},
    {'claim':'One vector sensitivity budget controls the whole release.', 'justification':'The scalar exponents add to the l1 change, which is at most Delta1, producing exponent Delta1/b=epsilon.'},
], requires=('scalar-laplace-proof',), boxes=('thm-laplace',))

card('disjoint-blocks-share-a-budget', 'Use fixed disjoint blocks', 'Use the privacy theorem', r'''
<p><strong>HW8 Q1(v)</strong> splits the survey at \(\lfloor n/2\rfloor\), the integer part of \(n/2\). It adds independent \(\operatorname{Lap}(0,1)\) noise to each block's bit sum, obtaining \(V_0,V_1\), and publishes \(V_0+V_1\).</p>
<p>Each sum has sensitivity one, making each noisy answer \(1\)-DP. But a replacement affects only one fixed block, so the pair needs just that same budget.</p>
<p>If the changed row lies in block zero, independent noises give a product density. Block one's unchanged density cancels:</p>
\[\begin{gathered}
\frac{p_D(v_0,v_1)}{p_{D'}(v_0,v_1)}\\
=\frac{p_{D,0}(v_0)p_1(v_1)}{p_{D',0}(v_0)p_1(v_1)}\le e.
\end{gathered}\]
<p>A change in block one reverses the roles. Hence the pair is \(1\)-DP, and releasing its sum preserves privacy by post-processing.</p>
<p>This parallel-composition argument gives budget \(\max_j\varepsilon_j\) for fixed disjoint blocks with budgets \(\varepsilon_j\): only the affected block contributes a ratio. Disjointness matters; independent repeated answers about the same students generally add their budgets.</p>
''', ('W8 Q1(v)',), ('fixed disjoint partition', 'parallel composition', 'unchanged-factor cancellation'), [
    {'claim':'The two-block noisy sum is1-DP.', 'justification':'Only one block changes under replacement; the unchanged positive Laplace density cancels from the joint ratio, leaving one factor at most e. Summation is post-processing.'},
    {'claim':'The relevant general budget is the maximum over fixed disjoint blocks.', 'justification':'A replaced row contributes to just one block, whose bound is no larger than the maximum budget.'},
], requires=('vector-laplace-proof', 'composition-proof', 'postprocessing-proof'))

card('clipping-is-not-positive-noise', 'Repair a negative answer', 'Use the privacy theorem', r'''
<p>To avoid negative counts, <strong>endterm Q1(d)</strong> proposes \(f(D)+|Z|\), where \(Z\sim\operatorname{Lap}(0,1/\varepsilon)\). Does post-processing justify this?</p>
<p>Compare neighboring counts zero and one. Event \([0,1)\) is possible from zero when \(|Z|<1\), but impossible from one. The positive-versus-zero comparison disproves pure DP.</p>
<p>A valid repair first forms private answer \(Y=f(D)+Z\), then publishes \(\max\{0,Y\}\). This uses only the release. For nonnegative true counts, it also reduces a negative estimate's error from \(f(D)-Y\) to \(f(D)\); nonnegative estimates are unchanged.</p>
<p><strong>HW8 Q1(vi)</strong> tests uniform noise on \([-1,1]\), with density \(1/2\). A true fraction of one cannot produce a negative answer. Replacing one one by zero gives fraction \(1-1/n\); noises in \([-1,-1+1/n)\) now yield negative answers. This interval's width \(1/n\) gives probability \(1/(2n)>0\). Again an event possible on only one neighbor violates pure DP.</p>
''', ('E Q1(d)', 'W8 Q1(vi)', 'L p. 5'), ('post-processing boundary', 'impossible-event counterexample', 'clipping', 'finite-support noise'), [
    {'claim':'Positive Laplace noise and bounded uniform noise fail pure DP.', 'justification':'Each has a neighboring pair and an output interval possible under only one input; for uniform noise the constant density1/2 times interval width1/n explicitly gives the positive probability1/(2n).'},
    {'claim':'Clipping the saved noisy count preserves privacy and does not increase error.', 'justification':'It is a function only of the private release; checking negative and nonnegative Y proves the separate absolute-error comparison.'},
], requires=('vector-laplace-proof', 'postprocessing-proof'))

card('laplace-accuracy', 'Bound the answer’s error', 'Accuracy of private answers', r'''
<p>Privacy is proved, but the university also needs an accurate count. For \(f(D)+Z\), absolute error is \(|Z|\). Its tail probability tells us how often the error exceeds a proposed radius.</p>
<section class="statement"><h2>Laplace tail bound</h2><p>The supplied distributional property is, for \(Z\sim\operatorname{Lap}(0,b)\) and \(t\ge0\),</p>
\[\Pr[|Z|\ge t]=e^{-t/b}.\]</section>
<p>Choose accuracy-failure allowance \(\beta\in(0,1)\). Solving \(e^{-t/b}=\beta\) gives \(-t/b=\ln\beta\), hence \(t=b\ln(1/\beta)\). The fraction uses scale \(b=1/(\varepsilon n)\), so its error radius is</p>
\[\alpha=\frac{\ln(1/\beta)}{\varepsilon n}\]
<p>with success probability at least \(1-\beta\). Thus \(\beta\) concerns accuracy, while \(\varepsilon\) controls privacy.</p>
''' + accuracy_lab() + r'''
<p>Increasing \(n\) reduces the fraction error from the same count-noise magnitude. Setting \(\beta=1/n\) makes success approach one, the lecture's “high probability”, and gives radius \(\ln n/(\varepsilon n)\).</p>
''', ('L pp. 9–10',), ('tail probability', 'accuracy failure allowance', 'error radius', 'high-probability meaning'), [
    {'claim':'The fraction radius is ln(1/beta)/(epsilon n).', 'justification':'Solve the supplied tail equation for t, then substitute the fraction mechanism’s scale1/(epsilon n).'},
    {'claim':'The beta=1/n choice yields high probability as n grows.', 'justification':'The failure probability1/n tends to0 and substitution gives logarithmic radius ln(n)/(epsilon n).'},
], requires=('vector-laplace-proof',), boxes=('laplace-tail',))

card('many-queries-one-budget', 'Keep all answers accurate', 'Accuracy of private answers', r'''
<p>Suppose \(k\) questions each ask for a fraction. Predicate \(\phi_j\) returns one when a record satisfies condition \(j\), otherwise zero, giving answer</p>
\[f_j(D)=\frac1n\sum_{i=1}^n\phi_j(x_i).\]
<p>A replacement can affect every question, but each changes by at most \(1/n\). Adding coordinate changes bounds vector sensitivity by \(k/n\). Independent Laplace noises of scale \(b=k/(\varepsilon n)\) therefore give total privacy \(\varepsilon\).</p>
<p>We want all answers accurate together. Give each noise failure allowance \(\beta/k\); its Laplace tail at radius \(t=b\ln(k/\beta)\) then equals \(\beta/k\). The union bound adds these failure probabilities:</p>
\[\Pr[\text{any failure}]\le k\frac\beta k=\beta.\]
<p>It may count outcomes with several failures repeatedly, making it an upper bound without requiring independence. Thus every error is at most \(k\ln(k/\beta)/(\varepsilon n)\) with probability at least \(1-\beta\).</p>
<p>Alternatively, budget \(\varepsilon/k\) per question gives the same scale. Conditional composition also permits choosing later questions from earlier private answers, provided every fixed-history sensitivity bound holds.</p>
''', ('L pp. 9–10', 'E Q2(c.5)'), ('predicate query', 'vector sensitivity upper bound', 'union bound', 'adaptive query budgets'), [
    {'claim':'Scale k/(epsilon n) suffices for k fraction queries.', 'justification':'Each coordinate changes by at most1/n; summing gives sensitivity at most k/n, which the Laplace theorem calibrates.'},
    {'claim':'The stated common radius controls all answers.', 'justification':'Its per-coordinate tail is beta/k; the union bound sums k failures to at most beta.'},
], requires=('laplace-accuracy', 'composition-proof'))

card('private-cluster-counts', 'Release private cluster counts', 'Apply sensitivity and composition', r'''
<p><strong>HW8 Q4</strong> concerns Lloyd's \(k\)-means. Records \(\mathbf x_i\) join their nearest of \(k\) centers, forming groups called clusters. Each center becomes its group's average. Nearest means the smallest sum of squared coordinate differences; a public rule resolves ties.</p>
<p>Hold the centers fixed. Let \(S_j\) contain the indices assigned to center \(j\), so \(|S_j|\) is its count. Parts (a,b) ask to publish every count with budget \(\varepsilon_1\).</p>
<p>One count has sensitivity one. Giving each budget \(\varepsilon_1/k\) uses Laplace scale \(k/\varepsilon_1\); composition totals \(\varepsilon_1\). The union-bound calculation gives radius</p>
\[\alpha_a=\frac{k}{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>Joint analysis improves this. Fixed centers leave unchanged records' assignments unchanged. A replacement removes one member from at most one cluster and adds one to at most another. The count vector therefore has sensitivity at most two, permitting scale \(2/\varepsilon_1\) and radius</p>
\[\alpha_b=\frac2{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>With \(\beta=1/n\), success approaches one as requested. The homework's \(\widetilde O\) notation suppresses constants and logarithmic factors in these radii.</p>
''', ('W8 Q4(a,b)',), ('k-means assignments', 'fixed-history cluster counts', 'coordinate versus joint sensitivity', 'explicit accuracy radii'), [
    {'claim':'Splitting the budget across k counts gives scale k/epsilon1.', 'justification':'Each count has sensitivity1, gets budget epsilon1/k, and basic composition totals epsilon1.'},
    {'claim':'Joint analysis improves the scale to2/epsilon1.', 'justification':'At fixed centers a replacement changes at most two counts by one; vector sensitivity is at most2, and the same union-bound calculation gives its error radius.'},
], requires=('many-queries-one-budget', 'histogram-change'))

card('private-cluster-updates', 'Update centers privately', 'Apply sensitivity and composition', r'''
<p><strong>HW8 Q4(c)</strong> also needs cluster sums \(\mathbf s_j=\sum_{i\in S_j}\mathbf x_i\), with budget \(\varepsilon_2\). Every record obeys \(\|\mathbf x_i\|_1\le1\). Collect the \(k\) sums, each having \(d\) coordinates, into one vector of \(kd\) entries.</p>
<p>A replacement moving between clusters removes \(\mathbf x\) from one sum and adds \(\mathbf x'\) to another. Its total absolute change is bounded by</p>
\[\|\mathbf x\|_1+\|\mathbf x'\|_1\le2.\]
<p>Within one cluster, the triangle inequality also gives \(\|\mathbf x-\mathbf x'\|_1\le2\). Thus scale \(2/\varepsilon_2\) in every entry privately releases all sums.</p>
<p>For part (d), initialize centers independently of the records. Each iteration releases private counts and sums, then divides the noisy sums by noisy counts, replacing denominators below one by one. These updates are post-processing.</p>
<p>Fixing earlier private answers fixes the current centers, so the sensitivity arguments apply at every history. Each iteration costs \(\varepsilon_1+\varepsilon_2\); adaptive composition across \(T\) iterations gives</p>
\[\varepsilon_{\mathrm{total}}=T(\varepsilon_1+\varepsilon_2).\]
''', ('W8 Q4(c,d)',), ('cluster vector sums', 'sum sensitivity', 'private center post-processing', 'adaptive repeated updates'), [
    {'claim':'The joint cluster-sum sensitivity is at most2.', 'justification':'A replacement either removes and adds two vectors of norm at most1 in different blocks, or changes one block by their difference, bounded by the triangle inequality.'},
    {'claim':'T private iterations have budget T(epsilon1+epsilon2).', 'justification':'Initialization is independent of the records. Fixing it and past private releases fixes the centers; counts and sums then compose within an iteration, center updates use only these releases, and adaptive composition adds the iteration budgets.'},
], requires=('private-cluster-counts', 'query-and-domain-both-matter', 'postprocessing-proof'))

card('saved-histogram-answers', 'Reuse one private histogram', 'Reuse a private histogram', r'''
<p>Endterm Q2(c) avoids repeated record access by publishing one noisy histogram. For \(d\) category counts, release \(\widetilde h_j=h_j(D)+Z_j\) with independent \(Z_j\sim\operatorname{Lap}(0,2/\varepsilon)\). Histogram sensitivity two makes the whole saved vector \(\varepsilon\)-DP.</p>
<p>A predicate \(\phi\) selects categories \(A=\{j:\phi(j)=1\}\). Adding their counts counts each selected record once, giving the true fraction and its estimate:</p>
\[\begin{gathered}
p_A=\frac1n\sum_{j\in A}h_j(D),\\
\widehat p_A=\frac1n\sum_{j\in A}\widetilde h_j.
\end{gathered}\]
<p>The tilde marks noisy counts; the hat marks an estimate. Because the estimate uses only the saved histogram, post-processing proves Q2(c.1) without further privacy cost.</p>
<p>For Q2(c.2), subtraction cancels the true counts:</p>
\[\widehat p_A-p_A=\frac1n\sum_{j\in A}Z_j.\]
<p>For \(A\) fixed independently of the noise, the sum's expectation is the sum of its zero noise means. Hence \(\mathbb E[\widehat p_A]=p_A\). This unbiasedness means errors cancel on average across repetitions; a bound for one release still requires analyzing the noise sum.</p>
''', ('E Q2(c.1–2)', 'L pp. 7–9'), ('histogram reuse', 'predicate category set', 'linearity of expectation', 'unbiasedness'), [
    {'claim':'Every saved-histogram estimate inherits epsilon-DP.', 'justification':'The histogram’s sensitivity2 calibrates the independent noises, and each estimate reads only that private release.'},
    {'claim':'A predicate fixed independently of the noise gives an unbiased estimate.', 'justification':'Subtract the true histogram sum, then take the expectation of the fixed selected sum of zero-mean noises.'},
], requires=('vector-laplace-proof', 'many-queries-one-budget', 'postprocessing-proof'))

card('sums-of-laplace-noise', 'Bound a sum of noises', 'Reuse a private histogram', r'''
<p>Selecting \(m=|A|\) bins gives error \(n^{-1}\sum_{j\in A}Z_j\). Since positive and negative noises can cancel, endterm Q2(c.3) bounds the sum itself.</p>
<section class="statement"><h2>Supplied tool · Laplace sums</h2><p>Chaudhuri–Vinterbo Lemma 3 states that for \(m\ge2\) independent \(U_i\sim\operatorname{Lap}(0,1)\) and \(s\ge0\),</p>
\[\begin{gathered}
\Pr\!\left[\sum_{i=1}^mU_i\ge s\right]\\
\le4e^{-s/\sqrt m}.
\end{gathered}\]
<p>Its general proof is supplied, not developed here.</p></section>
<p>Our noises have scale \(b=2/\varepsilon\). Dividing them by \(b\) gives independent scale-one draws, so substituting \(s=t/b\) controls a sum exceeding \(t\). Symmetry gives the negative tail too. Adding both bounds yields</p>
\[\begin{gathered}
\Pr\!\left[\left|\sum_{i=1}^mZ_i\right|\ge t\right]\\
\le8e^{-t/(b\sqrt m)}.
\end{gathered}\]
<p>At \(t=b\sqrt m\ln(8/\beta)\), failure has probability at most \(\beta\). Dividing by \(n\) gives fraction-error radius</p>
\[\frac{2\sqrt m}{\varepsilon n}\ln\frac8\beta.\]
<p>For one bin, use the ordinary Laplace tail; for no bins, error is zero.</p>
''', ('E Q2(c.3)', 'CV Lemma 3, PDF p. 16'), ('concentration theorem', 'scaling random variables', 'two-sided tail', 'histogram-query error'), [
    {'claim':'The scaled two-sided bound follows from the supplied standard-Laplace theorem.', 'justification':'Normalize each independent noise by its common scale, substitute t/b, then add upper and symmetric lower tails.'},
    {'claim':'The displayed fraction radius has failure probability at most beta.', 'justification':'Substitute the proposed sum threshold into the bound to obtain beta exactly, then divide the noise sum and threshold by n.'},
], requires=('saved-histogram-answers', 'laplace-accuracy'))

card('many-histogram-queries', 'Compare histogram reuse', 'Reuse a private histogram', r'''
<p>Endterm Q2(c.4–5) compares \(k\) fixed questions answered from one histogram with answering them directly. Every question selects at most \(d\) categories. Replacing \(m\) by \(d\) in the preceding sum bound, with failure allowance \(\beta/k\), gives</p>
\[\alpha_{\mathrm{hist}}
=\frac{2\sqrt d}{\varepsilon n}\ln\frac{8k}{\beta}.\]
<p>The union bound totals the \(k\) failure probabilities to at most \(\beta\). All answers meet this radius together, even though their errors share noises and are dependent.</p>
<p>Direct release instead gave</p>
\[\alpha_{\mathrm{direct}}
=\frac{k}{\varepsilon n}\ln\frac{k}{\beta}.\]
<p>Ignoring constants and logarithms, as the exam requests, the ratio of these bounds is \(\sqrt d/k\). Histogram reuse is asymptotically better when that ratio tends to zero, equivalently when \(d/k^2\to0\). We write this \(d=o(k^2)\), where little-o means a vanishing ratio.</p>
<p>Choosing \(\beta=1/n\) makes success approach one. These accuracy bounds assume the questions are chosen independently of the realized noise; the post-processing privacy guarantee also permits questions selected afterward.</p>
''', ('E Q2(c.4–5)', 'L pp. 9–10'), ('simultaneous query accuracy', 'correlated estimates', 'asymptotic comparison', 'little-o notation'), [
    {'claim':'The common histogram radius controls all k fixed queries.', 'justification':'Use a per-query failure allowance beta/k and at most d selected bins, then add the k failure probabilities.'},
    {'claim':'Ignoring logarithms and constants, the histogram bound is smaller when d=o(k²).', 'justification':'Divide the leading sqrt(d) factor by k and require this nonnegative ratio, equivalently its square d/k², to tend to zero.'},
], requires=('sums-of-laplace-noise', 'many-queries-one-budget'))

card('choosing-queries-after-the-noise', 'Choosing after seeing noise', 'Reuse a private histogram', r'''
<p>Post-processing permits choosing a question after seeing the private histogram. Unbiasedness, however, used a fixed collection of zero-mean noises. Choosing that collection from the noise can prevent cancellation.</p>
<p>Suppose all records belong to category one, with \(d\ge2\). The analyst selects other categories with positive published counts:</p>
\[A=\{j\ge2:\widetilde h_j>0\}.\]
<p>The true selected fraction is always zero because those bins are empty. Their published counts equal their noises, so the estimate is</p>
\[\widehat p_A=\frac1n\sum_{j=2}^d\max\{0,Z_j\}.\]
<p>Every contribution is nonnegative. Whenever \(Z_2>0\), which has probability \(1/2\), the estimate is strictly positive. Its expectation is therefore positive despite a true value of zero. Selection has kept positive errors and discarded negative errors.</p>
<p>Both the selected set and its estimate use only the private histogram, so they remain \(\varepsilon\)-DP. The earlier accuracy proof fails because this is no longer a fixed sum of zero-mean noises; a valid accuracy argument must account for the selection rule.</p>
''', ('E Q2(c.2–4) · teaching boundary example', 'L p. 5'), ('adaptive predicate selection', 'selection bias', 'post-processing versus unbiasedness'), [
    {'claim':'Selecting positive empty-bin noises produces positive bias.', 'justification':'The true answer is always0, whereas the estimate is a finite nonnegative sum with a positive-probability strictly positive summand.'},
    {'claim':'The adaptive selection still preserves privacy.', 'justification':'Both selection and estimation are functions only of the already private histogram, so the post-processing theorem applies.'},
], requires=('many-histogram-queries', 'saved-histogram-answers', 'postprocessing-proof'))

card('local-randomized-response', 'Protect reports before collection', 'Privacy before collection', r'''
<p>Suppose Mira does not trust the university with her original medical bit. She can randomize it before sending, so the collector sees only a distorted report. This is the local model.</p>
<p>Randomized response uses \(\gamma\in[0,1/2]\). Student \(i\) sends \(y_i=x_i\) with probability \(1/2+\gamma\), and the opposite bit \(y_i=1-x_i\) with probability \(1/2-\gamma\). Each student chooses independently. Thus \(\gamma\) measures how far truthful reporting is favored above an even chance.</p>
''' + rr_lab() + r'''
<p>A received one can come from a truthful one or a reversed zero. At \(\gamma=0\), both original bits produce equally likely reports, revealing no information. At \(\gamma=1/2\), the report is always truthful, so neighboring bits become distinguishable. Between these endpoints, useful information remains while we limit each message's evidence.</p>
''', ('L pp. 1–2,6–7', 'W8 Q3 setup'), ('local model', 'randomized-response probabilities', 'lecture gamma parameter', 'endpoint behavior'), [
    {'claim':'The report1 probabilities are1/2+gamma for true1 and1/2−gamma for true0.', 'justification':'Report1 is the truthful branch for input1 and the opposite branch for input0; gamma directly measures the excess truthful probability above1/2.'},
    {'claim':'The two endpoint choices remove all signal or reveal the input.', 'justification':'At gamma0 the conditional distributions coincide; at gamma1/2 they are deterministic different bits.'},
], requires=('the-universal-bound', 'uncertain-other-records'))

card('randomized-response-privacy', 'Protect every randomized report', 'Privacy before collection', r'''
<p>The collector sees the whole report vector \(M(D)=(y_1,\ldots,y_n)\). For \(0\le\gamma<1/2\), every report has positive probability. Fix a possible vector \(\mathbf b=(b_1,\ldots,b_n)\) and neighbors differing at position \(j\).</p>
<p>Independent reporting makes its probability a product. Unchanged students have identical factors on both inputs, leaving</p>
\[\frac{\Pr[M(D)=\mathbf b]}{\Pr[M(D')=\mathbf b]}
=\frac{\Pr[y_j=b_j\mid x_j]}{\Pr[y_j=b_j\mid x_j']}.\]
<p>For differing bits, report \(b_j\) is truthful for one input and reversed for the other. The largest ratio is therefore</p>
\[\frac{1/2+\gamma}{1/2-\gamma}.\]
<p>Its logarithm gives the exact privacy parameter:</p>
\[\varepsilon_{\mathrm{RR}}
=\ln\!\left(\frac{1/2+\gamma}{1/2-\gamma}\right).\]
<p>The bound holds for every vector, so summing over events proves DP. A truthful report attains the largest ratio, ruling out smaller parameters. There is no factor \(n\): only one student's distribution changes. Statistics computed from these protected reports inherit privacy by post-processing.</p>
''', ('L pp. 6–7',), ('independent report probability product', 'unchanged-factor cancellation', 'exact local privacy parameter'), [
    {'claim':'The complete report vector is epsilonRR-DP.', 'justification':'Factor independent report probabilities, cancel unchanged rows, bound the sole differing ratio, then sum the pointwise inequality over events.'},
    {'claim':'The displayed epsilon is tight and has no n multiplier.', 'justification':'The changed student reporting the first input attains(1/2+gamma)/(1/2−gamma); only this factor changes under replacement.'},
], requires=('local-randomized-response', 'from-points-to-events', 'postprocessing-proof'))

card('debias-randomized-response', 'Correct the reporting bias', 'Privacy before collection', r'''
<p>The collector observes report average \(\overline y=n^{-1}\sum_i y_i\) but wants true fraction \(p=n^{-1}\sum_i x_i\). Their relationship follows from the average behavior of one report.</p>
<p>Since \(y_i\) is zero or one, its probability-weighted average equals its probability of being one. The reporting rule therefore gives</p>
\[\mathbb E[y_i]=(1/2-\gamma)+2\gamma x_i.\]
<p>For an original zero this is \(1/2-\gamma\); for an original one it is \(1/2+\gamma\), exactly the two reporting probabilities. Averaging the expression across the fixed records therefore yields</p>
\[\mathbb E[\overline y]=(1/2-\gamma)+2\gamma p.\]
<p>The offset and multiplier are known from the protocol. For \(\gamma>0\), we can undo them by subtracting \(1/2-\gamma\) and dividing by \(2\gamma\):</p>
\[\widehat p=\frac{\overline y-1/2+\gamma}{2\gamma}.\]
<p>Expectation distributes over these operations, giving \(\mathbb E[\widehat p]=(2\gamma p)/(2\gamma)=p\). This establishes unbiasedness. For \(\gamma=1/4\), the correction is \(2\overline y-1/2\). At \(\gamma=0\), the division is impossible because the expected report average contains no term depending on \(p\).</p>
''', ('L pp. 1–2',), ('expectation of a bit', 'linearity', 'known bias', 'unbiased estimator'), [
    {'claim':'The report expectation equals1/2−gamma+2gamma x_i.', 'justification':'A bit’s expectation equals its report1 probability; substituting both input values reproduces the protocol probabilities.'},
    {'claim':'Subtracting the offset and dividing by2gamma removes bias.', 'justification':'Average the already verified per-record expectations, undo the offset and scale, then explicitly substitute that mean into the estimator expectation.'},
], requires=('randomized-response-privacy', 'laplace-distribution'))

card('randomized-response-accuracy', 'Bound the corrected error', 'Privacy before collection', r'''
<p>Removing bias does not eliminate fluctuations between runs. The supplied Hoeffding inequality bounds them: for independent \(y_i\in[0,1]\), average \(\overline y\), and \(t\ge0\),</p>
\[\begin{gathered}
\Pr[|\overline y-\mathbb E[\overline y]|\ge t]\\
\le2e^{-2nt^2}.
\end{gathered}\]
<p>Our independent binary reports satisfy these assumptions on every fixed database, even when their individual reporting probabilities differ.</p>
<p>Subtracting the true fraction from the corrected estimator and substituting the preceding expectation gives</p>
\[\widehat p-p
=\frac{\overline y-\mathbb E[\overline y]}{2\gamma}.\]
<p>Thus correction magnifies the report-average fluctuation by \(1/(2\gamma)\). For failure allowance \(\beta\), solving \(2e^{-2nt^2}=\beta\) gives \(-2nt^2=\ln(\beta/2)\), hence \(t^2=\ln(2/\beta)/(2n)\). Taking its nonnegative square root and dividing by \(2\gamma\) yields radius</p>
\[\alpha_{\mathrm{RR}}=
\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}.\]
<p>The estimate meets this radius with probability at least \(1-\beta\). Smaller \(\gamma\) hides each bit more effectively, but amplifies the corrected estimation error.</p>
''', ('L pp. 2,10',), ('Hoeffding assumptions', 'concentration', 'centered estimation error', 'explicit tail inversion'), [
    {'claim':'Hoeffding applies for every fixed dataset.', 'justification':'The report variables are independent and bounded in[0,1]; the theorem does not require identical report probabilities.'},
    {'claim':'The displayed radius has failure probability at most beta.', 'justification':'Subtract the true fraction and combine over2gamma to expose the centered report average; invert the exponential tail by logarithms and a nonnegative square root, then divide the threshold by2gamma.'},
], requires=('debias-randomized-response', 'laplace-accuracy'))

card('compare-equal-privacy', 'Compare equal privacy levels', 'Privacy before collection', r'''
<p>Choose randomized response with \(\gamma=1/4\): truthful probability \(3/4\) gives privacy \(\varepsilon=\ln3\). Compare the central Laplace mechanism at that same parameter, requiring success \(0.95\), so \(\beta=0.05\) for both.</p>
<p>Substituting into the central fraction radius gives</p>
\[\begin{gathered}
\alpha_{\mathrm{central}}
=\frac{\ln20}{(\ln3)n}\\
\approx\frac{2.727}{n}.
\end{gathered}\]
<p>For randomized response, \(2\gamma=1/2\), so</p>
\[\begin{gathered}
\alpha_{\mathrm{RR}}=2\sqrt{\frac{\ln40}{2n}}\\
\approx\frac{2.716}{\sqrt n}.
\end{gathered}\]
<p>At \(n=10\,000\), the radii are approximately \(0.000273\) and \(0.0272\). The central curator combines original bits before adding one noise value. Locally, every report is already distorted, and the estimator must average those fluctuations and correct their bias.</p>
<p>These are sufficient bounds for two specified algorithms with matched parameters. Establishing an unavoidable error for every local protocol would require a separate lower-bound theorem.</p>
''', ('L pp. 1–2,7,9–10',), ('matched parameter comparison', 'central versus local observations', 'bound versus optimality'), [
    {'claim':'The comparison uses identical privacy and failure parameters.', 'justification':'Both algorithms use epsilon=ln3 and beta=.05; substitution into their established radii gives the displayed coefficients and examples.'},
    {'claim':'The calculation is not a universal local lower bound.', 'justification':'It compares two proved sufficient bounds without invoking any impossibility result over other local algorithms.'},
], requires=('randomized-response-accuracy', 'laplace-accuracy'))

card('how-many-students-are-needed', 'Choose the survey size', 'Privacy before collection', r'''
<p>Suppose the university requires fraction error at most \(\alpha>0\) with failure probability at most \(\beta\). For randomized response, its sufficient radius must satisfy</p>
\[\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}\le\alpha.\]
<p>For \(\gamma>0\), multiplying by \(2\gamma\) and squaring the nonnegative sides gives \(\ln(2/\beta)/(2n)\le4\gamma^2\alpha^2\). Multiplying by \(2n\) and dividing by positive \(8\gamma^2\alpha^2\) gives the sufficient population size:</p>
\[n\ge\frac{\ln(2/\beta)}{8\gamma^2\alpha^2}.\]
<p>This explains the lecture's \(\widetilde O(1/(\gamma^2\alpha^2))\) sample requirement. Halving the desired error multiplies this count by four. The central radius instead needs \(n\ge\ln(1/\beta)/(\varepsilon\alpha)\), so its sufficient count only doubles.</p>
<p>To implement a chosen privacy parameter, the university also needs the corresponding reporting bias \(\gamma\). Exponentiating our exact privacy formula gives \(e^\varepsilon(1/2-\gamma)=1/2+\gamma\). Moving the \(\gamma\)-terms together yields</p>
\[\begin{gathered}
\gamma(e^\varepsilon+1)=(e^\varepsilon-1)/2,\\
\gamma=\frac{e^\varepsilon-1}{2(e^\varepsilon+1)}.
\end{gathered}\]

''', ('L pp. 2,7,9–10',), ('sample-size requirement', 'error versus population size', 'gamma and epsilon relation'), [
    {'claim':'The stated randomized-response participant count suffices.', 'justification':'Multiply the positive-factor error inequality by2gamma, square its nonnegative sides, then multiply by2n and divide by8gamma²alpha².'},
    {'claim':'The exact gamma–epsilon conversion is as displayed.', 'justification':'Exponentiate the exact report-ratio expression, cross-multiply its positive denominator, collect gamma(e^epsilon+1), and divide by that factor.'},
], requires=('compare-equal-privacy',))

card('randomized-reports-and-subset-queries', 'Find an inaccurate subset', 'Apply the local guarantee', r'''
<p><strong>HW8 Q3(a)</strong> publishes randomized reports with \(\gamma=1/4\), calling them \(x_i'\) instead of \(y_i\). A predicate \(\phi:[n]\to\{0,1\}\), with \([n]=\{1,\ldots,n\}\), selects positions. Its raw query error is</p>
\[\begin{gathered}
e(\phi)\\
=\frac1n\left|\sum_i\phi(i)(x_i-x_i')\right|.
\end{gathered}\]
<p>At least half the original bits agree. Suppose zeros occupy a set \(B\) of size \(m\ge n/2\), and select those positions. Their true sum is zero; each erroneous one report occurs with probability \(1/4\). Thus</p>
\[\begin{gathered}
e(\phi)=\frac1n\sum_{i\in B}x_i',\\
\mathbb E[e(\phi)]=\frac{m}{4n}.
\end{gathered}\]
<p>Apply Hoeffding to \(n\) independent bounded terms, setting unselected terms to zero. Substituting deviation \(t=m/(8n)\) gives probability at most \(2e^{-m^2/(32n)}\le2e^{-n/128}\). Otherwise error is at least \(m/(8n)\ge1/16\).</p>
<p>This proves \(\Omega(1)\) error with probability approaching one: a fixed positive lower bound. If ones form the majority, count their erroneous zero reports instead. The argument proves existence of a subset, without assuming the analyst knows its original bits.</p>
''', ('W8 Q3(a)', 'L p. 10'), ('position predicate', 'existence of an inaccurate subset', 'Hoeffding application', 'constant-error lower bound'), [
    {'claim':'The chosen subset has expected normalized error m/(4n).', 'justification':'Its true bits are zero and each of its m reports independently equals1 with probability1/4.'},
    {'claim':'Its error is at least1/16 with high probability.', 'justification':'Hoeffding with threshold m/(8n) gives failure2exp(−m²/(32n)); m≥n/2 bounds failure by2exp(−n/128) and the remaining error from below by1/16.'},
], requires=('randomized-response-accuracy', 'local-randomized-response'))

card('randomized-reports-and-reconstruction', 'Interpret partial reconstruction', 'Apply the local guarantee', r'''
<p><strong>HW8 Q3(b)</strong> asks for expected recovery of three quarters of the original database's entries. Guessing each published \(x_i'\) achieves this.</p>
<p>Let \(I_i\) equal one for a correct guess at position \(i\), otherwise zero. This indicator's expectation is its probability of being one, namely \(3/4\). Therefore the expected recovered fraction is</p>
\[\begin{gathered}
\mathbb E\!\left[\frac1n\sum_i I_i\right]\\
=\frac1n\sum_i\frac34=\frac34.
\end{gathered}\]
<p>Part (c) compares this with Dinur–Nissim reconstruction. Given error at most \(E\) for every normalized subset query, its theorem guarantees at most \(4En\) wrong entries. Making that wrong fraction vanish requires \(E\to0\).</p>
<p>With probability approaching one, our subset has error at least \(1/16\), so the premise needed for almost-complete recovery is unavailable. Expected recovery of three quarters leaves a constant wrong fraction and therefore does not establish blatant non-privacy: recovery of all but a vanishing fraction. This comparison shows consistency with the theorem; it does not bound every attacker's success.</p>
''', ('W8 Q3(b,c)', 'Lecture 20–22 · Theorem 1, recalled for this question'), ('indicator expectation', 'expected recovery fraction', 'uniform query error', 'blatant nonprivacy boundary'), [
    {'claim':'Guessing the reported bits recovers a3/4 fraction in expectation.', 'justification':'Each correctness indicator has mean3/4; average their expectations without requiring a claim that every run has that fraction.'},
    {'claim':'This does not contradict the all-subsets reconstruction theorem.', 'justification':'Its vanishing-error premise is unavailable because the previous result produces a constant-error query; the guessing calculation also does not claim optimality.'},
], requires=('randomized-reports-and-subset-queries',))

card('what-an-attack-ratio-proves', 'Interpret an attack’s advantage', 'Apply the definition to an attack', r'''
<p><strong>Endterm Q1(e)</strong> gives a membership-inference attack with true-positive to false-positive ratio ten. Does this rule out \(\varepsilon=\ln9\)?</p>
<p>Fix neighboring training databases \(D,D'\). Let \(S\) mean the attack guesses that \(D\) produced the released model. Its true-positive rate is that guess's probability on \(D\); its false-positive rate is the same guess's probability on \(D'\):</p>
\[\begin{gathered}
\mathrm{TPR}=P_D(S),\\
\mathrm{FPR}=P_{D'}(S).
\end{gathered}\]
<p>The attack uses only the release and independent randomness. Post-processing therefore requires \(\mathrm{TPR}\le e^\varepsilon\mathrm{FPR}\). For positive \(\mathrm{FPR}\), dividing and taking logarithms gives</p>
\[\ln\!\left(\frac{\mathrm{TPR}}{\mathrm{FPR}}\right)\le\varepsilon.\]
<p>An exact ratio ten requires \(\varepsilon\ge\ln10>\ln9\), making the statement true. This is a necessary lower bound from one event, not a proof of \(\ln10\)-DP for every event and pair.</p>
<p>Rates measured in finitely many trials only estimate these probabilities. Using an empirical ratio to reject a parameter also requires accounting for sampling uncertainty.</p>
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
