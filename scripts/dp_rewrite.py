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


card('survey-and-disclosure', 'A count can reveal one person', 'What differential privacy protects', r'''<p><strong>Publishing only a total can still reveal someone’s answer.</strong> Suppose ten students report whether they have a medical condition. Mira is one of them.</p>
<p>Student \(i\)’s answer is \(x_i=1\) for yes and \(x_i=0\) for no. The database \(D=(x_1,\ldots,x_n)\) contains all \(n\) answers. Adding them gives the number of yes answers:</p>
\[c(D)=\sum_{i=1}^{n}x_i.\]
<p>The symbol \(\sum\) means “add these terms”. If you already know that four of the other nine students answered yes, a published total of five tells you Mira answered yes. Her answer \(B\) must satisfy \(4+B=5\), so \(B=1\).</p>
<p>We need to reduce how much changing Mira’s answer can change what gets published. Differential privacy does this by allowing random variation in the published answer.</p>
<section class="statement"><h2>The privacy promise</h2><p>Replacing one person’s record should cause only a limited change in the probabilities of the published answers.</p></section>
<p>Here the university sees the original records and is trusted to protect them. It is the <strong>curator</strong>; whoever studies the publication is the <strong>analyst</strong>. This arrangement is called the central model.</p>
''', ('L pp. 1–4',), ('central curator and analyst', 'exact survey count', 'known-record disclosure', 'record-influence promise'), [{'claim': 'An exact population total can reveal Mira’s individual report.', 'justification': 'The analyst knows four positive reports among the other nine. A published total of five leaves the equation4+B=5, so B=1.'}, {'claim': 'Randomization must satisfy a neighboring-output comparison.', 'justification': 'The privacy promise limits how replacing one record changes publication probabilities; merely making an answer random does not establish that limit.'}], boxes=('promise',))

card('neighbors-and-events', 'What changes when Mira changes her answer?', 'What differential privacy protects', r'''<p>Imagine two versions of the same survey. In \(D\), Mira answers yes; in \(D'\), she answers no. Everyone else gives the same answer. The totals are five and four.</p>
<section class="statement"><h2>Definition 1 · Neighboring databases</h2><p>Write \(D\sim D'\) when the databases have the same size and differ in at most one row. We call them <strong>neighbors</strong>.</p></section>
<p>Suppose a randomized algorithm \(M\) reports either high or low. On \(D\), it reports high with probability \(0.4\); on \(D'\), with probability \(0.2\). The remaining chances, \(0.6\) and \(0.8\), produce low.</p>
<p>Thus <strong>seeing high is twice as likely when Mira answers yes</strong>. To compare an observation, let \(S\) be the set of answers we are interested in. Such a set is called an event. For example, \(S=\{\text{high}\}\). We abbreviate its probability as</p>
\[P_D(S)=\Pr[M(D)\in S].\]
<p>Read this as “the chance that the published answer on \(D\) belongs to \(S\)”. Choose an observation below.</p>
''' + event_lab() + r'''
''', ('L pp. 3–5',), ('replacement adjacency', 'mechanism randomness', 'distribution', 'event probabilities'), [
    {'claim':'The displayed inputs are neighbors.', 'justification':'Only Mira’s row changes; all other rows and database size are fixed.'},
    {'claim':'The four event probabilities exhaust this example.', 'justification':'The output set has two elements: high, low, both, and neither. Complementing the high probabilities gives low; the full and empty sets have probabilities1 and0.'},
], requires=('survey-and-disclosure',), boxes=('def-neighbors',))

card('the-universal-bound', 'How much change does privacy allow?', 'What differential privacy protects', r'''<p>The previous example compared one observation for one pair of surveys. <strong>Differential privacy requires the comparison to hold for every person, database, and observation.</strong></p>
<section class="statement"><h2>Definition 2 · Differential privacy</h2><p>A randomized algorithm \(M:\mathcal X^n\to\mathcal Y\) is \(\varepsilon\)-DP if, for every \(D\sim D'\) and every event \(S\subseteq\mathcal Y\),</p>
\[\begin{gathered}\Pr[M(D)\in S]\\\le e^\varepsilon\Pr[M(D')\in S].\end{gathered}\]
<p>Here \(\mathcal X\) is the set of possible records, \(\mathcal X^n\) contains databases of \(n\) records, and \(\mathcal Y\) contains possible answers. Events must have defined probabilities; intervals are valid events for numerical answers.</p></section>
<p>The parameter \(\varepsilon\ge0\) sets the allowed multiplier. Since \(e\approx2.718\), choosing \(\varepsilon=\ln2\) gives \(e^\varepsilon=2\). The logarithm \(\ln\) reverses exponentiation.</p>
<p>The definition also applies with \(D,D'\) exchanged. When both probabilities are positive, their ratio must therefore lie between \(e^{-\varepsilon}\) and \(e^\varepsilon\). Neither direction may change too much.</p>
<p><strong>Smaller \(\varepsilon\) means stronger protection.</strong> An algorithm satisfying \(1/2\)-DP also satisfies the looser \(1\)-DP bound. This answers HW8 Q1(iv).</p>
''', ('L pp. 4–5', 'W8 Q1(iv)'), ('full DP definition', 'privacy multiplication factor', 'exponential and logarithm', 'universal comparisons'), [
    {'claim':'Smaller epsilon gives a stronger requirement.', 'justification':'The increasing exponential gives a smaller right-hand multiplier; any inequality meeting the smaller factor also meets a larger one.'},
    {'claim':'Positive probability ratios are bounded in both directions.', 'justification':'Apply the defining inequality to both ordered neighboring pairs and divide only by positive probabilities.'},
], requires=('neighbors-and-events',), boxes=('def-dp',))

card('uncertain-other-records', 'Even an uncertain total can teach us about Mira', 'What differential privacy protects', r'''<p>You do not need to know everyone else’s answers perfectly to learn about Mira. Suppose their total \(R\) is four with probability \(0.8\), or five with probability \(0.2\). Initially, Mira’s answer \(B\) is equally likely to be zero or one, regardless of \(R\).</p>
<p>This last assumption is <strong>independence</strong>: knowing \(R\) does not change the probabilities for \(B\). We multiply their probabilities; for example, \(0.8\cdot0.5=0.4\). The full total is \(C=R+B\).</p>
<table class="dp-table"><thead><tr><th>Others \(R\)</th><th>Mira \(B\)</th><th>Total \(C\)</th><th>Chance</th></tr></thead><tbody>
<tr><td>\(4\)</td><td>\(0\)</td><td>\(4\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(4\)</td><td>\(1\)</td><td>\(5\)</td><td>\(0.4\)</td></tr>
<tr class="dp-selected"><td>\(5\)</td><td>\(0\)</td><td>\(5\)</td><td>\(0.1\)</td></tr>
<tr><td>\(5\)</td><td>\(1\)</td><td>\(6\)</td><td>\(0.1\)</td></tr></tbody></table>
<p>If five is published, only the highlighted cases remain. Their combined probability is \(0.5\); the case where Mira answered yes contributes \(0.4\). Thus</p>
\[\begin{gathered}\Pr[B=1\mid C=5]\\=\frac{0.4}{0.4+0.1}=0.8.\end{gathered}\]
<p>The bar means “given that”. <strong>The publication raises our belief from 50% to 80%.</strong> These probabilities describe our uncertainty about records. The DP definition instead compares fixed databases and the algorithm’s random answers.</p>
''', ('L pp. 3–4 · teaching example with specified prior',), ('independence', 'conditional probability', 'uncertain data versus randomized computation'), [
    {'claim':'The conditional probability becomes0.8.', 'justification':'Independence gives joint probabilities0.4,0.4,0.1,0.1; the observed total5 leaves probability0.4 for B=1 out of total0.5.'},
    {'claim':'This calculation is not itself a DP comparison.', 'justification':'It varies possible records in an observer model; DP fixes each compared database and varies the mechanism’s random choices.'},
], requires=('the-universal-bound',))

card('determinism-and-support', 'Why a useful private answer needs randomness', 'What differential privacy protects', r'''<p>A <strong>deterministic</strong> algorithm always gives the same answer for the same database. Suppose it gives \(y\) on \(D\), but a different answer on neighbor \(D'\). Observing \(y\) then tells us which database it used.</p>
<p>Choose event \(S=\{y\}\). Its probabilities are one on \(D\) and zero on \(D'\). The DP requirement becomes</p>
\[1\le e^\varepsilon\cdot0.\]
<p>This is impossible for every finite \(\varepsilon\). A deterministic private algorithm must therefore give identical answers on neighbors. Any two databases can be connected by replacing one row at a time, so it must give the same answer everywhere.</p>
<p><strong>Endterm Q1(a):</strong> “A deterministic algorithm can never be DP” is false. Always publishing zero is \(0\)-DP. It simply tells us nothing about the actual count.</p>
<p>The same zero-probability problem can defeat randomized algorithms. If an observation is possible on one neighbor and impossible on the other, pure DP fails, even if the observation is rare. <strong>Adding randomness is useful only when its probabilities satisfy the definition.</strong></p>
''', ('L p. 4', 'E Q1(a)'), ('determinism', 'constant mechanism exception', 'impossible-event test'), [
    {'claim':'Deterministic pure-DP mechanisms are constant on the fixed-size domain.', 'justification':'A differing neighbor yields an impossible1≤0 inequality; agreement propagates along one-row replacement paths connecting arbitrary databases.'},
    {'claim':'A constant mechanism refutes the exam statement.', 'justification':'Its distribution is independent of every record, so both sides have equal event probability at epsilon0.'},
], requires=('the-universal-bound',))

