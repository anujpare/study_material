"""Differential Privacy: a connected, phone-sized reading route.

Author the teaching here. Do not copy source PDFs into the public site.
All 11 boxed items in lectures 23–25 have a card-level coverage mapping.
"""
from html import escape
from math import exp

SOURCES = {
    'L': 'Lecture 23–24–25 — Differential Privacy (FS2026), typed notes, 11 PDF pages.',
    'C': 'Lecture 23–24–25 — Carol’s handwritten supplement, 4 PDF pages.',
    'H': 'Lecture 23–24–25 — handwritten lecture notes, 18 PDF pages.',
    'E': 'Privacy Enhancing Technologies HS2025 Endterm (Solution), especially Q1 and Q2(a,c).',
    'W7': 'Exercise Sheet 7 solutions, especially Q1(c) and Q4.',
    'W8': 'Exercise Sheet 8 solutions, especially Q1 and Q4.',
}
BOX_LABELS = {
    'promise': 'Informal privacy promise · L p. 3',
    'def-neighbors': 'Definition 1 · Neighboring databases · L p. 3',
    'def-dp': 'Definition 2 · Differential privacy · L p. 4',
    'thm-postprocessing': 'Theorem 1 · Post-processing · L p. 5',
    'thm-composition': 'Theorem 2 · Basic composition · L p. 5',
    'thm-group': 'Theorem 3 · Group privacy · L p. 6',
    'def-sensitivity': 'Definition 3 · ℓ₁ sensitivity · L p. 7',
    'def-laplace': 'Definition 4 · Laplace distribution · L p. 7',
    'def-mechanism': 'Definition 5 · Vector Laplace mechanism · L p. 8',
    'thm-laplace': 'Theorem 4 · Laplace mechanism is ε-DP · L pp. 8–9',
    'laplace-tail': 'Laplace tail bound · L p. 10',
}
SOURCE_ISSUES = [
    'The deck covers pure DP in lectures 23–25. Approximate DP, advanced composition, DP-SGD, and later membership-inference material are separate topics.',
    'All five definitions, four numbered theorems, the informal privacy promise, and the boxed Laplace tail statement are mapped below. Proofs focus on the mechanism of the argument rather than every technical case.',
    'Replace-one adjacency is used throughout. Histogram count sensitivity is 2, not the add/remove value 1.',
    'The informal source claim that DP prevents all personal inference is too strong. DP limits one record’s influence; population correlations and prior knowledge remain possible.',
    'The typed post-processing proof drops e^ε in its final equality. The factor is retained here.',
    'Basic adaptive composition requires the next mechanism’s DP guarantee for each fixed earlier transcript. Marginal guarantees with arbitrarily shared randomness do not suffice.',
    'The typed error section calls 2/√n exponentially decreasing. It is polynomially decreasing. The handwritten 1/n failure probability is not cryptographically negligible.',
    'The randomized-response error bound holds for every fixed database; it does not need the typed source’s all-zero worst-case assumption.',
    'The Laplace variance is 2b². One handwritten substitution loses the factor 2.',
    'Histogram query unbiasedness and fixed-query accuracy assume the selected subsets are fixed independently of the realized noise. Post-processing privacy also holds for adaptive reuse.',
    'Long concentration proofs and extended homework examples are not reproduced. The deck prioritizes the boxed syllabus and the highest-yield exam distinctions.',
    'Interactive probabilities are exact calculations for the illustrated mechanisms, not empirical privacy proofs. Every privacy guarantee is universal over the specified neighboring inputs and output events.',
]

def statement(label, body):
    return f'<section class="statement" aria-label="{escape(label)}"><h2>{label}</h2>{body}</section>'

def steps(items):
    return '<ol class="steps">'+''.join('<li>'+item+'</li>' for item in items)+'</ol>'

def check(question, answer):
    return f'<div class="checkpoint"><p>{question}</p><details class="answer"><summary>Show the reasoning</summary><div>{answer}</div></details></div>'

def worlds():
    return '''<figure class="figure world-pair" aria-label="Neighboring databases: the other 99 records are identical; Mira’s bit changes from 0 to 1; counts change from 40 to 41.">
    <div><strong>World D</strong><span>Other 99: 40 yes</span><span class="changed">Mira: 0</span><span>True count: <b>40</b></span></div>
    <div><strong>World D′</strong><span>Other 99: 40 yes</span><span class="changed">Mira: 1</span><span>True count: <b>41</b></span></div></figure>'''

def event_lab():
    return '''<div class="lab" data-dp-lab="event" aria-label="Compare the probability of the same output event for two neighboring counts">
    <label class="lab-controls">Event: released count ≥ <output data-value="threshold">42</output><input type="range" min="38" max="45" step="1" value="42" data-param="threshold" aria-label="Event threshold"></label>
    <div class="prob-row"><span>D · true count 40</span><output data-value="p0">6.8%</output><div class="prob-track"><div data-bar="p0" style="width:6.77%"></div></div></div>
    <div class="prob-row second"><span>D′ · true count 41</span><output data-value="p1">18.4%</output><div class="prob-track"><div data-bar="p1" style="width:18.39%"></div></div></div>
    <p class="lab-readout" aria-live="polite">Same event, different input. Larger probability ratio: <strong data-value="ratio">2.72×</strong>.</p></div>'''

def rr_lab():
    return '''<div class="lab" data-dp-lab="rr" aria-label="Randomized response truth probability and privacy">
    <label class="lab-controls">Tell the truth: <output data-value="truth">75%</output><input type="range" min="50" max="100" value="75" step="1" data-param="truth" aria-label="Truth probability"></label>
    <div class="prob-row"><span>Report 1 when true bit is 1</span><output data-value="one">75%</output><div class="prob-track"><div data-bar="one" style="width:75%"></div></div></div>
    <div class="prob-row second"><span>Report 1 when true bit is 0</span><output data-value="zero">25%</output><div class="prob-track"><div data-bar="zero" style="width:25%"></div></div></div>
    <p class="lab-readout" aria-live="polite">Worst ratio: <strong data-value="ratio">3.00×</strong> · Smallest ε: <strong data-value="epsilon">1.099</strong></p></div>'''

