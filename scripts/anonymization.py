"""Data anonymization and reconstruction, with explicit source repairs."""

SOURCES = {
    'L': 'Lecture 20–21–22 · Data Anonymization and Reconstruction Attacks · typed notes, 12 PDF pages',
    'W7': 'Exercise Sheet 7 · Problems 1–3 · supplied solutions, PDF pp. 1–4',
    'DN': 'Dinur and Nissim (2003), Revealing Information while Preserving Privacy · original Theorem 3 and reconstruction algorithm · https://systems.cs.columbia.edu/private-systems-class/papers/DinurNissim2003Revealing.pdf',
    'T': 'Original teaching derivations and exact finite examples; the Hadamard construction is an explicit addition, not an exercise printed in HW7',
}
BOX_LABELS = {
    'def-k-anonymity': r'Definition 1 · \(k\)-anonymity · L p. 4',
    'def-blatant': 'Definition 2 · Blatant non-privacy · L p. 9',
    'thm-all-subsets': r'Theorem 1 · All \(2^n\) subsets and the \(4En\) bound · L pp. 9–10',
    'thm-linear': 'Theorem 2 · Linear-query reconstruction, with query-count and proof-scope clarification · L pp. 10–11',
}
SOURCE_INTRO = r'''<p>This chapter develops the data-anonymization lectures through two questions: can a released row be linked to a person, and can accurate aggregate answers reconstruct private rows? All four formal lecture boxes are retained. The relevant HW7 applications concern auxiliary-information matching, the meaning of blatant non-privacy, and noisy linear reconstruction.</p>
<p>The original Dinur–Nissim paper is checked separately from the lecture's compressed sketch. The chapter gives a simultaneous binary-candidate proof, teaches the general SVD and pseudoinverse method from HW7, and derives an explicit Hadamard construction for efficient reconstruction. The latter uses exactly \(n\) subset queries for power-of-two sizes, and fewer than \(2n\) after padding. It is not presented as a proof of an arbitrary-size, exactly-\(n\)-query linear-program claim.</p>'''
SOURCE_CONTEXT = r'''<p>Queries return fractions normalized by the original number of private records \(n\); an error bound \(E\) therefore corresponds to count error \(nE\). Errors may be correlated, biased or chosen adversarially within their bound. The original source PDFs are not republished. No membership-inference material is included.</p>'''
SOURCE_ISSUES = [
    r'\(k\)-anonymity is a property of a released table relative to specified quasi-identifiers. It does not imply an unconditional \(1/k\) identity probability, equal posterior weights, or uncertainty about sensitive attributes.',
    r'Vaccination does not logically exclude influenza. The background-knowledge example explicitly assumes independently established knowledge that the target does not have flu.',
    r'The number of possible demographic combinations alone does not establish an empirical uniqueness rate. The route explains linking mechanisms without deriving the source’s reported percentage from that counting heuristic.',
    r'The downcoding example specifies a minimal-range release algorithm. Its exact-endpoint inference is not asserted for every generalization method.',
    r'HW7 Q2 samples \(k\) distinct coordinates. If two rows agree on \(a\) of \(m\) coordinates, the exact match probability is \(\binom ak/\binom mk\), at most \((a/m)^k\). The power expression is exact for independent sampling with replacement, and an upper bound here. The finite profile lab reveals a chosen prefix, not random coordinates.',
    r'HW7 Q2(b) requires a sufficiently similar row, not unique identification: with the stated sample threshold, every surviving row is close except with probability \(\alpha\). Q2(c) adds the sparse-database condition and uniform target selection to obtain exact recovery with probability at least \(1-\beta-\alpha\). The two guarantees are taught separately.',
    r'HW7 Q1(b) asks whether secure computation can hide the identity that the minimum-salary task expressly outputs. The diagnosis-count subtraction is a separate teaching example. The example exposing only the first private bit belongs to Q1(d); in its two-database proof the two error counts sum to at least \(n-1\), because a wrong guess at the shared first position adds two further mistakes.',
    r'The all-subsets consistency condition includes an absolute value. Its proof budgets error on both the true and guessed databases before splitting upward and downward mistakes.',
    r'At \(E=1/401\), the \(4En\) bound permits at most \(4/401\approx0.9975\%\) wrong entries and guarantees at least \(397/401\approx99.0025\%\) correct. Constant error fraction is not itself the asymptotic \(o(n)\) requirement.',
    r'The lecture’s Theorem 2 states \(n\) queries, while the original Dinur–Nissim Theorem 3 algorithm uses \(n(\log n)^2\) random queries and a fractional linear program followed by rounding. The lecture’s informal \(n\)-query sketch does not supply that efficient proof.',
    r'A random sum with standard deviation proportional to \(\sqrt n\) is not beyond a fixed multiple of \(\sqrt n\) with probability tending to one. The needed anti-concentration statement bounds a shrinking window. The route states the binomial point-mass tool and applies a union bound to every far binary candidate simultaneously.',
    r'Binary candidate search can take exponential time. An LP permits real coordinates in \([0,1]\), so a union bound over binary candidates is not by itself a proof for every fractional feasible solution.',
    r'HW7 Q3(a) defines the normalized matrix \(\mathbf A=\mathbf Q/n\). Consequently a hypothesized smallest singular value of order \(n^{-1/2}\) for \(\mathbf Q\) becomes order \(n^{-3/2}\) for \(\mathbf A\); the solution to Q3(d) omits this scaling. Its square-random-matrix high-probability premise also must not be reused as an unqualified fact.',
    r'The Hadamard repair uses legal subset queries, including the total. Converting a subset answer to a signed answer produces error at most \(3E\), not \(E\). General-size padding keeps normalization by the original \(n\).',
    r'Rounding at \(1/2\), including ties, makes each wrong bit contribute at least \(1/4\) to squared error. The bound is \(4\lVert\widehat{\boldsymbol s}-\boldsymbol s\rVert_2^2\), rather than a bound on the unsquared norm.',
    r'The deck illustrates HW7 Q1(a)’s noise idea using explicitly unnormalized singleton counts; the exercise writes Ans(S) without fixing that convention locally. The two possible output sets remain disjoint despite the large noise, and the normalization must be stated when listing their values.',
]


def statement(title, body):
    return f'<section class="statement"><h2>{title}</h2>{body}</section>'


def groups_lab():
    return r'''<div class="lab anon-lab" data-course-lab="groups">
<label class="lab-controls">Released age precision
<select data-param="level" aria-label="Precision of the released age"><option value="exact">Exact age</option><option value="decades" selected>Decade</option><option value="hidden">Age hidden</option></select></label>
<table class="anon-table"><thead><tr><th>Released age</th><th>Diagnosis</th></tr></thead><tbody>
<tr><td data-value="age0">20–29</td><td>Flu</td></tr><tr><td data-value="age1">20–29</td><td>Heart condition</td></tr>
<tr><td data-value="age2">40–49</td><td>Cancer</td></tr><tr><td data-value="age3">40–49</td><td>Cancer</td></tr>
</tbody></table><p class="lab-readout">Smallest age group: \(k=\)<output data-value="k">2</output>.</p>
<noscript><p>The static table releases decades.</p></noscript></div>'''


def profile_lab():
    return r'''<div class="lab anon-lab" data-course-lab="profile">
<label class="lab-controls">Known leading positions \(k\): <output data-value="known">2</output>
<input type="range" min="0" max="4" step="1" value="2" data-param="known" aria-label="Number of leading positions observed"></label>
<table class="anon-table anon-profile"><thead><tr><th>Row</th><th>\(1\)</th><th>\(2\)</th><th>\(3\)</th><th>\(4\)</th></tr></thead><tbody>
<tr data-row="0"><th>\(\boldsymbol r_1\)</th><td>\(1\)</td><td>\(0\)</td><td>\(1\)</td><td>\(1\)</td></tr>
<tr data-row="1"><th>\(\boldsymbol r_2\)</th><td>\(1\)</td><td>\(0\)</td><td>\(0\)</td><td>\(1\)</td></tr>
<tr data-row="2" class="anon-rejected"><th>\(\boldsymbol r_3\)</th><td>\(1\)</td><td>\(1\)</td><td>\(1\)</td><td>\(0\)</td></tr>
<tr data-row="3" class="anon-rejected"><th>\(\boldsymbol r_4\)</th><td>\(0\)</td><td>\(0\)</td><td>\(1\)</td><td>\(1\)</td></tr>
</tbody></table><p class="lab-readout">Matching rows: <output data-value="matches">2</output>. The target is \(\boldsymbol r_1\).</p>
<noscript><p>The first two positions are known in the static example.</p></noscript></div>'''


def ages_lab():
    return r'''<div class="lab anon-lab" data-course-lab="ages">
<label class="lab-controls">Youngest age \(A\): <output data-value="younger">20</output>
<input type="range" min="0" max="30" step="1" value="20" data-param="younger" aria-label="Youngest of the three ages"></label>
<div class="anon-values"><div><span>\(A\)</span><output data-value="young">20</output></div><div><span>\(B\)</span><output data-value="middle">30</output></div><div><span>\(C\)</span><output data-value="older">82</output></div></div>
<p class="lab-readout">Sum: <output data-value="sum">132</output> years. Mean: <output data-value="mean">44</output> years. Every slider position satisfies both published statistics.</p></div>'''