card('what-the-guarantee-does-not-hide', 'What DP can and cannot hide', 'What differential privacy protects', r'''<p><strong>DP limits the extra evidence supplied by one person’s record.</strong> Other information can still tell us something about that person.</p>
<p>In <strong>endterm Q1(b)</strong>, an insurer already knows that Florian smokes. A medical study shows that smokers tend to live shorter lives, so the insurer raises his premium. Would DP necessarily prevent this?</p>
<p>No. The other patients’ records may already establish the smoking–lifespan relationship. Replacing Florian’s record need not change that result. The insurer can combine the population finding with what it already knows about him.</p>
<p>To judge whether DP holds, we must compare what the algorithm could publish on different databases. Looking at one published answer is insufficient.</p>
<p>This resolves <strong>HW7 Q1(c)</strong>: DP is a property of the <strong>algorithm</strong>. By contrast, \(k\)-anonymity is a property of a <strong>released table</strong>: every displayed combination of the chosen identifying attributes must appear in at least \(k\) rows. The claim that both are properties of algorithms is false.</p>
''', ('L pp. 3–4', 'W7 Q1(c)', 'E Q1(b)'), ('algorithm-level guarantee', 'population correlations', 'privacy versus utility'), [
    {'claim':'DP is a property of the release algorithm, not a single answer.', 'justification':'Its definition quantifies over distributions on alternative inputs; one observed value does not determine those distributions.'},
    {'claim':'The insurance inference is not ruled out by record-level DP.', 'justification':'The two stated premises can hold without depending on Florian’s record in the analyzed dataset.'},
], requires=('determinism-and-support', 'survey-and-disclosure'))

card('from-points-to-events', 'Why we can check one answer at a time', 'Tools for proving privacy', r'''<p>An event may contain many answers. For a discrete example, “the reported count is at least eight” contains eight, nine, ten, and so on. Its probability is the sum of those answers’ probabilities.</p>
<p>Let \(p_D(y)=\Pr[M(D)=y]\). If every answer satisfies \(p_D(y)\le e^\varepsilon p_{D'}(y)\), adding these inequalities gives</p>
\[\begin{aligned}
P_D(S)&=\sum_{y\in S}p_D(y)\\
&\le e^\varepsilon\sum_{y\in S}p_{D'}(y)\\
&=e^\varepsilon P_{D'}(S).
\end{aligned}\]
<p>The same multiplier applies to every term. Conversely, the DP definition includes events containing just one answer. <strong>For discrete outputs, checking every individual answer is enough.</strong></p>
<p>Continuous noise can take any real value. An exact value then has probability zero; probabilities come from <strong>areas under a density curve</strong>. Writing that area with an integral gives</p>
\[P_D(S)=\int_S p_D(y)\,dy.\]
<p>If one density is at most \(e^\varepsilon\) times the other at every point, its area over any event obeys the same bound. This is why the coming noise proofs compare density heights. A height itself is not a probability.</p>
''', ('L p. 5',), ('probability mass', 'event sums', 'continuous density', 'integration of inequalities'), [
    {'claim':'Pointwise discrete bounds imply the all-event bound.', 'justification':'Sum the inequalities over answers in the event and pull out the same positive constant.'},
    {'claim':'A pointwise density bound is sufficient for event privacy.', 'justification':'Integrating the bound over the same region compares the two areas, which are the event probabilities.'},
], requires=('the-universal-bound',))

card('postprocessing-proof', 'You can reuse a private answer', 'Tools for proving privacy', r'''<p><strong>Rounding a private answer does not use up more privacy.</strong> It reads the published number, without looking at anyone’s record again.</p>
<section class="statement"><h2>Theorem 1 · Post-processing</h2><p>If \(M\) is \(\varepsilon\)-DP, then \(g(M(D))\) is also \(\varepsilon\)-DP when \(g\) uses only that answer, fixed public information, and independent random choices.</p></section>
<p>Why? Fix a deterministic rule \(g\). For a final event \(S\), let \(T\) contain all original answers that \(g\) sends into \(S\). For example, rounding to five collects all numbers that round to five. Thus</p>
\[\begin{gathered}
\Pr[g(M(D))\in S]=P_D(T)\\
\le e^\varepsilon P_{D'}(T)\\
=e^\varepsilon\Pr[g(M(D'))\in S].
\end{gathered}\]
<p>If \(g\) randomizes, first fix its random choices, apply this argument, then average the resulting inequalities. Those choices have the same probabilities on both databases.</p>
<p><strong>HW8 Q1(iii)</strong> instead averages private output \(z\) with raw mean \(\overline x\). Taking the valid private algorithm \(z=0\) produces \(\overline x/2\), which is deterministic and nonconstant, so it fails DP. The mistake is returning to the raw data.</p>
''', ('L p. 5', 'W8 Q1(iii)'), ('post-processing', 'event before transformation', 'randomized function', 'data access boundary'), [
    {'claim':'Deterministic transformations preserve the privacy factor.', 'justification':'The final event corresponds exactly to the preimage T, to which the original mechanism’s event guarantee applies.'},
    {'claim':'Independent randomized transformations preserve the factor.', 'justification':'Fix each random choice, use the deterministic argument, then average the resulting inequalities with identical choice distributions.'},
    {'claim':'Mixing the private result with the raw mean need not preserve privacy.', 'justification':'A constant initial mechanism is private but the resulting mean/2 varies deterministically with a neighbor, giving the earlier impossible-event witness.'},
], requires=('from-points-to-events', 'determinism-and-support'), boxes=('thm-postprocessing',))

card('composition-proof', 'New questions add privacy costs', 'Tools for proving privacy', r'''<p>A saved private answer can be reused freely. <strong>Asking the records a new question generally adds a privacy cost.</strong> The new question may depend on the earlier answer; this is called adaptive choice.</p>
<section class="statement"><h2>Theorem 2 · Basic composition</h2><p>If answer \(i\) is produced by an \(\varepsilon_i\)-DP algorithm for every fixed sequence of earlier answers, the complete sequence is \((\sum_i\varepsilon_i)\)-DP.</p></section>
<p>For two answers, the chance of seeing both is the chance of the first, multiplied by the chance of the second given the first:</p>
\[\begin{gathered}p_D(y_1,y_2)\\=p_D(y_1)p_D(y_2\mid y_1).\end{gathered}\]
<p>Here \(p_D\) denotes answer probabilities, and the bar means “given”. Compare this same pair on neighbors. The first factor can increase by at most \(e^{\varepsilon_1}\). After fixing \(y_1\), the second can increase by at most \(e^{\varepsilon_2}\). Therefore</p>
\[\begin{gathered}p_D(y_1,y_2)\\\le e^{\varepsilon_1+\varepsilon_2}p_{D'}(y_1,y_2).\end{gathered}\]
<p>We used \(e^a e^b=e^{a+b}\). Adding over pairs proves the event bound; each further answer adds another factor. Impossible histories contribute zero probability. For continuous answers, densities and areas give the same argument.</p>
''', ('L pp. 5–6',), ('history and transcript', 'conditional probability chain rule', 'adaptive composition'), [
    {'claim':'Two privacy budgets add.', 'justification':'Factor the joint probability, apply each bound at the same history, multiply the factors, and sum over complete transcript events.'},
    {'claim':'Adaptive questions are covered under the stated premise.', 'justification':'The next mechanism must satisfy its guarantee after any fixed previously observed answer; the proof compares exactly that same history on both neighboring databases.'},
], requires=('postprocessing-proof', 'uncertain-other-records'), boxes=('thm-composition',))

card('why-conditional-guarantees-matter', 'Two harmless-looking answers can reveal a bit', 'Tools for proving privacy', r'''<p>Why must composition check the second answer <em>after fixing the first</em>? Consider a private bit \(x\). Choose \(R=0\) or \(R=1\), each with probability \(1/2\), and publish \(Y_1=R\).</p>
<p>Next publish \(Y_2=R\oplus x\). The operation \(\oplus\), called exclusive-or, gives zero for equal bits and one for different bits. So the second answer repeats \(R\) when \(x=0\), and flips it when \(x=1\).</p>
<table class="dp-table"><thead><tr><th>Secret</th><th>Possible pairs, equally likely</th></tr></thead><tbody><tr><th>\(x=0\)</th><td>\((0,0)\) or \((1,1)\)</td></tr><tr><th>\(x=1\)</th><td>\((0,1)\) or \((1,0)\)</td></tr></tbody></table>
<p>Either answer alone is equally likely to be zero or one, whatever \(x\) is. Each alone is \(0\)-DP. <strong>Together, they reveal \(x\) exactly:</strong> equal answers mean zero; different answers mean one.</p>
<p>Once \(Y_1\) is known, \(R\) is known too. Then \(Y_2\) exposes the secret, so it does not meet the theorem’s conditional requirement.</p>
<p>Repeating a saved private answer twice is different: it only copies information already published. That remains post-processing.</p>
''', ('L pp. 5–6 · teaching counterexample to an omitted premise',), ('exclusive-or', 'shared random values', 'individual versus joint observations', 'conditional guarantee'), [
    {'claim':'The individual answers are0-DP but their pair is not.', 'justification':'The table gives equal individual bit distributions and a pair event with probabilities1 versus0.'},
    {'claim':'The example violates the composition premise.', 'justification':'Fixing the first answer fixes R, after which the second answer changes deterministically with the private bit.'},
], requires=('composition-proof',))