def histogram_lab():
    return '''<div class="lab" data-dp-lab="histogram" aria-label="One record moves between histogram categories">
    <label class="lab-controls">Replace one A with<select data-param="destination" aria-label="Replacement category"><option value="0">A</option><option value="1" selected>B</option><option value="2">C</option></select></label>
    <table class="small-table"><thead><tr><th>Bin</th><th>D</th><th>D′</th><th>Change</th></tr></thead><tbody><tr><th>A</th><td>4</td><td data-count="0">3</td><td data-delta="0">−1</td></tr><tr><th>B</th><td>3</td><td data-count="1">4</td><td data-delta="1">+1</td></tr><tr><th>C</th><td>3</td><td data-count="2">3</td><td data-delta="2">0</td></tr></tbody></table>
    <p class="lab-readout" aria-live="polite">Sum of absolute changes: <strong data-value="change">2</strong>. Largest possible: <strong>2</strong>.</p></div>'''

def laplace_lab():
    values = [(x, exp(-abs(x))/2) for x in [(-8+i/20) for i in range(321)]]
    path = ' '.join(('M' if i==0 else 'L')+f'{18+(x+8)*284/16:.2f},{126-y*100:.2f}' for i,(x,y) in enumerate(values))
    return f'''<div class="lab" data-dp-lab="laplace" aria-label="Laplace density: change its center and spread">
    <div class="lab-controls control-pair"><label>Center μ: <output data-value="mu">0</output><input type="range" min="-2" max="2" step="1" value="0" data-param="mu" aria-label="Laplace center"></label><label>Scale b: <output data-value="scale">1.0</output><input type="range" min="0.5" max="3" step="0.5" value="1" data-param="scale" aria-label="Laplace scale"></label></div>
    <div class="plot-label">Density</div><svg class="density-plot" viewBox="0 0 320 144" role="img" aria-label="A symmetric density centered at zero with exponentially decreasing tails"><path class="plot-axis" d="M18 10V126H302"/><path class="curve" d="{path}" data-curve="laplace"/></svg><div class="plot-ticks"><span>−8</span><span>Noise value z</span><span>8</span></div>
    <p class="lab-readout" aria-live="polite">Mean: <strong data-value="mean">0</strong> · Variance: <strong data-value="variance">2</strong></p></div>'''

def epsilon_lab():
    return '''<div class="lab" data-dp-lab="epsilon" aria-label="Privacy parameter and permitted evidence factor">
    <label class="lab-controls">ε: <output data-value="epsilon">0.69</output><input type="range" min="0" max="2" step="0.01" value="0.69" data-param="epsilon" aria-label="Privacy parameter"></label>
    <div class="factor-comparison"><span>Allowed factor e<sup>ε</sup></span><strong data-value="factor">1.99×</strong></div>
    <p class="lab-readout" aria-live="polite" data-value="verdict">A 2× event ratio exceeds this bound.</p></div>'''

def inverse_map():
    return '''<figure class="figure inverse-map" aria-label="Noisy answers 38 and 39 map to low; 40 and 41 map to high. The event high corresponds to all original answers at least 40."><div><span>38, 39, … below 40</span><span aria-hidden="true">→</span><strong>low</strong></div><div class="selected"><span>40, 41, … at least 40</span><span aria-hidden="true">→</span><strong>high</strong></div></figure>'''

CARDS = []
def card(id, title, section, body, sources, concepts, requires=(), boxes=()):
    if isinstance(sources, str):
        sources = (sources,)
    CARDS.append(dict(id=id,title=title,section=section,body=body,sources=list(sources),concepts=list(concepts),requires=list(requires),boxes=list(boxes)))

card('a-useful-survey','Learn about the class. Protect each answer.','Protect one person',r'''
<p>A university wants to know <strong>how common cheating is</strong>. A useful survey should reveal the fraction, without making one student’s answer easy to uncover.</p>
<figure class="figure flow-steps" aria-label="Student records are collected by a trusted university; a statistic is published to everyone"><span>Private student records</span><span aria-hidden="true">↓</span><span>Trusted university</span><span aria-hidden="true">↓</span><strong>One public survey result</strong></figure>
<p>For now, the university may see the true records. Our question is what its <em>publication</em> reveals. Later, we will protect answers even from the university.</p>
<p><strong>Differential privacy asks how much one person’s record can change the evidence released.</strong> It leaves room to learn about a population.</p>
<p>We will follow one survey: 100 students, with either 40 or 41 “yes” answers depending on one student, Mira. First, see why even a harmless-looking total can reveal her answer.</p>
''',('L pp. 1–3','E Q1(b)'),('population utility','central trust model','one-person influence'))

card('two-neighboring-worlds','An exact count can reveal one person.','Protect one person',r'''
<p>Suppose an observer already knows the other 99 answers: exactly 40 are “yes”. Mira’s answer is the only uncertainty.</p>
'''+worlds()+r'''
<p>Publishing the exact total solves that uncertainty: <strong>40 means Mira said no; 41 means she said yes.</strong> Aggregating records did not protect her.</p>
'''+statement('Definition 1 · Neighboring databases',r'''<p>\(D\sim D'\) means the databases have the <strong>same number of rows</strong> and differ in <strong>at most one row</strong>.</p>''')+r'''
<p>This comparison isolates one person’s influence. Everyone else stays fixed. A row may hold an entire record, not just one bit. This course replaces a row; it does not add or remove a person.</p>
''',('L p. 3','C p. 1'),('replace-one adjacency','differencing attack'),('a-useful-survey',),('def-neighbors',))

