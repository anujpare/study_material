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
SOURCE_INTRO = r'''<p>A released record can expose its owner through outside information; a collection of statistics can expose the records that generated it. This chapter develops both attacks from the lecture's hospital and aggregate-query settings. It includes all four formal lecture statements and the assigned anonymization material in HW7 Problems 1–3.</p>
<p>The random-query argument distinguishes a binary existence proof from the original Dinur–Nissim fractional reconstruction algorithm. The matrix section supplies the prerequisites for the homework's SVD method and corrects its missing query normalization. An added Hadamard construction then provides a complete efficient reconstruction proof with legal subset queries.</p>'''
SOURCE_CONTEXT = r'''<p>Throughout the reconstruction arguments, the curator divides selected counts by the original number of private records \(n\). Bounded errors may depend on one another and need not be random. The Hadamard teaching construction uses \(n\) queries at power-of-two sizes, or fewer than \(2n\) after padding. The source documents remain separate from this reader.</p>'''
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
    r'HW7 Q3(a) defines each row of \(\mathbf A\) as a predicate vector divided by \(n\). Writing \(\mathbf B\) for the raw binary selections therefore gives \(\mathbf A=\mathbf B/n\). A hypothesized smallest singular value of order \(n^{-1/2}\) for \(\mathbf B\) becomes order \(n^{-3/2}\) for \(\mathbf A\); the solution to Q3(d) omits this scaling. Its square-random-matrix high-probability premise also must not be reused as an unqualified fact.',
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
<label class="lab-controls">Positions revealed \(k\): <output data-value="known">2</output>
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
<div class="anon-controls"><label class="lab-controls">Extra ones \(u\): <output data-value="upward">2</output><input type="range" min="0" max="4" step="1" value="2" data-param="upward" aria-label="Zero bits guessed as one"></label>
<label class="lab-controls">Missing ones \(d\): <output data-value="downward">2</output><input type="range" min="0" max="4" step="1" value="2" data-param="downward" aria-label="One bits guessed as zero"></label></div>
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

section('Released records')

card('released-answer', 'The answer itself can expose a patient', r'''<p><strong>A perfectly secure calculation can still publish a revealing answer.</strong> Suppose a hospital reports that seven patients have a diagnosis. A researcher already knows that six patients other than Alice have it.</p>
<p>Subtracting reveals Alice’s answer:</p>
\[c-r=7-6=1.\]
<p>Here \(c\) is the published count, and \(r\) is the known count among everyone else. The remaining one means Alice has the diagnosis. No intermediate calculation or original record had to be exposed.</p>
<p>The hospital is the <strong>curator</strong>: it holds the records and is trusted to protect them. The researcher is an <strong>analyst</strong>: they receive the released information. Our question is what the curator can safely tell the analyst.</p>
<p><strong>HW7 Q1(b)</strong> makes the same point about salaries. If friends ask who earns the least, that person’s identity is the intended output. Even maliciously secure MPC must reveal it when the computation completes.</p>
<p>We must therefore examine what the intended answer reveals, including what can be learned by combining it with information the recipient already has.</p>
''', ['L pp. 1–2; W7 Q1(b)'], ['An intended answer can disclose an individual fact'], 'The hospital count and the known other-patient contribution determine Alice by subtraction. The actual homework minimum-salary identity is itself the specified output, so protecting the computation cannot remove it.')

card('pseudonyms-and-linking', 'Removing a name may leave an identifiable row', r'''<p>Suppose the hospital replaces every name with a random label, called a <strong>pseudonym</strong>. The label hides the name directly. Other columns may still identify its owner.</p>
<p>An observer knows Alice’s age and postcode, and knows she is in the released table. If just one row matches both facts, that row must be hers. Its diagnosis is now linked to Alice. This is a <strong>linking attack</strong>.</p>
<p>The lecture’s taxi and movie examples use the same idea. An observed taxi journey can locate a trip in the data. Public movie ratings can match a person to a longer private rating history.</p>
<p>What if the label is calculated by hashing the original identifier? A <strong>hash function</strong> always maps the same input to the same fixed-length output. If identifiers come from a short list, an attacker can hash every candidate and look for the matching label.</p>
<p><strong>Random labels prevent that direct guessing procedure, but not linking through other attributes.</strong> We need to consider the whole released row and the observer’s outside information.</p>
''', ['L pp. 2–4'], ['Outside knowledge can link a replacement label to its owner'], 'Follow the released patient record through a unique attribute match, then explain the distinct dictionary-hashing route by calculating and comparing candidate labels.')

card('k-anonymity', 'Make rows look alike', r'''<p>The linking attack found one row matching Alice. A proposed repair makes several rows share the released identifying information.</p>
<p>The chosen identifying columns, such as age and postcode, are called <strong>quasi-identifiers</strong>.</p>
<section class="statement"><h2>Definition 1 · \(k\)-anonymity</h2><p>For an integer \(k\ge1\), every row must have at least \(k-1\) other rows matching it on all specified quasi-identifiers.</p></section>
<p>With ages \(21,23,41,43\), exact ages distinguish four rows. Decades create two pairs; hiding age puts all four together. Here age is the only quasi-identifier.</p>
''' + groups_lab() + r'''
<p>The choices give \(k=1,2,4\). The <strong>smallest matching group</strong> sets the guarantee.</p>
<p>Replacing values by ranges is <strong>generalization</strong>; hiding them is <strong>suppression</strong>. Matching rows need not be equally likely to be Alice’s; outside information may favor one.</p>
''', ['L pp. 4–5; W7 Q1(c)'], ['The released quasi-identifiers must match in groups of at least k'], 'Motivate the row-count condition through the preceding unique-match attack; the four ages show how generalization and suppression change its minimum group size without implying equal identity probabilities.', ['def-k-anonymity'])

card('attribute-disclosure', 'You can learn the diagnosis without finding the exact row', r'''<p><strong>Uncertainty about someone’s row does not necessarily hide their diagnosis.</strong> Suppose Alice belongs to the pair of patients in their forties, and both rows say cancer.</p>
<p>Either possible row gives the same answer: Alice has cancer. This is a <strong>homogeneity attack</strong>, meaning the sensitive value is the same throughout the matching group. The table still satisfies its age-based \(2\)-anonymity.</p>
<p>Now consider a different pair: one row says flu, the other a heart condition. Either diagnosis initially fits Alice. If the observer independently knows that Alice does not have flu, only the heart condition remains.</p>
<p>This is a <strong>background-knowledge attack</strong>. The released table leaves two possibilities, but information from elsewhere rules one out.</p>
<p>The exclusion must be justified. Knowing Alice was vaccinated against flu would not make flu impossible. Our deduction assumes reliable knowledge that she does not have it. A privacy argument must state what the observer actually knows.</p>
''', ['L p. 5'], ['Several possible identities may still imply one sensitive value'], 'Develop the diagnosis inference for a homogeneous pair, then vary only the outside knowledge in the heterogeneous pair; require genuine exclusion rather than the lecture vaccination shortcut.')

card('release-intersection', 'Two ambiguous tables can give one exact answer', r'''<p>The hospital publishes two differently generalized tables about the same patients and the same unchanged diagnoses. Alice’s known attributes place her in a pair in each table.</p>
<p>The first pair says she has either flu or a heart condition. The second says either flu or a virus. Let their possible diagnoses be the sets</p>
\[\begin{gathered}A=\{\text{flu},\text{heart}\},\\B=\{\text{flu},\text{virus}\}.\end{gathered}\]
<p>A <strong>set</strong> is a collection of possible values. Alice’s diagnosis must occur in both sets. Their <strong>intersection</strong>, written \(A\cap B\), keeps exactly the shared values:</p>
\[A\cap B=\{\text{flu}\}.\]
<p><strong>Each table leaves two possibilities; together they leave only flu.</strong> This is a composition attack on two individually \(2\)-anonymous releases.</p>
<p>The attacker need not match exact rows across tables. But Alice must be present in both, her matching groups must be correctly identified, and both tables must concern the same diagnosis. If the diagnosis changed, the lists would not constrain one common answer.</p>
''', ['L p. 5'], ['The same private fact must satisfy the constraints from both releases'], 'Use one unchanged diagnosis to justify intersecting the two explicitly displayed candidate sets; explain both the resulting singleton and the assumptions that make the intersection legitimate.')