card('encryption-and-statistical-privacy', 'Encryption and DP ask different questions', 'Tools for proving privacy', r'''<p><strong>HW8 Q1(i)</strong> hides a binary database with a fresh random mask \(\mathbf R\), chosen equally from all \(2^n\) strings of \(n\) bits. It publishes \(D\oplus\mathbf R\), applying exclusive-or at each position.</p>
<p>For any proposed output \(\mathbf y\), exactly one mask produces it: \(\mathbf R=D\oplus\mathbf y\). Since every mask has the same chance,</p>
\[\Pr[D\oplus\mathbf R=\mathbf y]=2^{-n}.\]
<p><strong>The output probabilities do not depend on the database.</strong> This one-time-pad release is therefore \(0\)-DP, and also \(1\)-DP. The mask must remain secret.</p>
<p><strong>HW8 Q1(ii)</strong> instead uses encryption with a fixed key, such as a secure use of AES. Its protection concerns attackers with limited computing time. DP places no such limit.</p>
<p>Consider the set of ciphertexts that decrypt to \(D\) under that key. Correct decryption means this event has probability one when encrypting \(D\), and zero when encrypting a different neighbor \(D'\). It violates DP even if finding the key or recognizing the event is computationally infeasible.</p>
<p>Encryption can therefore provide its intended protection without satisfying DP.</p>
''', ('W8 Q1(i,ii)', 'L p. 4'), ('one-time pad', 'fixed-key encryption', 'computational versus statistical guarantees'), [
    {'claim':'Fresh unreleased uniform-pad encryption is0-DP.', 'justification':'Each target encrypted string corresponds to exactly one of the2^n equally likely masks for every input.'},
    {'claim':'Correct fixed-key encryption fails pure DP.', 'justification':'Ciphertexts decrypting to the first database form an event with probability1 on that input and0 on a different neighbor, irrespective of efficient recognizability.'},
], requires=('why-conditional-guarantees-matter', 'the-universal-bound'))

card('group-privacy-proof', 'What if several people change their records?', 'Tools for proving privacy', r'''<p>DP starts with one changed record. To compare surveys differing in \(r\) records, replace those records one at a time:</p>
\[D_0\sim D_1\sim\cdots\sim D_r.\]
<p>Here \(D_0=D\) is the starting survey and \(D_r=D'\) is the final one. Each step allows a factor \(e^\varepsilon\). For example,</p>
\[\begin{aligned}
P_{D_0}(S)&\le e^\varepsilon P_{D_1}(S)\\
&\le e^{2\varepsilon}P_{D_2}(S).
\end{aligned}\]
<p>Substituting the next inequality adds another factor. After \(r\) replacements we obtain:</p>
<section class="statement"><h2>Theorem 3 · Group privacy</h2><p>If \(M\) is \(\varepsilon\)-DP and \(D,D'\) differ in at most \(r\) rows,</p>
\[P_D(S)\le e^{r\varepsilon}P_{D'}(S)\]
<p>for every event \(S\).</p></section>
<p><strong>Protection weakens as more people change their records.</strong> Here we run one algorithm on different databases. Composition instead concerns several releases about the same database.</p>
<p>When \(\varepsilon=0\), exchanging \(D,D'\) forces equality in both directions. The output probabilities must then be identical on every database, although the answer itself may still be random.</p>
''', ('L p. 6',), ('neighboring chain', 'group privacy', 'zero-DP output distribution'), [
    {'claim':'The group multiplier is exp(r epsilon).', 'justification':'Replace r records successively and substitute each next event bound into the preceding inequality.'},
    {'claim':'Zero-DP makes the output distribution input-independent.', 'justification':'At epsilon0 the group inequality and its reverse imply equality for every event on every connected input pair.'},
], requires=('composition-proof',), boxes=('thm-group',))

card('privacy-and-accuracy-cannot-be-arbitrary', 'Perfect accuracy and very strong privacy conflict', 'Tools for proving privacy', r'''<p>Suppose we want the fraction of yes answers, \(p(D)=c(D)/n\). Compare a survey \(D_0\) containing only zeros with a survey \(D_1\) containing only ones. Their true fractions are zero and one.</p>
<p>Require an estimate within \(1/4\) of the truth with probability at least \(3/4\), on every database. Then answers in \(S=[-1/4,1/4]\) occur with probability at least \(3/4\) on \(D_0\).</p>
<p>Those same answers are far from one, so they are errors on \(D_1\). Their probability there is at most \(1/4\). The surveys differ in \(n\) rows, so group privacy requires</p>
\[\frac34\le e^{n\varepsilon}\frac14.\]
<p>Multiply by four to get \(3\le e^{n\varepsilon}\). Taking the increasing logarithm gives \(\ln3\le n\varepsilon\), and dividing by \(n>0\) gives</p>
\[\varepsilon\ge\frac{\ln3}{n}.\]
<p><strong>Below this privacy parameter, the stated accuracy cannot hold on both surveys.</strong> This is a necessary bound, not a construction. We next build an algorithm and calculate the accuracy it actually provides.</p>
''', ('L pp. 4,6 · teaching accuracy argument',), ('success and failure events', 'privacy–accuracy lower bound', 'necessary condition'), [
    {'claim':'The same event has probability at least3/4 on one database and at most1/4 on the other.', 'justification':'It is exactly a success interval for mean0 and lies entirely outside the permitted error around mean1.'},
    {'claim':'The accuracy requirement needs epsilon≥ln3/n.', 'justification':'Apply group privacy for n replacements, multiply by4, take the increasing logarithm, and divide by n.'},
], requires=('group-privacy-proof',))

card('sensitivity-as-a-worst-case-change', 'How far can one person move the answer?', 'Construct a private release', r'''<p>We will publish the true answer plus a random error, called <strong>noise</strong>. To choose its size, first ask how much one changed record can move the true answer.</p>
<p>This largest possible movement is the query’s <strong>sensitivity</strong>. For a query \(f\) returning one number,</p>
\[\begin{gathered}\Delta_1(f)\\=\sup_{D\sim D'}|f(D)-f(D')|.\end{gathered}\]
<p>Absolute value measures distance without a sign. The supremum means the smallest bound that works for all neighboring pairs; when attained, it is simply a maximum.</p>
<p>For a yes-count \(c(D)\), only the replaced answer at position \(j\) survives subtraction:</p>
\[c(D)-c(D')=x_j-x_j'.\]
<p>Each answer is zero or one, so the change is at most one. Replacing zero with one achieves it. Thus \(\Delta_1(c)=1\).</p>
<p>The fraction divides the count by \(n\). Its sensitivity is therefore \(1/n\): with 100 students, one person moves it by at most \(0.01\); with 1,000, by \(0.001\).</p>
<p><strong>A larger survey makes each person’s influence on the fraction smaller.</strong> That will let us add less noise to the fraction while maintaining the same privacy.</p>
''', ('L p. 7',), ('noise', 'scalar global sensitivity', 'maximum change', 'attaining example'), [
    {'claim':'Bit-count sensitivity equals1.', 'justification':'Cancel the unchanged rows, bound the absolute difference between two bits by1, and attain it by changing0 to1.'},
    {'claim':'Fraction sensitivity equals1/n.', 'justification':'Both inputs have the same size, so their count difference and its attaining example are scaled by1/n.'},
], requires=('privacy-and-accuracy-cannot-be-arbitrary',))

card('histogram-change', 'One replacement can move two category counts', 'Construct a private release', r'''<p>A histogram counts records in each category. Write \(\mathbf h(D)=(4,3,3)\) for three category counts. Bold notation indicates a <strong>vector</strong>: a list of numbers.</p>
<p>Move one record from category \(a\) to category \(b\). The changes are \((-1,1,0)\). Two counts changed. Add their absolute movements: \(|-1|+|1|+|0|=2\).</p>
''' + histogram_lab() + r'''
<section class="statement"><h2>Definition 3 · One-norm sensitivity</h2><p>The one-norm adds a vector’s absolute entries:</p>
\[\|\mathbf v\|_1=\sum_{j=1}^k|v_j|.\]
<p>For a query \(\mathbf f:\mathcal X^n\to\mathbb R^k\) returning \(k\) numbers,</p>
\[\begin{gathered}\Delta_1(\mathbf f)\\=\sup_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_1.\end{gathered}\]</section>
<p>A replacement moves at most two counts by one each. With two or more possible categories, <strong>sensitivity is two</strong>, answering endterm Q2(a). Dividing counts by \(n\) makes it \(2/n\).</p>
''', ('L p. 7', 'E Q2(a)'), ('histogram', 'vector and coordinates', 'l1 norm', 'vector sensitivity'), [
    {'claim':'Histogram sensitivity is2.', 'justification':'Every replacement changes at most two bins by one; a cross-category replacement attains the sum of absolute changes2.'},
    {'claim':'The vector sensitivity definition measures total absolute change.', 'justification':'Apply the l1 sum to the coordinate differences and maximize over allowed neighboring replacements.'},
], requires=('sensitivity-as-a-worst-case-change',), boxes=('def-sensitivity',))