def witness_lab():
    return r'''<div class="lab anon-lab" data-course-lab="witness">
<div class="anon-controls"><label class="lab-controls">Upward errors \(u\): <output data-value="upward">2</output><input type="range" min="0" max="4" step="1" value="2" data-param="upward" aria-label="Zero bits guessed as one"></label>
<label class="lab-controls">Downward errors \(d\): <output data-value="downward">2</output><input type="range" min="0" max="4" step="1" value="2" data-param="downward" aria-label="One bits guessed as zero"></label></div>
<p>Wrong bits: <output data-value="mistakes">4</output>. Largest subset-answer gap: <output data-value="gap">0.250</output>.</p>
<div class="anon-gap-track" role="img" aria-label="Largest answer gap on a scale from zero to one half; the marker is the compatibility limit of one quarter"><div data-bar="gap" style="width:50%"></div><span class="anon-gap-limit"></span></div>
<div class="anon-scale"><span>\(0\)</span><span>\(2E=1/4\)</span><span>\(1/2\)</span></div>
<p class="lab-readout" data-value="status">A common bounded-error transcript is possible.</p><noscript><p>The static candidate has \(u=d=2\).</p></noscript></div>'''


def hadamard_lab():
    return r'''<div class="lab anon-lab" data-course-lab="hadamard">
<label class="lab-controls">Normalized error \(E\): <output data-value="error">0.050</output><input type="range" min="0" max="0.30" step="0.025" value="0.05" data-param="error" aria-label="Maximum normalized query error"></label>
<label class="lab-controls">Signs of the four query errors<select data-param="pattern" aria-label="Pattern of query errors"><option value="mixed" selected>First negative, others positive</option><option value="same">All positive</option></select></label>
<table class="anon-table"><thead><tr><th>True bit</th><th>Estimate</th><th>Rounded</th></tr></thead><tbody>
<tr><td>\(1\)</td><td data-value="estimate0">1.400</td><td data-value="rounded0">1</td></tr>
<tr><td>\(0\)</td><td data-value="estimate1">−0.200</td><td data-value="rounded1">0</td></tr>
<tr><td>\(1\)</td><td data-value="estimate2">0.800</td><td data-value="rounded2">1</td></tr>
<tr><td>\(0\)</td><td data-value="estimate3">−0.200</td><td data-value="rounded3">0</td></tr>
</tbody></table><p class="lab-readout">Wrong bits: <output data-value="errors">0</output>. Error length: <output data-value="length">0.5292</output>, at most <output data-value="radius">0.6000</output> by the proved bound.</p><noscript><p>The static errors use \(E=0.05\), negative on the total query and positive on the other three.</p></noscript></div>'''


CARDS = []
REASONING_AUDIT = {}
ALIASES = {}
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

section('From released rows to identified people')

card('released-answer', 'First ask what the released answer reveals', r'''
<p>A hospital stores one record per patient. The organization holding the original records is the <strong>curator</strong>; someone receiving statistics is an <strong>analyst</strong>. We trust the curator with the records. The question is what its published answers reveal to the analyst.</p>
<p>Let \(n\) be the number of patients. Write \(s_i=1\) if patient \(i\) has a diagnosis and \(s_i=0\) otherwise. This zero-or-one value is a <strong>bit</strong>. Adding all \(n\) bits gives the diagnosed count:</p>
\[c=\sum_{i=1}^{n}s_i.\]
<p>Suppose the analyst knows that everyone except Alice contributes a total of \(r=6\). A released count \(c=7\) determines Alice's bit: \(c-r=1\). Hiding the computation cannot remove information contained in its answer.</p>
<p><strong>HW7 Q1(b)</strong> asks whether secure computation can hide who has the lowest salary when that identity is the requested output. It cannot: even an ideal protocol reveals the agreed answer. This is the same limitation, although the salary question concerns a minimum, not a total.</p>
<p>We therefore need to examine the released information itself, together with what the observer already knows.</p>
''', ['L pp. 1–2; W7 Q1(b)'], ['An allowed answer can reveal a private record'], 'Separate the trusted-curator model from output inference; work the diagnosis subtraction and state the actual minimum-salary homework scenario without relabeling the teaching example.')

card('pseudonyms-and-linking', 'Removing a name does not remove every identifier', r'''
<p>A released table contains age, postcode and diagnosis but no names. An observer knows Alice is included and knows her age and postcode. If only one row matches those accurate facts, its diagnosis is Alice's.</p>
<p>This is a <strong>linking attack</strong>: additional information connects a person to a released record. The lecture's taxi and movie-rating examples use known locations, times or ratings.</p>
<p>A <strong>pseudonym</strong> is a replacement label, such as a randomly assigned patient number. Reusing it connects that patient's records. The recorded attributes may still identify her.</p>
<p>A <strong>hash function</strong> converts an input into a fixed-length output. It is deterministic: the same input always gives the same output. If a public hash labels a small set of possible identifiers, an attacker can hash each candidate and compare with the released label. A unique match reveals the identifier without reversing the calculation.</p>
<p>The attacker can therefore recover an identifier or match the remaining attributes. A replacement label alone prevents neither route.</p>
''', ['L pp. 2–4'], ['Pseudonyms leave auxiliary-information linking possible'], 'Develop the two distinct linking routes through the same released-record setting; define deterministic behavior at first use rather than assume the word explains the attack.')

card('k-anonymity', 'Make identifying patterns repeat', r'''
<p>Choose the <strong>quasi-identifiers</strong>: columns an observer may use to match a person, such as age and postcode. Rows equal on all these released columns form an <strong>anonymity group</strong>. Choose an integer \(k\ge1\) as the minimum group size.</p>
''' + statement(r'Definition 1 · \(k\)-anonymity', r'''<p>A released table is \(k\)-anonymous if every row has at least \(k-1\) other rows matching it on all specified quasi-identifiers.</p>''') + r'''
<p>Here age is the only quasi-identifier, with exact values \(21,23,41,43\). <strong>Generalization</strong> replaces an exact value by a range; <strong>suppression</strong> removes it.</p>
''' + groups_lab() + r'''
<p>With decades, each age group contains two rows, so \(k=2\). Exact ages give \(k=1\); hiding age gives \(k=4\). The smallest group determines the guarantee for every row. Matching rows need not be equally likely identities.</p>
''', ['L Definition 1, pp. 4–5; W7 Q1(c)'], ['k-anonymity constrains group sizes for specified columns'], 'Count the matching rows under each release and distinguish those counts from probabilities of identity.', ['def-k-anonymity'])

card('attribute-disclosure', 'A hidden row identity can still reveal the diagnosis', r'''
<p>In the previous table, both patients in their forties have cancer. If Alice is known to belong to that group, her diagnosis is known even though the observer cannot tell which of the two rows is hers.</p>
<p>This is a <strong>homogeneity attack</strong>. “Homogeneous” means that the sensitive values within the group are all the same. The \(k\)-anonymity requirement only constrains the identifying columns, so it allows this disclosure.</p>
<p>Now examine the group with flu and a heart condition. Suppose the observer has independently established that Alice does not have flu. Only the heart-condition row remains possible. This is a <strong>background-knowledge attack</strong>: a fact outside the released table rules out one of its candidate rows.</p>
<p>The exclusion needs evidence: vaccination alone does not rule out flu. Background information can also change plausibility without establishing certainty.</p>
<p>Group size therefore does not describe what an observer can infer about sensitive attributes. Another released table can supply information too.</p>
''', ['L attacks, p. 5'], ['Attribute disclosure does not require unique row identification'], 'Evaluate every remaining candidate diagnosis, then show how a separately justified exclusion changes that candidate set.')

card('release-intersection', 'Combine the possibilities from two releases', r'''
<p>Alice appears in two tables about the same unchanged diagnosis. Each table puts her in a group of two matching rows. The first group contains flu and a heart condition; the second contains flu and a virus.</p>
<p>A <strong>set</strong> collects possible values without counting repetitions. Let \(A\) and \(B\) be the possible diagnoses from the two tables:</p>
\[\begin{gathered}
A=\{\text{flu},\text{heart}\},\\
B=\{\text{flu},\text{virus}\}.
\end{gathered}\]
<p>Alice's diagnosis must occur in both sets. Their <strong>intersection</strong>, written \(A\cap B\), consists of values belonging to both:</p>
\[A\cap B=\{\text{flu}\}.\]
<p>Thus two individually \(2\)-anonymous releases can jointly reveal her diagnosis. This is a <strong>composition attack</strong>. It does not require matching the exact row positions across the tables.</p>
<p>The argument depends on Alice being present in both tables, correct identification of her two groups, and the diagnosis referring to the same fact. If her diagnosis changed between releases, intersecting the values would not be justified.</p>
''', ['L composition attack, p. 5'], ['Two releases can eliminate each other’s uncertainty'], 'Define intersection and compute the single common diagnosis under explicitly shared-record assumptions.')