card('a-distribution-of-answers','One input can produce many possible answers.','Protect one person',r'''
<p>To avoid giving the observer a decisive answer, let the publishing algorithm add random noise. Call that algorithm a <strong>mechanism</strong>, \(M\).</p>
<figure class="figure sample-runs" aria-label="Illustrative random releases from fixed databases"><div><strong>Keep D fixed: true count 40</strong><span>39.4 &nbsp; 40.8 &nbsp; 41.2 &nbsp; …</span></div><div><strong>Keep D′ fixed: true count 41</strong><span>40.2 &nbsp; 41.7 &nbsp; 39.8 &nbsp; …</span></div></figure>
<p>Imagine many runs to understand what each input <em>could</em> produce. This is a thought experiment; we normally publish one answer. The <strong>distribution</strong> describes how likely each possible release is.</p>
'''+statement('The informal privacy promise',r'''<p>Changing one person’s record should change the <strong>distribution of released answers</strong> only a little.</p>''')+r'''
<p>We are not asking whether two random draws happen to match. We ask whether an observed release would strongly favor one input over the other. The definition will make “only a little” precise.</p>
''',('L pp. 3–4','C pp. 1–2'),('mechanism randomness','output distribution','informal promise'),('two-neighboring-worlds',),('promise',))

card('what-an-event-means','Turn an answer into a yes-or-no question.','Protect one person',r'''
<p>An observer might ask: <strong>“Was the released count at least 42?”</strong> The set of answers that make this true is an <strong>event</strong>:</p>
\[S=[42,\infty).\]
<p>Read \(\Pr[M(D)\in S]\) as “the chance that the algorithm’s answer lands in this set, when the input is \(D\).” <strong>The input stays fixed; the random noise varies.</strong></p>
'''+event_lab()+r'''
<p>The illustration uses the noise rule we will construct later. Move the threshold to change the question. We always compare the <em>same event</em> in both worlds.</p>
<p>The event \(S\) contains possible <strong>answers</strong>, not students. It could also mean “the released count is between 39 and 41” or “the algorithm returns yes”. DP must protect against every such interpretation of its output.</p>
''',('L pp. 4–5','C p. 2'),('output event','probability over randomness'),('a-distribution-of-answers',))

card('read-the-definition','The definition limits that change in evidence.','Protect one person',r'''
<p>We now have the three ingredients: <strong>two neighboring inputs</strong>, a <strong>randomized mechanism</strong>, and the <strong>same output event</strong>.</p>
'''+statement('Definition 2 · Differential privacy',r'''
<p>Let \(M:\mathcal X^n\to\mathcal Y\) be randomized and \(\varepsilon\ge0\). It is <strong>ε-DP</strong> if the following holds for every neighboring pair \(D\sim D'\) and every output event \(S\subseteq\mathcal Y\):</p>
\[\begin{gathered}\Pr[M(D)\in S]\\ \le e^\varepsilon\Pr[M(D')\in S].\end{gathered}\]
''')+r'''
<p>\(\mathcal X\) is the set of possible records; \(\mathcal X^n\) means a database with \(n\) rows. \(\mathcal Y\) is the set of possible outputs. The arrow says what \(M\) takes in and returns.</p>
<p>Read the inequality from left to right: <strong>an event’s probability in one world is no more than a permitted factor times its probability in the other.</strong> That factor is \(e^\varepsilon\).</p>
<p>The two “every” requirements are essential. A proof must cover every neighboring pair and event. A counterexample needs only one pair and one event.</p>
<p>There is no assumption that the observer has limited computing power or little background knowledge.</p>
''',('L p. 4','C pp. 1–2'),('full DP definition','universal quantifiers','type notation'),('what-an-event-means',),('def-dp',))

card('epsilon-is-a-factor','Epsilon controls how much more likely.','Protect one person',r'''
<p>Suppose an event has probabilities 0.30 and 0.15. Its ratio is \(0.30/0.15=2\): seeing that event favors one world by a factor of two.</p>
<p>To permit that ratio, we need \(e^\varepsilon\ge2\), or \(\varepsilon\ge\ln2\). The logarithm reverses the exponential: \(e^{\ln2}=2\).</p>
'''+epsilon_lab()+r'''
<p><strong>Smaller ε means stronger privacy.</strong> At ε = 0, the factor is 1, so the two probabilities must be equal. ε is not a probability that privacy fails.</p>
<p>The guarantee also works backwards: the definition applies after swapping \(D\) and \(D'\). When both probabilities are positive,</p>
\[e^{-\varepsilon}\le\frac{\Pr[M(D)\in S]}{\Pr[M(D')\in S]}\le e^\varepsilon.\]
<p>One observed ratio of 2 gives a <em>lower bound</em> on ε. Another event could require a larger value. That is why the definition says “every event”.</p>
''',('L p. 4','C p. 2','E Q1(e)'),('epsilon','symmetry','likelihood-ratio lower bound'),('read-the-definition',))

card('rare-is-not-impossible','A rare answer can still reveal too much.','Protect one person',r'''
<p>Imagine an event that happens only once in a million runs in \(D\), but never in \(D'\). Its probability is tiny, yet observing it <strong>rules out \(D'\) completely</strong>.</p>
'''+statement('Why the bound is multiplicative',r'''
\[0.000001\ \not\le\ e^\varepsilon\cdot0.\]
<p>No finite factor can turn zero into a positive probability. Pure DP forbids this revealing event.</p>''')+r'''
<p>This explains why an exact count fails: for the event “output 40”, our two worlds give probabilities 1 and 0.</p>
<p>A mechanism that always outputs the same constant is different: its distribution never changes, so it is 0-DP. <strong>Privacy alone does not promise a useful answer.</strong></p>
<p>Nor does DP erase what is already known about someone. A private survey may reveal a population pattern that also applies to them. It limits the extra evidence caused by changing their own record.</p>
<p>Next: if we do obtain a useful private answer, what are we allowed to do with it?</p>
''',('L pp. 3–4','C p. 2','E Q1(a,b)'),('zero-probability events','deterministic exception','population inference'),('epsilon-is-a-factor',))