card('query-and-domain-both-matter', 'An average can be much less sensitive than a median', 'Construct a private release', r'''<p><strong>HW7 Q4(a,b)</strong> compares sensitivity with <strong>range diameter</strong>, the largest distance between any two answers, even if many records change.</p>
<p>In part (a), each record \(\mathbf x_i\) has one-norm at most one. The query averages the vectors: \(\mathbf f(D)=\frac1n\sum_i\mathbf x_i\). Replacing row \(j\) changes the mean by \((\mathbf x_j-\mathbf x_j')/n\). Since \(|a-b|\le|a|+|b|\) in each coordinate,</p>
\[\begin{gathered}\|\mathbf f(D)-\mathbf f(D')\|_1\\\le\frac{\|\mathbf x_j\|_1+\|\mathbf x_j'\|_1}{n}\le\frac2n.\end{gathered}\]
<p>Replacing \((1,0,\ldots)\) with \((-1,0,\ldots)\) reaches \(2/n\). Also, the mean’s one-norm is at most the average of the records’ norms, hence at most one. Any two means are at most two apart. Databases made entirely of those opposite records reach diameter two.</p>
<p>In part (b), the median is the middle of \(n=2r+1\) sorted numbers in \([0,1]\). Start with \(r+1\) zeros and \(r\) ones: the median is zero. Change one zero to one: the median becomes one.</p>
<p><strong>One person can move the median across its entire range.</strong> Both its sensitivity and diameter are one.</p>
''', ('W7 Q4(a,b)',), ('vector mean', 'triangle inequality', 'range diameter', 'median sensitivity'), [
    {'claim':'The bounded vector mean has sensitivity2/n and diameter2.', 'justification':'The coordinate triangle inequality bounds a replacement by2/n and any mean norm by1; opposite unit vectors attain both corresponding bounds.'},
    {'claim':'Median sensitivity and diameter are1.', 'justification':'A one-record majority change switches the median from0 to1, while every possible median remains in[0,1].'},
], requires=('histogram-change',))

card('decision-distance-and-paths', 'A small neighboring change can hide a large overall range', 'Construct a private release', r'''<p>In <strong>HW7 Q4(c)</strong>, a nonconstant deterministic rule \(A(D)\) allocates parliamentary seats from residence records. Let \(f(D)\) be the fewest residence changes needed to alter the allocation.</p>
<p>If neighbors \(D,D'\) already have different allocations, both distances are one. Otherwise, start from \(D'\), change one row to reach \(D\), then follow a shortest route to a different allocation. This gives \(f(D')\le1+f(D)\). Reversing their roles gives</p>
\[|f(D)-f(D')|\le1.\]
<p>Yet distances range from one to \(n\). For example, award all seats to Zurich if anyone lives there; otherwise to Geneva. All-Zurich data need \(n\) changes, while all-Geneva data need one. The diameter reaches \(n-1\), though other rules may give less.</p>
<p><strong>Sensitivity measures one replacement; diameter allows all records to change.</strong></p>
<p>Part (d) asks for a graph’s shortest path between two fixed vertices. A path follows edges, and its length counts them. Return \(\infty\) if no path exists. Replacing an edge on their only connecting path with an irrelevant edge changes a finite answer to \(\infty\). Both sensitivity and diameter are then unbounded.</p>
''', ('W7 Q4(c,d)',), ('distance to decision change', 'neighbor path argument', 'range diameter bound', 'unbounded graph query'), [
    {'claim':'Distance to a changed allocation has sensitivity at most1.', 'justification':'Neighbors with different allocations both have distance1; neighbors with the same allocation have distances to the same target set that differ by at most the one extra replacement.'},
    {'claim':'Its range diameter is at most n−1 and the bound can be attained.', 'justification':'Distances lie between1 and n; the stated nonconstant Zurich rule produces both endpoints.'},
    {'claim':'The shortest-path query has no finite sensitivity bound.', 'justification':'A replacement can remove the only connecting edge and change a finite path length to infinity.'},
], requires=('query-and-domain-both-matter',))

card('laplace-distribution', 'Noise that usually stays near zero', 'Construct a private release', r'''<p><strong>Laplace noise</strong> favors small errors while keeping every real error possible. Thus neighboring true answers can produce overlapping releases.</p>
<section class="statement"><h2>Definition 4 · Laplace distribution</h2><p>Writing \(Z\sim\operatorname{Lap}(\mu,b)\) means “draw \(Z\) from a Laplace distribution”. Its center is \(\mu\in\mathbb R\), its scale is \(b>0\), and its density at value \(z\) is</p>
\[p_Z(z)=\frac1{2b}e^{-|z-\mu|/b}.\]</section>
<p>The distance \(|z-\mu|\) controls how quickly the curve falls. Increasing \(b\) makes it wider: large errors become more likely. The factor \(1/(2b)\) keeps the total area equal to one.</p>
''' + laplace_lab() + r'''
<p>The probability-weighted average, or <strong>expectation</strong>, is \(\mathbb E[Z]=\mu\). The <strong>variance</strong> averages the squared distance from that mean and equals \(2b^2\). Doubling \(b\) therefore quadruples the variance.</p>
<p>For a private count, we center the noise at zero.</p>
''', ('L pp. 7–8',), ('Laplace density', 'sample versus possible value', 'expectation', 'variance and scale'), [
    {'claim':'The curve is symmetric and positive at every finite value.', 'justification':'Its density depends only on absolute distance, and both its exponential and positive normalizer are positive.'},
    {'claim':'Doubling scale quadruples variance.', 'justification':'Substitution of2b into the supplied identity2b² gives8b², four times the original variance.'},
], requires=('from-points-to-events', 'histogram-change'), boxes=('def-laplace',))

card('laplace-mechanism', 'Set noise from sensitivity and privacy', 'Construct a private release', r'''<p><strong>More sensitivity needs more noise; stronger privacy also needs more noise.</strong> Both requirements appear in the scale</p>
\[b=\frac{\Delta_1}{\varepsilon}.\]
<p>Here \(\Delta_1>0\) is a finite sensitivity and \(\varepsilon>0\) is the requested privacy parameter.</p>
<section class="statement"><h2>Definition 5 · Laplace mechanism</h2><p>For a query returning \(k\) numbers, draw independent noises \(Y_j\sim\operatorname{Lap}(0,\Delta_1/\varepsilon)\), and release</p>
\[\begin{gathered}M(D)=\mathbf f(D)+\mathbf Y,\\\mathbf Y=(Y_1,\ldots,Y_k).\end{gathered}\]
<p>Each answer receives its own noise. Independence means knowing the other noise values does not change the probabilities for this one.</p></section>
<p>A yes-count has sensitivity one, so it uses scale \(1/\varepsilon\). A fraction uses \(1/(\varepsilon n)\). A count histogram uses \(2/\varepsilon\) for every category, giving the constant \(C=2\) in endterm Q2(a).</p>
<p>Adding the true answer moves the noise curve’s center. We still need to prove that moving it by one record’s influence changes densities by at most \(e^\varepsilon\).</p>
<p>If sensitivity is zero, every neighboring answer already agrees. Replacing rows one by one shows the query is constant, so its exact answer is private without noise.</p>
''', ('L pp. 7–9', 'E Q2(a)'), ('Laplace mechanism', 'independent coordinate noise', 'calibration', 'noise versus output distribution'), [
    {'claim':'The specified count, fraction and histogram scales follow from their sensitivities.', 'justification':'Substitute1,1/n,2 into the common positive calibration Delta1/epsilon.'},
    {'claim':'Zero sensitivity allows exact private release.', 'justification':'Agreement on neighbors propagates along row replacements, making the query constant on the fixed-size domain.'},
], requires=('laplace-distribution', 'histogram-change'), boxes=('def-mechanism',))

card('scalar-laplace-proof', 'Why shifting Laplace noise preserves privacy', 'Construct a private release', r'''<p>Compare neighboring true counts \(a=f(D)\) and \(a'=f(D')\). To publish the same answer \(y\), the noises must be \(y-a\) and \(y-a'\). The first output’s density is</p>
\[p_D(y)=\frac1{2b}e^{-|y-a|/b}.\]
<p>Divide by the second density. The common factor cancels; dividing exponentials subtracts their exponents:</p>
\[\frac{p_D(y)}{p_{D'}(y)}=e^{(|y-a'|-|y-a|)/b}.\]
<p>The distance from \(y\) to \(a'\) is at most the distance to \(a\), plus the distance from \(a\) to \(a'\). Thus</p>
\[\begin{gathered}|y-a'|-|y-a|\\\le|a-a'|\le\Delta_1.\end{gathered}\]
<p>Substituting gives a ratio at most \(e^{\Delta_1/b}=e^\varepsilon\), because \(b=\Delta_1/\varepsilon\).</p>
''' + likelihood_lab() + r'''
<p><strong>No output favors one neighbor by more than the allowed factor.</strong> The argument holds for every \(y\) and neighboring pair. Adding density areas over an event gives the DP probability bound.</p>
''', ('L pp. 8–9',), ('shifted densities', 'exponent subtraction', 'triangle inequality', 'scalar privacy proof'), [
    {'claim':'At this output, the density ratio is the exponential of the difference of distances divided by b.', 'justification':'Write the shifted densities, cancel their equal normalizers, and subtract the exponents upon division.'},
    {'claim':'The ratio is at most exp(epsilon).', 'justification':'Use y−a′=(y−a)+(a−a′), the absolute-value triangle inequality, sensitivity, and b=Delta1/epsilon; integrate the universal pointwise inequality for event privacy.'},
], requires=('laplace-mechanism',))