card('algorithm-aware-release', 'How the chosen age range can give away exact ages', r'''<p>Sometimes the algorithm’s choices reveal extra information. Suppose it groups exactly two patients and publishes the <em>smallest</em> age interval containing both.</p>
<p>For ages \(a\le b\), that interval is \([a,b]\): all values from \(a\) to \(b\), including the endpoints. Imagine the released interval is \([21,23]\).</p>
<p>One patient must be 21. Otherwise the algorithm could raise the lower endpoint and publish a smaller interval. Similarly, one must be 23. Because there are exactly two patients, their ages are 21 and 23.</p>
<p><strong>The interval has revealed both exact ages.</strong> If the observer knows one patient is 21, they learn that the other is 23, even though both released rows display the same interval.</p>
<p>Using the release algorithm to recover more precise original values is a <strong>downcoding attack</strong>.</p>
<p>The inference depends on the promise to choose the smallest interval. A fixed decade \([20,29]\) could contain ages 21 and 23 without either endpoint occurring. That release would not justify the same deduction.</p>
''', ['L pp. 5–6; T'], ['A minimal interval exposes endpoints that fixed ranges need not expose'], 'Prove each endpoint using the contradiction with a smaller covering interval, then use the two-person group size to identify both exact ages; delimit the conclusion by changing the algorithm to fixed decades.')

section('Matching profiles')

card('partial-profiles', 'Match a transaction history', r'''<p><strong>HW7 Q2</strong> removes names from transaction histories. The attacker knows a few transactions belonging to one customer and compares them with the released rows.</p>
<p>A row remains possible only if it matches every known transaction. Write a history as \(\boldsymbol r=(r_1,\ldots,r_m)\), a list of \(m\) entries. Such a list is a <strong>vector</strong>; an entry’s position is a <strong>coordinate</strong>.</p>
<p>Below, the target is row \(\boldsymbol r_1\), and entries are zero or one. Here \(k\) counts observed positions, rather than an anonymity-group size.</p>
''' + profile_lab() + r'''
<p>The first two entries leave rows 1 and 2 possible; the third separates them. <strong>A small known part can identify the whole history.</strong></p>
<p>The control reveals a fixed left-to-right sequence. The homework instead chooses \(k\) distinct positions uniformly at random: every set of \(k\) positions is equally likely. We next calculate the chance that a wrong row matches all those observations.</p>
''', ['W7 Q2; T'], ['A released profile remains possible exactly when all observed entries agree'], 'Introduce vector positions through the transaction comparison, show the competing rows in the prefix lab, and explicitly distinguish the lab selection from the uniform distinct-position sampling analyzed next.')

card('sampling-without-replacement', 'How likely is a wrong profile to match?', r'''<p>Suppose a competing row agrees with the target in \(a\) of \(m\) positions. The first random observation agrees with probability \(a/m\). If it agrees, only \(a-1\) agreeing positions remain among \(m-1\).</p>
<p>For example, with \(m=5\), \(a=3\), and two distinct observations, the chance of both agreeing is \((3/5)(2/4)=0.3\). We multiply because the second fraction describes the chance <em>given</em> the first agreement.</p>
<p>For \(k\le a\) observations, this becomes</p>
\[\begin{gathered}\Pr[\text{all agree}]\\=\prod_{j=0}^{k-1}\frac{a-j}{m-j}=\frac{\binom ak}{\binom mk}.\end{gathered}\]
<p>The symbol \(\prod\) multiplies the factors. The binomial coefficient \(\binom mk\) counts sets of \(k\) positions; \(\binom ak\) counts the fully agreeing sets. If \(k>a\), agreement is impossible.</p>
<p>For every factor, \((a-j)/(m-j)\le a/m\). Cross-multiplying reduces this to \(aj\le mj\), true because \(a\le m\). Therefore</p>
\[\Pr[\text{all agree}]\le(a/m)^k.\]
<p>HW7 Q2(a) writes the disagreement fraction as \(\alpha\), so \(a/m=1-\alpha\). <strong>More observations make a false match less likely.</strong></p>
''', ['W7 Q2(a)'], ['Distinct observations progressively remove agreeing positions'], 'Derive the exact without-replacement product and equivalent set-count ratio, justify the upper bound by cross-multiplication, and substitute the homework disagreement fraction with a strict finite example.')

card('linking-probability', 'Enough observations eliminate every very different row', r'''<p>HW7 Q2(b) asks for a row matching at least a fraction \(1-\alpha\) of the target, with \(0<\alpha<1\). Call a row <strong>far</strong> if it differs on more than \(\alpha m\) positions.</p>
<p>Each far row matches all \(k\) observations with probability at most \((1-\alpha)^k\). With \(n\) rows, the <strong>union bound</strong> adds these possibilities:</p>
\[\begin{gathered}\Pr[\text{some far row survives}]\\\le n(1-\alpha)^k.\end{gathered}\]
<p>Adding may count overlapping failures twice, but never misses one. To make the bound less than \(\alpha\), require \((1-\alpha)^k<\alpha/n\).</p>
<p>The natural logarithm \(\ln\) is increasing, reverses powers of \(e\), and satisfies \(\ln(x^k)=k\ln x\). Taking logarithms gives</p>
\[k\ln(1-\alpha)<\ln(\alpha/n).\]
<p>Since \(\ln(1-\alpha)<0\), dividing reverses the inequality:</p>
\[k>\frac{\ln(\alpha/n)}{\ln(1-\alpha)}.\]
<p>If an integer \(k\le m\) meets this threshold, return any matching row. The real target always matches. Except with probability \(\alpha\), no far row remains, so <strong>every remaining choice is close enough</strong>. Exact identification is unnecessary here.</p>
''', ['W7 Q2(b)'], ['Eliminating all far candidates guarantees approximate recovery'], 'Use the exact homework approximate target, union-bound the far rows, explain the logarithmic transformation and negative division, and show why any surviving row works without uniqueness.')

card('sparse-profile-linking', 'When a close match must be the exact person', r'''<p>The previous method finds a similar row. <strong>To identify the exact row, we also need the target to have no close lookalike.</strong></p>
<p>HW7 Q2(c) calls the database <strong>\((\alpha,\beta)\)-sparse</strong> if at most a fraction \(\beta\) of its rows have another row agreeing on at least a fraction \(1-\alpha\) of positions. Here \(0\le\beta\le1\). “Sparse” refers to close alternatives, not to the number of zero entries.</p>
<p>Choose the target uniformly among rows. With probability at least \(1-\beta\), it has no close alternative. The preceding observation bound eliminates all far alternatives except with probability at most \(\alpha\).</p>
<p>Failure therefore requires one of two things: a close lookalike exists, or a far row survives the observations. The union bound gives failure probability at most \(\beta+\alpha\), hence</p>
\[\begin{gathered}\Pr[\text{exact recovery}]\\\ge1-\alpha-\beta.\end{gathered}\]
<p>When neither failure occurs, the target is the only matching row. No independence between the two failure events is needed: the union bound remains valid when they overlap.</p>
''', ['W7 Q2(c)'], ['Separation between rows upgrades approximate matching to exact identity'], 'Describe both possible failures in the same matching procedure, justify the exceptional-target probability using uniform selection, and combine it with far-row failure without assuming independence.')