card('use-the-saved-answer','You can keep working with the saved answer.','Use a private answer',r'''
<p>Suppose the university releases one private noisy count, 41.7. You round it, divide it by 100, or label it “high”. <strong>All those results use the same evidence already released.</strong></p>
<figure class="figure reuse-map" aria-label="The same saved noisy count supports three transformations"><strong>Saved noisy count: 41.7</strong><div><span>Round → 42</span><span>Fraction → 0.417</span><span>At least 40? → high</span></div></figure>
'''+statement('Theorem 1 · Post-processing',r'''<p>If \(M\) is \(\varepsilon\)-DP, then \(g\circ M\) is also \(\varepsilon\)-DP for any possibly randomized processing function \(g\) that uses no fresh private-data access.</p>''')+r'''
<p>The notation \(g\circ M\) means “run \(M\), then apply \(g\) to its output”. Processing may throw information away; it cannot extract extra evidence from records it never sees.</p>
<p>This includes many calculations from one saved noisy histogram. Averaging the noisy result with the <em>true</em> count is not covered: that step returns to the private database.</p>
''',('L p. 5','C pp. 2–3','E Q2(c.1,c.4)','W8 Q1(a.iii)'),('post-processing','saved release versus raw access'),('rare-is-not-impossible',),('thm-postprocessing',))

card('translate-the-event','The proof gives the same event a new name.','Use a private answer',r'''
<p>Why does post-processing preserve the exact same bound? Let \(g\) label numbers at least 40 “high”. We want to protect the final event \(S=\{\text{high}\}\).</p>
'''+inverse_map()+r'''
<p>The original DP guarantee applies to <em>numerical answers</em>. Translate our final event back into those answers:</p>
\[T=\{y:g(y)\in S\}.\]
<p>Here, \(T=[40,\infty)\).</p>
<p>Read \(T\) as “all original answers that \(g\) sends into \(S\)”. We introduced it to make the original guarantee usable.</p>
'''+steps([
r'''<span>Translate the event:</span>\[\begin{gathered}\Pr[g(M(D))\in S]\\ =\Pr[M(D)\in T].\end{gathered}\]''',
r'''<span>Apply DP to that set:</span>\[\begin{gathered}\Pr[M(D)\in T]\\ \le e^\varepsilon\Pr[M(D')\in T].\end{gathered}\]''',
r'''<span>Translate back:</span>\[\begin{gathered}\Pr[M(D')\in T]\\ =\Pr[g(M(D'))\in S].\end{gathered}\]'''
])+r'''<p>The factor \(e^\varepsilon\) stays in front of the last probability. Nothing required increasing ε.</p>''',('L p. 5','C pp. 2–3'),('post-processing proof','preimage event'),('use-the-saved-answer',))

card('fresh-answers-compose','Asking again produces new evidence.','Use a private answer',r'''
<p>Repeated fresh releases can be averaged, reducing uncertainty about the true count. <strong>Each can therefore add evidence.</strong></p>
'''+statement('Theorem 2 · Basic composition',r'''<p>Releasing results from mechanisms with privacy parameters \(\varepsilon_1,\ldots,\varepsilon_k\), using independent randomness or the adaptive condition below, gives the bound</p>\[\varepsilon_{\mathrm{total}}=\sum_{i=1}^{k}\varepsilon_i.\]''')+r'''
<p>For independent releases, the probability of getting a particular pair of answers is the product of their probabilities. So its between-world ratio is a product too:</p>
\[\text{joint ratio}\le e^{\varepsilon_1}e^{\varepsilon_2}=e^{\varepsilon_1+\varepsilon_2}.\]
<p>That exponent rule is why the parameters add. It is an upper bound; it need not be tight.</p>
<p>Queries can be chosen <strong>adaptively</strong>, after earlier answers, provided each next mechanism is DP for every fixed earlier history. Separately private outputs can fail this condition if they share arbitrary random coins.</p>
'''+check('At ε = 0.1: ten fresh answers, or ten plots?',r'''<p>Fresh answers give a 1-DP composition bound. Ten plots of one saved release still have its 0.1-DP guarantee.</p>'''),('L pp. 5–6','C p. 3'),('basic composition','adaptive composition','privacy budget'),('use-the-saved-answer',),('thm-composition',))

card('more-people-change','Protecting one person still permits population findings.','Use a private answer',r'''
<p>Our guarantee compares 40 and 41 “yes” answers. It does not force the university to hide the difference between 40 and 90: that comparison changes many people.</p>
<p>To compare databases differing in three rows, replace one row at a time:</p>
<figure class="figure group-chain" aria-label="Three neighboring replacements connect D to D prime"><span>D</span><span>→ D₁</span><span>→ D₂</span><span>→ D′</span></figure>
<p>Each step can multiply an event’s probability by at most \(e^\varepsilon\). Three steps give \(e^\varepsilon e^\varepsilon e^\varepsilon=e^{3\varepsilon}\).</p>
'''+statement('Theorem 3 · Group privacy',r'''<p>If \(M\) is \(\varepsilon\)-DP and \(D,D'\) differ in at most \(k\) rows, then for every event \(S\),</p>\[\begin{gathered}\Pr[M(D)\in S]\\ \le e^{k\varepsilon}\Pr[M(D')\in S].\end{gathered}\]''')+r'''
<p><strong>Composition counts fresh releases. Group privacy counts changed records.</strong> They multiply the same kind of probability bound, but answer different questions.</p>
<p>We can now reason about using a private answer. Next, we need a way to construct one.</p>
''',('L p. 6','C p. 4'),('group privacy','one-row chain','population differences'),('fresh-answers-compose',),('thm-group',))

card('one-persons-influence','How far can one person move the answer?','Build a private answer',r'''
<p>We want to release a true statistic plus noise. To choose the noise, first measure the change we need to conceal.</p>
<figure class="figure influence-pair" aria-label="One record moves a count by one and the fraction by one hundredth"><div><strong>Count</strong><span>40 → 41</span><span>Change: 1</span></div><div><strong>Fraction</strong><span>0.40 → 0.41</span><span>Change: 1/100</span></div></figure>
<p>This largest possible one-row change is <strong>sensitivity</strong>. For one numerical answer \(f(D)\),</p>
\[\Delta_1=\max\limits_{D\sim D'}|f(D)-f(D')|.\]
<p>Read it as “compare neighboring inputs, measure the answer’s change, and take the largest change allowed”. It is a property of the query, not an estimate from this particular dataset.</p>
<p>For a bit count, all unchanged rows cancel. Only the old bit \(x_j\) and its replacement \(x_j'\) remain: \(|x_j-x_j'|\le1\). Dividing by the fixed \(n\) gives mean sensitivity \(1/n\).</p>
<p>The mean can range from 0 to 1 across very different databases. That is its <em>range</em>, not its one-row sensitivity. Next, what if we publish several numbers together?</p>
''',('L p. 7','L p. 9','W7 Q4'),('scalar sensitivity','count and mean','sensitivity versus range'),('more-people-change',))