card('vector-laplace-proof', 'Why a whole histogram uses one privacy budget', 'Construct a private release', r'''<p>A histogram publishes many counts together. <strong>We must protect their combined release.</strong> Let \(\mathbf a=\mathbf f(D)\) and \(\mathbf a'=\mathbf f(D')\) be the true answer vectors.</p>
<p>Because the noises are independent, the density of an output \(\mathbf y\) is the product of its coordinate densities. Here \(p_{D,j}(y_j)\) is the density for coordinate \(j\), and \(\prod\) means multiply:</p>
\[\frac{p_D(\mathbf y)}{p_{D'}(\mathbf y)}
=\prod_{j=1}^k\frac{p_{D,j}(y_j)}{p_{D',j}(y_j)}.\]
<p>The preceding scalar proof bounds each factor by \(e^{|a_j-a_j'|/b}\). Multiplying these exponentials adds the absolute changes:</p>
\[\begin{aligned}
\frac{p_D(\mathbf y)}{p_{D'}(\mathbf y)}
&\le e^{\sum_j|a_j-a_j'|/b}\\
&=e^{\|\mathbf a-\mathbf a'\|_1/b}\\
&\le e^{\Delta_1/b}=e^\varepsilon.
\end{aligned}\]
<p>Sensitivity already bounds the total movement across all coordinates. Integrating over an event preserves the bound.</p>
<section class="statement"><h2>Theorem 4 · Laplace privacy</h2><p>Adding independent Laplace noise of scale \(\Delta_1/\varepsilon\) to each coordinate makes the entire vector \(\varepsilon\)-DP.</p></section>
<p>We do not multiply this budget by the number of bins: their combined influence was already included in \(\Delta_1\).</p>
''', ('L pp. 8–9',), ('independent joint density', 'product notation', 'sum of coordinate changes', 'vector Laplace theorem'), [
    {'claim':'The joint density ratio factors into coordinate ratios.', 'justification':'The mechanism samples noises independently and shifts each by a fixed answer coordinate, preserving independence.'},
    {'claim':'One vector sensitivity budget controls the whole release.', 'justification':'The scalar exponents add to the l1 change, which is at most Delta1, producing exponent Delta1/b=epsilon.'},
], requires=('scalar-laplace-proof',), boxes=('thm-laplace',))

card('disjoint-blocks-share-a-budget', 'Separate groups can share a privacy budget', 'Use the privacy theorem', r'''<p>Suppose we split students into two fixed groups. <strong>Changing one student affects only one group’s answer.</strong> This can avoid adding the two privacy costs.</p>
<p>In <strong>HW8 Q1(v)</strong>, the split is after position \(\lfloor n/2\rfloor\), meaning round \(n/2\) down. Add independent \(\operatorname{Lap}(0,1)\) noise to each group’s yes-count, giving \(V_0,V_1\). Each count has sensitivity at most one, so each release is \(1\)-DP.</p>
<p>If the changed record is in group zero, group one’s density \(p_1\) is unchanged. Independence lets us write the pair’s density as a product, then cancel that unchanged factor:</p>
\[\begin{gathered}
\frac{p_D(v_0,v_1)}{p_{D'}(v_0,v_1)}\\
=\frac{p_{D,0}(v_0)p_1(v_1)}{p_{D',0}(v_0)p_1(v_1)}\le e.
\end{gathered}\]
<p>The same argument applies when the change is in group one. The pair is \(1\)-DP, and publishing \(V_0+V_1\) is post-processing.</p>
<p>More generally, fixed disjoint groups with budgets \(\varepsilon_j\) need total budget \(\max_j\varepsilon_j\). This is <strong>parallel composition</strong>. Separate random draws alone are insufficient: repeated questions about the same students generally add their costs.</p>
''', ('W8 Q1(v)',), ('fixed disjoint partition', 'parallel composition', 'unchanged-factor cancellation'), [
    {'claim':'The two-block noisy sum is1-DP.', 'justification':'Only one block changes under replacement; the unchanged positive Laplace density cancels from the joint ratio, leaving one factor at most e. Summation is post-processing.'},
    {'claim':'The relevant general budget is the maximum over fixed disjoint blocks.', 'justification':'A replaced row contributes to just one block, whose bound is no larger than the maximum budget.'},
], requires=('vector-laplace-proof', 'composition-proof', 'postprocessing-proof'))

card('clipping-is-not-positive-noise', 'Fix a negative count after adding noise', 'Use the privacy theorem', r'''<p>Noise can make a reported count negative. <strong>Clipping the final answer to zero is safe; making the noise positive is not.</strong></p>
<p><strong>Endterm Q1(d)</strong> proposes \(f(D)+|Z|\), with \(Z\sim\operatorname{Lap}(0,1/\varepsilon)\). Compare true counts zero and one. An output in \([0,1)\) is possible from zero but impossible from one. That positive-versus-zero probability violates pure DP.</p>
<p>Instead, first compute the private answer \(Y=f(D)+Z\), then publish \(\max\{0,Y\}\). This reads only \(Y\), so post-processing applies. For a true nonnegative count, replacing a negative estimate by zero even reduces its error: the distance falls from \(f(D)-Y\) to \(f(D)\).</p>
<p><strong>HW8 Q1(vi)</strong> exposes a similar problem with uniform noise on \([-1,1]\). A true fraction of one can never produce a negative answer. Its neighbor with fraction \(1-1/n\) can, when the noise lies in \([-1,-1+1/n)\).</p>
<p>That interval has width \(1/n\) within a uniform interval of width two, so its probability is \(1/(2n)>0\). Again, one observation rules out a neighbor completely.</p>
''', ('E Q1(d)', 'W8 Q1(vi)', 'L p. 5'), ('post-processing boundary', 'impossible-event counterexample', 'clipping', 'finite-support noise'), [
    {'claim':'Positive Laplace noise and bounded uniform noise fail pure DP.', 'justification':'Each has a neighboring pair and an output interval possible under only one input; for uniform noise the constant density1/2 times interval width1/n explicitly gives the positive probability1/(2n).'},
    {'claim':'Clipping the saved noisy count preserves privacy and does not increase error.', 'justification':'It is a function only of the private release; checking negative and nonnegative Y proves the separate absolute-error comparison.'},
], requires=('vector-laplace-proof', 'postprocessing-proof'))

card('laplace-accuracy', 'How large will the error usually be?', 'Accuracy of private answers', r'''<p>For release \(f(D)+Z\), the error is the noise \(Z\). We now ask how often its size exceeds a chosen tolerance \(t\).</p>
<section class="statement"><h2>Laplace tail bound</h2><p>For \(Z\sim\operatorname{Lap}(0,b)\) and \(t\ge0\), the distribution satisfies</p>
\[\Pr[|Z|\ge t]=e^{-t/b}.\]
<p>This is the probability of falling in either far end, or tail, of the noise distribution.</p></section>
<p>Allow an inaccurate answer with probability at most \(\beta\in(0,1)\). Set \(e^{-t/b}=\beta\). Taking logarithms gives \(-t/b=\ln\beta\), hence \(t=b\ln(1/\beta)\).</p>
<p>For a survey fraction, \(b=1/(\varepsilon n)\). Its error is therefore at most</p>
\[\alpha=\frac{\ln(1/\beta)}{\varepsilon n}\]
<p>with probability at least \(1-\beta\). <strong>Privacy uses \(\varepsilon\); accuracy uses tolerance \(\alpha\) and failure chance \(\beta\).</strong></p>
''' + accuracy_lab() + r'''
<p>With the same count-noise, a larger survey has a smaller fraction error. Choosing \(\beta=1/n\) makes the success probability approach one and gives tolerance \(\ln n/(\varepsilon n)\).</p>
''', ('L pp. 9–10',), ('tail probability', 'accuracy failure allowance', 'error radius', 'high-probability meaning'), [
    {'claim':'The fraction radius is ln(1/beta)/(epsilon n).', 'justification':'Solve the supplied tail equation for t, then substitute the fraction mechanism’s scale1/(epsilon n).'},
    {'claim':'The beta=1/n choice yields high probability as n grows.', 'justification':'The failure probability1/n tends to0 and substitution gives logarithmic radius ln(n)/(epsilon n).'},
], requires=('vector-laplace-proof',), boxes=('laplace-tail',))

card('many-queries-one-budget', 'Keep several answers accurate at once', 'Accuracy of private answers', r'''<p>Suppose we answer \(k\) yes/no questions. A <strong>predicate</strong> \(\phi_j\) returns one when a record meets condition \(j\), and zero otherwise. The fraction meeting it is</p>
\[f_j(D)=\frac1n\sum_{i=1}^n\phi_j(x_i).\]
<p>One replacement can move each answer by at most \(1/n\). Adding across \(k\) answers bounds sensitivity by \(k/n\). Thus independent Laplace noises with scale \(b=k/(\varepsilon n)\) give total privacy \(\varepsilon\).</p>
<p>How do we make <em>all</em> answers accurate? Give each one failure allowance \(\beta/k\). The Laplace tail then gives tolerance \(t=b\ln(k/\beta)\).</p>
<p>The <strong>union bound</strong> says the probability that any answer fails is at most the sum of their failure probabilities:</p>
\[\Pr[\text{any failure}]\le k\frac\beta k=\beta.\]
<p>It may count the same outcome several times, so it remains an upper bound even without independence. Every answer is within \(k\ln(k/\beta)/(\varepsilon n)\) with probability at least \(1-\beta\).</p>
<p>Equivalently, give each question budget \(\varepsilon/k\). This also permits later questions to depend on earlier private answers, provided each fixed earlier sequence still gives sensitivity at most \(1/n\).</p>
''', ('L pp. 9–10', 'E Q2(c.5)'), ('predicate query', 'vector sensitivity upper bound', 'union bound', 'adaptive query budgets'), [
    {'claim':'Scale k/(epsilon n) suffices for k fraction queries.', 'justification':'Each coordinate changes by at most1/n; summing gives sensitivity at most k/n, which the Laplace theorem calibrates.'},
    {'claim':'The stated common radius controls all answers.', 'justification':'Its per-coordinate tail is beta/k; the union bound sums k failures to at most beta.'},
], requires=('laplace-accuracy', 'composition-proof'))