card('algorithm-aware-release', 'An algorithm can expose exact ages', r'''
<p>An observer may know how the anonymization algorithm chose its ranges. A <strong>downcoding attack</strong> uses that knowledge to infer more precise original values.</p>
<p>Consider this specific rule for a two-person group: publish the smallest closed age interval containing both exact ages. “Closed” means its endpoints are included. If the ages are \(a\le b\), the released interval is \([a,b]\), and both rows receive that same interval.</p>
<p>If the release is \([21,23]\), the two exact ages must be \(21\) and \(23\). Why? The smallest covering interval starts at the youngest age and ends at the oldest age. With only two people, these are exactly their two ages. If the observer also knows one person's age is \(21\), the other's must be \(23\).</p>
<p>Both released rows match on age, satisfying \(2\)-anonymity for that column. The algorithm nevertheless exposes exact endpoint information.</p>
<p>This conclusion is specific to the stated minimal-interval rule. An algorithm that always rounds ages to fixed decades can output \([20,29]\) even when neither endpoint is an actual age. We must analyze the algorithm's real rule before making the deduction.</p>
''', ['L downcoding, pp. 5–6; T specified two-person example'], ['An algorithm’s range-selection rule can reveal original values'], 'Use minimality to identify the minimum and maximum of a two-person group and contrast with a fixed-range rule to delimit the claim.')

section('Matching partial profiles')

card('partial-profiles', 'A few known attributes can identify a long profile', r"""
<p>A <strong>vector</strong> is an ordered list of values; a <strong>coordinate</strong> is one position in it. A binary profile \(\boldsymbol r=(r_1,\ldots,r_m)\) records \(m\) zero-or-one attributes. HW7 Q2 uses transaction profiles, whose entries may be more general values. The matching rule is the same.</p>
<p>A candidate survives only if it matches the target at every known position. Here the target is \(\boldsymbol r_1\). Following HW7, let \(k\) count revealed positions; its meaning here differs from group size in \(k\)-anonymity.</p>
""" + profile_lab() + r"""
<p>Two known positions leave rows \(1\) and \(2\). Position \(3\) distinguishes them. The control reveals a fixed prefix; the homework instead chooses distinct positions uniformly at random, so every permitted choice is equally likely.</p>
<p>We first calculate how often a wrong row survives, then distinguish finding a similar row from recovering the exact target.</p>
""", ['W7 Q2; T fixed-prefix interactive example'], ['A profile is filtered by agreement at all observed coordinates'], 'Use the visible binary profile to teach matching, then explicitly transition to the homework general-valued profiles, random coordinate selection and original sample-count symbol k.')

card('sampling-without-replacement', 'Count false matches when positions cannot repeat', r'''
<p>In <strong>HW7 Q2(a)</strong>, suppose the target and a competing row agree on \(a\) of their \(m\) positions. Reveal \(k\) distinct uniformly selected positions, where \(1\le k\le m\). The false row survives only if all selected positions agree.</p>
<p>The first choice agrees with probability \(a/m\). <strong>Conditional probability</strong> means probability after restricting to an already specified outcome. Given that this first choice agreed, only \(a-1\) agreements remain among \(m-1\) positions. The next agreement probability is therefore \((a-1)/(m-1)\).</p>
<p>To agree at every choice, we multiply these successive conditional probabilities:</p>
\[\Pr[\text{all agree}]
=\prod_{j=0}^{k-1}\frac{a-j}{m-j}.\]
<p>The product sign means multiply one factor for each \(j=0,\ldots,k-1\). If \(k>a\), survival is impossible. Otherwise each factor is at most \(a/m\), since \(m(a-j)\le a(m-j)\) follows from \(a\le m\). Hence</p>
\[\Pr[\text{all agree}]\le(a/m)^k.\]
<p>In the homework, a fraction \(\alpha\) of positions differ, so \(a/m=1-\alpha\) and the bound is \((1-\alpha)^k\). For \(m=5,a=3,k=2\), the exact value is \((3/5)(2/4)=0.3\), below \((3/5)^2=0.36\).</p>
''', ['L linking attacks, pp. 2–5; W7 Q2(a)'], ['Sampling distinct positions requires conditional multiplication'], 'Teach successive conditional probabilities for distinct draws, derive the product bound and connect it to the exact homework sampling symbol.')

card('linking-probability', 'Find a sufficiently similar row before asking for exact identity', r'''
<p><strong>HW7 Q2(b)</strong> asks for a row agreeing with the target on at least a fraction \(1-\alpha\) of positions, where \(0<\alpha<1\). Exact identification is not required. Call a row <strong>far</strong> if it differs on more than \(\alpha m\) positions.</p>
<p>A far row agrees on fewer than \((1-\alpha)m\) positions. The preceding calculation bounds its survival probability by \((1-\alpha)^k\). The <strong>union bound</strong> adds event probabilities to bound the chance that any event happens; overlapping outcomes only make that sum larger. Among \(n\) rows,</p>
\[\begin{gathered}
\Pr[\text{some far row survives}]\\
\le n(1-\alpha)^k.
\end{gathered}\]
<p>To make this less than \(\alpha\), divide by \(n\) and take natural logarithms. The natural logarithm \(\ln x\) is the exponent on \(e\approx2.718\) that gives \(x>0\). It increases with \(x\), and \(\ln(x^k)=k\ln x\). Thus</p>
\[\begin{gathered}
k\ln(1-\alpha)<\ln(\alpha/n),\\
k>\frac{\ln(\alpha/n)}{\ln(1-\alpha)}.
\end{gathered}\]
<p>The inequality reverses when dividing by \(\ln(1-\alpha)<0\). Choose an integer \(k\le m\) above this threshold. Return any matching row: one exists because the target matches. Except with probability \(\alpha\), every matching row is sufficiently similar, even if several remain.</p>
''', ['L linking attacks, pp. 2–5; W7 Q2(b)'], ['Approximate profile recovery does not require unique identification'], 'Define far candidates, union-bound only their survival, solve the logarithmic threshold and prove why choosing any matching row achieves the actual approximate-recovery homework goal.')

card('sparse-profile-linking', 'Separate unusual targets from failed random sampling', r'''
<p><strong>HW7 Q2(c)</strong> calls a database <strong>\((\alpha,\beta)\)-sparse</strong> if at most a fraction \(\beta\) of its rows have another row agreeing on at least a fraction \(1-\alpha\) of positions. Here \(0\le\beta\le1\), and \(\alpha\) is the preceding similarity tolerance. “Sparse” concerns nearby alternatives, not the number of ones within a row.</p>
<p>Choose the target uniformly from the dataset. With probability at least \(1-\beta\), it has no sufficiently similar alternative. Choose \(k\) observed positions as before. Except with probability \(\alpha\), no far row survives.</p>
<p>When both conditions hold, the target is the only matching row: any surviving alternative would have to be similar, but none exists. The preceding algorithm therefore recovers the target exactly.</p>
\[\begin{gathered}
\Pr[\text{exact recovery}]\\
\ge1-\beta-\alpha.
\end{gathered}\]
<p>We subtracted bounds on the two failures, using the union bound. They need not be independent. The separation condition upgrades the approximate-recovery guarantee to exact recovery.</p>
''', ['L linking attacks, pp. 2–5; W7 Q2(c)'], ['A sparse profile table upgrades approximate recovery to exact recovery'], 'State the actual Q2(c) sparse-database condition, reuse the Q2(b) matching algorithm and combine approximate-match failure with exceptional-target failure without assuming independence.')

section('Aggregate answers become constraints')

card('aggregate-constraints', 'An average and a median restrict the original records', r'''
<p>Suppose the curator releases only statistics about three ages, ordered as \(A\le B\le C\). Their mean is \(44\), and their median is \(30\). The <strong>mean</strong> adds the values and divides by their number; the <strong>median</strong> is the middle value after sorting.</p>
<p>Translate each release into an equation:</p>
\[\frac{A+B+C}{3}=44,\qquad B=30.\]
<p>Multiplying the first equation by \(3\) gives a total of \(132\). Subtracting the known middle age gives \(A+C=102\), so \(C=102-A\).</p>
''' + ages_lab() + r'''
<p>If ages are nonnegative integers, the ordering requires \(0\le A\le30\). Every such \(A\) gives a valid \(C\ge72\), leaving \(31\) possible sorted triples. These two statistics restrict the records but do not identify one exact triple. Additional overlapping statistics can impose further constraints.</p>
''', ['L census example, pp. 6–7; T three-age calculation'], ['Aggregate releases translate into simultaneous constraints'], 'Define mean and median, derive the total and residual sum, and count the 31 integer triples rather than implying complete recovery.')

card('differencing', 'Subtract overlapping totals to isolate one person', r'''
<p>Let \(S\) be a set of patients and let \(i\) be one patient in that set. Write \(S\setminus\{i\}\) for the same set with patient \(i\) removed. An exact diagnosis count for \(S\), followed by an exact count for this smaller set, reveals \(s_i\).</p>
\[\begin{gathered}
\sum_{j\in S}s_j\\
=s_i+\sum_{j\in S\setminus\{i\}}s_j.\end{gathered}\]
<p>The notation \(j\in S\) means “indices belonging to \(S\)”. Subtract the smaller-set sum from both sides. Every other bit cancels; only \(s_i\) remains.</p>
<p>For example, counts \(17\) and \(16\) reveal \(s_i=1\). This <strong>differencing attack</strong> works even if each answer describes a large group. Suppressing direct one-person queries does not prevent the analyst from constructing a one-person difference.</p>
<p>If the two released counts have errors \(e_1\) and \(e_2\), their difference is \(s_i+e_1-e_2\). Thus the amount and structure of error matter. We now specify the query model and an explicit error bound before analyzing more powerful attacks.</p>
''', ['L aggregate attacks and query model, pp. 6–9'], ['Overlapping totals can expose a single private bit'], 'Write the two index sets explicitly and cancel the common terms, retaining both errors in the noisy version.')