section('Aggregate constraints')

card('aggregate-constraints', 'A mean and a median already reveal part of the records', r'''<p>Suppose we publish no rows, only statistics. <strong>Each statistic still restricts which hidden records are possible.</strong> Consider three hidden ages with mean 44 and median 30.</p>
<p>Order the ages as \(A\le B\le C\). The mean adds them and divides by three; the median is the middle one. Thus</p>
\[\frac{A+B+C}{3}=44,\qquad B=30.\]
<p>Multiply the mean equation by three: the ages total 132. Subtract the known middle age to get \(A+C=102\). Once we choose \(A\), the oldest age is forced to be \(C=102-A\).</p>
''' + ages_lab() + r'''
<p>If ages are integers between 0 and 125, the youngest can be any integer from 0 to 30. Each gives a valid oldest age between 72 and 102. Only 31 triples remain.</p>
<p>We already know the middle age exactly. Additional statistics about overlapping groups can remove further possibilities. This is the basic idea behind reconstruction: combine the restrictions supplied by many answers.</p>
''', ['L pp. 6–7; T'], ['Each aggregate answer imposes an equation on the underlying records'], 'Translate mean and median into equations, derive the forced oldest age, and enumerate all 31 admissible youngest ages under the stated age domain; distinguish restriction from unique recovery.')

card('differencing', 'Subtract two counts to isolate one patient', r'''<p><strong>Two large-group answers can reveal one person.</strong> Let \(S\) be a group containing patient \(i\). Each patient’s private bit \(s_j\) is one if they have the diagnosis, and zero otherwise.</p>
<p>The count for \(S\) includes patient \(i\)’s bit plus everyone else’s:</p>
\[\begin{gathered}\sum_{j\in S}s_j\\=s_i+\sum_{j\in S\setminus\{i\}}s_j.\end{gathered}\]
<p>The symbol \(\sum_{j\in S}\) means add the bits in \(S\). The set \(S\setminus\{i\}\) is the same group with \(i\) removed.</p>
<p>If the two published counts are 17 and 16, subtraction gives \(s_i=17-16=1\). Everyone else’s contribution cancels. This is a <strong>differencing attack</strong>, even though neither question directly asks for one person’s diagnosis.</p>
<p>If the curator adds errors \(e_1\) and \(e_2\), subtraction gives \(s_i+e_1-e_2\). Whether we can still recognize the bit depends on those errors.</p>
<p>We next specify the questions and permitted errors to analyze reconstruction.</p>
''', ['L pp. 6–9; T'], ['The difference of two overlapping counts contains the unmatched contribution'], 'Introduce diagnosis bits through the count, explain the sum and set-difference notation at the subtraction step, and carry both signed errors into the noisy result.')

card('query-model', 'A query chooses whose bits to add', r'''<p>Patient \(i\) has public attributes \(\boldsymbol z_i\) and a private diagnosis bit \(s_i\). We assume the attacker knows the distinct public records and may select any subset of them.</p>
<p>A <strong>predicate</strong> \(\phi\) is a yes/no test: \(\phi(\boldsymbol z_i)=1\) selects patient \(i\); zero excludes them. Multiplication keeps selected bits and removes excluded ones. The lecture’s query is</p>
\[f_\phi(D)=\frac1n\sum_{i=1}^{n}\phi(\boldsymbol z_i)s_i.\]
<p><strong>Divide by the whole database size \(n\), not by the selected group size.</strong> With four patients, selecting two whose bits are one and zero gives \(1/4\), not \(1/2\). This division is called normalization.</p>
<p>Store the selection results as a vector \(\boldsymbol v\), with entries \(v_i=\phi(\boldsymbol z_i)\), and the secrets as \(\boldsymbol s\). Then</p>
\[f_{\boldsymbol v}(\boldsymbol s)=\frac{\boldsymbol v\cdot\boldsymbol s}{n}.\]
<p>The <strong>dot product</strong> \(\boldsymbol v\cdot\boldsymbol s\) means multiply matching entries and add. It is the same calculation in shorter notation. Allowing every predicate makes every subset available; that is an assumption about the interface.</p>
''', ['L pp. 8–9; W7 Q3(a)'], ['Predicates produce zero-or-one coefficients in a normalized count'], 'Start with the exact source predicate query, interpret its coefficients and denominator on a concrete two-patient selection, then introduce vector shorthand without changing the model.')

card('bounded-error', 'A little noise may leave the bit obvious', r'''<p>For a query selecting \(\boldsymbol v\), the curator releases</p>
\[\begin{gathered}y_{\boldsymbol v}=f_{\boldsymbol v}(\boldsymbol s)+e_{\boldsymbol v},\\|e_{\boldsymbol v}|\le E.\end{gathered}\]
<p>Here \(y_{\boldsymbol v}\) is the reply, called \(\operatorname{Ans}(\phi)\) in the lecture. The error \(e_{\boldsymbol v}\) may be positive or negative, but its size is at most \(E\).</p>
<p>Select just one patient. A zero bit gives true answer zero, so possible replies lie in \([-E,E]\). A one bit gives \(1/n\), so replies lie in \([1/n-E,1/n+E]\).</p>
<p>The intervals do not overlap when</p>
\[\begin{gathered}E<1/n-E,\\2E<1/n,\\E<1/(2n).\end{gathered}\]
<p>Adding \(E\) to both sides gives \(2E<1/n\); dividing by two gives the final condition. <strong>When the intervals are separate, the reply identifies the bit exactly.</strong></p>
<p>Later attacks tolerate more noise. They require only the magnitude bound: errors can be fixed, biased, or related across queries. They need not be random or independent.</p>
<p>Answers are fractions. Multiplying by \(n\) converts them to counts, whose errors are bounded by \(nE\).</p>
''', ['L p. 9; W7 Q3(a)'], ['Small bounded error leaves the two singleton-answer intervals disjoint'], 'Compare the interval endpoints, perform the inequality rearrangement, and distinguish normalized from count errors while preserving fully arbitrary error dependence.')

card('blatant-nonprivacy', 'What does recovering almost everyone mean?', r'''<p>An attacker guesses the private bits as a binary vector \(\widetilde{\boldsymbol s}\). The <strong>Hamming distance</strong> from the true vector \(\boldsymbol s\) counts their disagreeing positions.</p>
<p>We want to describe recovery so strong that the fraction of mistakes approaches zero as the database grows.</p>
<section class="statement"><h2>Definition 2 · Blatant non-privacy</h2><p>There is an attacker that, for every database of size \(n\), reconstructs its bits with only \(o(n)\) mistakes, with probability \(1-o(1)\).</p></section>
<p>The notation \(b_n=o(n)\) means \(b_n/n\to0\). For example, \(\sqrt n\) mistakes qualify because the wrong fraction is \(1/\sqrt n\), which tends to zero.</p>
<p><strong>A fixed 1% wrong fraction does not qualify.</strong> It stays at \(0.01\) however large the database becomes.</p>
<p>The probability requirement says that reconstruction succeeds with probability tending to one. Any random choices may come from the attacker or curator.</p>
<p>Both conditions must hold for every database. An attack that succeeds only on a few convenient inputs does not establish this definition.</p>
''', ['L p. 9; W7 Q1'], ['Near-total reconstruction requires both shrinking mistake fraction and shrinking failure probability'], 'Explain the two limits separately through the actual recovery task, supply contrasting error-rate examples, and retain every-database and randomness quantifiers.', ['def-blatant'])