card('private-cluster-counts', 'Private clustering: count everyone’s group', 'Apply sensitivity and composition', r'''<p><strong>HW8 Q4</strong> studies \(k\)-means clustering. Each record \(\mathbf x_i\) joins its nearest center, then each center moves to its group’s average. Distance is measured by the sum of squared coordinate differences, with a fixed rule for ties.</p>
<p>First hold the centers fixed. Let \(S_j\) contain the records assigned to center \(j\); \(|S_j|\) is that group’s size. We want all \(k\) counts with privacy budget \(\varepsilon_1\).</p>
<p>Part (a) treats them separately. Each count has sensitivity at most one. Giving each budget \(\varepsilon_1/k\) needs noise scale \(k/\varepsilon_1\). The preceding union-bound calculation gives simultaneous error tolerance</p>
\[\alpha_a=\frac{k}{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>Part (b) uses a better observation: <strong>one replacement changes at most two group counts</strong>, one down and one up. Unchanged records keep their groups because the centers are fixed.</p>
<p>The count vector’s sensitivity is therefore at most two. We can use scale \(2/\varepsilon_1\), giving</p>
\[\alpha_b=\frac2{\varepsilon_1}\ln\frac{k}{\beta}.\]
<p>Set \(\beta=1/n\) for success approaching one. The homework’s \(\widetilde O\) notation hides constants and logarithmic factors in these formulas.</p>
''', ('W8 Q4(a,b)',), ('k-means assignments', 'fixed-history cluster counts', 'coordinate versus joint sensitivity', 'explicit accuracy radii'), [
    {'claim':'Splitting the budget across k counts gives scale k/epsilon1.', 'justification':'Each count has sensitivity1, gets budget epsilon1/k, and basic composition totals epsilon1.'},
    {'claim':'Joint analysis improves the scale to2/epsilon1.', 'justification':'At fixed centers a replacement changes at most two counts by one; vector sensitivity is at most2, and the same union-bound calculation gives its error radius.'},
], requires=('many-queries-one-budget', 'histogram-change'))

card('private-cluster-updates', 'Private clustering: move the centers', 'Apply sensitivity and composition', r'''<p>To find a group’s average, we also need the sum of its records. <strong>HW8 Q4(c)</strong> asks for private sums \(\mathbf s_j=\sum_{i\in S_j}\mathbf x_i\), using budget \(\varepsilon_2\). Every record satisfies \(\|\mathbf x_i\|_1\le1\).</p>
<p>Combine the \(k\) sums, each with \(d\) coordinates, into one vector of \(kd\) numbers. If a replacement moves groups, it removes \(\mathbf x\) from one sum and adds \(\mathbf x'\) to another. The total movement is at most</p>
\[\|\mathbf x\|_1+\|\mathbf x'\|_1\le2.\]
<p>If it stays in one group, \(\|\mathbf x-\mathbf x'\|_1\le2\) gives the same bound. Add independent Laplace noise with scale \(2/\varepsilon_2\) to every sum coordinate.</p>
<p>For part (d), start with centers chosen independently of the records. At each iteration, publish private counts and sums. Divide the noisy sums by noisy counts, replacing denominators below one by one. <strong>These center updates use only private answers</strong>, so they are post-processing.</p>
<p>Once earlier private answers are fixed, the current centers are fixed too. Each new iteration costs \(\varepsilon_1+\varepsilon_2\). Across \(T\) iterations, composition gives</p>
\[\varepsilon_{\mathrm{total}}=T(\varepsilon_1+\varepsilon_2).\]
''', ('W8 Q4(c,d)',), ('cluster vector sums', 'sum sensitivity', 'private center post-processing', 'adaptive repeated updates'), [
    {'claim':'The joint cluster-sum sensitivity is at most2.', 'justification':'A replacement either removes and adds two vectors of norm at most1 in different blocks, or changes one block by their difference, bounded by the triangle inequality.'},
    {'claim':'T private iterations have budget T(epsilon1+epsilon2).', 'justification':'Initialization is independent of the records. Fixing it and past private releases fixes the centers; counts and sums then compose within an iteration, center updates use only these releases, and adaptive composition adds the iteration budgets.'},
], requires=('private-cluster-counts', 'query-and-domain-both-matter', 'postprocessing-proof'))

card('saved-histogram-answers', 'Answer from one private histogram', 'Reuse a private histogram', r'''<p><strong>Endterm Q2(c)</strong> publishes one noisy histogram, then answers questions from that saved copy.</p>
<p>For \(d\) categories, let \(h_j(D)\) be category \(j\)’s count. Release \(\widetilde h_j=h_j(D)+Z_j\), using independent \(Z_j\sim\operatorname{Lap}(0,2/\varepsilon)\). Sensitivity two makes the whole histogram \(\varepsilon\)-DP.</p>
<p>A question selects categories \(A=\{j:\phi(j)=1\}\), where predicate \(\phi\) says which categories count. The true fraction and its estimate are</p>
\[\begin{gathered}p_A=\frac1n\sum_{j\in A}h_j(D),\\
\widehat p_A=\frac1n\sum_{j\in A}\widetilde h_j.\end{gathered}\]
<p>The tilde marks a noisy count; the hat marks an estimate. <strong>Using these saved counts costs no further privacy</strong>, by post-processing. This proves Q2(c.1).</p>
<p>For Q2(c.2), subtract the true fraction:</p>
\[\widehat p_A-p_A=\frac1n\sum_{j\in A}Z_j.\]
<p>If \(A\) was fixed independently of the noise, each selected noise has mean zero. Expectations add, so \(\mathbb E[\widehat p_A]=p_A\). This is <strong>unbiasedness</strong>: errors cancel on average across repetitions. It does not say that any single answer is exact.</p>
''', ('E Q2(c.1–2)', 'L pp. 7–9'), ('histogram reuse', 'predicate category set', 'linearity of expectation', 'unbiasedness'), [
    {'claim':'Every saved-histogram estimate inherits epsilon-DP.', 'justification':'The histogram’s sensitivity2 calibrates the independent noises, and each estimate reads only that private release.'},
    {'claim':'A predicate fixed independently of the noise gives an unbiased estimate.', 'justification':'Subtract the true histogram sum, then take the expectation of the fixed selected sum of zero-mean noises.'},
], requires=('vector-laplace-proof', 'many-queries-one-budget', 'postprocessing-proof'))

card('sums-of-laplace-noise', 'Adding noisy bins need not add their worst errors', 'Reuse a private histogram', r'''<p>If a question selects \(m=|A|\) bins, its error is \(\frac1n\sum_{j\in A}Z_j\). <strong>Positive and negative noises can cancel.</strong> Q2(c.3) uses a bound that accounts for this.</p>
<section class="statement"><h2>Supplied theorem · Laplace sums</h2><p>For \(m\ge2\) independent scale-one noises \(U_i\sim\operatorname{Lap}(0,1)\) and \(s\ge0\), Chaudhuri–Vinterbo Lemma 3 gives</p>
\[\begin{gathered}\Pr\!\left[\sum_{i=1}^mU_i\ge s\right]\\\le4e^{-s/\sqrt m}.\end{gathered}\]
<p>We use this theorem without proving it here.</p></section>
<p>Our noises have scale \(b=2/\varepsilon\). Dividing them by \(b\) gives scale-one noises, so replace \(s\) by \(t/b\). The negative tail has the same bound by symmetry. Adding the two tails gives</p>
\[\begin{gathered}\Pr\!\left[\left|\sum_{i=1}^mZ_i\right|\ge t\right]\\\le8e^{-t/(b\sqrt m)}.\end{gathered}\]
<p>Choose \(t=b\sqrt m\ln(8/\beta)\); the right side becomes \(\beta\). Divide by \(n\) to get fraction-error tolerance</p>
\[\frac{2\sqrt m}{\varepsilon n}\ln\frac8\beta.\]
<p>For one bin, use the ordinary Laplace tail. For zero bins, the answer and error are both zero.</p>
''', ('E Q2(c.3)', 'CV Lemma 3, PDF p. 16'), ('concentration theorem', 'scaling random variables', 'two-sided tail', 'histogram-query error'), [
    {'claim':'The scaled two-sided bound follows from the supplied standard-Laplace theorem.', 'justification':'Normalize each independent noise by its common scale, substitute t/b, then add upper and symmetric lower tails.'},
    {'claim':'The displayed fraction radius has failure probability at most beta.', 'justification':'Substitute the proposed sum threshold into the bound to obtain beta exactly, then divide the noise sum and threshold by n.'},
], requires=('saved-histogram-answers', 'laplace-accuracy'))

card('many-histogram-queries', 'When is reusing a histogram more accurate?', 'Reuse a private histogram', r'''<p>For \(k\) questions fixed before seeing the noise, each selects at most \(d\) categories. In the previous bound, replace \(m\) by \(d\) and give each question failure allowance \(\beta/k\). This gives</p>
\[\alpha_{\mathrm{hist}}=\frac{2\sqrt d}{\varepsilon n}\ln\frac{8k}{\beta}.\]
<p>The union bound makes all \(k\) answers meet this tolerance with probability at least \(1-\beta\). Their errors can share noise; the union bound does not require independence.</p>
<p>By comparison, answering the questions directly with fresh Laplace noise gave</p>
\[\alpha_{\mathrm{direct}}=\frac{k}{\varepsilon n}\ln\frac{k}{\beta}.\]
<p><strong>Histogram error mainly grows with \(\sqrt d\); direct-release error mainly grows with \(k\).</strong> Ignoring constants and logarithms, as endterm Q2(c.4–5) requests, their ratio is \(\sqrt d/k\).</p>
<p>Histogram reuse therefore wins in this comparison when \(d/k^2\) tends to zero as the problem grows. This is written \(d=o(k^2)\); little-o means that the ratio vanishes.</p>
<p>Choosing \(\beta=1/n\) makes success approach one. These accuracy arguments use questions fixed independently of the noise. Privacy also allows questions chosen after the histogram is published.</p>
''', ('E Q2(c.4–5)', 'L pp. 9–10'), ('simultaneous query accuracy', 'correlated estimates', 'asymptotic comparison', 'little-o notation'), [
    {'claim':'The common histogram radius controls all k fixed queries.', 'justification':'Use a per-query failure allowance beta/k and at most d selected bins, then add the k failure probabilities.'},
    {'claim':'Ignoring logarithms and constants, the histogram bound is smaller when d=o(k²).', 'justification':'Divide the leading sqrt(d) factor by k and require this nonnegative ratio, equivalently its square d/k², to tend to zero.'},
], requires=('sums-of-laplace-noise', 'many-queries-one-budget'))