card('query-model', 'Represent a counting query as a selection vector', r'''
<p>We now study aggregate queries rather than released rows. In the lecture, record \(i\) contains public information \(z_i\) and one private bit \(s_i\). The public identifiers are distinct and known to the analyst.</p>
<p>A <strong>predicate</strong> \(\phi\) is a yes-or-no test: \(\phi(z_i)=1\) selects person \(i\), and \(\phi(z_i)=0\) excludes them. The lecture's normalized query is</p>
\[f_\phi(D)=\frac1n\sum_{i=1}^{n}\phi(z_i)s_i.\]
<p>Each selected bit contributes once; each excluded bit is multiplied by zero. Write \(v_i=\phi(z_i)\), collecting the selections into \(\boldsymbol v\) and the private bits into \(\boldsymbol s\). The <strong>dot product</strong> multiplies corresponding entries and adds them. We can therefore write the same query more briefly as</p>
\[f_{\boldsymbol v}(\boldsymbol s)
=\frac{\boldsymbol v\cdot\boldsymbol s}{n}.\]
<p>For \(\boldsymbol s=(1,0,1,1)\) and \(\boldsymbol v=(1,1,0,0)\), the numerator is \(1+0+0+0=1\), giving \(1/4\). The denominator is all \(n=4\) records, not the two selected records.</p>
<p>The upcoming attacks assume arbitrary predicates on the known identifiers. They can therefore select any subset of people. A restricted query interface may not permit these attacks.</p>
''', ['L normalized counting query, pp. 8–9; W7 Q3(a)'], ['A query is a normalized dot product with a public selection vector'], 'Begin with the lecture public/private record model and exact predicate notation, then derive the selection-vector shorthand and explain normalization on the same numeric example.')

card('bounded-error', 'State exactly how inaccurate each answer may be', r'''
<p>Write \(y_{\boldsymbol v}\) for the lecture's noisy reply \(\operatorname{Ans}(\phi)\). Then \(y_{\boldsymbol v}=f_{\boldsymbol v}(\boldsymbol s)+e_{\boldsymbol v}\), where \(e_{\boldsymbol v}\) is its signed error. We assume \(|e_{\boldsymbol v}|\le E\) for a fixed \(E\ge0\). Absolute value measures distance from zero: the reply lies within \(E\) of the true normalized answer.</p>
<p>Multiplying an answer by \(n\) turns it into a count. Its error can then be as large as \(nE\). These are different units.</p>
<p>Consider selecting one person. If their bit is \(0\), the possible replies lie in \([-E,E]\). If it is \(1\), they lie in \([1/n-E,1/n+E]\). The intervals do not overlap when</p>
\[\begin{gathered}
E<1/n-E,\\
2E<1/n,\\ E<1/(2n).
\end{gathered}\]
<p>At such small error, even one query identifies the bit by checking which interval contains the reply.</p>
<p>Later attacks allow larger errors. Only their magnitude is bounded: errors may consistently lean one way, depend on one another, or be fixed instead of random. We will not assume averaging makes them cancel.</p>
''', ['L error model, p. 9; W7 Q3(a)'], ['A bounded normalized error has a definite count scale'], 'Convert units and solve the interval-separation inequality while keeping the noise assumptions explicit.')

card('blatant-nonprivacy', 'Define what it means to recover almost the whole database', r'''
<p>An attacker outputs guessed bits \(\widetilde{\boldsymbol s}\). Count the positions where the guess differs from the true vector \(\boldsymbol s\). This count is their <strong>Hamming distance</strong>.</p>
''' + statement('Definition 2 · Blatant non-privacy', r'''<p>A curator is blatantly non-private if an attacker can, for every database, reconstruct all but \(o(n)\) private bits with probability \(1-o(1)\).</p>''') + r'''
<p>The notation \(b_n=o(n)\) means \(b_n/n\to0\) as the database size \(n\) grows. The arrow means this ratio approaches zero. For example, \(\sqrt n\) errors are allowed because \(\sqrt n/n=1/\sqrt n\to0\). A fixed \(1\%\) error rate is not \(o(n)\), because its ratio stays \(0.01\).</p>
<p>Likewise, a failure probability is \(o(1)\) when it approaches zero. There are two separate requirements: the fraction of wrong bits shrinks, and the chance of failing that recovery guarantee shrinks. “For every database” prevents an attacker from claiming success merely because it always guesses a particularly common dataset.</p>
<p>This is a severe privacy failure. Its absence is a weak promise: a mechanism might expose one person's bit exactly while making full reconstruction impossible.</p>
''', ['L Definition 2, p. 9; W7 Q1'], ['Blatant non-privacy requires two vanishing error quantities'], 'Define the distance and both little-o limits, compare square-root and fixed-percentage errors, and retain the every-database quantifier.', ['def-blatant'])

card('all-subset-attack', 'Search for a database compatible with every answer', r'''
<p>Each of the \(n\) positions is either selected or omitted, so there are \(2^n\) subsets. Imagine asking all of them and storing their replies \(y_{\boldsymbol v}\).</p>
<section class="statement"><h2>Theorem 1 · All-subsets reconstruction</h2><p>If every normalized reply has error at most \(E\), an attacker with all \(2^n\) subset replies can find a binary guess with at most \(4En\) wrong bits.</p></section>
<p>Write \(\widetilde{\boldsymbol s}\) for a guessed private vector, as in the lecture. The attacker tests each binary guess. It is <strong>feasible</strong>, meaning compatible with the replies, if</p>
\[\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})-y_{\boldsymbol v}\right|\le E.\]
<p>This must hold for every selection \(\boldsymbol v\). The true vector satisfies it by the error assumption, so the search can return the first feasible guess.</p>
<p>Why must the guess be close? A subset containing its extra ones separates the guessed and true answers. A subset of missing ones does the same for the opposite mistakes. Both subsets were queried. We next use them to prove the \(4En\) bound.</p>
<p>This attack uses exponentially many queries and candidate tests; later constructions reduce those costs.</p>
''', ['L Theorem 1 and attack, pp. 9–10'], ['An exhaustive consistency search always has a feasible candidate'], 'Keep the lecture guessed-vector notation through feasibility, existence and the separating-subset explanation; motivate both directions of the subsequent error proof.', ['thm-all-subsets'])

card('four-en-proof', 'Budget for both answers before counting the wrong bits', r'''
<p>Both a feasible guess's predicted answer and the true answer are within \(E\) of the same reply \(y_{\boldsymbol v}\). The <strong>triangle inequality</strong> says their distance is at most the sum of those two distances. Hence</p>
\[\begin{gathered}
\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})-f_{\boldsymbol v}(\boldsymbol s)\right|\\
\le E+E=2E.
\end{gathered}\]
<p>The lecture separates mistakes according to the true bit. Let \(S_0\) contain positions where the truth is \(0\) but the guess is \(1\), and let \(u\) be their number. Querying exactly \(S_0\) gives true answer \(0\) and guessed answer \(u/n\). Thus \(u/n\le2E\), or \(u\le2En\).</p>
<p>Let \(S_1\) contain positions where the truth is \(1\) but the guess is \(0\), and let \(d\) be their number. That query gives true answer \(d/n\) and guessed answer \(0\), so \(d\le2En\).</p>
<p>Every wrong bit belongs to exactly one of these sets. Adding their sizes gives</p>
\[\begin{gathered}
u+d\le2En+2En\\
=4En.
\end{gathered}\]
<p>The attacker need not know these sets: all subsets were queried. The sets are used in the proof to show that any feasible guess must be close. If \(E\to0\), its wrong fraction is at most \(4E\to0\), giving the required \(o(n)\) mistakes.</p>
''', ['L Theorem 1 proof, p. 10'], ['Separate upward and downward mistakes yield the four-En bound'], 'Use the lecture S0/S1 and guessed-vector notation consistently; derive the two error counts separately and distinguish the proof witness from information available to the attacker.')

card('reconstruction-budget', 'See when a wrong candidate can share the same replies', r'''
<p>Take \(n=8\) and \(E=1/8\). The candidate makes \(u\) upward mistakes and \(d\) downward mistakes. A subset can collect all upward mistakes, all downward mistakes, or a mixture whose signed contributions cancel. The largest possible normalized answer gap is therefore \(\max(u,d)/8\).</p>
<p>A common reply can be within \(E\) of both answers exactly when their gap is at most \(2E=1/4\). Necessity follows from the triangle inequality. Sufficiency follows by taking the midpoint of the two answers for every query.</p>
''' + witness_lab() + r'''
<p>Both \(u\) and \(d\) can be \(2\), giving four mistakes while remaining compatible. This shows why we must bound both directions separately.</p>
<p>At the lecture's \(E=1/401\), the theorem guarantees at least \(397/401\approx99.0025\%\) correct bits. A fixed percentage does not meet the vanishing-fraction definition.</p>
''', ['L Theorem 1, p. 10; T exact eight-bit feasibility calculation'], ['A common bounded-error transcript exists exactly at the two-error distance bound'], 'Compute the maximum signed subset discrepancy and prove midpoint sufficiency as well as triangle-inequality necessity.')

section('Why fewer queries can suffice')