card('histogram-sensitivity','A move between bins changes two answers.','Build a private answer',r'''
<p>A histogram counts people in categories. For a smaller survey, let 10 students report “never” (A), “once” (B), or “more often” (C). Replacing A with B changes two bins.</p>
'''+histogram_lab()+r'''
<p>The counts still sum to 10, but <strong>the released vector changed</strong>. Subtracting and adding cannot cancel when measuring what an observer sees.</p>
'''+statement('Definition 3 · ℓ₁ sensitivity',r'''
<p>For a vector \(\mathbf f(D)=(f_1(D),\ldots,f_k(D))\),</p>
\[\Delta_1=\max\limits_{D\sim D'}\|\mathbf f(D)-\mathbf f(D')\|_1.\]
<p>The ℓ₁ norm means add absolute coordinate changes:</p>
\[\begin{gathered}\|\mathbf f(D)-\mathbf f(D')\|_1\\ =\sum_{j=1}^k|f_j(D)-f_j(D')|.\end{gathered}\]
''')+r'''
<p>Our change is \((-1,+1,0)\), with ℓ₁ size 2. A replacement can affect at most two bins, so histogram sensitivity is exactly 2. For histogram <em>fractions</em>, divide by \(n\): sensitivity \(2/n\).</p>
''',('L p. 7','E Q2(a)'),('vector sensitivity','absolute coordinate changes','histogram sensitivity 2'),('one-persons-influence',),('def-sensitivity',))

card('meet-laplace-noise','A noise curve with a center and a spread.','Build a private answer',r'''
<p>Choose positive and negative noise, with small deviations more common than large ones. The <strong>Laplace distribution</strong> lets us control its spread.</p>
'''+laplace_lab()+statement('Definition 4 · Laplace distribution',r'''
<p>\(Z\sim\operatorname{Laplace}(\mu,b)\) means the random noise Z is drawn from this distribution. For one possible value z, with \(b>0\), its density is</p>
\[p_Z(z)=\frac{1}{2b}e^{-|z-\mu|/b}.\]
''')+r'''
<p><strong>μ moves the center; b controls the spread.</strong> The distance \(|z-\mu|\) grows into the tails, making the exponential smaller. The factor \(1/(2b)\) keeps total area equal to 1.</p>
<p>Probability is <strong>area over an interval</strong>, not the curve’s height at one point. One exact real value has probability zero.</p>
<p>The mean is μ and the variance is \(2b^2\). Variance measures average squared distance from the mean. For added noise we choose μ = 0, so it does not systematically shift the answer.</p>
''',('L pp. 7–8','H pp. 11–14'),('Laplace density','center and scale','density versus probability','variance'),('histogram-sensitivity',),('def-laplace',))

card('calibrate-the-noise','More influence—or stronger privacy—needs more noise.','Build a private answer',r'''
<p>We can now specify the publication rule. For \(\varepsilon>0\) and positive sensitivity, add Laplace noise with scale</p>
\[b=\frac{\Delta_1}{\varepsilon}.\]
<p>A larger one-person change \(\Delta_1\) requires broader noise. A smaller ε demands more similar output distributions, also requiring broader noise. Zero sensitivity needs no noise: the answer never changes between neighbors.</p>
'''+statement('Definition 5 · Laplace mechanism',r'''
<p>For a vector-valued query \(\mathbf f\) with ℓ₁ sensitivity \(\Delta_1\), release</p>
\[M(D)=\mathbf f(D)+\mathbf Z.\]
<p>Here \(\mathbf Z=(Z_1,\ldots,Z_k)\), with each \(Z_j\) drawn independently from \(\operatorname{Laplace}(0,\Delta_1/\varepsilon)\). “i.i.d.” means independent and identically distributed.</p>
''')+statement('Theorem 4 · Privacy guarantee',r'''<p>This mechanism is \(\varepsilon\)-DP.</p>''')+r'''
<p>For one count, \(\Delta_1=1\). Choosing ε = 1 gives \(b=1\). This is the rule used in our earlier event experiment. For a count histogram, every bin uses the <strong>whole vector’s</strong> sensitivity 2.</p>
<p>Why does this scale actually enforce the definition? Follow one possible released answer.</p>
''',('L pp. 8–9'),('Laplace mechanism','independent coordinate noise','noise calibration'),('meet-laplace-noise',),('def-mechanism','thm-laplace'))

card('which-noise-produced-it','Fix the released answer. Work backwards to the noise.','Build a private answer',r'''
<p>Suppose the published count is <strong>38</strong>. Under true count 40, it required noise −2. Under true count 41, it required noise −3.</p>
<div class="lab" data-dp-lab="likelihood" aria-label="Which noise produces the same released answer under neighboring counts?">
<label class="lab-controls">Released answer y: <output data-value="y">38</output><input type="range" min="35" max="46" step="0.5" value="38" data-param="y" aria-label="Candidate released count"></label>
<div class="noise-pair"><span>D needs noise <strong data-value="noise0">−2</strong></span><span>D′ needs noise <strong data-value="noise1">−3</strong></span></div><p class="lab-readout" aria-live="polite">Density ratio D / D′: <strong data-value="ratio">2.718</strong> · b = 1</p></div>
<p>Small noise is more plausible, so 38 favors the world with count 40. To quantify that, name the true answers \(a=f(D)\) and \(a'=f(D')\).</p>
<p>Releasing \(y\) requires noise \(y-a\). Substitute that into the density:</p>
\[p_D(y)=\frac1{2b}e^{-|y-a|/b}.\]
<p>Do the same for \(a'\), then divide. The identical \(1/(2b)\) factors cancel. Dividing exponentials subtracts their exponents:</p>
\[\frac{p_D(y)}{p_{D'}(y)}=\exp\!\left(\frac{|y-a'|-|y-a|}{b}\right).\]
<p>At \(y=38\), the exponent is \((3-2)/1=1\). Next we need a bound that works for <em>every</em> y.</p>
''',('L pp. 8–9','H pp. 14–15'),('shifted density','same candidate output','likelihood ratio'),('calibrate-the-noise',))