card('choosing-queries-after-the-noise', 'A private answer can still be statistically misleading', 'Reuse a private histogram', r'''<p><strong>Choosing a question after seeing the noise can create bias.</strong> It does not break post-processing privacy, but it can break our accuracy argument.</p>
<p>Suppose all records are in category one. Every other true count is zero. After seeing the noisy histogram, the analyst chooses only other categories with positive published counts:</p>
\[A=\{j\ge2:\widetilde h_j>0\}.\]
<p>The true fraction in those categories is zero. Their published counts are just their noises, so the estimate becomes</p>
\[\widehat p_A=\frac1n\sum_{j=2}^d\max\{0,Z_j\}.\]
<p>This keeps positive errors and throws away negative errors. Every term is nonnegative. For \(d\ge2\), whenever \(Z_2>0\), which happens with probability \(1/2\), the estimate is positive. Its expectation is therefore positive although the truth is zero.</p>
<p>The selected question and answer use only the private histogram, so they remain \(\varepsilon\)-DP. But the selected noises no longer average to zero: selection favored their positive values.</p>
<p>An accuracy proof must therefore account for how the categories were chosen.</p>
''', ('E Q2(c.2–4) · teaching boundary example', 'L p. 5'), ('adaptive predicate selection', 'selection bias', 'post-processing versus unbiasedness'), [
    {'claim':'Selecting positive empty-bin noises produces positive bias.', 'justification':'The true answer is always0, whereas the estimate is a finite nonnegative sum with a positive-probability strictly positive summand.'},
    {'claim':'The adaptive selection still preserves privacy.', 'justification':'Both selection and estimation are functions only of the already private histogram, so the post-processing theorem applies.'},
], requires=('many-histogram-queries', 'saved-histogram-answers', 'postprocessing-proof'))

card('local-randomized-response', 'What if students do not trust the collector?', 'Privacy before collection', r'''<p>So far, the university sees everyone’s original answer. <strong>Randomized response protects a student before the answer is sent.</strong> This is the local model of privacy.</p>
<p>Student \(i\) has true bit \(x_i\). They send report \(y_i=x_i\) with probability \(1/2+\gamma\), and the opposite bit \(y_i=1-x_i\) with probability \(1/2-\gamma\). Students make their choices independently.</p>
<p>The parameter \(\gamma\in[0,1/2]\) measures the preference for truth over an even chance. For \(\gamma=1/4\), truth is reported 75% of the time.</p>
''' + rr_lab() + r'''
<p>A received yes may be truthful or a flipped no; it does not directly reveal the bit.</p>
<p>At \(\gamma=0\), both original answers produce equally likely reports: the data leave no signal. At \(\gamma=1/2\), every report is truthful and reveals its bit. Between these extremes, reports retain some useful information.</p>
''', ('L pp. 1–2,6–7', 'W8 Q3 setup'), ('local model', 'randomized-response probabilities', 'lecture gamma parameter', 'endpoint behavior'), [
    {'claim':'The report1 probabilities are1/2+gamma for true1 and1/2−gamma for true0.', 'justification':'Report1 is the truthful branch for input1 and the opposite branch for input0; gamma directly measures the excess truthful probability above1/2.'},
    {'claim':'The two endpoint choices remove all signal or reveal the input.', 'justification':'At gamma0 the conditional distributions coincide; at gamma1/2 they are deterministic different bits.'},
], requires=('the-universal-bound', 'uncertain-other-records'))

card('randomized-response-privacy', 'Why collecting more reports does not multiply this privacy cost', 'Privacy before collection', r'''<p>The collector receives every randomized report. <strong>Replacing one student’s bit changes only that student’s reporting probabilities.</strong></p>
<p>Fix neighbors differing at position \(j\), and a possible report vector \(\mathbf b=(b_1,\ldots,b_n)\). With independent reports, its probability is a product. In the ratio, all unchanged students’ factors cancel:</p>
\[\frac{\Pr[M(D)=\mathbf b]}{\Pr[M(D')=\mathbf b]}
=\frac{\Pr[y_j=b_j\mid x_j]}{\Pr[y_j=b_j\mid x_j']}.\]
<p>For \(0\le\gamma<1/2\), the denominator is positive. The largest ratio occurs when the report is truthful on the first input and flipped on the second:</p>
\[e^{\varepsilon_{\mathrm{RR}}}=\frac{1/2+\gamma}{1/2-\gamma}.\]
<p>Taking its logarithm gives the exact privacy parameter:</p>
\[\varepsilon_{\mathrm{RR}}=\ln\!\left(\frac{1/2+\gamma}{1/2-\gamma}\right).\]
<p>Every possible report vector obeys this bound, so adding their probabilities proves the event guarantee. A truthful report reaches the bound, so a smaller parameter would fail.</p>
<p>There is no factor \(n\), because only one person changes between neighbors. Any statistic calculated from these protected reports inherits the same privacy by post-processing.</p>
''', ('L pp. 6–7',), ('independent report probability product', 'unchanged-factor cancellation', 'exact local privacy parameter'), [
    {'claim':'The complete report vector is epsilonRR-DP.', 'justification':'Factor independent report probabilities, cancel unchanged rows, bound the sole differing ratio, then sum the pointwise inequality over events.'},
    {'claim':'The displayed epsilon is tight and has no n multiplier.', 'justification':'The changed student reporting the first input attains(1/2+gamma)/(1/2−gamma); only this factor changes under replacement.'},
], requires=('local-randomized-response', 'from-points-to-events', 'postprocessing-proof'))

card('debias-randomized-response', 'Recover the true fraction from distorted reports', 'Privacy before collection', r'''<p>The report average \(\overline y=\frac1n\sum_i y_i\) is distorted. We want the true yes-fraction \(p=\frac1n\sum_i x_i\). <strong>We can undo the known distortion on average.</strong></p>
<p>A zero-one report’s expectation equals its chance of being one. The reporting rule gives</p>
\[\mathbb E[y_i]=(1/2-\gamma)+2\gamma x_i.\]
<p>Check both cases: \(x_i=0\) gives \(1/2-\gamma\), while \(x_i=1\) gives \(1/2+\gamma\). Averaging over the fixed records gives</p>
\[\mathbb E[\overline y]=(1/2-\gamma)+2\gamma p.\]
<p>To isolate \(p\), subtract the known offset \(1/2-\gamma\), then divide by the known multiplier \(2\gamma\). For \(\gamma>0\), define</p>
\[\widehat p=\frac{\overline y-1/2+\gamma}{2\gamma}.\]
<p>Expectations follow those same operations, so \(\mathbb E[\widehat p]=p\): the estimate is unbiased.</p>
<p>For \(\gamma=1/4\), this is \(\widehat p=2\overline y-1/2\). A report average of \(0.35\) estimates a true fraction of \(0.20\). At \(\gamma=0\), division is impossible because the expected reports contain no information about \(p\).</p>
''', ('L pp. 1–2',), ('expectation of a bit', 'linearity', 'known bias', 'unbiased estimator'), [
    {'claim':'The report expectation equals1/2−gamma+2gamma x_i.', 'justification':'A bit’s expectation equals its report1 probability; substituting both input values reproduces the protocol probabilities.'},
    {'claim':'Subtracting the offset and dividing by2gamma removes bias.', 'justification':'Average the already verified per-record expectations, undo the offset and scale, then explicitly substitute that mean into the estimator expectation.'},
], requires=('randomized-response-privacy', 'laplace-distribution'))

card('randomized-response-accuracy', 'Correcting the bias also magnifies random error', 'Privacy before collection', r'''<p>Our correction divides by \(2\gamma\). <strong>That restores the signal but also enlarges random fluctuations.</strong> Subtracting the true fraction from the estimator gives</p>
\[\widehat p-p=\frac{\overline y-\mathbb E[\overline y]}{2\gamma}.\]
<p>We use the supplied <strong>Hoeffding inequality</strong>: for independent reports \(y_i\in[0,1]\), with average \(\overline y\),</p>
\[\begin{gathered}\Pr[|\overline y-\mathbb E[\overline y]|\ge t]\\\le2e^{-2nt^2},\quad t\ge0.\end{gathered}\]
<p>It bounds how far an average strays from its expectation. Our independent binary reports meet its assumptions, even when different students have different chances of reporting one.</p>
<p>For failure allowance \(\beta\), set \(2e^{-2nt^2}=\beta\). Taking logarithms gives \(-2nt^2=\ln(\beta/2)\), so</p>
\[t^2=\frac{\ln(2/\beta)}{2n}.\]
<p>Take the nonnegative square root, then divide by \(2\gamma\) to account for the correction. With probability at least \(1-\beta\), the error is at most</p>
\[\alpha_{\mathrm{RR}}=\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}.\]
<p>Smaller \(\gamma\) gives stronger privacy, but makes this error bound larger.</p>
''', ('L pp. 2,10',), ('Hoeffding assumptions', 'concentration', 'centered estimation error', 'explicit tail inversion'), [
    {'claim':'Hoeffding applies for every fixed dataset.', 'justification':'The report variables are independent and bounded in[0,1]; the theorem does not require identical report probabilities.'},
    {'claim':'The displayed radius has failure probability at most beta.', 'justification':'Subtract the true fraction and combine over2gamma to expose the centered report average; invert the exponential tail by logarithms and a nonnegative square root, then divide the threshold by2gamma.'},
], requires=('debias-randomized-response', 'laplace-accuracy'))