card('linear-query-theorem', 'Separate the number of questions from the recovery algorithm', r'''
<p>The all-subsets attack uses exponentially many queries: doubling \(n\) squares \(2^n\). The next result says that far fewer questions can already expose almost all bits.</p>
''' + statement('Theorem 2 · Lecture statement', r'''<p>If an attacker can ask \(n\) counting queries and every normalized answer has error \(E=o(1/\sqrt n)\), the curator is blatantly non-private.</p>''') + r'''
<p>The error condition means \(E\sqrt n\to0\). It is stronger than merely \(E\to0\): for example, \(E=1/n\) satisfies it, whereas \(E=1/\sqrt n\) does not.</p>
<p>We first prove that \(n\) random queries suffice for binary candidate search. This limits the questions but may still require trying \(2^n\) candidates.</p>
<p>The original Dinur–Nissim paper gives an efficient method using \(n(\log n)^2\) random queries and guesses with coordinates between zero and one. Our binary-candidate proof does not establish that algorithm. Later we derive an efficient explicit construction with \(n\) queries for power-of-two sizes, and fewer than \(2n\) for other sizes.</p>
<p>Few queries need not mean little computation.</p>
''', ['L Theorem 2, pp. 10–11; DN Theorem 3 and query phase'], ['The square-root error threshold supports reconstruction with few queries'], 'Translate the little-o condition and distinguish lecture query count, binary search complexity, original-paper algorithm and the later explicit construction.', ['thm-linear'])

card('random-query-counting', 'Express one random query as a sum of independent bits', r'''
<p>Fix a wrong candidate \(\widetilde{\boldsymbol s}\), and let \(h\) be its number of disagreements with the truth. Form a random query by selecting each person independently with probability \(1/2\). Independence means that the selection probability at one position remains \(1/2\) after the other selections are known.</p>
<p>The unnormalized difference between the guessed and true answers is</p>
\[X=\sum_{i=1}^{n}v_i(\widetilde s_i-s_i).\]
<p>Matching positions contribute zero. Each upward mistake contributes \(v_i\); each downward mistake contributes \(-v_i=(1-v_i)-1\). If there are \(d\) downward mistakes, this rewrites \(X\) as</p>
\[X=U_1+\cdots+U_h-d,\]
<p>where each \(U_j\) is an independent bit equally likely to be \(0\) or \(1\). Replacing a fair bit by \(1\) minus itself preserves those properties.</p>
<p>The sum before subtracting \(d\) has a <strong>binomial distribution</strong>. To get value \(r\), exactly \(r\) of the \(h\) bits must equal \(1\). There are \(\binom hr\) such patterns among \(2^h\) equally likely patterns; the notation \(\binom hr\) counts ways to select \(r\) positions from \(h\). Thus its probability is \(\binom hr/2^h\).</p>
''', ['L random-query sketch, pp. 10–11; T explicit shifted-binomial reduction'], ['A random query difference is a shifted binomial sum'], 'Rewrite each negative Bernoulli contribution as a complemented fair bit minus one and count the equally likely binary patterns.')

card('random-query-separation', 'Bound the chance that one query misses a large disagreement', r'''
<p>We use this supplied counting bound: for some fixed constant \(K\ge1\), no single value of a sum of \(h\ge1\) independent fair bits has probability greater than \(K/\sqrt h\). It is a standard bound on the largest binomial coefficient; we use it as a stated result.</p>
<p>Subtracting \(d\) moves the possible values but leaves their probabilities unchanged. Therefore the same point-probability bound applies to \(X\).</p>
<p>If the candidate and truth fit the same reply within error \(E\), the earlier triangle argument requires</p>
\[|X|\le2En.\]
<p>There are at most \(4En+1\) integers in the interval \([-2En,2En]\). Add their probabilities to get</p>
\[\begin{gathered}\Pr[\text{candidate can pass}]\\
\le\frac{K(4En+1)}{\sqrt h}.\end{gathered}\]
<p>This is an <strong>anti-concentration</strong> bound: it limits the probability of landing inside a short interval.</p>
<p>If \(h\) grows proportionally to \(n\), this bound tends to zero under \(E\sqrt n\to0\). Next we rule out every far candidate simultaneously.</p>
''', ['L Theorem 2 sketch; T supplied binomial maximum-mass bound and interval count'], ['A small interval cannot contain much of the random query difference'], 'State the non-elementary counting tool, count integer outcomes in the compatibility interval and sum their individual probability bounds.')

card('all-candidates-at-once', 'Reject all far candidates together', r'''
<p>We need to rule out all inaccurate guesses together. Choose a tolerated wrong fraction</p>
\[\rho_n=K(4E\sqrt n+1/\sqrt n).\]
<p>It approaches zero because \(E\sqrt n\to0\). Call a candidate far if its number of mistakes satisfies \(h\ge\rho_n n\). This choice of fraction makes the preceding one-query bound simplify to</p>
\[\begin{gathered}
\frac{K(4En+1)}{\sqrt h}\\
\le\frac{K(4En+1)}{\sqrt{\rho_n n}}
=\sqrt{\rho_n}.
\end{gathered}\]
<p>Choose \(n\) queries independently. For a fixed far candidate to fit all replies, each answer difference must lie in its permitted interval. Its probability is therefore at most \((\sqrt{\rho_n})^n\).</p>
<p>There are at most \(2^n\) binary candidates. The union bound adds their probabilities:</p>
\[\begin{gathered}
\Pr[\text{some far guess passes}]\\
\le 2^n(\sqrt{\rho_n})^n=(2\sqrt{\rho_n})^n.
\end{gathered}\]
<p>Eventually \(\rho_n<1/16\), making this at most \(2^{-n}\), which tends to zero. The true vector always fits. Searching for any feasible binary vector therefore returns fewer than \(\rho_n n=o(n)\) mistakes with probability tending to one. The query choices need independence; the errors do not.</p>
''', ['L Theorem 2; T complete simultaneous binary-candidate argument'], ['The union bound removes all far binary candidates with high probability'], 'Motivate the shrinking tolerated error fraction, explain why its chosen expression simplifies the single-candidate bound, and then apply independence and the finite union bound in separate steps.')

section('Solve the noisy equations')

card('linear-system', 'Put the noisy query answers into a matrix equation', r'''
<p>HW7 Q3 asks how to recover private values by solving noisy equations. Make \(m\) subset queries about \(n\) private bits \(\boldsymbol s=(s_1,\ldots,s_n)\). A <strong>matrix</strong> is a rectangular table: let \(\mathbf B\) have \(m\) rows and \(n\) columns, with \(B_{ji}=1\) when query \(j\) selects record \(i\), and \(0\) otherwise.</p>
<p>The queries return fractions, so their coefficients are \(A_{ji}=B_{ji}/n\). If \(e_j\) is the error in answer \(j\), that answer is</p>
\[y_j=\sum_{i=1}^{n}A_{ji}s_i+e_j.\]
<p>For example, with \(n=3\), the row \((1/3,0,1/3)\) and bits \((1,1,0)\) give \(y_j=1/3+e_j\). Collect the answers and errors into vectors. Matrix–vector multiplication performs one row dot product per answer, so all equations become</p>
\[\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e.\]
<p>To measure an error vector’s total size, its <strong>Euclidean length</strong> adds squared entries and takes a square root:</p>
\[\|\boldsymbol v\|_2=\sqrt{\sum_i v_i^2}.\]
<p>A candidate \(\boldsymbol x\) predicts \(\mathbf A\boldsymbol x\). <strong>Least squares</strong> chooses it to minimize \(\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2\), the sum of squared mismatches. Squaring preserves the order of nonnegative lengths, so either objective gives the same choice.</p>
''', ['W7 Q3(a)', 'T · matrix notation and numerical row example'], ['matrix rows and columns', 'normalized query matrix', 'matrix-vector multiplication', 'Euclidean length', 'least squares'], 'Each query is its selected-bit sum divided by n plus its error. Row dot products collect those equations into A s+e; the Euclidean square adds coordinate errors without signed cancellation. Least squares minimizes that nonnegative squared residual.')

card('multiply-matrices', 'Matrix products describe consecutive computations', r'''
<p>We will combine several linear calculations. If \(\mathbf C\) acts first and \(\mathbf B\) acts second, the combined matrix is \(\mathbf B\mathbf C\), because \(\mathbf B(\mathbf C\boldsymbol x)=(\mathbf B\mathbf C)\boldsymbol x\). The rightmost matrix acts first.</p>
<p>To calculate entry \((i,j)\) of a product, take the dot product of row \(i\) of the first matrix with column \(j\) of the second:</p>
\[(\mathbf B\mathbf C)_{ij}=\sum_k B_{ik}C_{kj}.\]
<p>The row and column must have the same number of entries. For example, an \(m\)-by-\(k\) matrix times a \(k\)-by-\(n\) matrix produces an \(m\)-by-\(n\) matrix.</p>
<p>The <strong>transpose</strong>, written \(\mathbf B^\top\), exchanges rows and columns. For example,</p>
\[\begin{gathered}\mathbf B=\begin{pmatrix}1&2\\0&1\end{pmatrix},\\
\mathbf B^\top=\begin{pmatrix}1&0\\2&1\end{pmatrix}.\end{gathered}\]
<p>Thus \((\mathbf B^\top\mathbf B)_{12}=1\cdot2+0\cdot1=2\): it compares the first and second columns of \(\mathbf B\). In general, \((\mathbf B^\top\mathbf B)_{ij}\) is the dot product of columns \(i,j\).</p>
<p>The <strong>identity matrix</strong> \(\mathbf I_n\) has diagonal \(1\)'s and zeros elsewhere. It leaves vectors unchanged: \(\mathbf I_n\boldsymbol x=\boldsymbol x\), since each output selects its matching input. An inverse reverses a matrix computation; their product is the identity.</p>
''', ['W7 Q3(b,c) · required matrix operations', 'T · row-column examples'], ['matrix multiplication', 'composition order', 'transpose', 'identity', 'inverse'], 'Expanding B(Cx) collects coefficients sum_k B_ik C_kj, which is the row-column product rule. A transposed row is an original column, so B^T B contains column dot products. Identity rows select one matching coordinate each.')