card('all-subset-attack', 'Try guesses against every published answer', r'''<p>Imagine asking about every subset. Each of the \(n\) patients can be included or excluded, giving \(2^n\) questions. An attacker can test a proposed database against all the replies.</p>
<section class="statement"><h2>Theorem 1 · All-subsets reconstruction</h2><p>If every normalized reply has error at most \(E\), these \(2^n\) answers allow a binary guess with at most \(4En\) wrong bits.</p></section>
<p>The attack tries binary guesses \(\widetilde{\boldsymbol s}\). Keep one only if, for every selection \(\boldsymbol v\), its predicted answer is within \(E\) of the actual reply:</p>
\[\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})-y_{\boldsymbol v}\right|\le E.\]
<p>A guess passing all these checks is called <strong>feasible</strong>. The true database passes by the error assumption, so searching the finite list always finds a feasible guess.</p>
<p><strong>The key question is how wrong a feasible guess can be.</strong> Extra guessed ones increase one subset’s count; missing ones decrease another subset’s count. Both subsets were queried, so the reply constraints limit both kinds of mistake. The next card works out that limit.</p>
''', ['L pp. 9–10'], ['A feasible binary guess exists and is constrained by every subset'], 'Motivate consistency checking from the answers, establish existence via the true vector, and identify the two sorts of discrepancies whose separating queries prove the theorem.', ['thm-all-subsets'])

card('four-en-proof', 'Why at most four times the error fraction can be wrong', r'''<p>A feasible guess and the truth are each within \(E\) of the same reply. Their predicted answers can therefore be at most \(2E\) apart:</p>
\[\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})-f_{\boldsymbol v}(\boldsymbol s)\right|\le E+E.\]
<p>This is the <strong>triangle inequality</strong>: going through the shared reply bounds the direct distance.</p>
<p>Call the positions where truth says zero but the guess says one \(S_0\). If there are \(u\) of them, querying exactly \(S_0\) gives true answer zero and guessed answer \(u/n\). Thus \(u/n\le2E\), or \(u\le2En\).</p>
<p>Call the opposite mistakes \(S_1\): truth says one, the guess says zero. If there are \(d\), querying \(S_1\) gives answers \(d/n\) and zero. Hence \(d\le2En\).</p>
<p>Every mistake belongs to one of these sets, so</p>
\[\begin{gathered}u+d\le2En+2En\\=4En.\end{gathered}\]
<p><strong>The attacker need not know these mistake sets in advance.</strong> They are already among all subsets it queried; we use them to analyze the resulting guess.</p>
<p>If \(E\to0\), the wrong fraction is at most \(4E\to0\). This holds for every permitted sequence of errors.</p>
''', ['L p. 10'], ['Two separating subsets bound both directions of error'], 'Explain the shared-reply triangle inequality, derive the upward and downward counts using the source S0/S1 sets, and add their disjoint contributions to get the 4En bound.')

card('reconstruction-budget', 'Why both kinds of mistake matter', r'''<p>Take \(n=8\), \(E=1/8\), with \(u\) extra ones and \(d\) missing ones. Selecting each kind separately gives gaps \(u/8\) and \(d/8\); mixing them allows cancellation.</p>
<p>The largest gap is \(\max(u,d)/8\). The triangle inequality requires a gap at most \(2E=1/4\) for a reply to fit both answers. This is also sufficient: their midpoint is within \(E\) of both.</p>
''' + witness_lab() + r'''
<p>With two mistakes of each kind, all gaps are at most \(1/4\), even though four bits are wrong. <strong>Bounding only one kind of mistake would miss the other.</strong></p>
<p>The control tests whether a shared <strong>transcript</strong>, or list of replies, exists. It does not claim that every list works.</p>
<p>At \(E=1/401\), at least \(397/401\), about 99.0025%, are correct. A fixed percentage still does not make the wrong fraction vanish.</p>
''', ['L p. 10; T'], ['The midpoint supplies a common reply precisely within the two-error distance limit'], 'Calculate the largest subset discrepancy from the two error directions, prove midpoint sufficiency, and interpret the theorem percentage without confusing a constant fraction with a vanishing one.')

section('Random queries')

card('linear-query-theorem', 'Can far fewer questions still reconstruct the data?', r'''<p>Asking every subset is expensive: one extra patient doubles \(2^n\). <strong>Reconstruction can also succeed with a number of questions proportional to the database size.</strong></p>
<section class="statement"><h2>Theorem 2 · Linear-query reconstruction</h2><p>If an attacker can ask \(n\) counting queries and every normalized answer has error at most \(E=o(1/\sqrt n)\), the curator is blatantly non-private.</p></section>
<p>The condition means \(E\sqrt n\to0\). For \(E=1/n\), this product is \(1/\sqrt n\to0\). For \(E=1/\sqrt n\), it stays at one, so that error does not meet the condition.</p>
<p>We first explain why \(n\) independently chosen random subsets eliminate all sufficiently wrong binary guesses with probability approaching one.</p>
<p>This answers the question-count problem, but not yet the computing-time problem. Finding a surviving binary guess might still require trying \(2^n\) possibilities. We will distinguish that proof from the original paper’s efficient algorithm, then build an explicit efficient example.</p>
''', ['L pp. 10–11'], ['Few random queries can suffice even when candidate search remains expensive'], 'Explain the error scale through two examples, then distinguish the number of questions from the number of candidate guesses that must be examined.', ['thm-linear'])

card('random-query-counting', 'A random subset tests many mistaken bits together', r'''<p>Fix a guess with \(h\) wrong bits. Select each patient independently with probability \(1/2\). Thus knowing other selections does not change any patient’s chance of inclusion.</p>
<p>Let \(v_i\) be the selection bit. The difference between the guessed and true <em>counts</em> is</p>
\[X=\sum_{i=1}^{n}v_i(\widetilde s_i-s_i).\]
<p>Correct positions contribute zero. An extra guessed one contributes \(v_i\); a missing one contributes \(-v_i\).</p>
<p>Rewrite a negative contribution as \(-v_i=(1-v_i)-1\). The value \(1-v_i\) is still equally likely to be zero or one. If \(d\) mistakes are missing ones, we obtain</p>
\[X=U_1+\cdots+U_h-d,\]
<p>where the \(U_j\) are independent random bits, each equally likely zero or one.</p>
<p><strong>Every disagreement adds another random contribution to the count difference.</strong> The number of ones among these \(h\) bits has a <strong>binomial distribution</strong>: exactly \(r\) ones occur with probability \(\binom hr/2^h\). The numerator counts the placements of those ones among all \(2^h\) equally likely patterns.</p>
''', ['L pp. 10–11; T'], ['A fixed candidate difference is a shifted sum of independent fair bits'], 'Start with testing a wrong database, isolate disagreements in the query sum, complement each negative contribution, and count the resulting sum probabilities without an unexplained probability primer.')

card('random-query-separation', 'A very wrong guess is unlikely to survive one query', r'''<p>A guess can match a noisy reply only if its predicted answer is close enough to the truth. We now bound how often the random count difference \(X\) is that small.</p>
<p>We use a supplied binomial fact: for \(h\ge1\) independent equally likely bits, the probability of any particular sum is at most \(K/\sqrt h\), for a fixed constant \(K\ge1\). Subtracting the fixed number \(d\) changes the sum’s location, not its probabilities, so the bound also applies to \(X\).</p>
<p>Both predictions must be within \(E\) of the same normalized reply. Their difference must therefore be at most \(2E\). In count units, this means</p>
\[|X|\le2En.\]
<p>The interval \([-2En,2En]\) contains at most \(4En+1\) integers. Add the probability bound for each:</p>
\[\begin{gathered}\Pr[\text{guess can pass}]\\\le\frac{K(4En+1)}{\sqrt h}.\end{gathered}\]
<p><strong>A larger mistake count \(h\) makes survival less likely.</strong> The term <strong>anti-concentration</strong> means that a short interval cannot contain too much probability.</p>
<p>One query only tests one fixed guess. To prove reconstruction, we must show that no very wrong guess survives all our queries.</p>
''', ['L pp. 10–11; T'], ['The compatibility interval contains few possible count differences'], 'State the binomial mass bound as supplied, explain why the shift preserves it, count the interval integers, and sum their probabilities before motivating simultaneous rejection.')