card('compare-equal-privacy', 'Compare the same privacy and accuracy confidence', 'Privacy before collection', r'''<p>Choose \(\gamma=1/4\), so reports are truthful with probability \(3/4\). Randomized response then has \(\varepsilon=\ln3\). Compare central Laplace noise at the same privacy parameter, with 95% confidence for both: \(\beta=0.05\).</p>
<p>The central fraction-error bound becomes</p>
\[\alpha_{\mathrm{central}}=\frac{\ln20}{(\ln3)n}\approx\frac{2.727}{n}.\]
<p>For randomized response, \(2\gamma=1/2\). Its bound becomes</p>
\[\alpha_{\mathrm{RR}}=2\sqrt{\frac{\ln40}{2n}}\approx\frac{2.716}{\sqrt n}.\]
<p>At \(n=10\,000\), these are about \(0.000273\) and \(0.0272\): roughly 0.027 and 2.72 percentage points.</p>
<p><strong>The trusted curator can add noise after combining everyone’s true answers.</strong> In the local approach, every answer is already distorted; the estimator must average those fluctuations and correct the bias.</p>
<p>These are sufficient accuracy bounds for these two algorithms under matched parameters. They do not prove that every possible local protocol must have this error. Such a claim would need a separate lower-bound theorem.</p>
''', ('L pp. 1–2,7,9–10',), ('matched parameter comparison', 'central versus local observations', 'bound versus optimality'), [
    {'claim':'The comparison uses identical privacy and failure parameters.', 'justification':'Both algorithms use epsilon=ln3 and beta=.05; substitution into their established radii gives the displayed coefficients and examples.'},
    {'claim':'The calculation is not a universal local lower bound.', 'justification':'It compares two proved sufficient bounds without invoking any impossibility result over other local algorithms.'},
], requires=('randomized-response-accuracy', 'laplace-accuracy'))

card('how-many-students-are-needed', 'How many students are enough?', 'Privacy before collection', r'''<p>Suppose we require fraction error at most \(\alpha>0\), with failure chance at most \(\beta\). For randomized response, require its error bound to satisfy</p>
\[\frac1{2\gamma}\sqrt{\frac{\ln(2/\beta)}{2n}}\le\alpha.\]
<p>Multiply by \(2\gamma>0\), then square the nonnegative sides. This gives \(\ln(2/\beta)/(2n)\le4\gamma^2\alpha^2\). Multiply by \(2n\) and rearrange:</p>
\[n\ge\frac{\ln(2/\beta)}{8\gamma^2\alpha^2}.\]
<p><strong>Halving the target error requires four times as many participants</strong> under this bound. This is the lecture’s \(\widetilde O(1/(\gamma^2\alpha^2))\) requirement; the notation hides logarithmic factors. Central Laplace noise instead needs \(n\ge\ln(1/\beta)/(\varepsilon\alpha)\), which only doubles when \(\alpha\) halves.</p>
<p>To choose \(\gamma\) from a desired privacy \(\varepsilon\), rearrange the report-probability ratio:</p>
\[e^\varepsilon(1/2-\gamma)=1/2+\gamma.\]
<p>Collecting the \(\gamma\)-terms gives \(\gamma(e^\varepsilon+1)=(e^\varepsilon-1)/2\). Hence</p>
\[\gamma=\frac{e^\varepsilon-1}{2(e^\varepsilon+1)}.\]
''', ('L pp. 2,7,9–10',), ('sample-size requirement', 'error versus population size', 'gamma and epsilon relation'), [
    {'claim':'The stated randomized-response participant count suffices.', 'justification':'Multiply the positive-factor error inequality by2gamma, square its nonnegative sides, then multiply by2n and divide by8gamma²alpha².'},
    {'claim':'The exact gamma–epsilon conversion is as displayed.', 'justification':'Exponentiate the exact report-ratio expression, cross-multiply its positive denominator, collect gamma(e^epsilon+1), and divide by that factor.'},
], requires=('compare-equal-privacy',))

card('randomized-reports-and-subset-queries', 'Some subsets remain inaccurate', 'Apply the local guarantee', r'''<p><strong>HW8 Q3(a)</strong> uses \(\gamma=1/4\), calling the reports \(x_i'\) instead of \(y_i\). It asks whether some subset has an error that stays large as \(n\) grows.</p>
<p>A predicate \(\phi:[n]\to\{0,1\}\) selects positions; \([n]=\{1,\ldots,n\}\). The absolute error is</p>
\[\begin{gathered}e(\phi)\\=\frac1n\left|\sum_i\phi(i)(x_i-x_i')\right|.\end{gathered}\]
<p>At least half the original bits agree. Suppose zeros occupy a set \(B\) of size \(m\ge n/2\). Select those positions. Their true sum is zero, while each report becomes one with probability \(1/4\). Thus</p>
\[\begin{gathered}e(\phi)=\frac1n\sum_{i\in B}x_i',\\
\mathbb E[e(\phi)]=\frac{m}{4n}.\end{gathered}\]
<p>Apply Hoeffding to the \(n\) independent bounded terms, using zero for unselected positions. Set \(t=m/(8n)\), half the expectation. The chance of a deviation at least \(t\) is at most \(2e^{-m^2/(32n)}\le2e^{-n/128}\).</p>
<p>Otherwise, the error is at least \(m/(8n)\ge1/16\). <strong>This fixed positive error does not vanish.</strong> The notation \(\Omega(1)\) expresses that. If ones are the majority, count flipped zero reports instead. The proof establishes that a subset exists; the analyst need not know which original bits are zero.</p>
''', ('W8 Q3(a)', 'L p. 10'), ('position predicate', 'existence of an inaccurate subset', 'Hoeffding application', 'constant-error lower bound'), [
    {'claim':'The chosen subset has expected normalized error m/(4n).', 'justification':'Its true bits are zero and each of its m reports independently equals1 with probability1/4.'},
    {'claim':'Its error is at least1/16 with high probability.', 'justification':'Hoeffding with threshold m/(8n) gives failure2exp(−m²/(32n)); m≥n/2 bounds failure by2exp(−n/128) and the remaining error from below by1/16.'},
], requires=('randomized-response-accuracy', 'local-randomized-response'))

card('randomized-reports-and-reconstruction', 'Recovering three quarters', 'Apply the local guarantee', r'''<p>In <strong>HW8 Q3(b)</strong>, simply guess that every published report \(x_i'\) equals its original bit. Each guess succeeds with probability \(3/4\).</p>
<p>Let \(I_i=1\) for a correct guess at position \(i\), and zero otherwise. Its expectation is \(3/4\). Adding expectations gives</p>
\[\begin{gathered}\mathbb E\!\left[\frac1n\sum_i I_i\right]\\
=\frac1n\sum_i\frac34=\frac34.\end{gathered}\]
<p><strong>The expected wrong fraction stays at 25%.</strong></p>
<p>Part (c) compares this with the Dinur–Nissim theorem: if <em>every</em> normalized subset answer has error at most \(E\), reconstruction makes at most \(4En\) mistakes. To guarantee a wrong fraction tending to zero, we need \(E\to0\).</p>
<p>The previous card found a subset whose error is at least \(1/16\), with probability approaching one. That prevents the uniform error bound from vanishing.</p>
<p>Thus 75% recovery is consistent with the theorem and does not establish blatant non-privacy. This argument checks the theorem’s assumptions; it does not rule out better attacks.</p>
''', ('W8 Q3(b,c)', 'Lecture 20–22 · Theorem 1, recalled for this question'), ('indicator expectation', 'expected recovery fraction', 'uniform query error', 'blatant nonprivacy boundary'), [
    {'claim':'Guessing the reported bits recovers a3/4 fraction in expectation.', 'justification':'Each correctness indicator has mean3/4; average their expectations without requiring a claim that every run has that fraction.'},
    {'claim':'This does not contradict the all-subsets reconstruction theorem.', 'justification':'Its vanishing-error premise is unavailable because the previous result produces a constant-error query; the guessing calculation also does not claim optimality.'},
], requires=('randomized-reports-and-subset-queries',))

card('what-an-attack-ratio-proves', 'An attack can rule out a claimed privacy level', 'Apply the definition to an attack', r'''<p><strong>Endterm Q1(e)</strong> gives an attack whose true-positive rate is ten times its false-positive rate. Can the algorithm be \(\ln9\)-DP?</p>
<p>Fix neighboring training databases \(D,D'\). Let event \(S\) mean “the attack guesses that \(D\) produced the released model”. Then</p>
\[\begin{gathered}\mathrm{TPR}=P_D(S),\\\mathrm{FPR}=P_{D'}(S).\end{gathered}\]
<p>A true positive makes that guess when \(D\) was used. A false positive makes the same guess when \(D'\) was used.</p>
<p>The attack reads only the model and uses independent randomness, so post-processing requires \(\mathrm{TPR}\le e^\varepsilon\mathrm{FPR}\). For positive \(\mathrm{FPR}\), divide and take logarithms:</p>
\[\ln\!\left(\frac{\mathrm{TPR}}{\mathrm{FPR}}\right)\le\varepsilon.\]
<p>A ratio of ten therefore needs \(\varepsilon\ge\ln10>\ln9\). <strong>It rules out the claimed \(\ln9\) guarantee.</strong></p>
<p>It does not prove \(\ln10\)-DP: we tested one event, whereas a guarantee must cover every event and neighboring pair. Also, measured rates from finitely many trials are estimates. Rejecting a parameter from those estimates requires accounting for sampling uncertainty.</p>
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