card('orthogonal-transformations', 'An orthogonal matrix preserves Euclidean length', r'''
<p>Two vectors are <strong>perpendicular</strong> when their dot product is zero. A unit vector has Euclidean length \(1\). An <strong>orthogonal</strong> square matrix \(\mathbf O\) has perpendicular unit columns and rows; equivalently,</p>
\[\mathbf O^\top\mathbf O
=\mathbf O\mathbf O^\top=\mathbf I.\]
<p>In \(\mathbf O^\top\mathbf O\), column dot products give \(1\) for the same column and \(0\) for different columns. The other product gives row dot products. The identity equations show that transposing reverses the transformation.</p>
<p>To check length preservation, expand each squared output coordinate, keeping every pair of terms:</p>
\[\begin{gathered}
\|\mathbf O\boldsymbol x\|_2^2\\
=\sum_i\left(\sum_j O_{ij}x_j\right)^2\\
=\sum_{j,k} x_jx_k
\left(\sum_i O_{ij}O_{ik}\right).
\end{gathered}\]
<p>The inner sum is a column dot product. It is zero when \(j\ne k\) and one when \(j=k\). Only equal-index terms remain:</p>
\[\|\mathbf O\boldsymbol x\|_2^2
=\sum_j x_j^2=\|\boldsymbol x\|_2^2.\]
<p>Taking square roots gives equal lengths. We can analyze errors in these new coordinates without changing their length.</p>
''', ['W7 Q3(b,c) · orthogonal matrices', 'T · expanded length calculation'], ['perpendicular vectors', 'unit vectors', 'orthogonal matrix', 'transpose inverse', 'length preservation'], 'The product O^T O records dot products of columns. Expanding the squared length produces all coordinate pairs; different-column dot products are zero and same-column dot products are one, leaving exactly sum_j x_j².')

card('singular-values', 'Singular values tell us how a matrix stretches different directions', r'''
<p>Orthogonal transformations preserve length, but the query matrix need not. The supplied <strong>singular value decomposition</strong>, or SVD, theorem separates a general real \(m\)-by-\(n\) matrix, with \(m\ge n\), into three simpler computations:</p>
\[\mathbf A=\mathbf P\boldsymbol\Sigma\mathbf Q^\top.\]
<p>Here \(\mathbf Q\) is an orthogonal \(n\)-by-\(n\) matrix and \(\mathbf P\) an orthogonal \(m\)-by-\(m\) matrix. The \(m\)-by-\(n\) matrix \(\boldsymbol\Sigma\) has nonnegative numbers \(\sigma_1,\ldots,\sigma_n\) on its diagonal and zero elsewhere. These are the <strong>singular values</strong>.</p>
<p>Reading right to left, \(\mathbf Q^\top\) changes the input coordinates without changing length. Next, \(\boldsymbol\Sigma\) multiplies coordinate \(j\) by \(\sigma_j\), appending zeros if \(m&gt;n\). Finally, \(\mathbf P\) changes the output coordinates, again preserving length. For example, scales \(3\) and \(1/2\) turn coordinates \((2,4)\) into \((6,2)\) before the final coordinate change.</p>
<p>Assume <strong>full column rank</strong>: \(\mathbf A\boldsymbol x=\boldsymbol0\) implies \(\boldsymbol x=\boldsymbol0\). No input direction disappears, so every \(\sigma_j&gt;0\). Order them \(\sigma_1\ge\cdots\ge\sigma_n\); write \(\sigma_{\min}=\sigma_n\). Reversing a small scale divides by a small number and can amplify noise. We next calculate this effect.</p>
''', ['W7 Q3(b,c) · supplied SVD theorem'], ['singular value decomposition', 'matrix dimensions', 'directional scale', 'full column rank', 'smallest singular value'], 'The supplied SVD expresses A as orthogonal coordinate changes surrounding diagonal scaling. Orthogonal factors preserve lengths, so a zero scale loses an input direction and the smallest positive scale controls the largest reciprocal magnification. This card applies the existence theorem without claiming to prove it.')

card('pseudoinverse-least-squares', 'Reverse the nonzero scales to obtain the least-squares estimate', r'''
<p>To undo the query calculation, reverse its coordinate changes and divide by its positive scales. Form the \(n\)-by-\(m\) matrix \(\boldsymbol\Sigma^\dagger\): replace each diagonal \(\sigma_j>0\) by \(1/\sigma_j\), leaving the other entries zero. The <strong>pseudoinverse</strong> is</p>
\[\mathbf A^\dagger=\mathbf Q\boldsymbol\Sigma^\dagger\mathbf P^\top.\]
<p>It discards the extra output coordinates when \(m>n\). On outputs generated by \(\mathbf A\), it exactly reverses the calculation, because \(\boldsymbol\Sigma^\dagger\boldsymbol\Sigma=\mathbf I_n\):</p>
\[\begin{gathered}
\mathbf A^\dagger\mathbf A
=\mathbf Q\boldsymbol\Sigma^\dagger
\underbrace{\mathbf P^\top\mathbf P}_{\mathbf I_m}
\boldsymbol\Sigma\mathbf Q^\top\\
=\mathbf Q\mathbf I_n\mathbf Q^\top=\mathbf I_n.
\end{gathered}\]
<p>For noisy answers, why does \(\widehat{\boldsymbol s}=\mathbf A^\dagger\boldsymbol y\) minimize the squared mismatch? Set \(\boldsymbol z=\mathbf P^\top\boldsymbol y\) and \(\boldsymbol v=\mathbf Q^\top\boldsymbol x\). Applying length-preserving \(\mathbf P^\top\) to the mismatch gives</p>
\[\begin{gathered}
\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2\\
=\sum_{j=1}^{n}(\sigma_jv_j-z_j)^2\\
+\sum_{j=n+1}^{m}z_j^2.
\end{gathered}\]
<p>The final sum is constant and is zero if empty. We can choose each \(v_j=z_j/\sigma_j\), making every preceding square zero. Each such vector corresponds to \(\boldsymbol x=\mathbf Q\boldsymbol v\). Consequently the minimizing choice is \(\boldsymbol x=\mathbf Q\boldsymbol\Sigma^\dagger\boldsymbol z=\mathbf A^\dagger\boldsymbol y\).</p>
''', ['W7 Q3(b)', 'T · full-column-rank least-squares derivation'], ['pseudoinverse', 'reciprocal scales', 'left inverse', 'least-squares minimization'], 'Explain why rectangular reversal discards extra coordinates, prove the left-inverse identity, and make the freedom to choose every transformed coordinate explicit in the least-squares minimization.')

card('general-reconstruction-error', 'The smallest scale determines the reconstruction error bound', r'''
<p><strong>HW7 Q3(b,c).</strong> Substitute the noisy-answer equation into the estimator and use \(\mathbf A^\dagger\mathbf A=\mathbf I_n\):</p>
\[\begin{gathered}
\widehat{\boldsymbol s}
=\mathbf A^\dagger(\mathbf A\boldsymbol s+\boldsymbol e)\\
=\boldsymbol s+\mathbf A^\dagger\boldsymbol e.
\end{gathered}\]
<p>The difference from the true vector is therefore \(\mathbf A^\dagger\boldsymbol e\). To bound its length, put \(\boldsymbol w=\mathbf P^\top\boldsymbol e\). Orthogonality gives \(\|\boldsymbol w\|_2=\|\boldsymbol e\|_2\), and the final \(\mathbf Q\) factor also preserves length. Hence</p>
\[\begin{gathered}
\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
=\sum_{j=1}^{n}\frac{w_j^2}{\sigma_j^2}\\
\le\frac1{\sigma_{\min}^2}\sum_{j=1}^{m}w_j^2
=\frac{\|\boldsymbol e\|_2^2}{\sigma_{\min}^2}.
\end{gathered}\]
<p>We replaced each denominator by the smallest one, increasing the bound, and then included the unused nonnegative coordinates. Taking square roots gives</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\|\boldsymbol e\|_2}{\sigma_{\min}}.\]
<p>If each of the \(m\) query errors satisfies \(|e_j|\le E\), then \(\|\boldsymbol e\|_2^2=\sum_j e_j^2\le mE^2\). The final bound is therefore \(\sqrt mE/\sigma_{\min}\). It holds for arbitrary errors within those limits; no randomness or independence assumption is needed.</p>
''', ['W7 Q3(b,c)'], ['error propagation', 'orthogonal norm preservation', 'minimum singular value bound', 'bounded coordinate errors'], 'Substitute y=A s+e and use the previously established left inverse. In SVD coordinates, the squared error is the sum of w_j²/sigma_j². Bounding denominators by sigma_min and extending to all m coordinates gives the norm inequality; the coordinate error bound supplies ||e||≤sqrt(m)E.')