card('all-candidates-at-once', 'Make every sufficiently wrong guess fail', r'''<p>We want the permitted mistake fraction to shrink toward zero. Choose</p>
\[\rho_n=K(4E\sqrt n+1/\sqrt n).\]
<p>Under \(E\sqrt n\to0\), both terms vanish, so \(\rho_n\to0\). Call a guess far if it has \(h\ge\rho_n n\) mistakes.</p>
<p>Substitute this minimum \(h\) into the previous one-query bound:</p>
\[\frac{K(4En+1)}{\sqrt h}
\le\frac{\rho_n\sqrt n}{\sqrt{\rho_n n}}
=\sqrt{\rho_n}.\]
<p>We rewrote the numerator using the definition of \(\rho_n\). This choice makes the survival probability simple.</p>
<p>For a fixed far guess, independent queries give independent count differences. Surviving all \(n\) queries therefore has probability at most \((\sqrt{\rho_n})^n\).</p>
<p>There are at most \(2^n\) binary guesses. The union bound gives</p>
\[\begin{gathered}\Pr[\text{some far guess survives}]\\\le(2\sqrt{\rho_n})^n.\end{gathered}\]
<p>Eventually \(\rho_n<1/16\), making this at most \(2^{-n}\to0\). The true database always fits. Thus <strong>with probability approaching one, every feasible guess has fewer than \(\rho_n n=o(n)\) mistakes</strong>.</p>
<p>The randomness is in our query choices. The reply errors need not be independent.</p>
''', ['L pp. 10–11; T'], ['Independent tests and a finite union bound exclude every far binary guess'], 'Choose and interpret a vanishing error fraction, explain the algebraic cancellation in the single-candidate bound, then use query independence followed by a union over all candidates to establish both required limits.')

card('original-linear-program', 'Finding a guess efficiently is a separate problem', r'''<p>The random-query proof reduces the number of questions. Trying all binary guesses can still take exponential time. <strong>Dinur and Nissim avoid this search by allowing fractional guesses first.</strong></p>
<p>Let each guessed entry \(x_i\) be any real number in \([0,1]\). A reply \(y_{\boldsymbol v}\) with error at most \(E\) gives two requirements:</p>
\[\begin{gathered}f_{\boldsymbol v}(\boldsymbol x)\le y_{\boldsymbol v}+E,\\f_{\boldsymbol v}(\boldsymbol x)\ge y_{\boldsymbol v}-E.\end{gathered}\]
<p>These are <strong>linear inequalities</strong>: unknowns occur in weighted sums, without multiplication between unknowns. Together with \(0\le x_i\le1\), they form a <strong>linear program</strong>. Such a program finds values satisfying linear inequalities while minimizing a weighted sum. We can use a constant objective because any feasible solution is acceptable.</p>
<p>The original paper proves recovery after rounding using \(n(\log n)^2\) random queries. Here \(\log\) denotes a fixed-base logarithm. We use that theorem without proving it; our earlier argument covered only binary guesses.</p>
<p>The homework offers a different calculation: choose real values whose predicted answers have the smallest total squared mismatch. We develop this least-squares method next.</p>
''', ['DN Theorem 3; L pp. 10–11'], ['Fractional feasible guesses form a linear-programming problem'], 'Motivate real variables by binary-search cost, derive both consistency inequalities, explain what linear programming solves, and locate precisely the additional theorem needed for fractional solutions.')

section('Matrix reconstruction')

card('linear-system', 'Write all the query equations in one table', r'''<p>We have \(m\) replies about \(n\) private bits. Store the query selections in a <strong>matrix</strong> \(\mathbf B\): a rectangular table with one row per query and one column per patient. Entry \(B_{ji}\) is one if query \(j\) selects patient \(i\), otherwise zero.</p>
<p>Our replies divide counts by \(n\), so use \(\mathbf A=\mathbf B/n\). Reply \(j\) satisfies</p>
\[y_j=\sum_{i=1}^{n}A_{ji}s_i+e_j.\]
<p>For instance, row \((1/3,0,1/3)\) applied to secrets \((1,1,0)\) gives \(1/3+e_j\). Matrix–vector multiplication performs that dot product for every row:</p>
\[\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e.\]
<p><strong>Least squares chooses the guess that best fits all replies.</strong> It now permits any real entries in \(\boldsymbol x\), dropping the \([0,1]\) restriction; we round later. Its objective is</p>
\[\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2.\]
<p>For any vector \(\boldsymbol u\), its Euclidean length is \(\|\boldsymbol u\|_2=\sqrt{\sum_j u_j^2}\). Thus the objective adds squared prediction errors. Squaring prevents positive and negative errors from cancelling. Minimizing length or squared length gives the same answer because squaring preserves the order of nonnegative numbers.</p>
''', ['W7 Q3(a); T'], ['Noisy queries form a matrix equation whose residual can be minimized'], 'Build the coefficient table from queries and explain one row calculation. Explicitly drop the preceding fractional box constraints for unconstrained least squares, then define Euclidean length to express the squared prediction-error objective.')

card('multiply-matrices', 'How matrix operations combine', r'''<p>A matrix changes a vector by taking dot products with its rows. If \(\mathbf C\) acts first, then \(\mathbf M\), their combined operation is written \(\mathbf M\mathbf C\): the rightmost acts first.</p>
<p>Input \(x_j\) contributes \(C_{\ell j}x_j\) at intermediate position \(\ell\). The next operation contributes \(M_{i\ell}C_{\ell j}x_j\) at output \(i\). Add over intermediate positions:</p>
\[(\mathbf M\mathbf C)_{ij}=\sum_\ell M_{i\ell}C_{\ell j}.\]
<p>This is the row–column rule: multiply matching entries from one row and one column, then add. An \(m\)-by-\(k\) matrix times a \(k\)-by-\(n\) matrix gives an \(m\)-by-\(n\) matrix.</p>
<p>The <strong>transpose</strong>, \(\mathbf M^\top\), exchanges rows and columns. For example,</p>
\[\begin{gathered}\mathbf M=\begin{pmatrix}1&2\\0&1\end{pmatrix},\\\mathbf M^\top=\begin{pmatrix}1&0\\2&1\end{pmatrix}.\end{gathered}\]
<p>Consequently, \(\mathbf M^\top\mathbf M\) contains all column dot products. Its entry \((1,2)\) here is \(1\cdot2+0\cdot1=2\).</p>
<p>The <strong>identity matrix</strong> \(\mathbf I_n\) has diagonal ones and other entries zero, so \(\mathbf I_n\boldsymbol x=\boldsymbol x\). An <strong>inverse</strong> reverses a matrix operation: multiplying them gives the identity.</p>
''', ['W7 Q3(b,c); T'], ['Matrix products record consecutive operations and their reversals'], 'Derive the product coefficient through intermediate coordinates, motivate transpose through column comparisons, calculate one product entry, and explain why identity detects a reversed computation.')