card('why-the-bound-holds','The difference in distances cannot exceed the shift.','Build a private answer',r'''
<p>Our ratio depends on two distances from the same \(y\). Moving the center from \(a\) to \(a'\) can change that distance by at most \(|a-a'|\).</p>
'''+steps([
r'''<span>The triangle inequality makes this precise:</span>\[\begin{gathered}|y-a'|\\ \le |y-a|+|a-a'|.\end{gathered}\]''',
r'''<span>Subtract the first distance, then use sensitivity:</span>\[\begin{gathered}|y-a'|-|y-a|\\ \le |a-a'|\le\Delta_1.\end{gathered}\]''',
r'''<span>Substitute this bound into the exponent:</span>\[\frac{p_D(y)}{p_{D'}(y)}\le e^{\Delta_1/b}=e^\varepsilon.\]'''
])+r'''
<p>The last equality uses our choice \(b=\Delta_1/\varepsilon\). The bound no longer depends on y. Adding the density over any event gives the same bound on its probability: <strong>exactly what DP asks for</strong>.</p>
<p>For vector answers, independent coordinate densities multiply. Their exponents therefore add, producing the sum of absolute changes—the reason for <strong>ℓ₁ sensitivity</strong>.</p>
<p>A proven upper bound on sensitivity also works: extra noise only reduces \(\Delta_1/b\). We will use that when several queries might all change.</p>
''',('L p. 9','H p. 15'),('Laplace proof','triangle inequality','density to event','vector proof'),('which-noise-produced-it',),('thm-laplace',))

card('an-unsafe-repair','Changing the noise can break the guarantee.','Build a private answer',r'''
<p>A noisy count can be negative. Someone suggests making the noise positive: publish \(c(D)+|Z|\), where \(c(D)\) is a true count.</p>
<p>Test the definition. Choose neighboring true counts 0 and 1, and the event \(S=[0,1)\):</p>
<figure class="figure support-pair" aria-label="Adding absolute noise: count zero can release a number between zero and one; count one cannot"><div><strong>Count 0 + |Z|</strong><span>Can land in [0, 1)</span></div><div><strong>Count 1 + |Z|</strong><span>Always at least 1</span></div></figure>
<p>The event has positive probability in one world and zero in the other. <strong>No finite ε works.</strong></p>
<p>Clipping the <em>whole noisy answer</em> is different:</p>
\[\max\{0,c(D)+Z\}.\]
<p>First make the valid Laplace release, then transform that saved answer. This is post-processing and preserves its privacy.</p>
<p>This is an actual endterm trap. “Adds randomness” and “looks noisy” do not prove DP. Even Gaussian noise, which has no hard edge, can have unbounded tail ratios; the later approximate-DP lectures address that.</p>
''',('E Q1(d)','L pp. 4,8','W8 Q1(a.vi)'),('support mismatch','absolute noise versus clipping','pure DP tails'),('why-the-bound-holds','use-the-saved-answer'))

card('how-wrong-can-it-be','Privacy is proved. How accurate is the answer?','Build a private answer',r'''
<p>The release is \(f(D)+Z\), so its distance from the truth is exactly \(|Z|\). Scale b tells us how large this error tends to be.</p>
'''+statement('Laplace tail bound',r'''
<p>For \(Z\sim\operatorname{Laplace}(0,b)\) and \(t>0\),</p>
\[\Pr(|Z|\ge tb)\le e^{-t}.\]
<p>Read t as “how many noise scales away”. At three scales, the chance is \(e^{-3}\approx5\%\).</p>
''')+r'''
<p>Choose an allowed <strong>accuracy failure probability</strong> \(0<\beta<1\). To make \(e^{-t}=\beta\), take logs: \(t=-\ln\beta=\ln(1/\beta)\).</p>
<p>Thus, with probability at least \(1-\beta\),</p>
\[|\text{error}|\le b\ln(1/\beta).\]
<p>For our count with ε = 1, b = 1. With 95% probability, error is at most \(\ln20\approx3\) students. Dividing by 100 gives about <strong>3 percentage points</strong>.</p>
<p><strong>β concerns accuracy, not a chance that DP fails.</strong> The pure-DP guarantee still covers every output event.</p>
''',('L p. 10','H p. 17'),('Laplace tail bound','accuracy confidence','beta versus epsilon'),('an-unsafe-repair',),('laplace-tail',))

card('more-questions-more-influence','One record can affect every new question.','Build a private answer',r'''
<p>The university now wants three fractions: who cheated, who attended, and who passed. Replacing Mira’s full record could change <strong>all three answers</strong>.</p>
<p>Each fraction changes by at most \(1/n\). For k fraction queries, add those changes:</p>
\[\Delta_1\le\underbrace{1/n+\cdots+1/n}_{k\text{ answers}}=\frac{k}{n}.\]
<p>So a sufficient common Laplace scale is</p>
\[b=\frac{k}{\varepsilon n}.\]
<p>This protects the <em>entire vector</em> under a total budget ε. The k factor appears because one person can influence k released numbers.</p>
<p>Composition reaches the same result. Give each fresh query budget \(\varepsilon/k\). Its sensitivity is \(1/n\), so its noise scale is</p>
\[\frac{1/n}{\varepsilon/k}=\frac{k}{\varepsilon n}.\]
<p>The budgets add to ε. This approach also allows choosing the next query from earlier answers.</p>
<p>But “each answer is usually accurate” is weaker than “all answers are accurate together”. We need one more step.</p>
''',('L pp. 9–10'),('multiple normalized counts','joint sensitivity','budget allocation'),('how-wrong-can-it-be','fresh-answers-compose'))