card('normalization-correction', 'Keep the query normalization when applying the homework bound', r'''
<p>HW7 Q3(d) asks us to assume a smallest singular value of order \(1/\sqrt n\) for a square random binary matrix. Treat this as the question’s conditional premise: for fixed positive constants \(c,C\),</p>
\[\frac c{\sqrt n}\le\sigma_{\min}(\mathbf B)
\le\frac C{\sqrt n}.\]
<p>But our queries are normalized fractions, so their matrix is \(\mathbf A=\mathbf B/n\), not \(\mathbf B\). Dividing a matrix by \(n\) divides every scale in its SVD by \(n\). Thus</p>
\[\sigma_{\min}(\mathbf A)
=\frac{\sigma_{\min}(\mathbf B)}n
\ge\frac c{n\sqrt n}.\]
<p>There are \(m=n\) query errors. The valid general bound consequently gives</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\sqrt nE}{c/(n\sqrt n)}
=\frac{n^2E}{c}.\]
<p>The homework’s \(E=o(1/\sqrt n)\) means \(E\sqrt n\to0\). It does not make this bound \(o(\sqrt n)\): for example, \(E=1/n\) satisfies that premise but leaves the bound \(n/c\).</p>
<p>For this particular bound to be \(o(\sqrt n)\), it would need \(n^{3/2}E\to0\), or \(E=o(n^{-3/2})\). This identifies a missing normalization in the supplied argument, not a disproof of the reconstruction theorem. Next we choose a query matrix whose scale factors can be calculated exactly.</p>
''', ['W7 Q3(d) · normalization correction', 'T · conditional bound calculation'], ['normalized versus raw query matrix', 'singular-value scaling', 'conditional source premise', 'little-o error comparison'], 'Even accepting the exercise’s raw-matrix premise, scaling B to A=B/n scales sigma_min by1/n. Combining m=n, ||e||≤sqrt(n)E and sigma_min(A)≥c/(n sqrt(n)) gives n²E/c. Its ratio to sqrt(n) vanishes only under n^(3/2)E→0; E=1/n shows why the stated weaker assumption does not ensure this bound vanishes.')

card('orthogonal-signs', 'Construct sign patterns with exactly known scale factors', r'''
<p>For a concrete reconstruction method, let \(n\) be a power of two. We construct a <strong>Hadamard matrix</strong> \(\mathbf H_n\), whose entries are \(1\) or \(-1\). Start with \(\mathbf H_1=(1)\). Given an \(m\)-by-\(m\) matrix, define</p>
\[\mathbf H_{2m}=
\begin{pmatrix}
\mathbf H_m&\mathbf H_m\\
\mathbf H_m&-\mathbf H_m
\end{pmatrix}.\]
<p>The bottom-right block reverses every sign; the others copy the preceding matrix. The first step gives rows \((1,1)\) and \((1,-1)\), whose dot product is zero.</p>
<p>Suppose \(\mathbf H_m^\top\mathbf H_m=m\mathbf I_m\), which holds at \(m=1\). Apply the row-column multiplication rule to the four blocks. Diagonal blocks add two copies of \(\mathbf H_m^\top\mathbf H_m\); off-diagonal blocks subtract identical copies:</p>
\[\begin{gathered}
\mathbf H_{2m}^\top\mathbf H_{2m}\\
=\begin{pmatrix}2m\mathbf I_m&\mathbf0\\
\mathbf0&2m\mathbf I_m\end{pmatrix}\\
=2m\mathbf I_{2m}.
\end{gathered}\]
<p>Repeating proves \(\mathbf H_n^\top\mathbf H_n=n\mathbf I_n\). The blocks also preserve symmetry, \(\mathbf H_n^\top=\mathbf H_n\), so rows obey the same rule. Thus \(\mathbf H_n/\sqrt n\) is orthogonal; every singular value of \(\mathbf H_n\) is \(\sqrt n\). Its first row remains all \(1\).</p>
<p>This added construction uses negative entries. Next we implement them with legal zero–one subset queries.</p>
''', ['T · recursive Hadamard construction', 'W7 Q3 · connection to the general noisy-system framework'], ['recursive sign matrix', 'block multiplication', 'orthogonal columns', 'known singular values', 'query legality'], 'Inductively multiply the transposed block matrix by the matrix: equal diagonal products add to2m I, while opposite off-diagonal products cancel. The base case proves H_n^T H_n=n I for powers of two. Dividing by sqrt(n) gives an orthogonal matrix and hence all scale factors sqrt(n); the first row stays positive by the recursive definition.')

section('Recover the bits with explicit legal queries')

card('legal-subset-queries', 'Convert permitted subset counts into signed sums', r'''
<p>The curator accepts zero-or-one selections, whereas a Hadamard row also contains \(-1\). For each row \(j\), ask for the subset of positions with sign \(+1\), and call the noisy normalized answer \(y_j\). The first row is all \(+1\), so \(y_1\) is the noisy total divided by \(n\).</p>
<p>Twice a selected-subset sum minus the total gives coefficient \(2-1=1\) on selected positions and \(0-1=-1\) elsewhere. Therefore keep \(r_1=y_1\), and for \(j>1\) calculate \(r_j=2y_j-y_1\).</p>
<p>If \(e_j\) is the original query error, the new error is \(\eta_1=e_1\) for the first row and</p>
\[\eta_j=2e_j-e_1\quad(j>1).\]
<p>The triangle inequality bounds its magnitude:</p>
\[|\eta_j|\le2|e_j|+|e_1|\le3E.\]
<p>Collecting all signed replies and errors into vectors gives</p>
\[\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta.\]
<p>We used exactly \(n\) legal queries, including the total. The transformed errors share \(e_1\) and need not be independent. Their magnitude bound will be enough for the proof.</p>
''', ['T legal Hadamard queries; L subset-query model, p. 8'], ['Signed queries can be implemented with legal subsets and a shared total'], 'Check selected and omitted coefficients separately, retain the first total query and derive the three-E bound without an independence assumption.')

card('invert-the-answers', 'Use the column dot products to undo the queries', r'''
<p>The Hadamard property is \(\mathbf H_n^{\mathsf T}\mathbf H_n=n\mathbf I_n\): each column has dot product \(n\) with itself and zero with another column. This gives a direct estimate of the secret vector:</p>
\[\widehat{\boldsymbol s}=\mathbf H_n^{\mathsf T}\boldsymbol r.\]
<p>Substitute the expression for the signed replies and distribute the multiplication across the sum:</p>
\[\begin{gathered}
\widehat{\boldsymbol s}
=\frac{\mathbf H_n^{\mathsf T}\mathbf H_n\boldsymbol s}{n}
+\mathbf H_n^{\mathsf T}\boldsymbol\eta,\\
\widehat{\boldsymbol s}
=\boldsymbol s+\mathbf H_n^{\mathsf T}\boldsymbol\eta.
\end{gathered}\]
<p>The factor \(n\) from the column dot products cancels the division by \(n\) in each query. With no error, the formula recovers every bit exactly. With noise, it tells us precisely what must be bounded: the error vector is \(\mathbf H_n^{\mathsf T}\boldsymbol\eta\).</p>
<p>The estimate may contain real numbers outside \([0,1]\); we have not rounded it yet. Computing \(n\) dot products of length \(n\) takes a number of arithmetic operations proportional to \(n^2\). This is polynomial growth in \(n\), unlike enumerating \(2^n\) candidates.</p>
''', ['T explicit inversion; W7 Q3(b), inverse-error identity'], ['Hadamard orthogonality yields an explicit noisy reconstruction'], 'Distribute the transpose through the query equation and cancel the known n factor before discussing arithmetic cost.')

card('reconstruction-error', 'Bound the combined error using the row dot products', r'''
<p>Write \(\boldsymbol w=\widehat{\boldsymbol s}-\boldsymbol s=\mathbf H_n^{\mathsf T}\boldsymbol\eta\). Its coordinate \(i\) is \(w_i=\sum_j H_{ji}\eta_j\). Squaring this sum produces every pair of terms; adding over \(i\) gives</p>
\[\begin{gathered}\|\boldsymbol w\|_2^2\\
=\sum_{j,k}\eta_j\eta_k
\left(\sum_i H_{ji}H_{ki}\right).\end{gathered}\]
<p>The sum \(\sum_{j,k}\) includes every pair of row indices. The inner sum is the dot product of rows \(j\) and \(k\). It equals zero for different rows and \(n\) for the same row, so only terms with \(j=k\) remain:</p>
\[\|\boldsymbol w\|_2^2=n\sum_{j=1}^{n}\eta_j^2.\]
<p>There are \(n\) errors, each satisfying \(|\eta_j|\le3E\). Their squared values sum to at most \(n(3E)^2\). Consequently</p>
\[\begin{gathered}\|\boldsymbol w\|_2^2\le9n^2E^2,\\
\|\boldsymbol w\|_2\le3nE.\end{gathered}\]
<p>The second inequality takes the nonnegative square root. This is a deterministic guarantee for every permitted error vector. Opposite error signs do not need to average away, and no independence assumption has been used.</p>
''', ['T full orthogonality expansion; W7 Q3(c), error-amplification objective'], ['The squared reconstruction error is bounded under arbitrary bounded query errors'], 'Expand coordinate squares into a double sum, use the proved row products, bound each squared error and take the nonnegative square root.')