card('orthogonal-transformations', 'Some matrix operations preserve the size of an error', r'''<p>To analyze errors, we will rearrange coordinates using matrices that leave vector length unchanged. A square matrix \(\mathbf O\) is <strong>orthogonal</strong> when its rows and columns each have length one, and distinct rows or columns have dot product zero, meaning they are perpendicular.</p>
<p>Column dot products give \(\mathbf O^\top\mathbf O=\mathbf I\); row dot products give \(\mathbf O\mathbf O^\top=\mathbf I\). Thus the transpose reverses the operation.</p>
<p>Why is length preserved? Expand each output coordinate’s square, as with \((a+b)^2\), then add:</p>
\[\begin{gathered}\|\mathbf O\boldsymbol x\|_2^2\\=\sum_i\left(\sum_jO_{ij}x_j\right)^2\\=\sum_{j,k}x_jx_k\left(\sum_iO_{ij}O_{ik}\right).\end{gathered}\]
<p>The inner sum compares columns \(j\) and \(k\). It is zero for different columns and one for the same column. All mixed terms disappear, leaving</p>
\[\|\mathbf O\boldsymbol x\|_2^2=\sum_jx_j^2=\|\boldsymbol x\|_2^2.\]
<p>Taking square roots proves equal lengths. <strong>Changing coordinates this way does not enlarge or reduce the error.</strong> That lets us analyze the same error in coordinates where the equations are easier.</p>
''', ['W7 Q3(b,c); T'], ['Orthogonal coordinate changes preserve the squared error'], 'Connect perpendicular unit columns to the identity product, explicitly expand coordinate squares into all pairs, and explain cancellation of cross terms before taking square roots.')

card('singular-values', 'Which part of a matrix can magnify noise?', r'''<p><strong>Dividing by a small number magnifies error.</strong> The singular value decomposition, or <strong>SVD</strong>, shows where those small numbers occur when we undo a matrix operation.</p>
<p>This supplied theorem says that any real \(m\)-by-\(n\) matrix, with \(m\ge n\), can be written</p>
\[\mathbf A=\mathbf P\boldsymbol\Sigma\mathbf Q^\top.\]
<p>Read from right to left. The orthogonal \(n\)-by-\(n\) matrix \(\mathbf Q^\top\) first changes coordinates without changing length. The \(m\)-by-\(n\) matrix \(\boldsymbol\Sigma\) then multiplies coordinate \(j\) by a nonnegative scale \(\sigma_j\), with zeros elsewhere. Finally, the orthogonal \(m\)-by-\(m\) matrix \(\mathbf P\) changes coordinates again.</p>
<p>The scales \(\sigma_j\) are the <strong>singular values</strong>. For example, scales three and one-half change \((2,4)\) to \((6,2)\). When \(m>n\), this step also appends zeros.</p>
<p>We assume no nonzero input disappears: \(\mathbf A\boldsymbol x=\boldsymbol0\) implies \(\boldsymbol x=\boldsymbol0\). This is <strong>full column rank</strong>, equivalent to all \(n\) scales being positive.</p>
<p>Order them as \(\sigma_1\ge\cdots\ge\sigma_n>0\). The smallest, \(\sigma_{\min}=\sigma_n\), determines the largest possible amplification when we divide by the scales.</p>
''', ['W7 Q3(b,c)'], ['The singular values are the only length-changing part of the query matrix'], 'Read the source P Sigma Q-transpose decomposition in operation order, specify every dimension, explain diagonal scaling through a numerical example, and connect full column rank to reversible positive scales.')

card('pseudoinverse-least-squares', 'Undo the scales to find the best fit', r'''<p>Undo a positive scale \(\sigma_j\) by dividing by it. Put \(1/\sigma_j\) on the diagonal of an \(n\)-by-\(m\) matrix \(\boldsymbol\Sigma^\dagger\), with zeros elsewhere. Reversing all three SVD steps gives the <strong>pseudoinverse</strong>:</p>
\[\mathbf A^\dagger=\mathbf Q\boldsymbol\Sigma^\dagger\mathbf P^\top.\]
<p>For exact answers it undoes \(\mathbf A\), because</p>
\[\begin{aligned}
\mathbf A^\dagger\mathbf A
&=\mathbf Q\boldsymbol\Sigma^\dagger(\mathbf P^\top\mathbf P)\boldsymbol\Sigma\mathbf Q^\top\\
&=\mathbf Q\mathbf I_n\mathbf Q^\top=\mathbf I_n.
\end{aligned}\]
<p>We used \(\mathbf P^\top\mathbf P=\mathbf I_m\), then each scale times its reciprocal equals one.</p>
<p>For noisy answers, set \(\boldsymbol z=\mathbf P^\top\boldsymbol y\) and \(\boldsymbol v=\mathbf Q^\top\boldsymbol x\). The coordinate changes preserve length, so the squared mismatch is</p>
\[\begin{gathered}\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2\\=\sum_{j=1}^n(\sigma_jv_j-z_j)^2\\+\sum_{j=n+1}^m z_j^2.\end{gathered}\]
<p>The last sum cannot change with the guess. Every other square becomes zero by choosing \(v_j=z_j/\sigma_j\). Converting back gives</p>
\[\widehat{\boldsymbol s}=\mathbf A^\dagger\boldsymbol y.\]
<p><strong>This is a least-squares solution because it minimizes every adjustable square.</strong> Extra output coordinates cannot be fitted, so the pseudoinverse discards them.</p>
''', ['W7 Q3(b); T'], ['The pseudoinverse minimizes the squared mismatch by fitting each available transformed coordinate'], 'Construct reciprocal scales with rectangular dimensions, prove the left inverse by factor cancellation, and derive least-squares optimality by splitting the residual into adjustable squares and a fixed remainder.')

card('general-reconstruction-error', 'The smallest scale controls reconstruction error', r'''<p>HW7 Q3(b,c) asks how much reply noise affects the recovered values. Substitute \(\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e\) into our estimate:</p>
\[\begin{aligned}
\widehat{\boldsymbol s}
&=\mathbf A^\dagger(\mathbf A\boldsymbol s+\boldsymbol e)\\
&=\boldsymbol s+\mathbf A^\dagger\boldsymbol e.
\end{aligned}\]
<p>We used \(\mathbf A^\dagger\mathbf A=\mathbf I_n\). <strong>The reconstruction error is the reply noise after applying the pseudoinverse.</strong></p>
<p>Let \(\boldsymbol w=\mathbf P^\top\boldsymbol e\). This preserves error length. The reciprocal scales divide its entries by \(\sigma_j\), and the final \(\mathbf Q\) preserves length again. Thus</p>
\[\begin{aligned}
\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
&=\sum_{j=1}^n\frac{w_j^2}{\sigma_j^2}\\
&\le\frac1{\sigma_{\min}^2}\sum_{j=1}^m w_j^2.
\end{aligned}\]
<p>Replacing each denominator by the smallest one enlarges the terms. Adding the remaining nonnegative squares also enlarges the sum. Take square roots:</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\|\boldsymbol e\|_2}{\sigma_{\min}}.\]
<p>With \(m\) errors of size at most \(E\), we have \(\|\boldsymbol e\|_2\le\sqrt mE\). This bound uses only error sizes, without assuming randomness or independence.</p>
''', ['W7 Q3(b,c)'], ['The smallest positive singular value bounds the worst noise enlargement'], 'Substitute the noisy equation and left inverse, track noise through all three pseudoinverse factors, justify both inequalities in squared coordinates, and convert the coordinate error bound to a length bound.')