card('all-errors-at-once','Many chances for one answer to go wrong.','Build a private answer',r'''
<p>Let \(Z_j\) be the noise on answer j. If we want every answer accurate, failure means <strong>at least one</strong> of the k noises is too large.</p>
<p>The <strong>union bound</strong> says the probability of at least one failure is no greater than the sum of the failure probabilities. It can overcount overlaps, which is why it is an upper bound.</p>
<p>Each Laplace tail is at most \(e^{-t}\), so</p>
\[\Pr\!\left[\max_j|Z_j|\ge tb\right]\le k e^{-t}.\]
<p>Make the right side β: divide by k, then take logs. This gives \(t=\ln(k/\beta)\). With confidence \(1-\beta\), all errors satisfy</p>
\[\max_j|Z_j|\le\frac{k}{\varepsilon n}\ln\frac{k}{\beta}.\]
<p><strong>The k outside the logarithm comes from sensitivity. The logarithm comes from controlling all failures together.</strong></p>
<p>The union bound does not require independent failures. Later answers can share noise and we can still use it. Next, that reuse will save privacy.</p>
''',('L p. 10','E Q2(c.4)'),('union bound','simultaneous accuracy','two sources of k'),('more-questions-more-influence',))

card('reuse-one-histogram','A better plan: publish once, calculate many times.','Build a private answer',r'''
<p>In our survey, adding bins B and C estimates the fraction who ever cheated. If later questions can all use sums of bins, publish <strong>one</strong> noisy histogram and reuse it.</p>
<p>Its sensitivity is 2. Each bin gets independent \(Z_i\sim\operatorname{Laplace}(0,2/\varepsilon)\). The full histogram is ε-DP; later calculations remain ε-DP by post-processing.</p>
<p>Fix a public set I of bins <em>before seeing the noise</em>. Let \(c_i\) be their true counts. The fraction estimate is</p>
\[\widehat f_I=\frac1n\sum_{i\in I}(c_i+Z_i).\]
<p>Its error is \(\frac1n\sum_{i\in I}Z_i\). Since each noise has mean zero, the estimate is <strong>unbiased</strong>: correct on average across repetitions.</p>
<p>If I contains m bins, independent variances add. With \(b=2/\varepsilon\), the error’s standard deviation—the square root of its variance—is</p>
\[\frac{\sqrt{m\cdot2b^2}}{n}=\frac{2\sqrt{2m}}{\varepsilon n}.\]
<p>With d bins total, compare growth like \(\sqrt d\) here with k for k fresh queries. Ignoring constants and confidence factors, reuse helps when \(\sqrt d\ll k\). Standard deviation is an error scale; the exam supplies a bound for high confidence.</p>
<p>All of this trusts the university with the original records. What if the students do not?</p>
''',('E Q2(a,c)','L pp. 5,7–10'),('histogram reuse','fixed-query unbiasedness','sum of independent noise'),('histogram-sensitivity','use-the-saved-answer','all-errors-at-once'))

card('protect-before-collecting','What if you do not trust the collector?','Privatize before collecting',r'''
<p>So far, the university saw everyone’s true answer and added noise to the total. In <strong>local differential privacy</strong>, each student randomizes their own answer first.</p>
<figure class="figure flow-steps" aria-label="Local privacy: true bit stays with the student; a randomized bit is sent to the university"><span>True bit stays with Mira</span><span aria-hidden="true">↓</span><strong>Her device randomizes it</strong><span aria-hidden="true">↓</span><span>University receives only the report</span></figure>
<p>The simplest rule is <strong>randomized response</strong>: tell the truth with probability q; flip the bit otherwise. With \(q=0.75\), a reported “yes” might come from either true answer.</p>
'''+rr_lab()+r'''
<p>Increasing q makes reports more useful, but more revealing. At q = 0.5 the report is a fair coin, independent of the truth. At q = 1 it reveals the bit exactly.</p>
<p>How does this tradeoff translate into the same ε definition?</p>
''',('L pp. 1,6–7','H pp. 2,9–10'),('local versus central DP','randomized response','truth probability'),('reuse-one-histogram',))

card('randomized-response-guarantee','A small probability table proves privacy.','Privatize before collecting',r'''
<p>There are only two possible outputs. Write how likely each is under the two possible true inputs:</p>
<table class="small-table"><thead><tr><th>True bit</th><th>Report 0</th><th>Report 1</th></tr></thead><tbody><tr><th>0</th><td>q</td><td>1 − q</td></tr><tr><th>1</th><td>1 − q</td><td>q</td></tr></tbody></table>
<p>For \(1/2\le q<1\), the largest between-input ratio is \(q/(1-q)\). For q = 0.75, it is \(0.75/0.25=3\).</p>
<p>The event “either output” has probability 1 in both worlds; the empty event has probability 0. We have therefore checked <strong>every possible event</strong>. The smallest valid parameter is</p>
\[\varepsilon=\ln\frac{q}{1-q}.\]
<p>The lecture writes \(q=1/2+\gamma\): γ is the extra probability of truth above a fair coin. Thus</p>
\[\varepsilon=\ln\frac{1/2+\gamma}{1/2-\gamma}.\]
<p>If all n students randomize independently, releasing their reports together is still <strong>ε-DP under one-row replacement</strong>. Only one student’s factor changes; the other n − 1 factors cancel in the ratio.</p>
<p>Repeating the question to the <em>same</em> student is different: those fresh reports compose.</p>
''',('L pp. 6–7','H pp. 8–9'),('randomized response privacy proof','gamma notation','parallel records versus repeated releases'),('protect-before-collecting','fresh-answers-compose'))