card('round-to-bits', 'Translate squared error into a number of wrong bits', r'''
<p>Round each real estimate to a bit: output \(\widetilde s_i=1\) if \(\widehat s_i\ge1/2\), and output \(0\) otherwise. This chooses the nearer bit and resolves an exact tie in favor of \(1\).</p>
<p>If a true \(0\) is rounded to \(1\), its estimate is at least \(1/2\) away from zero. If a true \(1\) is rounded to \(0\), its estimate is more than \(1/2\) away from one. Every mistake therefore contributes at least \(1/4\) to the sum of squared errors.</p>
<p>Let \(b\) be the number of wrong bits. Add those contributions and apply the previous error bound:</p>
\[\begin{gathered}
b/4\le\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2,\\
b\le36n^2E^2.
\end{gathered}\]
<p>Divide by \(n\) to obtain the wrong fraction:</p>
\[\frac bn\le36(E\sqrt n)^2\longrightarrow0.\]
<p>The limit follows exactly from \(E=o(1/\sqrt n)\), which means \(E\sqrt n\to0\). Thus the number of mistakes is \(o(n)\). For these power-of-two sizes, the attack works for every bounded error vector, so its recovery guarantee has probability \(1\).</p>
''', ['W7 Q3(d), rounding step; T corrected constructive bound'], ['Every wrong rounded bit consumes at least one quarter of squared error'], 'Check both types of rounding mistake including the tie, count their minimum squared contributions and substitute the little-o condition.')

card('padding-general-sizes', 'Handle other sizes without changing the query denominator', r'''
<p>For a database size \(n\) that is not a power of two, let \(N\) be the smallest power of two with \(N\ge n\). Then \(n\le N<2n\). Append \(N-n\) publicly known zeros to the secret vector, forming \(\boldsymbol s^{\mathrm{pad}}\).</p>
<p>Use the \(N\) Hadamard subsets, but query only their real patient positions. The denominator remains \(n\): padding did not add private people. The signed replies satisfy</p>
\[\boldsymbol r=\mathbf H_N\boldsymbol s^{\mathrm{pad}}/n+\boldsymbol\eta.\]
<p>Now the column products equal \(N\), so multiply by \((n/N)\mathbf H_N^{\mathsf T}\). This cancels \(N/n\) and recovers the padded vector plus noise. Its squared error is bounded by</p>
\[\begin{gathered}
(n/N)^2N\|\boldsymbol\eta\|_2^2\\
\le(n^2/N)\,N(3E)^2\\
=9n^2E^2.
\end{gathered}\]
<p>The same rounding proof applies to the \(n\) real coordinates. There are fewer than \(2n\) queries. This is written \(O(n)\): some fixed constant times \(n\) bounds their number. It does not claim exactly \(n\) queries for every size.</p>
''', ['T padding and normalization calculation'], ['Padding preserves the error bound with fewer than twice as many queries'], 'Keep the original denominator, introduce the compensating n/N factor and compute the resulting squared-error bound explicitly.')

card('reconstruction-experiment', 'Follow four actual replies through the reconstruction', r'''
<p>Take \(\boldsymbol s=(1,0,1,0)\), so \(n=4\). The Hadamard rows select all four positions, then \(\{1,3\}\), \(\{1,2\}\) and \(\{1,4\}\). Their exact normalized answers are \(0.5,0.5,0.25,0.25\).</p>
<p>At the default \(E=0.05\), the query errors are \((-E,E,E,E)\). Thus \(\boldsymbol y=(0.45,0.55,0.30,0.30)\). The conversion \(r_j=2y_j-y_1\) gives \(\boldsymbol r=(0.45,0.65,0.15,0.15)\). The first estimate adds these four entries, giving \(1.40\).</p>
''' + hadamard_lab() + r'''
<p>The computed error length is compared with the proved bound \(3nE\). These are selected bounded errors, not random samples. Changing their signs demonstrates why the proof used their maximum magnitude rather than an assumption that they cancel.</p>
''', ['T deterministic four-person worked example'], ['The numerical reconstruction follows the same legal-query and inversion formulas'], 'Compute the true replies, add the stated errors, transform to signed replies and explicitly evaluate the first recovered coordinate.')

section('Relate the proofs to the original attacks')

card('original-linear-program', 'Understand what the original linear program solves', r'''
<p>A <strong>linear program</strong> chooses real-valued variables subject to linear inequalities. Each inequality contains a weighted sum, with no products between unknown variables. An objective to minimize is also a weighted sum; a constant objective suffices when we only want a feasible solution.</p>
<p>For reconstruction, allow \(0\le x_i\le1\). Each reply supplies two constraints:</p>
\[\begin{gathered}
f_{\boldsymbol v}(\boldsymbol x)\le y_{\boldsymbol v}+E,\\
f_{\boldsymbol v}(\boldsymbol x)\ge y_{\boldsymbol v}-E.
\end{gathered}\]
<p>These restate absolute-error consistency as upper and lower bounds. The true database satisfies them, so a solution exists.</p>
<p>Dinur–Nissim asks \(n(\log n)^2\) random queries, finds a fractional feasible vector and rounds it. Its theorem ensures the queries constrain even fractional solutions sufficiently for recovery; this is a supplied result here.</p>
<p>Our earlier union bound checked only binary candidates. It cannot establish the same claim for every real vector in \([0,1]^n\). The Hadamard construction instead supplied an efficient attack with a complete error proof.</p>
''', ['DN Theorem 3 and reconstruction algorithm; L LP proof-scope clarification'], ['Linear programming relaxes binary candidates to fractional feasible values'], 'Define linear inequalities, rewrite the absolute constraint in both directions and identify exactly which guarantee is supplied rather than proved by the binary union bound.')

card('reconstruction-in-practice', 'Understand the lecture’s practical attacks', r'''
<p>The model assumes known identifiers, one private bit per person and arbitrary subset queries. A real attack must check the available queries and their errors.</p>
<p>In the lecture's <strong>Aircloak challenge</strong>, a system added more noise when queries used more attributes. The reported attack constructed roughly random subsets using few attributes, keeping noise small enough for reconstruction. This explains the failure of that tested system; it is not a claim about every system with the same label.</p>
<p>In <strong>Census reconstruction</strong>, overlapping statistics become constraints on individual records. A solver seeks records satisfying them, extending our three-age example to many attributes and groups. Some constraint problems are computationally difficult in the worst case, even when particular practical instances are solvable.</p>
<p>To evaluate recovery, compare it with guesses based on population statistics. Also distinguish recovering anonymous records from linking them to named people. The available queries and prior information determine what is possible.</p>
''', ['L practical attacks and discussion, pp. 6–7 and 11–12'], ['Practical reconstruction depends on the query interface, noise and auxiliary information'], 'Identify the mechanism reported in each lecture case and distinguish model assumptions, computational feasibility, population baselines and named-person linking.')

card('large-noise-counterexample', 'Large numerical error can still reveal the bit exactly', r'''
<p>HW7 Q1(a) warns that adding “a lot of noise” is not a sufficient privacy definition. Consider a singleton query in <strong>count units</strong>, so its exact answer is the private bit \(s_i\), with no division by \(n\).</p>
<p>Release \(s_i+Z\), where \(Z\) is \(+2\) or \(-2\), each with probability \(1/2\). The absolute error is always \(2\), larger than the entire range of the original bit. Yet the possible answers are</p>
\[\begin{array}{c|c}
s_i&\text{answers}\\
\hline
0&\{-2,2\}\\
1&\{-1,3\}
\end{array}\]
<p>These sets do not overlap. An even answer identifies \(s_i=0\); an odd answer identifies \(s_i=1\). The observer can therefore recover every bit using singleton queries.</p>
<p>The error's magnitude hid nothing because its pattern preserved an exact distinguishing feature. A privacy guarantee must constrain the full probabilities of observable outputs, including which outputs are possible. Differential privacy will compare those probabilities when one person's record changes.</p>
''', ['W7 Q1(a), explicit count-unit convention'], ['Large noise magnitude alone does not ensure privacy'], 'Enumerate both conditional output sets and show that their parity determines the original bit with certainty.')

card('individual-privacy', 'Failure to reconstruct everyone does not protect each person', r'''
<p>Suppose every query reveals only \(s_1\), the first person's bit. Person \(1\) has no privacy, yet the mechanism is not blatantly non-private.</p>
<p>Take two databases with the same first bit and opposite bits in every other position. They produce identical releases, so even a randomized attacker has the same output distribution on both.</p>
<p>For any guess, each of the \(n-1\) differing positions is wrong for exactly one database. Its two mistake counts therefore sum to at least \(n-1\). No guess can be within fewer than \((n-1)/2\) mistakes of both.</p>
<p>Thus the sets of highly accurate guesses for the two databases are disjoint. Since the attack uses the same output distribution, their success probabilities sum to at most \(1\); one is at most \(1/2\). It cannot meet the required near-total recovery guarantee with probability tending to one for every database.</p>
<p>Blatant non-privacy detects near-total reconstruction. Protecting individual people requires a stronger definition, motivating the neighboring-database comparison in Differential Privacy.</p>
''', ['W7 Q1(d); L transition to a stronger privacy definition'], ['Avoiding near-total reconstruction can coexist with complete disclosure of one person'], 'Construct two databases producing identical transcripts, lower-bound their combined error counts by n−1, prove disjoint near-recovery sets and bound the sum of their success probabilities.')