card('normalization-correction', 'Do not lose the division by the database size', r'''<p><strong>HW7 Q3(d)’s supplied calculation drops an important scale factor.</strong> Its assumption concerns a raw square binary matrix \(\mathbf B\), whose smallest singular value is between \(c/\sqrt n\) and \(C/\sqrt n\), for fixed positive constants \(c,C\). We treat this as a conditional premise.</p>
<p>Our normalized query matrix is \(\mathbf A=\mathbf B/n\). Dividing every answer by \(n\) divides every singular value by \(n\):</p>
\[\sigma_{\min}(\mathbf A)=\frac{\sigma_{\min}(\mathbf B)}n
\ge\frac{c}{n\sqrt n}.\]
<p>With \(m=n\), the proved error bound therefore gives</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\sqrt nE}{c/(n\sqrt n)}=\frac{n^2E}{c}.\]
<p>The condition \(E=o(1/\sqrt n)\) does not make this bound \(o(\sqrt n)\). For example, \(E=1/n\) satisfies that condition but leaves a bound of \(n/c\).</p>
<p>Dividing the bound by \(\sqrt n\) shows it would need \(n^{3/2}E\to0\), or \(E=o(n^{-3/2})\), to vanish.</p>
<p>This does not disprove reconstruction. It shows that the supplied calculation cannot prove the claimed result. We next choose queries whose scales we can calculate exactly.</p>
''', ['W7 Q3(d); T'], ['Normalizing query counts also normalizes the matrix singular values'], 'Treat the random-matrix premise conditionally, preserve the 1/n scaling in A, substitute it in the already-derived error bound, and show with E=1/n why the written homework conclusion does not follow.')

card('orthogonal-signs', 'Build query patterns whose errors are easy to track', r'''<p>We now construct an efficient attack explicitly. This <strong>Hadamard construction</strong> is a teaching addition beyond HW7, beginning with a power-of-two database size \(n\).</p>
<p>Start with \(\mathbf H_1=(1)\). To double the size, copy the matrix into four blocks and reverse signs in the lower-right block:</p>
\[\mathbf H_{2m}=\begin{pmatrix}
\mathbf H_m&\mathbf H_m\\
\mathbf H_m&-\mathbf H_m
\end{pmatrix}.\]
<p>At size two the rows are \((1,1)\) and \((1,-1)\), with dot product zero. Suppose \(\mathbf H_m^\top\mathbf H_m=m\mathbf I_m\). Block multiplication gives</p>
\[\begin{gathered}\mathbf H_{2m}^\top\mathbf H_{2m}\\=\begin{pmatrix}2m\mathbf I_m&\mathbf0\\\mathbf0&2m\mathbf I_m\end{pmatrix}.\end{gathered}\]
<p>The diagonal blocks add two identical products. Off the diagonal, the products cancel. Starting from size one and repeating this proves</p>
\[\mathbf H_n^\top\mathbf H_n=n\mathbf I_n.\]
<p>The construction also stays symmetric, so the rows obey the same relation. The original \(\mathbf H_n\) has singular values \(\sqrt n\). <strong>The normalized matrix \(\mathbf H_n/\sqrt n\) is orthogonal.</strong></p>
<p>Its entries include negative ones. We must implement those signed sums using the permitted zero-one subset queries.</p>
''', ['T; W7 Q3'], ['Recursive sign patterns produce exactly orthogonal rows and columns'], 'Motivate a controllable query scale, derive the block products inductively from size one, establish symmetry and the resulting singular values, and identify query legality as the remaining obstacle.')

section('Hadamard reconstruction')

card('legal-subset-queries', 'Obtain a signed sum using ordinary counts', r'''<p>The curator accepts subset queries, not negative coefficients. <strong>We can still calculate a signed sum from ordinary counts.</strong></p>
<p>For a Hadamard row, ask for the subset of positions marked \(+1\). Double that count, then subtract the population total. Selected positions receive coefficient \(2-1=1\); other positions receive \(0-1=-1\).</p>
<p>Let \(y_j\) be the noisy normalized reply for row \(j\)’s positive positions. The first Hadamard row is all positive, so \(y_1\) supplies the total. Keep \(r_1=y_1\), and calculate \(r_j=2y_j-y_1\) for \(j>1\). We used exactly \(n\) subset queries.</p>
<p>The same operation changes the errors. If reply \(j\) has error \(e_j\), then \(\eta_1=e_1\) and</p>
\[\begin{gathered}\eta_j=2e_j-e_1,\\|\eta_j|\le2|e_j|+|e_1|\le3E.\end{gathered}\]
<p>The triangle inequality bounds the transformed error. The signed replies now satisfy</p>
\[\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta.\]
<p>Reusing the total relates the errors across replies. That is allowed: the proof needs only their size bound, not independence.</p>
''', ['T; L p. 8'], ['A shared total converts legal subset counts into signed measurements'], 'Check the two coefficients produced by doubling and subtraction, count the total among the n legal queries, and carry the shared error through the conversion to derive the three-E bound.')

card('invert-the-answers', 'Recover the secret values by one matrix multiplication', r'''<p>Our signed replies satisfy \(\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta\). We proved \(\mathbf H_n^\top\mathbf H_n=n\mathbf I_n\), so multiplying by \(\mathbf H_n^\top\) will cancel the query’s division by \(n\).</p>
<p>Define the estimate</p>
\[\widehat{\boldsymbol s}=\mathbf H_n^\top\boldsymbol r.\]
<p>Substitute the expression for \(\boldsymbol r\) and distribute the multiplication:</p>
\[\begin{aligned}
\widehat{\boldsymbol s}
&=\frac{\mathbf H_n^\top\mathbf H_n\boldsymbol s}{n}
+\mathbf H_n^\top\boldsymbol\eta\\
&=\boldsymbol s+\mathbf H_n^\top\boldsymbol\eta.
\end{aligned}\]
<p><strong>Without errors, this recovers every private bit exactly.</strong> With errors, their full effect is isolated in the second term.</p>
<p>The estimated entries can be fractional or outside \([0,1]\). We will round after bounding their distance from the true bits.</p>
<p>This is an actual efficient computation: each of the \(n\) estimated entries needs a dot product of \(n\) terms. The work is proportional to \(n^2\), a polynomial. We no longer search through \(2^n\) binary guesses.</p>
''', ['T; W7 Q3(b)'], ['The known column products reverse the normalized query map'], 'Use the query denominator to motivate the exact inverse factor, substitute and distribute the equation, and identify both the residual error and the actual dot-product computation cost.')

card('reconstruction-error', 'Bound the error without assuming the noise cancels', r'''<p>The estimate’s error is \(\boldsymbol w=\mathbf H_n^\top\boldsymbol\eta\). We want its squared length, because that will let us count wrong bits after rounding.</p>
<p>Entry \(i\) is \(w_i=\sum_jH_{ji}\eta_j\). Squaring and adding all entries gives</p>
\[\begin{gathered}\|\boldsymbol w\|_2^2\\=\sum_{j,k}\eta_j\eta_k\left(\sum_iH_{ji}H_{ki}\right).\end{gathered}\]
<p>The inner sum is the dot product of rows \(j,k\). Different rows give zero; identical rows give \(n\). Hence all mixed terms disappear:</p>
\[\|\boldsymbol w\|_2^2=n\sum_{j=1}^n\eta_j^2.\]
<p>There are \(n\) transformed errors, each of size at most \(3E\). Each square is at most \(9E^2\), so</p>
\[\|\boldsymbol w\|_2^2\le9n^2E^2.\]
<p>Taking the nonnegative square root gives \(\|\boldsymbol w\|_2\le3nE\).</p>
<p><strong>The cancellation came from the query patterns, not from favorable noise.</strong> The row dot products removed the mixed terms exactly. The result therefore holds even when all errors are biased or depend on one another, as long as each meets its magnitude bound.</p>
''', ['T; W7 Q3(c)'], ['Orthogonal row products remove cross terms even for dependent errors'], 'Expand the error coordinates, identify the row dot products within the pair sum, eliminate unequal-row terms, and count bounded squares before taking the square root.')