card('recover-the-population-fraction','The reports are biased in a predictable way.','Privatize before collecting',r'''
<p>Let p be the true fraction of “yes” answers. With q = 0.75, true “yes” answers stay yes 75% of the time; true “no” answers become yes 25% of the time.</p>
<p>Let \(\bar y\) be the fraction of reports saying yes. Its expected value—the average over repeated randomizations—is</p>
\[\begin{gathered}\mathbb E[\bar y]\\ =0.75p+0.25(1-p)\\ =0.25+0.50p.\end{gathered}\]
<p>For p = 0.40, the expected report fraction is 0.45. Using \(\bar y\) directly would systematically overestimate p.</p>
<p><strong>Undo the known transformation:</strong> subtract 0.25, then divide by 0.50. This gives our estimate</p>
\[\widehat p=\frac{\bar y-0.25}{0.50}.\]
<p>A report fraction of 0.45 becomes an estimate of 0.40. With general \(q=1/2+\gamma\), the same calculation gives</p>
\[\widehat p=\frac{\bar y-(1/2-\gamma)}{2\gamma}.\]
<p>This requires γ &gt; 0. A fair coin contains no information to recover. The estimate is <strong>unbiased</strong>, meaning \(\mathbb E[\widehat p]=p\); any particular run still has random error.</p>
''',('L pp. 1–2','H pp. 3–4'),('reported fraction','expectation','unbiased estimator','debiasing randomized response'),('randomized-response-guarantee',))

card('the-cost-of-local-noise','Correcting the bias also amplifies the noise.','Privatize before collecting',r'''
<p>For q = 0.75, our correction multiplies by 2. A random fluctuation of 0.01 in the report fraction becomes 0.02 in the final estimate.</p>
<p>In general, subtract the expected report fraction from the observed one:</p>
\[\widehat p-p=\frac{\bar y-\mathbb E[\bar y]}{2\gamma}.\]
<p>An estimate error of at least α therefore requires a report error of at least \(2\gamma\alpha\). Here α is our desired accuracy threshold.</p>
<p><strong>Hoeffding’s bound</strong> applies to averages of n independent values in [0, 1]: the chance of being at least u away from the expectation is at most \(2e^{-2nu^2}\).</p>
<p>Our randomized reports satisfy those conditions. Substitute \(u=2\gamma\alpha\):</p>
\[\begin{gathered}\Pr(|\widehat p-p|\ge\alpha)\\ \le2e^{-8n\gamma^2\alpha^2}.\end{gathered}\]
<p>Set the bound to β. Divide by 2, then take logs:</p>
\[\begin{gathered}e^{-8n\gamma^2\alpha^2}=\beta/2,\\8n\gamma^2\alpha^2=\ln(2/\beta).\end{gathered}\]
<p>Divide by \(8n\gamma^2\) and take the square root. With confidence \(1-\beta\),</p>
\[|\widehat p-p|\le\sqrt{\frac{\ln(2/\beta)}{8n\gamma^2}}.\]
<p>More students reduce the error. A smaller γ protects each student more strongly, but makes the correction noisier.</p>
''',('L pp. 2,10','H p. 4'),('randomized response accuracy','Hoeffding bound','noise amplification','unbiased versus accurate'),('recover-the-population-fraction','how-wrong-can-it-be'))

card('compare-the-trust-models','The place where noise enters matters.','Privatize before collecting',r'''
<p>Both methods can estimate the same class fraction. Their accuracy differs because they protect the data at different points.</p>
<figure class="figure model-pair" aria-label="Central privacy adds one noise after counting; local privacy adds independent noise before collection"><div><strong>Central privacy</strong><span>University sees true bits</span><span>→ adds one noise to the count</span><span>→ divides by n</span></div><div><strong>Local privacy</strong><span>Each student randomizes</span><span>→ university averages reports</span><span>→ corrects their known bias</span></div></figure>
<p>For central Laplace, fraction sensitivity is \(1/n\), so the error scale is \(1/(\varepsilon n)\). For randomized response, it is \(1/(\gamma\sqrt n)\), keeping the confidence level fixed.</p>
<p>To compare at the same privacy level, solve the earlier ratio equation for \(q\), then subtract \(1/2\):</p>
\[\gamma=\frac{e^\varepsilon-1}{2(e^\varepsilon+1)}.\]
<p>For small positive ε, \(e^\varepsilon\approx1+\varepsilon\): the numerator is about ε and the denominator about 4. Thus \(\gamma\approx\varepsilon/4\), giving local error scale \(1/(\varepsilon\sqrt n)\).</p>
<p><strong>Four times as many students:</strong> central error becomes roughly one quarter; local error becomes roughly one half. Local privacy removes the need to trust the collector with raw answers, at an accuracy cost.</p>
''',('L pp. 6–7,9','H pp. 9–10,16'),('central-local comparison','trust boundary','sample-size scaling'),('the-cost-of-local-noise','how-wrong-can-it-be'))

card('design-the-release','Put the pieces together: design the survey release.','Apply the ideas',r'''
<p>The university has 1,000 student records in fixed categories. It wants to publish counts and answer later questions by adding bins. Its total budget is ε = 0.5.</p>
<p>Before calculating, ask: <strong>who sees the raw data, what can one row change, and which outputs use fresh data?</strong></p>
'''+check('Trusted collector: what should it publish?',r'''
<p>One noisy histogram. A replacement changes two bins, so \(\Delta_1=2\). Add independent Laplace noise with \(b=2/0.5=4\) to each bin. The whole histogram is 0.5-DP.</p>
''')+check('Do 100 later questions spend more privacy?',r'''
<p>Reusing the saved histogram is post-processing: no extra budget. Fresh releases from the original records need composition.</p>
''')+check('Untrusted collector: what changes?',r'''
<p>For a yes/no question, randomize on each student’s device. At ε = 0.5, choose \(q\approx0.622\), then correct the report fraction. Privacy holds before collection, with larger estimation error.</p>
''')+r'''
<p>In an exam, these three design choices tell you which definition, sensitivity calculation, or theorem to use—and why it applies.</p>
''',('E Q1,Q2(a,c)','L pp. 3–11'),('exam decision process','mechanism design','histogram post-processing','local trust choice'),('compare-the-trust-models','reuse-one-histogram'))
