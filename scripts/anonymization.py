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
<p>The original Dinur–Nissim paper is checked separately from the lecture's compressed sketch. The chapter gives a complete simultaneous argument for binary candidate search and an original, fully derived Hadamard construction for efficient reconstruction. The latter uses exactly \(n\) subset queries for power-of-two sizes, and fewer than \(2n\) after padding. It is not presented as a proof of an arbitrary-size, exactly-\(n\)-query linear-program claim.</p>'''
SOURCE_CONTEXT = r'''<p>Queries return fractions normalized by the original number of private records \(n\); an error bound \(E\) therefore corresponds to count error \(nE\). Errors may be correlated, biased or chosen adversarially within their bound. The original source PDFs are not republished. No membership-inference material is included.</p>'''
SOURCE_ISSUES = [
    r'\(k\)-anonymity is a property of a released table relative to specified quasi-identifiers. It does not imply an unconditional \(1/k\) identity probability, equal posterior weights, or uncertainty about sensitive attributes.',
    r'Vaccination does not logically exclude influenza. The background-knowledge example explicitly assumes independently established knowledge that the target does not have flu.',
    r'The number of possible demographic combinations alone does not establish an empirical uniqueness rate. The route explains linking mechanisms without deriving the source’s reported percentage from that counting heuristic.',
    r'The downcoding example specifies a minimal-range release algorithm. Its exact-endpoint inference is not asserted for every generalization method.',
    r'HW7 Q2 samples distinct coordinates. If two rows agree on \(a\) of \(m\) coordinates, the exact match probability is \(\binom a\ell/\binom m\ell\), at most \((a/m)^\ell\). The power expression is exact for independent sampling with replacement, and an upper bound here. The finite profile lab reveals a chosen prefix, not random coordinates.',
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
<label class="lab-controls">Known leading positions \(\ell\): <output data-value="known">2</output>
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


def card(id, title, section, body, sources, concepts, reasoning, requires=(), boxes=()):
    CARDS.append(dict(id=id, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = reasoning


card('released-answer', 'The released answer can be the privacy leak.', 'From rows to people', r'''
<p>A hospital has \(n\) patients. Patient \(i\) has public identifying information \(z_i\) and a private diagnosis bit \(s_i\): \(1\) means the diagnosis is present. The curator holds the database and releases information to an analyst.</p>
<p>Suppose the analyst learns the exact number of positive diagnoses,</p>
\[c=\sum_{i=1}^{n}s_i.\]
<p>If the other patients' bits are known and sum to \(r\), the remaining patient's bit is \(c-r\). For example, a total of \(7\) and an other-patient total of \(6\) reveal the remaining bit as \(1\).</p>
<p>Secure computation can ensure that only the requested total is released. It cannot remove a deduction that follows from that total. We therefore need to examine the released information itself, even when the curator behaves honestly.</p>
<p>We will first try releasing altered rows, then only aggregate answers. The central question is which deductions an analyst can make by combining those releases with information already known.</p>
''', ('L pp. 1–2', 'W7 Q1(b)'), ('trusted curator', 'allowed-output leakage', 'private data analysis'), [
 {'claim': 'An exact aggregate can reveal an individual bit.', 'justification': 'The total is the sum of the known other-patient total and the unknown bit, so subtracting the former gives the latter.'},
 {'claim': 'Secure computation does not prevent this deduction.', 'justification': 'The attack uses only the permitted output, without observing private computation or misbehavior.'},
])

card('pseudonyms-and-linking', 'Removing names leaves other ways to identify a row.', 'From rows to people', r'''
<p>Suppose the hospital removes names but retains age, postcode and diagnosis. An observer who knows a person is included, and knows their age and postcode, can search for rows with those values. If only one row matches, the observer learns that person's diagnosis.</p>
<p>This is a <strong>linking attack</strong>: public or auxiliary information connects a person to released data. The identifying combination need not have been designated as a name. The lecture's taxi example uses known pickup place and time; its movie-rating example uses ratings already published elsewhere.</p>
<p>Replacing a name with a stable random label preserves links between that person's records. It does not prevent matching their other attributes. Replacing a short identifier with a public hash can fail even earlier: an attacker can hash every candidate identifier and compare the results.</p>
<p>Thus there are two separate questions. Can the identifier replacement be reversed? Even if it cannot, do the retained attributes isolate one person's record? The next definition addresses the second question for a specified set of attributes.</p>
''', ('L pp. 2–4',), ('pseudonymization', 'auxiliary information', 'enumeration attack'), [
 {'claim': 'A unique auxiliary-information match reveals the linked row.', 'justification': 'The example assumes the target is present and the known attributes match exactly one released row.'},
 {'claim': 'A public hash of a small identifier domain is enumerable.', 'justification': 'The attacker evaluates the same public function on every possible identifier and compares outputs; no hash inversion algorithm is required.'},
], requires=('released-answer',))

card('k-anonymity', 'Make each released identifying pattern occur several times.', 'From rows to people', r'''
<p>Choose the <strong>quasi-identifiers</strong>: attributes an observer may use for linking. An anonymity group contains the rows with the same released values for all these attributes.</p>
''' + statement(r'Definition 1 · \(k\)-anonymity', r'''<p>A released dataset is \(k\)-anonymous when every row has at least \(k-1\) other rows with the same values for every specified quasi-identifier.</p>''') + r'''
<p>In this small example, age is the only retained quasi-identifier; the original ages are \(21,23,41,43\). <strong>Generalization</strong> replaces an age by a range. <strong>Suppression</strong> removes it altogether.</p>
''' + groups_lab() + r'''
<p>The smallest group determines \(k\), because the definition must hold for every row. This counts matching rows; it does not assert that the observer assigns equal probabilities to them.</p>
''', ('L Definition 1 and tables, pp. 4–5', 'W7 Q1(c)'), ('k-anonymity', 'quasi-identifiers', 'generalization', 'suppression'), [
 {'claim': 'The example has anonymity levels one, two and four.', 'justification': 'Exact ages are distinct, decades produce two groups of size two, and suppressing the only quasi-identifier leaves one group of four.'},
 {'claim': 'The definition supplies no unconditional one-over-k identification probability.', 'justification': 'It constrains group sizes, not an observer’s prior information or probabilities within a group.'},
], requires=('pseudonyms-and-linking',), boxes=('def-k-anonymity',))

card('attribute-disclosure', 'Uncertain identity can still leave a certain diagnosis.', 'From rows to people', r'''
<p>Return to the two patients whose released ages are in the forties. Both rows say “cancer”. If an observer knows the target belongs to that age group, every matching row gives the same diagnosis. The target's exact row remains uncertain, but the diagnosis does not.</p>
<p>This is the <strong>homogeneity attack</strong>. It succeeds because \(k\)-anonymity constrains the identifying columns, while all sensitive values inside a group may agree.</p>
<p>Now consider the group containing “flu” and “heart condition”. Suppose the observer has independently established that the target does not have flu. Eliminating the flu row leaves the heart-condition row. This is a <strong>background-knowledge attack</strong>.</p>
<p>The exclusion must be justified by the stated knowledge. Vaccination alone would not logically rule out flu. More generally, additional facts may change the plausibility of the rows without making any outcome certain. The table's group size does not encode those facts.</p>
''', ('L attacks, p. 5',), ('homogeneity attack', 'background-knowledge attack', 'attribute versus identity disclosure'), [
 {'claim': 'Homogeneity reveals the sensitive attribute without resolving row identity.', 'justification': 'Every remaining candidate row contains the same diagnosis.'},
 {'claim': 'The background-knowledge example identifies the remaining diagnosis.', 'justification': 'An explicit independently known exclusion removes one of the two candidate rows; vaccination is not treated as that exclusion.'},
], requires=('k-anonymity',))

card('release-intersection', 'Two releases can remove each other’s ambiguity.', 'From rows to people', r'''
<p>Alice appears in two hospital releases describing the same unchanged diagnosis. Her known attributes identify a group of two rows in each release, but the releases generalize different attributes.</p>
<p>Let \(A\) and \(B\) be the diagnoses compatible with Alice's group in the first and second tables:</p>
\[\begin{gathered}
A=\{\text{flu},\text{heart}\},\\
B=\{\text{flu},\text{virus}\}.\end{gathered}\]
<p>Her diagnosis must be in both sets, because both tables describe her. Their intersection is</p>
\[A\cap B=\{\text{flu}\}.\]
<p>Each table can satisfy \(2\)-anonymity on its own while their joint release reveals the diagnosis. No matching of row positions across the tables is required; the attack intersects the possible sensitive values.</p>
<p>This is a <strong>composition attack</strong>. Its assumptions matter: the target must be present in both releases, the group matches must be valid, and the sensitive attribute must refer to the same underlying fact.</p>
''', ('L composition attack and second table, p. 5',), ('composition attack', 'intersection of candidate values'), [
 {'claim': 'Two individually two-anonymous releases disclose Alice’s diagnosis.', 'justification': 'Given presence, valid group matching and an unchanged diagnosis, the true value belongs to both displayed two-element sets, whose intersection contains only flu.'},
], requires=('attribute-disclosure',))

card('algorithm-aware-release', 'The choice of a generalized range can reveal its endpoints.', 'From rows to people', r'''
<p>So far, the observer has inspected released values. The observer may also know how the anonymization algorithm chose them. A <strong>downcoding attack</strong> uses that extra constraint to infer more specific original values.</p>
<p>Consider a stated algorithm for a two-person group: publish the smallest closed age interval containing both exact ages, and replace both ages by that interval. If the ages are \(a\le b\), both released rows contain \([a,b]\), so they match on the age column.</p>
<p>Suppose the published range is \([21,30]\), and the observer knows one person's exact age is \(21\). The other age must be \(30\). If it were smaller, the algorithm would have published a smaller upper endpoint; if it were larger, the range would not contain it.</p>
<p>This inference uses the specified minimal-range algorithm. A method that always publishes \([20,39]\) for these ages would not reveal the exact upper endpoint. A table's visible group size therefore leaves out information carried by the procedure that produced it.</p>
''', ('L downcoding, pp. 5–6', 'T minimal-range example'), ('downcoding', 'algorithm-dependent leakage'), [
 {'claim': 'The minimal interval reveals the other person’s age.', 'justification': 'The algorithm must include both ages and have no slack; with the known lower endpoint, the other age must attain the published upper endpoint.'},
], requires=('release-intersection',))

card('partial-profiles', 'A few known attributes can narrow a long profile.', 'Linking in many dimensions', r'''
<p>HW7 studies the same linking question for transaction histories. A database has \(n\) rows, each a profile \(\boldsymbol r\in\mathcal X^m\) with \(m\) positions; \(\mathcal X\) contains the possible transaction values. The attacker learns the target's values at \(\ell\) positions. Here \(\ell\) replaces the homework's \(k\), to distinguish it from anonymity.</p>
<p>A candidate row survives only if it agrees at every observed position. The small binary profiles below illustrate this filtering. The control reveals a chosen prefix of the target row; it is not the random experiment used in the probability proof.</p>
''' + profile_lab() + r'''
<p>HW7 instead chooses \(\ell\) distinct positions uniformly at random. We now calculate how likely a substantially different row is to survive those observations.</p>
''', ('W7 Q2 setup, pp. 1–2', 'T finite prefix illustration'), ('partial profile', 'candidate filtering', 'sampling model'), [
 {'claim': 'The illustrated candidate counts are four, three, two, one and one.', 'justification': 'Each candidate is compared with the explicitly displayed target on exactly the chosen leading positions.'},
 {'claim': 'The probability model differs from the lab.', 'justification': 'The prose explicitly uses uniformly selected distinct positions for the theorem and a fixed prefix only for the finite illustration.'},
], requires=('algorithm-aware-release',))

card('linking-probability', 'How likely is a false match?', 'Linking in many dimensions', r'''
<p>A far competitor differs in at least an \(\alpha\) fraction of positions, where \(0<\alpha<1\). At most a \(1-\alpha\) fraction match. If \(a\) of \(m\) remaining positions match, a matching draw leaves fraction \((a-1)/(m-1)\) when another draw remains. This is at most \(a/m\): cross-multiplication gives \(a\le m\). The probability of \(\ell\) successive matches is the product of their conditional probabilities, each at most \(1-\alpha\):</p>
\[\Pr[\text{match}]\le(1-\alpha)^\ell.\]
<p>There are at most \(n\) competitors. The <strong>union bound</strong> says the probability that any bad event happens is at most the sum of their probabilities, even when the events depend on each other. Thus the chance that any far row survives is at most \(n(1-\alpha)^\ell\).</p>
<p>To make this less than \(\alpha\), divide by \(n\), then take natural logarithms:</p>
\[\begin{gathered}
\ell\ln(1-\alpha)<\ln(\alpha/n),\\
\ell>\frac{\ln(\alpha/n)}{\ln(1-\alpha)}.
\end{gathered}\]
<p>The inequality reverses when dividing by the negative number \(\ln(1-\alpha)\). If an integer \(\ell\le m\) satisfies this threshold, choose any surviving row. The target always survives, and the chosen profile is \(\alpha\)-close except with probability at most \(\alpha\).</p>
''', ('W7 Q2(a–b), p. 2',), ('sampling without replacement', 'union bound', 'logarithmic sample requirement'), [
 {'claim': 'A far competing row survives with probability at most the displayed power.', 'justification': 'Conditional on each previous matching draw, removing a matching position cannot increase the matching fraction.'},
 {'claim': 'The sample threshold excludes all far competitors simultaneously.', 'justification': 'The union bound covers every candidate, and the logarithmic inequality explicitly reverses when divided by a negative denominator.'},
], requires=('partial-profiles',))

card('sparse-profile-linking', 'When no similar neighbor exists, approximate matching becomes exact.', 'Linking in many dimensions', r'''
<p>The previous attack returns a profile agreeing with the target on at least a \(1-\alpha\) fraction of positions. That need not identify the exact row: two people could have very similar histories.</p>
<p>HW7 calls the database <strong>\((\alpha,\beta)\)-sparse</strong> if at most a \(\beta\) fraction of rows have another row agreeing on at least a \(1-\alpha\) fraction of positions. For a uniformly chosen target, a close competitor therefore exists with probability at most \(\beta\).</p>
<p>Use the previous sample threshold and call the chosen consistent row \(\widehat{\boldsymbol r}\). An incorrect result requires at least one of two events: a far competitor survives, or the target has a close competitor. Their probabilities are at most \(\alpha\) and \(\beta\), respectively. Another union bound gives</p>
\[\Pr[\widehat{\boldsymbol r}=\boldsymbol r]\ge1-\alpha-\beta.\]
<p>No independence between these events is needed. A sparse collection of long profiles can therefore be linked from few known positions even after explicit identifiers have been removed.</p>
''', ('W7 Q2(c), p. 2',), ('sparse database', 'exact profile reconstruction', 'failure-event union'), [
 {'claim': 'The attack identifies the exact row with probability at least one minus alpha minus beta.', 'justification': 'Outside both failure events every surviving row is close, and there is no distinct close row, so the survivor must be the target.'},
], requires=('linking-probability',))

card('aggregate-constraints', 'Averages and medians constrain individual records.', 'From aggregates to rows', r'''
<p>The hospital now withholds rows and publishes only statistics. Even these can be combined as equations. The lecture's census example reports three people with mean age \(44\) and median age \(30\).</p>
<p>Write their sorted integer ages as \(A\le B\le C\), each between \(0\) and \(125\). The median fixes \(B=30\). The mean fixes their sum:</p>
\[\begin{gathered}
A+B+C=3\cdot44=132,\\
A+C=132-30=102.
\end{gathered}\]
<p>Once \(A\) is chosen, \(C=102-A\). Every integer \(A\) from \(0\) through \(30\) gives a valid sorted triple, leaving exactly \(31\) possibilities.</p>
''' + ages_lab() + r'''
<p>Additional overlapping statistics impose additional constraints. The analyst can search for records satisfying them all; publishing no individual row does not prevent this reconstruction.</p>
''', ('L census table and worked constraint, pp. 6–7',), ('aggregate constraints', 'mean and median', 'reconstruction feasibility'), [
 {'claim': 'Exactly thirty-one age triples satisfy the stated constraints.', 'justification': 'The median fixes the middle age, the mean determines the oldest from the youngest, and all thirty-one integer youngest ages satisfy the sorting and age limits.'},
], requires=('sparse-profile-linking',))

card('differencing', 'Two large-group totals can isolate one person.', 'From aggregates to rows', r'''
<p>Suppose the curator suppresses answers about very small groups. This blocks an obvious request for one person's diagnosis, but overlapping larger groups can provide the same information.</p>
<p>For a set of patients \(S\), write \(c(S)=\sum_{i\in S}s_i\) for its positive-diagnosis count. Pick a target \(j\in S\). The two totals differ only in that person's contribution:</p>
\[c(S)-c(S\setminus\{j\})=s_j.\]
<p>For example, the counts may be \(3\) for four patients and \(2\) for the other three. Their difference reveals the target's bit as \(1\), although neither group has fewer than three members.</p>
<p>This is a <strong>differencing attack</strong>. It explains why judging each answer in isolation is insufficient. A suppressed statistic can sometimes be derived from other released statistics.</p>
<p>Noise changes the equations, but it does not remove their shared structure. To understand how much error reconstruction can tolerate, we need a precise model of the queries and their answers.</p>
''', ('L overlapping aggregates, pp. 6–8', 'T differencing example'), ('differencing', 'query overlap', 'suppression limits'), [
 {'claim': 'The difference of the two allowed aggregates reveals the target bit.', 'justification': 'Every other patient appears in both sums and cancels, leaving exactly the target’s contribution.'},
], requires=('aggregate-constraints',))

card('query-model', 'A subset query is a weighted sum with zero-or-one weights.', 'Formal reconstruction model', r'''
<p>Write the database as \(D=(\boldsymbol z,\boldsymbol s)\), where \(\boldsymbol s\in\{0,1\}^n\) contains the private bits. The analyst knows all identifiers \(z_i\), and they are distinct.</p>
<p>A predicate \(\varphi\) selects a row by returning \(1\), and excludes it by returning \(0\). Put \(v_i=\varphi(z_i)\), so the selection vector is \(\boldsymbol v\in\{0,1\}^n\). The requested answer is</p>
\[\begin{gathered}
f_{\boldsymbol v}(D)=\frac1n\sum_{i=1}^{n}v_i s_i\\
=\frac{\boldsymbol v\cdot\boldsymbol s}{n}.
\end{gathered}\]
<p>The dot denotes the sum of coordinatewise products. The denominator is the entire database size \(n\), not the selected group's size. Distinct known identifiers let the analyst specify any subset.</p>
<div class="figure anon-exchange" role="group" aria-label="The analyst sends a selection vector to the curator and receives a numeric answer">
<div class="anon-exchange-parties"><div><strong>Curator</strong><span>holds \(D\)</span></div><div><strong>Analyst</strong><span>knows \(\boldsymbol z\)</span></div></div>
<div class="anon-message"><span>query \(\boldsymbol v\)</span><svg viewBox="0 0 280 18" role="img" aria-label="The analyst sends the selection vector to the curator"><path d="M278 9H3M12 2L3 9L12 16"/></svg></div>
<div class="anon-message"><span>reply \(y_{\boldsymbol v}\)</span><svg viewBox="0 0 280 18" role="img" aria-label="The curator returns the numeric reply to the analyst"><path d="M2 9H277M268 2L277 9L268 16"/></svg></div>
</div>
<p>The reply \(y_{\boldsymbol v}\) may contain error. We next specify the accuracy promise the analyst can use.</p>
''', ('L formal model and query diagram, pp. 7–9',), ('private-bit database', 'predicate vector', 'normalized subset query', 'observer knowledge'), [
 {'claim': 'Every zero-or-one vector is an allowed subset query.', 'justification': 'The analyst can define the predicate separately on each distinct known identifier.'},
 {'claim': 'The dot product equals the selected positive count divided by database size.', 'justification': 'Excluded rows have weight zero and selected rows have weight one; the formula explicitly sums these products.'},
], requires=('differencing',))

card('bounded-error', 'The error bound must name its units and its assumptions.', 'Formal reconstruction model', r'''
<p>For each query, suppose the curator promises</p>
\[\begin{gathered}
y_{\boldsymbol v}=f_{\boldsymbol v}(D)+e_{\boldsymbol v},\\
|e_{\boldsymbol v}|\le E.
\end{gathered}\]
<p>The error \(e_{\boldsymbol v}\) is signed; \(E\ge0\) bounds its magnitude. We assume no distribution, zero mean or independence. Even errors chosen together to obstruct reconstruction must satisfy this promise.</p>
<p>Because queries are normalized, multiplying an answer by \(n\) gives a count estimate with error at most \(nE\). For \(n=1000\) and \(E=0.01\), that is a count error of at most \(10\).</p>
<p>A singleton query has true answer either \(0\) or \(1/n\). The first answer interval ends at \(E\); the second starts at \(1/n-E\). They are disjoint if \(E<1/n-E\), or equivalently</p>
\[2E<1/n.\]
<p>Under this inequality, one reply identifies the bit by deciding which interval contains it. Larger error can stop that simple attack. Our question is whether many overlapping queries still permit reconstruction when individual replies are ambiguous.</p>
''', ('L bounded-noise model, p. 8',), ('absolute error', 'normalized versus count units', 'arbitrary correlated errors'), [
 {'claim': 'Normalized error E becomes count error nE.', 'justification': 'Multiplying both the true and released normalized answers by n multiplies their difference by n.'},
 {'claim': 'Sufficiently small singleton-query error reveals the bit.', 'justification': 'The intervals of radius E around zero and one-over-n are disjoint when their centers are more than two E apart.'},
], requires=('query-model',))

card('blatant-nonprivacy', 'Reconstructing almost every bit is a formal failure criterion.', 'Formal reconstruction model', r'''
<p>Let \(\widetilde{\boldsymbol s}\in\{0,1\}^n\) be the attacker's guess. Its <strong>Hamming distance</strong> from the true vector is the number of wrong positions:</p>
\[\begin{gathered}\operatorname{dist}(\boldsymbol s,\widetilde{\boldsymbol s})\\
=\sum_{i=1}^{n}\mathbf 1[s_i\ne\widetilde s_i].\end{gathered}\]
<p>The indicator \(\mathbf 1[\cdot]\) equals \(1\) when its condition holds and \(0\) otherwise. We consider growing database sizes. The notation \(r_n=o(n)\) means \(r_n/n\to0\); similarly, \(\beta_n=o(1)\) means \(\beta_n\to0\).</p>
''' + statement('Definition 2 · Blatant non-privacy', r'''<p>The curator is blatantly non-private if an adversary can reconstruct all but \(o(n)\) bits with probability \(1-o(1)\).</p>''') + r'''
<p>Precisely, the attack works for each private database with at most \(r_n\) mistakes except with probability \(\beta_n\), where both limits above hold. Probability is over any curator and attacker randomness. “With high probability” here means that success tends to \(1\).</p>
<p>For example, \(\sqrt n\) wrong bits qualify because their fraction is \(1/\sqrt n\to0\). A fixed \(1\%\) error fraction does not.</p>
''', ('L Definition 2, p. 9', 'W7 Q1(d)'), ('Hamming distance', 'little-o notation', 'high probability', 'blatant non-privacy'), [
 {'claim': 'Sublinear errors mean a vanishing fraction, not necessarily zero errors.', 'justification': 'The definition explicitly divides the error count by n, and the square-root example evaluates that ratio.'},
 {'claim': 'Success probability refers to randomness rather than an assumed database prior.', 'justification': 'The guarantee is stated for each private database and identifies the two possible sources of coins.'},
], requires=('bounded-error',), boxes=('def-blatant',))

card('all-subset-attack', 'Ask every subset, then retain a database that fits every answer.', 'All-subsets reconstruction', r'''
''' + statement('Theorem 1 · All-subsets reconstruction', r'''<p>With all \(2^n\) subset queries and error at most \(E\) per normalized answer, an adversary can output a binary guess with at most \(4En\) wrong positions.</p>''') + r'''
<p>There are \(2^n\) subsets because each of the \(n\) rows can independently be included or excluded. The attacker collects every answer \(y_{\boldsymbol v}\), then searches the binary candidate vectors.</p>
<p>Retain a candidate \(\widetilde{\boldsymbol s}\) only if its answer is within the allowed error of every reply:</p>
\[\left|\frac{\boldsymbol v\cdot\widetilde{\boldsymbol s}}n
-y_{\boldsymbol v}\right|\le E.\]
<p>This must hold for every \(\boldsymbol v\in\{0,1\}^n\). The true vector satisfies all these inequalities by the curator's promise, so at least one candidate exists and exhaustive search terminates.</p>
<p>The surprising part is that <em>any</em> retained candidate is close to the truth. We now prove that claim. This first attack uses exponentially many queries and may take exponential computation.</p>
''', ('L Theorem 1 and attack, pp. 9–10',), ('all-subsets theorem', 'consistent candidate', 'exhaustive reconstruction'), [
 {'claim': 'A consistent binary candidate always exists.', 'justification': 'The true private vector satisfies the same bounded-error inequalities as a candidate.'},
 {'claim': 'Every retained candidate has at most four E n mistakes.', 'justification': 'The next card proves this for an arbitrary retained candidate by querying each direction of disagreement separately.'},
], requires=('blatant-nonprivacy',), boxes=('thm-all-subsets',))

card('four-en-proof', 'A query can collect only mistakes of one direction.', 'All-subsets reconstruction', r'''
<p>Both the true and guessed answers lie within \(E\) of the same reply. By adding those two distances, their difference satisfies</p>
\[\left|\frac{\boldsymbol v\cdot(\widetilde{\boldsymbol s}-\boldsymbol s)}n\right|\le2E.\]
<p>Opposite mistakes could cancel in a total. Separate them: \(S_+\) contains positions with \(s_i=0,\widetilde s_i=1\); \(S_-\) contains positions with \(s_i=1,\widetilde s_i=0\).</p>
<p>Choose the query selecting exactly \(S_+\). Each selected difference is \(1\), so the previous inequality becomes</p>
\[|S_+|/n\le2E.\]
<p>The query selecting exactly \(S_-\) has differences \(-1\); taking their absolute sum similarly gives \(|S_-|/n\le2E\). Every mistaken bit belongs to exactly one set. Multiplying both bounds by \(n\) and adding yields</p>
\[\begin{gathered}
\operatorname{dist}(\boldsymbol s,\widetilde{\boldsymbol s})\\
=|S_+|+|S_-|\le4En.
\end{gathered}\]
<p>The attacker need not know these error sets in advance: it queried every subset, so their answers are already among its constraints. The proof identifies the constraint that would reject a far candidate.</p>
''', ('L Theorem 1 proof, p. 10',), ('two error budgets', 'witness subsets', 'four E n derivation'), [
 {'claim': 'Consistent true and guessed answers differ by at most two E.', 'justification': 'The triangle inequality adds their two distances from the same released reply.'},
 {'claim': 'The witness subsets imply the four E n bound.', 'justification': 'Each one-direction error set has a sum with no cancellation and therefore at most two E n positions; the sets partition all errors.'},
 {'claim': 'The witness need not be computable from hidden truth.', 'justification': 'All subsets were queried before the candidate search, so existence of the separating query suffices.'},
], requires=('all-subset-attack',))

card('reconstruction-budget', 'Some ambiguity can attain the bound.', 'All-subsets reconstruction', r'''
<p>For an exact finite experiment, take \(n=8\), four zero bits and four one bits, with \(E=1/8\). Let \(u\) and \(d\) count upward and downward mistakes in a candidate.</p>
<p>Any subset's count difference lies between \(-d\) and \(u\); selecting only one mistake type attains an endpoint. Its largest normalized magnitude is therefore \(\max(u,d)/8\). A shared transcript is possible exactly when this is at most \(2E\): each reply can then be the midpoint of the two true answers.</p>
''' + witness_lab() + r'''
<p>At \(u=d=2\), the four mistakes attain \(4En=4\). The display tests the existence of a common transcript.</p>
<p>For large databases, \(E=1/401\) guarantees at least \(397/401\approx99.0025\%\) correct bits. If instead \(E=o(1)\), then \(4En=o(n)\), meeting blatant non-privacy.</p>
''', ('L numerical example, p. 9', 'T exact witness experiment'), ('sharpness example', 'constant versus vanishing error fraction'), [
 {'claim': 'The lab decides whether some transcript fits both databases.', 'justification': 'The largest subset gap is the larger one-direction error count divided by eight; two radius-E intervals overlap exactly when their centers differ by at most two E.'},
 {'claim': 'Vanishing normalized error yields blatant non-privacy for all subsets.', 'justification': 'Dividing the proved mistake bound by n gives at most four E, which tends to zero.'},
], requires=('four-en-proof',))

card('linear-query-theorem', 'Reconstruction does not require exponentially many queries.', 'From random queries to a usable attack', r'''
<p>The previous attack establishes a strong impossibility result but asks \(2^n\) questions. The next lecture theorem locates a reconstruction threshold using only linearly many queries.</p>
''' + statement('Theorem 2 · Lecture statement', r'''<p>If an adversary can ask \(n\) counting queries and every normalized answer has error at most \(E=o(1/\sqrt n)\), the curator is blatantly non-private.</p>''') + r'''
<p>The notation means \(E\sqrt n\to0\). Equivalently, the count-error bound \(nE\) is \(o(\sqrt n)\). This does not claim that every choice of \(n\) queries reconstructs the data; the attacker chooses suitable queries.</p>
<p>We will establish the claim for binary candidate search with \(n\) random queries. Then we will construct an efficient attack with exactly \(n\) queries when \(n\) is a power of two, and fewer than \(2n\) generally.</p>
<p>These are distinct proofs. The original Dinur–Nissim efficient algorithm uses \(n(\log n)^2\) random queries and a linear program; the lecture's short sketch omits the steps required for that algorithm.</p>
''', ('L Theorem 2, pp. 10–11', 'DN Theorem 3 and query phase, PDF p. 4'), ('linear-query reconstruction', 'normalized square-root threshold', 'query-count quantifiers'), [
 {'claim': 'The threshold is the same in normalized and count units.', 'justification': 'Multiplying E by n converts fraction error to count error, and dividing by square root n gives E times square root n.'},
 {'claim': 'The supplied theorem and the efficient proofs have different scopes.', 'justification': 'The card explicitly distinguishes binary search, power-of-two Hadamard queries, padded query count, and the original paper’s random-query LP algorithm.'},
], requires=('reconstruction-budget',), boxes=('thm-linear',))

card('random-query-separation', 'A random subset is unlikely to hide many fixed disagreements.', 'From random queries to a usable attack', r'''
<p>Fix a wrong binary candidate differing from the truth in \(h\) positions. Choose each query coefficient \(v_i\) independently as \(0\) or \(1\), each with probability \(1/2\). The unnormalized answer difference is</p>
\[X=\sum_i v_i(\widetilde s_i-s_i).\]
<p>An upward mistake contributes \(v_i\); a downward one contributes \(-v_i=(1-v_i)-1\). Since \(1-v_i\) is also a fair bit, \(X\) is a sum of \(h\) independent fair bits, shifted by a constant.</p>
<p>That sum equals \(j\) with probability \(\binom h j/2^h\): among \(2^h\) equally likely bit sequences, \(\binom h j\) have exactly \(j\) ones.</p>
<p>We use a <strong>binomial point-mass bound</strong>: any single integer value has probability at most \(K/\sqrt h\), for a fixed numerical constant \(K\). The earlier \(2E\) argument requires \(|X|\le2En\) for a candidate to fit the replies. This interval contains at most \(4En+1\) integers, so adding their probabilities gives</p>
\[\begin{gathered}\Pr[|X|\le2En]\\
\le\frac{K(4En+1)}{\sqrt h}.\end{gathered}\]
''', ('L random-query sketch, p. 11', 'DN anti-concentration argument', 'T binary-candidate formulation'), ('anti-concentration', 'fixed candidate', 'binomial point-mass bound'), [
 {'claim': 'The difference has a shifted binomial distribution.', 'justification': 'Each negative fair Bernoulli term is replaced by another fair Bernoulli term minus one, preserving independence.'},
 {'claim': 'The candidate’s one-query survival probability has the displayed bound.', 'justification': 'The necessary two-E consistency condition gives an integer interval; the number of integers times the maximum point probability bounds its mass.'},
], requires=('linear-query-theorem',))

card('all-candidates-at-once', 'The query set must reject every far candidate at once.', 'From random queries to a usable attack', r'''
<p>Rejecting one fixed candidate is insufficient: the attacker chooses a candidate after seeing the queries. We must cover them all. Define a vanishing distance fraction</p>
\[\rho_n=K(4E\sqrt n+1/\sqrt n).\]
<p>It tends to zero because \(E\sqrt n\to0\). If a candidate has \(h\ge\rho_n n\) errors, the preceding bound is at most \(\rho_n/\sqrt{\rho_n}=\sqrt{\rho_n}\).</p>
<p>Choose \(n\) independent random queries. A fixed far candidate passes all their necessary tests with probability at most \((\sqrt{\rho_n})^n\). There are at most \(2^n\) binary candidates, so the union bound gives</p>
\[\begin{gathered}
\Pr[\text{a far guess passes}]\\
\le2^n(\sqrt{\rho_n})^n\\
=(2\sqrt{\rho_n})^n\to0.
\end{gathered}\]
<p>The base is eventually at most \(1/2\), so this bound is at most \(2^{-n}\). The true vector is feasible. Thus exhaustive search returns fewer than \(\rho_n n=o(n)\) mistakes with high probability, despite arbitrary bounded answer errors.</p>
<p>Searching \(2^n\) candidates can be slow. Allowing fractional candidates in a linear program creates a larger family not covered by this finite union bound. We next build a direct reconstruction method instead.</p>
''', ('L Theorem 2 sketch, pp. 10–11', 'T explicit simultaneous binary-candidate proof'), ('uniform candidate rejection', 'independent query repetitions', 'existence versus efficient recovery'), [
 {'claim': 'The random query set rejects all far binary candidates with high probability.', 'justification': 'The explicit vanishing distance threshold bounds each survival probability; independence across queries and a union over all binary candidates give a vanishing failure bound.'},
 {'claim': 'The proof does not establish an efficient fractional LP attack.', 'justification': 'It explicitly searches the finite binary family and states that fractional feasible points are outside that family.'},
], requires=('random-query-separation',))

card('linear-system', 'Collect the answers into a system of linear equations.', 'A constructive efficient attack', r'''
<p>Exhaustive search treats every binary database separately. A linear-system approach instead uses the algebra shared by the queries.</p>
<p>Suppose we ask \(q\) queries. Put their normalized selection vectors into the rows of a matrix \(\mathbf A\), an array with \(q\) rows and \(n\) columns. Its entry in row \(j\), column \(i\), is \(1/n\) if query \(j\) selects person \(i\), and \(0\) otherwise.</p>
<p>Matrix multiplication forms one dot product per row. Thus \(\mathbf A\boldsymbol s\) is the vector of true answers. With released-answer vector \(\boldsymbol y\) and error vector \(\boldsymbol e\),</p>
\[\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e.\]
<p>HW7 proposes <strong>least squares</strong>: choose a real-valued vector \(\boldsymbol x\) whose predicted answers minimize the sum of squared discrepancies,</p>
\[\sum_{j=1}^{q}\bigl((\mathbf A\boldsymbol x)_j-y_j\bigr)^2.\]
<p>Squaring prevents positive and negative discrepancies from cancelling. We will choose a special query matrix whose equations can be inverted explicitly, then bound the damage caused by \(\boldsymbol e\). This supplies a complete worked instance of the reconstruction idea.</p>
''', ('W7 Q3(a–b), pp. 2–3', 'T constructive matrix route'), ('query matrix', 'matrix-vector multiplication', 'least squares'), [
 {'claim': 'The released queries form the stated noisy linear system.', 'justification': 'Each row contains exactly the normalized query coefficients, so multiplying it by the secret vector computes that query’s true answer.'},
 {'claim': 'Least squares measures disagreement without cancellation.', 'justification': 'Every residual is squared before summation, making each contribution nonnegative.'},
], requires=('all-candidates-at-once',))

card('orthogonal-signs', 'Choose sign patterns whose cross terms cancel.', 'A constructive efficient attack', r'''
<p>First take a size \(n\) that is a power of two. We want an \(n\)-by-\(n\) sign matrix \(\mathbf H_n\) whose different rows have dot product zero, while each row's dot product with itself is \(n\). Such rows are called <strong>orthogonal</strong>.</p>
<p>Start with \(\mathbf H_1=(1)\). From a current size \(m\), build the doubled matrix</p>
\[\mathbf H_{2m}=\begin{pmatrix}
\mathbf H_m&\mathbf H_m\\
\mathbf H_m&-\mathbf H_m
\end{pmatrix}.\]
<p>Each old row \(\boldsymbol h\) produces \((\boldsymbol h,\boldsymbol h)\) and \((\boldsymbol h,-\boldsymbol h)\). Rows of opposite types have cancelling dot products between their two halves. Rows of the same type have twice their old dot product: zero for distinct rows. A row's self-product is its length because every entry squares to \(1\).</p>
<p>This proves the property at each doubling. The matrices remain symmetric, meaning entries agree across the main diagonal, so the columns obey the same rule. The first row is all \(1\)'s. These are <strong>Hadamard matrices</strong>; their cancellation property will make reconstruction explicit.</p>
''', ('T Hadamard construction and induction',), ('orthogonal rows', 'Hadamard recursion', 'matrix symmetry'), [
 {'claim': 'The constructed sign rows are orthogonal with squared length n.', 'justification': 'The doubling proof checks opposite row types by cancellation, same types by the old dot product, and self-products by counting unit squares.'},
 {'claim': 'Columns have the same dot-product property.', 'justification': 'Symmetry is preserved by the stated block construction, so each column is the corresponding row.'},
], requires=('linear-system',))

card('legal-subset-queries', 'Build signed sums from the subset queries we are allowed to ask.', 'A constructive efficient attack', r'''
<p>The curator accepts zero-or-one selections, not negative weights. For row \(j\) of \(\mathbf H_n\), ask for the subset of positions whose sign is \(+1\). Let \(y_j\) be its released normalized answer.</p>
<p>The first row contains only \(+1\), so \(y_1\) already asks for the whole database. Twice a selected-subset sum minus the total gives coefficient \(+1\) on selected positions and \(-1\) elsewhere. Keep \(r_1=y_1\); for \(j>1\), construct</p>
\[r_j=2y_j-y_1.\]
<p>Their true values are the sign-row dot products divided by \(n\). If the original query errors are \(e_j\), the new errors satisfy</p>
\[\begin{gathered}
\eta_1=e_1,\quad \eta_j=2e_j-e_1,\\
|\eta_j|\le2|e_j|+|e_1|\le3E.
\end{gathered}\]
<p>Thus, with \(\boldsymbol r\) and \(\boldsymbol\eta\) collecting these values,</p>
\[\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta.\]
<p>We used exactly \(n\) legal subset queries, including the total. The transformed errors share \(e_1\), so they need not be independent; the proof will use only their magnitude bound.</p>
''', ('T legal implementation of signed queries', 'L normalized subset-query model, p. 8'), ('signed-to-subset conversion', 'reuse total query', 'three E error bound'), [
 {'claim': 'The signed answers are computable from n legal queries.', 'justification': 'The all-ones row supplies the total once; twice each positive subset minus that total implements every other sign row.'},
 {'claim': 'Transformed errors are bounded by three E.', 'justification': 'The triangle inequality bounds twice the query error plus the total-query error; independence is neither assumed nor needed.'},
], requires=('orthogonal-signs',))

card('invert-the-answers', 'Orthogonality gives a direct formula for the secret vector.', 'A constructive efficient attack', r'''
<p>The transpose \(\mathbf H_n^{\mathsf T}\) exchanges rows and columns. In a product \(\mathbf H_n^{\mathsf T}\mathbf H_n\), each entry is the dot product of two columns. The preceding orthogonality proof therefore gives</p>
\[\mathbf H_n^{\mathsf T}\mathbf H_n=n\mathbf I,\]
<p>where the identity matrix \(\mathbf I\) keeps every vector unchanged. Multiply the signed replies by the transpose and define the real-valued estimate \(\widehat{\boldsymbol s}=\mathbf H_n^{\mathsf T}\boldsymbol r\). Substituting their expression yields</p>
\[\begin{gathered}
\widehat{\boldsymbol s}
=\frac{\mathbf H_n^{\mathsf T}\mathbf H_n\boldsymbol s}{n}
+\mathbf H_n^{\mathsf T}\boldsymbol\eta\\
=\boldsymbol s+\mathbf H_n^{\mathsf T}\boldsymbol\eta.
\end{gathered}\]
<p>The factor \(n\) from the dot products cancels the normalization by \(n\). With zero error this recovers every bit exactly. With noise, it identifies the entire reconstruction error as \(\mathbf H_n^{\mathsf T}\boldsymbol\eta\).</p>
<p>Computing these \(n\) dot products takes at most a constant times \(n^2\) arithmetic operations. This is polynomial growth, unlike searching all \(2^n\) candidate databases.</p>
''', ('T explicit Hadamard inversion', 'W7 Q3(b), inverse-error identity'), ('transpose', 'identity matrix', 'explicit reconstruction', 'polynomial computation'), [
 {'claim': 'The transpose inverts the normalized sign-query matrix.', 'justification': 'The matrix product’s diagonal entries are n and its off-diagonal entries are zero; substitution cancels the normalization factor.'},
 {'claim': 'The algorithm is polynomial-time in its arithmetic count.', 'justification': 'It computes n sums of n signed terms rather than enumerating all binary vectors.'},
], requires=('legal-subset-queries',))

card('reconstruction-error', 'Bound the total squared error before rounding any bits.', 'A constructive efficient attack', r'''
<p>For a vector \(\boldsymbol w\), its squared Euclidean length is \(\|\boldsymbol w\|_2^2=\sum_i w_i^2\). It counts the combined size of its coordinates without letting opposite signs cancel.</p>
<p>We know the reconstruction error is \(\mathbf H_n^{\mathsf T}\boldsymbol\eta\). Expand the squares of its coordinates and add them. The coefficient of \(\eta_j\eta_k\) is the dot product of sign rows \(j\) and \(k\): zero when they differ and \(n\) when they agree. All cross terms disappear, leaving</p>
\[\begin{gathered}
\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
=n\sum_{j=1}^{n}\eta_j^2\\
\le n\cdot n(3E)^2=9n^2E^2.
\end{gathered}\]
<p>The inequality uses \(n\) error coordinates, each with squared magnitude at most \((3E)^2\). Taking the nonnegative square root also gives</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2\le3nE.\]
<p>No independence was used. This scale accounting matters in HW7 Q3(d): dividing a query matrix by \(n\) also divides every output-vector difference by \(n\); its unscaled matrix bound cannot remain unchanged. Next we turn the error into a count of wrong bits.</p>
''', ('T orthogonality-based error bound', 'W7 Q3(c), error-amplification objective', 'W7 Q3(d), normalization correction'), ('Euclidean length', 'cross-term cancellation', 'worst-case reconstruction error', 'normalization correction'), [
 {'claim': 'The squared reconstruction error is n times the transformed squared query error.', 'justification': 'Expanding the squares makes the coefficients row dot products; proved orthogonality removes every cross term.'},
 {'claim': 'The estimate holds for arbitrary bounded error.', 'justification': 'Only the coordinate bounds are used in summing squares; no expected value or independent-noise argument appears.'},
 {'claim': 'The HW7 matrix scaling cannot be omitted.', 'justification': 'Multiplication by a matrix divided by n scales every output-vector difference by that same factor; the derived reconstruction explicitly accounts for it.'},
], requires=('invert-the-answers',))

card('round-to-bits', 'Every wrongly rounded bit consumes at least a quarter of the error.', 'A constructive efficient attack', r'''
<p>The real estimates can lie outside \([0,1]\). To obtain bits, set \(\widetilde s_i=1\) when \(\widehat s_i\ge1/2\), and set \(\widetilde s_i=0\) otherwise. This also specifies how ties are handled.</p>
<p>If a true \(0\) becomes \(1\), the estimate is at least \(1/2\) away. If a true \(1\) becomes \(0\), it is more than \(1/2\) away. Thus every wrong bit contributes at least \((1/2)^2=1/4\) to the squared error.</p>
<p>Let \(b\) be the number of wrong bits. Summing those contributions and using the previous bound gives</p>
\[\begin{gathered}
b/4\le\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2,\\
b\le36n^2E^2.
\end{gathered}\]
<p>Divide by \(n\) to obtain the error fraction:</p>
\[b/n\le36(E\sqrt n)^2\to0.\]
<p>The final limit uses precisely \(E=o(1/\sqrt n)\). For this power-of-two construction, reconstruction is deterministic under every permitted error vector, so its success probability is \(1\). The number of mistakes is \(o(n)\), as required.</p>
''', ('W7 Q3(d), rounding step, p. 4', 'T corrected explicit error bound'), ('threshold rounding', 'squared error to Hamming distance', 'blatant non-privacy proof'), [
 {'claim': 'Wrong bits are bounded by four times squared reconstruction error.', 'justification': 'Each wrong threshold decision is at least one-half from its true bit and contributes at least one-quarter to the sum of squares.'},
 {'claim': 'The construction achieves a vanishing fraction of errors at the theorem’s threshold.', 'justification': 'The fraction bound is thirty-six times the square of E square root n, which tends to zero under the stated condition.'},
], requires=('reconstruction-error',))

card('padding-general-sizes', 'Padding changes the query count, not the privacy conclusion.', 'A constructive efficient attack', r'''
<p>If the real database size \(n\) is not a power of two, let \(N\) be the smallest power of two at least \(n\). Then \(n\le N<2n\). Append \(N-n\) public zeros to create \(\boldsymbol s^{\mathrm{pad}}\).</p>
<p>Use the \(N\) Hadamard subsets but query only their real patient positions. The denominator remains the real database size \(n\); the padding introduces no new private people. The signed replies satisfy</p>
\[\boldsymbol r=\mathbf H_N\boldsymbol s^{\mathrm{pad}}/n
+\boldsymbol\eta.\]
<p>Now the column dot products are \(N\), so reconstruct using \((n/N)\mathbf H_N^{\mathsf T}\boldsymbol r\). This cancels the factor \(N/n\). Its squared error is bounded by</p>
\[\begin{gathered}
(n/N)^2N\|\boldsymbol\eta\|_2^2\\
\le(n^2/N)\,N(3E)^2\\
=9n^2E^2.
\end{gathered}\]
<p>The same rounding argument applies to the real coordinates. There are fewer than \(2n\) queries: this is \(O(n)\), meaning a constant multiple of \(n\) bounds their number. It is the general-size linear-query construction, not an exactly-\(n\)-query claim.</p>
''', ('T arbitrary-size padding and normalization proof',), ('padding', 'original-size normalization', 'linear query count'), [
 {'claim': 'Padding preserves the error bound.', 'justification': 'The reconstruction factor n/N cancels the larger matrix’s normalization; its squared factor combines with N-length orthogonality and N bounded errors to give the same nine n-squared E-squared bound.'},
 {'claim': 'The query count is linear but not always exactly n.', 'justification': 'The smallest enclosing power of two lies between n and twice n, and one legal query is used per sign row.'},
], requires=('round-to-bits',))

card('reconstruction-experiment', 'Follow actual noisy queries through inversion and rounding.', 'A constructive efficient attack', r'''
<p>For \(n=4\), use the secret vector \(\boldsymbol s=(1,0,1,0)\). The recursive sign matrix selects the whole database, then subsets \(\{1,3\}\), \(\{1,2\}\), and \(\{1,4\}\). Their exact normalized answers are \(1/2,1/2,1/4,1/4\).</p>
<p>The control adds a stated error to each answer, converts the replies to signed sums, multiplies by \(\mathbf H_4^{\mathsf T}\), and rounds at \(1/2\). These are exact calculations, not random trials.</p>
''' + hadamard_lab() + r'''
<p>Different error directions can produce different bit mistakes at the same \(E\). The proved length bound is \(3nE=12E\), regardless of that direction.</p>
''', ('T exact four-query experiment',), ('exact reconstruction example', 'error direction'), [
 {'claim': 'The experiment implements the allowed-query algorithm.', 'justification': 'Its four explicit subsets generate normalized answers before error addition, signed conversion and transpose multiplication.'},
], requires=('padding-general-sizes',))

card('large-noise-counterexample', 'Large noise is not itself a privacy guarantee.', 'What the attacks establish', r'''
<p>The reconstruction theorems impose necessary limits on accuracy when many queries are released. They do not say that any noise above those limits is safe. HW7 gives a direct counterexample.</p>
<p>For this example, switch explicitly to an <em>unnormalized</em> singleton count, whose true value is \(s_i\in\{0,1\}\). Add \(+2\) or \(-2\), each with probability \(1/2\). The possible replies are</p>
<table class="anon-table"><thead><tr><th>True bit</th><th>Possible replies</th></tr></thead><tbody><tr><td>\(0\)</td><td>\(-2,\ 2\)</td></tr><tr><td>\(1\)</td><td>\(-1,\ 3\)</td></tr></tbody></table>
<p>The two output sets are disjoint. An even reply means the bit was \(0\); an odd reply means it was \(1\). Equivalently, the sign tells the analyst which noise value to undo for these singleton queries.</p>
<p>One query per person therefore reconstructs the database exactly, despite errors larger than the entire singleton signal. The problem is the distinguishability of the output possibilities, not merely the numerical magnitude of the noise.</p>
''', ('W7 Q1(a), p. 1', 'DN motivating large-noise example, PDF p. 2'), ('noise support', 'necessary versus sufficient conditions', 'singleton reconstruction'), [
 {'claim': 'Noise of magnitude two does not hide a singleton bit in this mechanism.', 'justification': 'The two possible output sets are written explicitly and are disjoint; parity identifies the original bit.'},
], requires=('reconstruction-experiment',))

card('individual-privacy', 'One exposed person still matters.', 'What the attacks establish', r'''
<p>A curator answers every query with \(s_1\), the first patient's bit. This exposes that patient, but does not permit near-total reconstruction for every database.</p>
<p>Take two databases with the same first bit and opposite remaining bits. Their replies are identical, while they differ in \(n-1\) positions. Any guess makes at least \((n-1)/2\) mistakes on one of them: each disagreement contributes a mistake against at least one database. Randomization cannot fix this: the two sets of close guesses are disjoint, so their success probabilities sum to at most \(1\).</p>
<p>Blatant non-privacy detects near-total reconstruction; avoiding it does not establish that each individual is protected.</p>
<p>Similarly, \(k\)-anonymity describes a released table's groups. A mechanism-level guarantee concerns the algorithm's behavior on different private inputs. Differential privacy, the next topic, compares output probabilities when one person's record changes, directly limiting that record's influence.</p>
''', ('W7 Q1(c–d), p. 1', 'L transition to differential privacy, p. 9'), ('limits of non-reconstruction', 'individual disclosure', 'table versus mechanism property'), [
 {'claim': 'Always revealing one bit is not a universal near-total reconstruction mechanism.', 'justification': 'Two inputs have the same transcript and opposite remaining bits, so a common guess cannot be close to both; their good-reconstruction outcome sets are disjoint.'},
 {'claim': 'Avoiding blatant non-privacy is weaker than protecting every person.', 'justification': 'The same mechanism reveals the first patient’s bit exactly while the indistinguishable-input argument prevents a general near-total reconstruction guarantee.'},
], requires=('large-noise-counterexample',))

assert len(CARDS) == 30