card('round-to-bits', 'Every wrong rounded bit costs at least a quarter', r'''<p>Turn the real estimate into bits: output \(\widetilde s_i=1\) when \(\widehat s_i\ge1/2\), and zero otherwise. This chooses the nearer bit, sending an exact tie to one.</p>
<p>How far must an estimate move to make a mistake? A true zero is wrong only if the estimate reaches \(1/2\). A true one is wrong only if the estimate falls below \(1/2\).</p>
<p>Thus <strong>each wrong bit contributes at least \((1/2)^2=1/4\) to the squared error</strong>. If \(b\) bits are wrong,</p>
\[\frac b4\le\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
\le9n^2E^2.\]
<p>Multiply by four, then divide by the number of bits:</p>
\[\frac bn\le36nE^2=36(E\sqrt n)^2.\]
<p>Under \(E=o(1/\sqrt n)\), the product \(E\sqrt n\) tends to zero. The wrong fraction therefore tends to zero too, giving \(o(n)\) mistakes.</p>
<p>For power-of-two sizes, this proves near-total reconstruction using exactly \(n\) subset queries and polynomial computation. It works for every allowed error vector, so the recovery guarantee holds with probability one.</p>
''', ['W7 Q3(d); T'], ['Every incorrect rounded bit accounts for at least one quarter of squared error'], 'Analyze both rounding directions and the tie, count their minimum squared contributions, and explicitly turn the squared-length inequality into a vanishing mistake fraction.')

card('padding-general-sizes', 'Use the construction for any database size', r'''<p>If \(n\) is not a power of two, choose the next power \(N\). Then \(n\le N<2n\). Append \(N-n\) known zeros to create \(\boldsymbol s^{\mathrm{pad}}\). No new private values are introduced.</p>
<p>For each Hadamard row, query only the real patient positions marked positive. The appended zeros contribute nothing. <strong>The curator still divides by the original size \(n\).</strong> Thus</p>
\[\boldsymbol r=\mathbf H_N\boldsymbol s^{\mathrm{pad}}/n+\boldsymbol\eta.\]
<p>Now \(\mathbf H_N^\top\mathbf H_N=N\mathbf I_N\). To cancel the factor \(N/n\), use estimate \((n/N)\mathbf H_N^\top\boldsymbol r\).</p>
<p>Its squared error is bounded by</p>
\[\begin{gathered}(n/N)^2N\|\boldsymbol\eta\|_2^2\\\le(n^2/N)N(3E)^2\\=9n^2E^2.\end{gathered}\]
<p>The first factor \(N\) comes from row orthogonality. The error vector has \(N\) entries of size at most \(3E\).</p>
<p>Discarding the appended coordinates cannot increase error. The same rounding bound therefore holds for the original patients. We used fewer than \(2n\) queries, written \(O(n)\) because a fixed multiple of \(n\) bounds the count. It is not exactly \(n\) for every size.</p>
''', ['T'], ['Known zero padding preserves the original normalized error bound'], 'Explain why padded positions contribute no count, retain the original denominator, derive the compensating n/N factor, and bound the padded error before restricting to real coordinates.')

card('reconstruction-experiment', 'Work through four noisy replies', r'''<p>Let the private bits be \(\boldsymbol s=(1,0,1,0)\). Query everyone, then \(\{1,3\}\), \(\{1,2\}\), and \(\{1,4\}\). Their normalized answers are \((0.5,0.5,0.25,0.25)\).</p>
<p>Start with error pattern \((-E,E,E,E)\) and \(E=0.05\). The replies are then</p>
\[\boldsymbol y=(0.45,0.55,0.30,0.30).\]
<p>Keep the first reply. For every other one, double it and subtract the first:</p>
\[\boldsymbol r=(0.45,0.65,0.15,0.15).\]
<p>The first Hadamard column is all positive. Adding the four entries gives estimate \(1.40\), which rounds to the correct bit, one.</p>
''' + hadamard_lab() + r'''
<p>Compare the error length with \(3nE\). These chosen error patterns illustrate the bound; they do not estimate success rates from random trials.</p>
''', ['T'], ['Legal queries, signed conversion, inversion and rounding form one numerical calculation'], 'Carry a fixed secret vector through all true replies, specified errors and signed conversion; work the first reconstructed coordinate and explain exactly what the interactive comparison measures.')

section('Practical consequences')

card('reconstruction-in-practice', 'Real reconstruction attacks', r'''<p><strong>Reconstruction combines many accurate statistics to recover the records behind them.</strong></p>
<p>In the lecture’s <strong>Aircloak attack</strong>, the query system added more noise when a question used more attributes. Attackers formed roughly random subsets using few attributes. This kept the noise small while supplying many useful constraints.</p>
<p>In <strong>census reconstruction</strong>, overlapping published statistics supply the constraints. A solver searches for individual records consistent with them, much as the three-age example combined a mean and a median.</p>
<p>Some general constraint problems are computationally difficult in the worst case. That does not make a particular published collection difficult to solve.</p>
<p>Compare recovery with what population frequencies alone predict. Recovering a row’s attributes is different from attaching a name to it: naming may require outside information.</p>
''', ['L pp. 6–7, 11–12'], ['A practical reconstruction must obtain informative constraints through the available interface'], 'Connect Aircloak to subset selection and error control, Census to overlapping constraints, and evaluation to baseline guessing and subsequent named-person linkage.')

card('large-noise-counterexample', 'Large noise can still reveal every bit', r'''<p>The reconstruction theorems identify error levels where attacks succeed. <strong>They do not guarantee privacy above those levels.</strong> HW7 Q1(a) gives a counterexample.</p>
<p>Here we switch to unnormalized counts. A singleton query’s true answer is the private bit \(s_i\), not \(s_i/n\). Add noise \(Z=2\) or \(Z=-2\), each with probability \(1/2\), and publish \(s_i+Z\).</p>
<p>The error has size two, larger than either possible true value. Yet the possible answers are:</p>
\[\begin{array}{c|c}
s_i&\text{possible replies}\\\hline
0&\{-2,2\}\\
1&\{-1,3\}
\end{array}\]
<p>The two sets do not overlap. An even reply reveals zero; an odd reply reveals one. One query per patient recovers all \(n\) bits exactly.</p>
<p>The problem is the pattern of possible answers, not just how far they lie from the truth.</p>
<p>Differential privacy will compare answer probabilities when one person’s record changes. It constrains the releasing <em>algorithm</em>, whereas \(k\)-anonymity describes a released <em>table</em>. This also answers HW7 Q1(c).</p>
''', ['W7 Q1(a,c)'], ['Disjoint reply possibilities can reveal a bit despite large added noise'], 'State the unnormalized singleton setting, enumerate both conditional output sets, derive the parity decoder, and explain why a reconstruction lower bound is not a sufficient privacy condition.')

card('individual-privacy', 'Protecting each person', r'''<p>In <strong>HW7 Q1(d)</strong>, every query returns the first patient’s bit \(s_1\). <strong>That patient loses all privacy, although near-total reconstruction is impossible.</strong></p>
<p>To prove the second claim, compare two databases with the same first bit and opposite bits everywhere else. Every reply is identical, so an attacker must use the same probabilities for its guesses on both databases.</p>
<p>For any fixed guess, each of the \(n-1\) differing positions is wrong in exactly one database. Therefore its two mistake counts sum to at least \(n-1\). A wrong guess at the shared first position only adds more mistakes.</p>
<p>No guess can consequently have fewer than \((n-1)/2\) mistakes on both databases. An \(o(n)\) error target eventually falls below this threshold, so the guesses that succeed on the two databases are disjoint.</p>
<p>Under their common guess distribution, these two success probabilities sum to at most one. At least one database has success probability at most \(1/2\). That rules out success approaching one for every database.</p>
<p>A privacy definition should therefore protect each person, rather than merely prevent recovery of almost the whole population.</p>
''', ['W7 Q1(d)'], ['A mechanism can expose one private bit without enabling near-total recovery'], 'Use indistinguishable first-bit releases from opposite remaining databases, prove the combined-error lower bound, then use disjoint accurate-guess sets to rule out the required every-database success probability.')
