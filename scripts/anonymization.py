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

card('released-answer', 'What the answer reveals', r'''
<p>A hospital wants researchers to study its patients without exposing each diagnosis. The hospital is the <strong>curator</strong>, trusted to hold the original records; the researchers receiving its statistics are <strong>analysts</strong>. The difficulty is deciding what the hospital can safely tell them.</p>
<p>Suppose the hospital publishes that seven patients have a particular diagnosis. The researcher knows that exactly six of the patients other than Alice have it. Subtracting those six from the published seven reveals that Alice has the diagnosis. If \(c\) is the published count and \(r\) is the known contribution from everyone except Alice, then Alice's contribution is</p>
\[c-r=7-6=1.\]
<p>The value \(1\) means that Alice is counted among the diagnosed patients. Nothing about the hidden computation needs to be exposed for this deduction to work.</p>
<p>The salary question in HW7 Q1(b) has the same difficulty. Friends agree to compute who earns the least, so that person's identity is the intended answer. Even a perfectly secure calculation must reveal it. We therefore need to ask what each answer reveals together with facts the recipient already knows.</p>
''', ['L pp. 1–2; W7 Q1(b)'], ['An intended answer can disclose an individual fact'], 'The hospital count and the known other-patient contribution determine Alice by subtraction. The actual homework minimum-salary identity is itself the specified output, so protecting the computation cannot remove it.')

card('pseudonyms-and-linking', 'Linking a nameless record', r'''
<p>The hospital might replace each name with a randomly assigned label, called a <strong>pseudonym</strong>. A researcher can connect records with the same label without knowing whose label it is. The remaining attributes may reveal the name.</p>
<p>Suppose the researcher knows Alice's age and postcode and knows she appears in the table. If only one row has both values, its diagnosis must be hers. This is a <strong>linking attack</strong>: outside information connects a person to released records. The lecture's examples similarly use an observed taxi journey or public movie ratings to identify further records.</p>
<p>Calculating labels from the identifiers can expose them another way. A <strong>hash function</strong> produces a fixed-length output, always returning the same result for the same input. If the identifier belongs to a short known list, the attacker can hash each candidate and compare it with the released label. A unique match within that list identifies the original. Randomly assigned labels prevent this guessing procedure, but do not prevent linking through age and postcode.</p>
''', ['L pp. 2–4'], ['Outside knowledge can link a replacement label to its owner'], 'Follow the released patient record through a unique attribute match, then explain the distinct dictionary-hashing route by calculating and comparing candidate labels.')

card('k-anonymity', 'Make identifying patterns repeat', r'''
<p>The linking attack succeeds because only one row fits Alice. The hospital can prevent that inference by making several rows share their released identifying information. These matching columns, such as age and postcode, are called <strong>quasi-identifiers</strong>.</p>
''' + statement(r'Definition 1 · \(k\)-anonymity', r'''<p>For an integer \(k\ge1\), a table is \(k\)-anonymous when every row has at least \(k-1\) other rows with the same values on all specified quasi-identifiers.</p>''') + r'''
<p>With age as the only quasi-identifier, replacing ages \(21,23,41,43\) by decades creates two pairs. Replacing exact values by ranges is <strong>generalization</strong>; hiding the values is <strong>suppression</strong>.</p>
''' + groups_lab() + r'''
<p>Exact ages give \(k=1\), decades give \(k=2\), and hidden ages give \(k=4\). The smallest group determines the guarantee for every row, without saying those rows are equally likely to belong to Alice.</p>
''', ['L pp. 4–5; W7 Q1(c)'], ['The released quasi-identifiers must match in groups of at least k'], 'Motivate the row-count condition through the preceding unique-match attack; the four ages show how generalization and suppression change its minimum group size without implying equal identity probabilities.', ['def-k-anonymity'])

card('attribute-disclosure', 'Discovering a diagnosis without a name', r'''
<p>Return to the two patients whose released ages are in their forties. Both rows say cancer. If the observer knows that Alice belongs to this pair, uncertainty about her exact row makes no difference: either choice gives the same diagnosis. This is called a <strong>homogeneity attack</strong>, because the sensitive value is identical throughout the matching group. The identifying columns repeat, as \(k\)-anonymity requires, but every possible row gives the same sensitive answer.</p>
<p>Suppose instead that Alice belongs to the other pair, containing flu and a heart condition. Either diagnosis initially fits her released information. If the observer independently learns that Alice does not have flu, the heart condition becomes the only remaining possibility. This is a <strong>background-knowledge attack</strong>: information acquired elsewhere eliminates a row that the released columns alone could not eliminate.</p>
<p>That exclusion needs reliable evidence. Knowing that Alice was vaccinated against flu would not establish that flu is impossible. The inference depends on the actual information available to the observer, including other tables the hospital may have released.</p>
''', ['L p. 5'], ['Several possible identities may still imply one sensitive value'], 'Develop the diagnosis inference for a homogeneous pair, then vary only the outside knowledge in the heterogeneous pair; require genuine exclusion rather than the lecture vaccination shortcut.')

card('release-intersection', 'Combine two releases', r'''
<p>Suppose the hospital publishes two differently generalized tables containing Alice's same, unchanged diagnosis. Her known attributes place her in a pair in each table. The first pair contains flu and a heart condition; the second contains flu and a virus. Looking at either pair alone leaves a choice, but Alice's diagnosis must satisfy both pieces of information.</p>
<p>We can record the possibilities as <strong>sets</strong>, collections in which each possible value appears once. Calling the first collection \(A\) and the second \(B\), we have</p>
\[\begin{gathered}
A=\{\text{flu},\text{heart}\},\\
B=\{\text{flu},\text{virus}\}.
\end{gathered}\]
<p>The values that occur in both collections form their <strong>intersection</strong>, written \(A\cap B\). Here only flu remains:</p>
\[A\cap B=\{\text{flu}\}.\]
<p>This <strong>composition attack</strong> combines two releases that each satisfy \(2\)-anonymity. It does not need to discover which row in one table corresponds to which row in the other. It does need Alice to be present in both tables, her matching groups to be correctly identified, and both tables to describe the same diagnosis. If her diagnosis changed, the two lists would no longer constrain one common fact.</p>
''', ['L p. 5'], ['The same private fact must satisfy the constraints from both releases'], 'Use one unchanged diagnosis to justify intersecting the two explicitly displayed candidate sets; explain both the resulting singleton and the assumptions that make the intersection legitimate.')

card('algorithm-aware-release', 'Why range endpoints matter', r'''
<p>The observer can also learn from why an anonymization algorithm chose a particular range. Suppose the hospital groups exactly two patients and replaces both ages by the <em>smallest</em> interval containing them. For ages \(a\le b\), this is \([a,b]\), meaning all ages from \(a\) through \(b\), including the endpoints.</p>
<p>If both released rows display \([21,23]\), the youngest original age must be \(21\). Otherwise the algorithm could have raised the lower endpoint and used a smaller interval. The same reasoning forces the oldest age to be \(23\). Because the group contains only two people, these are their two exact ages; knowing that one person is \(21\) reveals that the other is \(23\).</p>
<p>The rows still match on their released ages, as \(2\)-anonymity requires. The extra deduction comes from the algorithm's promise to choose the smallest possible range. Using that promise to recover more precise original values is an example of a <strong>downcoding attack</strong>.</p>
<p>With fixed decades, the interval \([20,29]\) could describe patients aged \(21\) and \(23\), without either endpoint occurring in the data. The exact-age deduction therefore depends on the promise to select the smallest range.</p>
''', ['L pp. 5–6; T'], ['A minimal interval exposes endpoints that fixed ranges need not expose'], 'Prove each endpoint using the contradiction with a smaller covering interval, then use the two-person group size to identify both exact ages; delimit the conclusion by changing the algorithm to fixed decades.')

section('Matching profiles')

card('partial-profiles', 'Match the known transactions', r'''
<p>HW7 Q2 releases transaction histories with names removed. To identify a customer, the attacker compares known transactions with each released row. A row remains possible only if every observed position agrees.</p>
<p>Writing a history as \(\boldsymbol r=(r_1,\ldots,r_m)\) keeps its \(m\) positions in order. Such an ordered list is a <strong>vector</strong>, and an individual position is a <strong>coordinate</strong>. The example below uses zero-or-one entries. Its target is \(\boldsymbol r_1\), and \(k\) counts known positions rather than an anonymity-group size.</p>
''' + profile_lab() + r'''
<p>The first two entries leave rows \(1\) and \(2\) possible; the third entry separates them. Here the control reveals positions from left to right. The homework instead selects \(k\) distinct positions uniformly at random, so all sets of that size have equal chances. We will calculate how likely those observations are to eliminate a competing row.</p>
''', ['W7 Q2; T'], ['A released profile remains possible exactly when all observed entries agree'], 'Introduce vector positions through the transaction comparison, show the competing rows in the prefix lab, and explicitly distinguish the lab selection from the uniform distinct-position sampling analyzed next.')

card('sampling-without-replacement', 'A competing profile survives', r'''
<p>The competing row agrees in \(a\) of \(m\) positions. A uniformly chosen position agrees with probability \(a/m\), because \(a\) of the \(m\) equally likely choices work. After an agreement, only \(a-1\) agreeing positions remain among \(m-1\). This next probability, \((a-1)/(m-1)\), is <strong>conditional</strong> on the first observation agreeing.</p>
<p>For \(1\le k\le m\) distinct observations, each agreement keeps a fraction of the sequences still possible. Surviving every choice therefore requires multiplying these successive fractions:</p>
\[\Pr[\text{all agree}]
=\prod_{j=0}^{k-1}\frac{a-j}{m-j}.\]
<p>Here \(\Pr\) denotes probability, and \(\prod\) multiplies the factors indexed by \(j\). Equivalently, the chance is \(\binom ak/\binom mk\), counting agreeing sets of \(k\) positions among all possible sets. It is zero if \(k>a\).</p>
<p>Otherwise each factor satisfies \((a-j)/(m-j)\le a/m\): cross-multiplication reduces to \(aj\le mj\), which holds because \(a\le m\). Therefore</p>
\[\Pr[\text{all agree}]\le(a/m)^k.\]
<p>HW7 Q2(a) uses disagreement fraction \(\alpha\), so \(a/m=1-\alpha\). For \(m=5,a=3,k=2\), the exact chance \((3/5)(2/4)=0.3\) is below the bound \((3/5)^2=0.36\).</p>
''', ['W7 Q2(a)'], ['Distinct observations progressively remove agreeing positions'], 'Derive the exact without-replacement product and equivalent set-count ratio, justify the upper bound by cross-multiplication, and substitute the homework disagreement fraction with a strict finite example.')

card('linking-probability', 'Finding a sufficiently similar row', r'''
<p>HW7 Q2(b) asks for a row agreeing with the target on at least a fraction \(1-\alpha\), where \(0<\alpha<1\). To obtain this, we need to eliminate rows differing on more than \(\alpha m\) positions. Call these rows <strong>far</strong>. Each survives with probability at most \((1-\alpha)^k\), by the preceding calculation.</p>
<p>Among \(n\) released rows, the chance that any far row survives is at most</p>
\[\begin{gathered}\Pr[\text{some far row survives}]\\
\le n(1-\alpha)^k.\end{gathered}\]
<p>This uses the <strong>union bound</strong>: adding the individual failure probabilities may count overlapping failures twice, but can never miss one. To make the bound smaller than \(\alpha\), we need \((1-\alpha)^k<\alpha/n\).</p>
<p>We can solve this using the natural logarithm \(\ln x\), the exponent on \(e\approx2.718\) giving \(x>0\). It increases with \(x\) and satisfies \(\ln(x^k)=k\ln x\), so</p>
\[\begin{gathered}
k\ln(1-\alpha)<\ln(\alpha/n),\\
k>\frac{\ln(\alpha/n)}{\ln(1-\alpha)}.
\end{gathered}\]
<p>Dividing reverses the inequality because \(\ln(1-\alpha)<0\). If an integer \(k\le m\) satisfies this threshold, return any matching row. The target ensures that a match exists. Except with probability \(\alpha\), every match is close enough, so uniqueness is unnecessary for this question.</p>
''', ['W7 Q2(b)'], ['Eliminating all far candidates guarantees approximate recovery'], 'Use the exact homework approximate target, union-bound the far rows, explain the logarithmic transformation and negative division, and show why any surviving row works without uniqueness.')

card('sparse-profile-linking', 'From similarity to exact identity', r'''
<p>The preceding procedure can return a close alternative. For exact identification, HW7 Q2(c) assumes that at most a fraction \(\beta\) of rows have another row agreeing on at least a fraction \(1-\alpha\) of positions. This is an <strong>\((\alpha,\beta)\)-sparse</strong> database, with \(0\le\beta\le1\). Sparsity here concerns close alternatives, not nonzero entries.</p>
<p>A uniformly chosen target has a close alternative with probability at most \(\beta\). Otherwise every competing row is far, so eliminating all far rows identifies the target exactly. The preceding calculation guarantees this elimination except with probability \(\alpha\).</p>
<p>Exact recovery can therefore fail because the target has a close competitor or because the observations let a far competitor survive. The union bound adds these failure probabilities, without requiring independence:</p>
\[\begin{gathered}\Pr[\text{exact recovery}]\\
\ge1-\beta-\alpha.\end{gathered}\]
<p>Whenever neither failure occurs, any matching row returned by the procedure is the target itself.</p>
''', ['W7 Q2(c)'], ['Separation between rows upgrades approximate matching to exact identity'], 'Describe both possible failures in the same matching procedure, justify the exceptional-target probability using uniform selection, and combine it with far-row failure without assuming independence.')

section('Aggregate constraints')

card('aggregate-constraints', 'Statistics constrain hidden ages', r'''
<p>The hospital might avoid releasing rows and publish only group statistics. Yet several answers can still restrict which records are possible. In the lecture's example, three hidden ages have mean \(44\) and median \(30\).</p>
<p>We order the hidden ages as \(A\le B\le C\). The mean adds all three and divides by three; the median selects the middle age in that order. The published statistics therefore require</p>
\[\frac{A+B+C}{3}=44,\qquad B=30.\]
<p>The first equation fixes the total at \(132\). Removing the known middle age leaves \(A+C=102\), so choosing \(A\) forces \(C=102-A\). The control varies that remaining choice.</p>
''' + ages_lab() + r'''
<p>For integer ages between \(0\) and \(125\), the youngest can range from \(0\) through \(30\). Each choice gives a valid oldest age from \(72\) to \(102\), leaving \(31\) possible triples. The middle age is already known exactly; more overlapping statistics can narrow the remaining choices.</p>
''', ['L pp. 6–7; T'], ['Each aggregate answer imposes an equation on the underlying records'], 'Translate mean and median into equations, derive the forced oldest age, and enumerate all 31 admissible youngest ages under the stated age domain; distinguish restriction from unique recovery.')

card('differencing', 'Isolate one person by subtraction', r'''
<p>Overlaps can be especially revealing when two groups differ by one person. Suppose \(S\) is a set of patients and \(i\) is one of them. Write \(s_j=1\) when patient \(j\) has the diagnosis and \(s_j=0\) otherwise. This zero-or-one value is their private <strong>bit</strong>.</p>
<p>The diagnosed count in \(S\) adds its members' bits. The notation \(\sum_{j\in S}\) means to add one term for every index \(j\) belonging to \(S\). Separating patient \(i\)'s contribution gives</p>
\[\begin{gathered}\sum_{j\in S}s_j\\
=s_i+\sum_{j\in S\setminus\{i\}}s_j.\end{gathered}\]
<p>Here \(S\setminus\{i\}\) is the same group with patient \(i\) removed. If the hospital publishes both counts, subtracting the smaller group's count cancels everyone else's contribution. Counts of \(17\) and \(16\), for example, reveal \(s_i=1\). This <strong>differencing attack</strong> exposes one person even though neither question directly asks about a single person.</p>
<p>If errors \(e_1\) and \(e_2\) are added to the counts, subtraction instead gives \(s_i+e_1-e_2\). Whether the bit remains recognizable depends on those errors. We will specify their permitted size before studying recovery from many answers.</p>
''', ['L pp. 6–9; T'], ['The difference of two overlapping counts contains the unmatched contribution'], 'Introduce diagnosis bits through the count, explain the sum and set-difference notation at the subtraction step, and carry both signed errors into the noisy result.')

card('query-model', 'Questions select private bits', r'''
<p>To analyze these attacks, the lecture represents patient \(i\)'s record by public attributes \(\boldsymbol z_i\) and a private bit \(s_i\). The \(n\) public records are distinct and known to the attacker. A question chooses patients by applying a <strong>predicate</strong> \(\phi\), a test returning \(1\) for a selected patient and \(0\) for an excluded one.</p>
<p>Multiplying by this test removes excluded patients from the sum. For database \(D\), the lecture's answer is</p>
\[f_\phi(D)=\frac1n\sum_{i=1}^{n}\phi(\boldsymbol z_i)s_i.\]
<p>The answer is <strong>normalized</strong>: division by \(n\) expresses the count as a fraction of the entire database. It does not divide by the number selected. If \(n=4\), selecting two patients with bits \(1\) and \(0\) therefore gives \(1/4\), not \(1/2\).</p>
<p>Because the public records are already fixed, we can store the test results as \(v_i=\phi(\boldsymbol z_i)\). Collecting them into \(\boldsymbol v\), and the secrets into \(\boldsymbol s\), lets us write the same question as</p>
\[f_{\boldsymbol v}(\boldsymbol s)
=\frac{\boldsymbol v\cdot\boldsymbol s}{n}.\]
<p>The <strong>dot product</strong> \(\boldsymbol v\cdot\boldsymbol s\) means multiplying matching entries and adding, exactly as in the previous sum. The attacks assume that any predicate on the known records is permitted, so every subset is available. That access is an assumption about the interface.</p>
''', ['L pp. 8–9; W7 Q3(a)'], ['Predicates produce zero-or-one coefficients in a normalized count'], 'Start with the exact source predicate query, interpret its coefficients and denominator on a concrete two-patient selection, then introduce vector shorthand without changing the model.')

card('bounded-error', 'Uncertainty in an inaccurate reply', r'''
<p>The curator may perturb a true answer before releasing it. For selection \(\boldsymbol v\), write the reply as \(y_{\boldsymbol v}=f_{\boldsymbol v}(\boldsymbol s)+e_{\boldsymbol v}\); this is the lecture's \(\operatorname{Ans}(\phi)\). We assume \(|e_{\boldsymbol v}|\le E\), where \(E\ge0\). Absolute value measures distance from zero, so the reply can fall up to \(E\) above or below the true answer.</p>
<p>Consider a query selecting just one patient. A private bit of \(0\) permits replies in \([-E,E]\), whereas a bit of \(1\) permits replies in \([1/n-E,1/n+E]\). These intervals are separate if the highest possible reply for zero is below the lowest possible reply for one:</p>
\[\begin{gathered}
E<1/n-E,\\
2E<1/n,\\ E<1/(2n).
\end{gathered}\]
<p>At that error level, the attacker can identify the bit by seeing which interval contains the reply. Adding a sufficiently small perturbation therefore leaves exact recovery possible.</p>
<p>Our later attacks tolerate larger errors, while assuming nothing about how they are produced. The errors can be fixed, favor one direction, or depend on one another. Only their magnitudes are bounded. Because answers are fractions, multiplying a reply by \(n\) gives count error at most \(nE\); that conversion will matter when we analyze reconstruction.</p>
''', ['L p. 9; W7 Q3(a)'], ['Small bounded error leaves the two singleton-answer intervals disjoint'], 'Compare the interval endpoints, perform the inequality rearrangement, and distinguish normalized from count errors while preserving fully arbitrary error dependence.')

card('blatant-nonprivacy', 'Recovering almost everyone', r'''
<p>An attacker may recover most bits without finding every one. To describe this failure precisely, we compare the true vector \(\boldsymbol s\) with its guessed vector \(\widetilde{\boldsymbol s}\). Both are <strong>binary vectors</strong>, containing only bits. Their <strong>Hamming distance</strong> counts positions where those bits disagree. The lecture calls a mechanism blatantly non-private when this count becomes negligible compared with the database size.</p>
''' + statement('Definition 2 · Blatant non-privacy', r'''<p>For every database of size \(n\), an attacker can produce a binary guess with only \(o(n)\) wrong positions, with probability \(1-o(1)\).</p>''') + r'''
<p>The expression \(b_n=o(n)\) means \(b_n/n\to0\): the wrong fraction approaches zero as \(n\) grows. For example, \(b_n=\sqrt n\) qualifies because its fraction is \(1/\sqrt n\). A fixed \(1\%\) error rate does not qualify, since its fraction stays \(0.01\).</p>
<p>The second requirement concerns the probability that the reconstruction succeeds. Its failure probability must also approach zero; any randomness belongs to the curator or attacker. An algorithm that merely succeeds on a few favored databases does not meet the definition, because the guarantee must hold for every database.</p>

''', ['L p. 9; W7 Q1'], ['Near-total reconstruction requires both shrinking mistake fraction and shrinking failure probability'], 'Explain the two limits separately through the actual recovery task, supply contrasting error-rate examples, and retain every-database and randomness quantifiers.', ['def-blatant'])

card('all-subset-attack', 'Find a compatible database', r'''
<p>Imagine that the attacker asks about every subset. Each of the \(n\) people can be included or excluded, giving \(2^n\) questions. A guessed database can then be checked against every reply: would each predicted answer lie within the curator's allowed error?</p>
''' + statement('Theorem 1 · All-subsets reconstruction', r'''<p>After obtaining all \(2^n\) subset answers with normalized error at most \(E\), an attacker can output a binary vector differing from the truth in at most \(4En\) positions.</p>''') + r'''
<p>The attacker tries binary guesses \(\widetilde{\boldsymbol s}\) until one satisfies</p>
\[\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})
-y_{\boldsymbol v}\right|\le E\]
<p>for every selection \(\boldsymbol v\). A guess meeting all these constraints is called <strong>feasible</strong>. The true database is feasible by the error assumption, so this finite search always finds an answer.</p>
<p>The interesting part is why a different feasible answer cannot be far away. Extra ones in the guess increase the count on the subset containing those mistakes; missing ones decrease another subset's count. Since both subsets were among the questions, neither discrepancy can be arbitrarily large. We will use this observation to calculate the bound, without assuming the attacker knows where its mistakes are.</p>
''', ['L pp. 9–10'], ['A feasible binary guess exists and is constrained by every subset'], 'Motivate consistency checking from the answers, establish existence via the true vector, and identify the two sorts of discrepancies whose separating queries prove the theorem.', ['thm-all-subsets'])

card('four-en-proof', 'Separate both kinds of mistake', r'''
<p>A feasible guess and the true database each predict an answer within \(E\) of the same reply. Their predictions can therefore be separated by at most \(2E\). This is the <strong>triangle inequality</strong>: going through the common reply gives an upper bound on the direct distance.</p>
\[\begin{gathered}
\left|f_{\boldsymbol v}(\widetilde{\boldsymbol s})
-f_{\boldsymbol v}(\boldsymbol s)\right|\\
\le E+E=2E.
\end{gathered}\]
<p>Following the lecture, call the positions with true bit \(0\) and guessed bit \(1\) the set \(S_0\). If there are \(u\) of them, selecting exactly this set gives true answer \(0\) and guessed answer \(u/n\). The distance bound forces \(u/n\le2E\), so \(u\le2En\).</p>
<p>The remaining mistakes form \(S_1\): their true bits are \(1\), but the guess says \(0\). If their number is \(d\), the query for \(S_1\) gives answers \(d/n\) and \(0\), forcing \(d\le2En\). Every mistaken position falls into one of these two sets, so</p>
\[\begin{gathered}u+d\le2En+2En\\=4En.\end{gathered}\]
<p>These sets help us analyze the returned guess; the attacker did not need to find them in advance because it asked every subset. If the permitted error \(E\) approaches zero with \(n\), the wrong fraction is at most \(4E\), which also approaches zero. Recovery is then guaranteed for every permitted sequence of replies.</p>
''', ['L p. 10'], ['Two separating subsets bound both directions of error'], 'Explain the shared-reply triangle inequality, derive the upward and downward counts using the source S0/S1 sets, and add their disjoint contributions to get the 4En bound.')

card('reconstruction-budget', 'When wrong guesses remain possible', r'''
<p>For \(n=8\) and \(E=1/8\), a guess has \(u\) extra ones and \(d\) missing ones. Selecting these types separately gives answer gaps \(u/8\) and \(d/8\). Mixing them causes cancellation, so the largest gap is \(\max(u,d)/8\), using the larger of \(u,d\).</p>
<p>A reply can lie within \(E\) of both answers exactly when their gap is at most \(2E=1/4\). The triangle inequality proved necessity; for sufficiency, use their midpoint, which lies within half the gap of each answer. This supplies a common <strong>transcript</strong>, meaning the list of replies to all queries.</p>
''' + witness_lab() + r'''
<p>Two mistakes of each type allow common replies despite four wrong bits. We therefore needed to bound both directions.</p>
<p>At the lecture's \(E=1/401\), the wrong fraction is at most \(4/401\), leaving \(397/401\approx99.0025\%\) correct. Although substantial, a fixed recovery percentage does not meet the definition requiring the wrong fraction to vanish.</p>
''', ['L p. 10; T'], ['The midpoint supplies a common reply precisely within the two-error distance limit'], 'Calculate the largest subset discrepancy from the two error directions, prove midpoint sufficiency, and interpret the theorem percentage without confusing a constant fraction with a vanishing one.')

section('Random queries')

card('linear-query-theorem', 'Reconstruct with fewer questions', r'''
<p>Asking about every subset eventually becomes impractical: adding one person doubles the \(2^n\) questions. The lecture's second theorem shows that reconstruction does not depend on obtaining all of them. A much shorter list can suffice when the answers are accurate enough.</p>
''' + statement('Theorem 2 · Linear-query reconstruction', r'''<p>If an attacker can ask \(n\) counting queries and each normalized answer has error at most \(E=o(1/\sqrt n)\), the curator is blatantly non-private.</p>''') + r'''
<p>The condition means \(E\sqrt n\to0\). For example, \(E=1/n\) satisfies it, whereas \(E=1/\sqrt n\) leaves the product equal to one. The error must shrink faster than the scale \(1/\sqrt n\).</p>
<p>We will show why \(n\) independently chosen random subsets eliminate all distant binary guesses with high probability. Finding a surviving guess may still require trying \(2^n\) possibilities, so reducing the questions does not yet make reconstruction fast. After proving why these questions suffice, we will address the computation.</p>
''', ['L pp. 10–11'], ['Few random queries can suffice even when candidate search remains expensive'], 'Explain the error scale through two examples, then distinguish the number of questions from the number of candidate guesses that must be examined.', ['thm-linear'])

card('random-query-counting', 'Test many disagreements together', r'''
<p>Suppose a fixed guess differs from the truth in \(h\) positions. To test it, the attacker selects each patient with probability \(1/2\), independently of the other selections. Independence here means that knowing everyone else's selection does not change a patient's chance of being selected.</p>
<p>With selection bits \(v_i\), the difference between the guessed and true counts is</p>
\[X=\sum_{i=1}^{n}v_i(\widetilde s_i-s_i).\]
<p>Positions where the two databases agree contribute zero. An extra guessed one contributes \(v_i\); a missing one contributes \(-v_i\). We can rewrite the latter as \((1-v_i)-1\). Since \(1-v_i\) is again equally likely to be zero or one, the count difference becomes</p>
\[X=U_1+\cdots+U_h-d,\]
<p>where the \(U_j\) are independent, equally likely zero-or-one values, and \(d\) counts the missing ones. Thus every disagreement supplies one random bit, followed by a fixed subtraction.</p>
<p>The sum has a <strong>binomial distribution</strong>: obtaining \(r\) ones has probability \(\binom hr/2^h\). The numerator counts the choices of their positions among all \(2^h\) equally likely patterns. These probabilities tell us how often the two counts remain too close to distinguish.</p>
''', ['L pp. 10–11; T'], ['A fixed candidate difference is a shifted sum of independent fair bits'], 'Start with testing a wrong database, isolate disagreements in the query sum, complement each negative contribution, and count the resulting sum probabilities without an unexplained probability primer.')

card('random-query-separation', 'When one question misses the mistakes', r'''
<p>A query can fail to separate the two databases if its random count difference \(X\) lands near zero. We need to bound the probability of that short interval. A supplied binomial bound provides a fixed constant \(K\ge1\) such that a sum of \(h\ge1\) independent bits, each equally likely zero or one, has probability at most \(K/\sqrt h\) of equaling any particular number.</p>
<p>Subtracting the fixed value \(d\) only moves the possible sums; it does not change their probabilities. The same bound therefore applies to each possible value of \(X\). To fit a common reply within error \(E\), the normalized answer difference must be at most \(2E\), requiring</p>
\[|X|\le2En.\]
<p>The interval from \(-2En\) to \(2En\) contains at most \(4En+1\) integers. Adding the bound for each of those possible outcomes gives</p>
\[\begin{gathered}\Pr[\text{candidate can pass}]\\
\le\frac{K(4En+1)}{\sqrt h}.\end{gathered}\]
<p>This is called <strong>anti-concentration</strong> because it limits how much probability can fit inside a short interval. A guess with many wrong bits is unlikely to survive this test. To prove recovery, however, we must also control the possibility that some other wrong guess survives all our questions.</p>
''', ['L pp. 10–11; T'], ['The compatibility interval contains few possible count differences'], 'State the binomial mass bound as supplied, explain why the shift preserves it, count the interval integers, and sum their probabilities before motivating simultaneous rejection.')

card('all-candidates-at-once', 'Reject every distant guess', r'''
<p>For reconstruction, the tolerated mistake fraction must itself tend to zero. A convenient choice is</p>
\[\rho_n=K(4E\sqrt n+1/\sqrt n),\]
<p>which approaches zero under \(E\sqrt n\to0\). We will call a guess far when its mistake count satisfies \(h\ge\rho_n n\). Substituting this lower bound into the one-query failure bound gives</p>
\[\begin{gathered}
\frac{K(4En+1)}{\sqrt h}\\
\le\frac{K(4En+1)}{\sqrt{\rho_n n}}
=\sqrt{\rho_n}.
\end{gathered}\]
<p>The equality follows because the numerator is \(\rho_n\sqrt n\). This is why the particular expression for \(\rho_n\) is useful.</p>
<p>Independent queries give independent count differences for a fixed far guess. Passing all \(n\) requires every difference to lie in the allowed interval, with probability at most \((\sqrt{\rho_n})^n\). The union bound over at most \(2^n\) binary guesses gives</p>
\[\begin{gathered}
\Pr[\text{some far guess survives}]\\
\le2^n(\sqrt{\rho_n})^n=(2\sqrt{\rho_n})^n.
\end{gathered}\]
<p>Eventually \(\rho_n<1/16\), so the bound is at most \(2^{-n}\to0\). Since the truth always fits, a feasible guess exists; with probability approaching one, every such guess has fewer than \(\rho_n n=o(n)\) mistakes. No independence of the reply errors was assumed.</p>
''', ['L pp. 10–11; T'], ['Independent tests and a finite union bound exclude every far binary guess'], 'Choose and interpret a vanishing error fraction, explain the algebraic cancellation in the single-candidate bound, then use query independence followed by a union over all candidates to establish both required limits.')

card('original-linear-program', 'Search among real-valued guesses', r'''
<p>The preceding proof leaves a computational obstacle: checking up to \(2^n\) binary guesses. Dinur and Nissim approach it by allowing a guessed coordinate \(x_i\) to take any real value between \(0\) and \(1\). A noisy reply still restricts what these guesses may predict:</p>
\[\begin{gathered}
f_{\boldsymbol v}(\boldsymbol x)\le y_{\boldsymbol v}+E,\\
f_{\boldsymbol v}(\boldsymbol x)\ge y_{\boldsymbol v}-E.
\end{gathered}\]
<p>These bounds are <strong>linear inequalities</strong>: unknowns occur in weighted sums, without multiplication between unknowns. Together with \(0\le x_i\le1\), they can be handled by <strong>linear programming</strong>, which finds real values satisfying linear inequalities while minimizing a weighted sum. We can use a constant objective because any feasible solution suffices.</p>
<p>The true database is feasible. The original paper proves recovery by rounding with \(n(\log n)^2\) random queries. Here \(\log\) is a fixed-base logarithm, and the guarantee covers fractional feasible solutions. We use that theorem as a supplied result; the earlier union bound covered only binary guesses.</p>
<p>The homework's alternative chooses values whose predictions have the smallest total squared mismatch. We now develop that calculation.</p>
''', ['DN Theorem 3; L pp. 10–11'], ['Fractional feasible guesses form a linear-programming problem'], 'Motivate real variables by binary-search cost, derive both consistency inequalities, explain what linear programming solves, and locate precisely the additional theorem needed for fractional solutions.')

section('Matrix reconstruction')

card('linear-system', 'Fit all the noisy answers', r'''
<p>To fit \(m\) replies about \(n\) private values, we store their selections in a rectangular table, or <strong>matrix</strong>. Its rows represent queries and its columns represent records. In this matrix \(\mathbf B\), entry \(B_{ji}\) is \(1\) if query \(j\) selects record \(i\), and \(0\) otherwise.</p>
<p>The released answers divide counts by \(n\), so their coefficients form \(\mathbf A=\mathbf B/n\). With error \(e_j\), reply \(j\) satisfies</p>
\[y_j=\sum_{i=1}^{n}A_{ji}s_i+e_j.\]
<p>For example, the row \((1/3,0,1/3)\) and secrets \((1,1,0)\) give \(y_j=1/3+e_j\). <strong>Matrix–vector multiplication</strong> performs this dot product for every row. Collecting all replies and errors into vectors therefore gives</p>
\[\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e.\]
<p>The <strong>least-squares</strong> alternative allows any real \(x_i\), dropping the earlier \([0,1]\) restriction. We will round later; for now, the predictions \(\mathbf A\boldsymbol x\) should minimize squared mismatch. For any vector \(\boldsymbol u\), its <strong>Euclidean length</strong> is</p>
\[\|\boldsymbol u\|_2=\sqrt{\sum_j u_j^2},\]
<p>The objective is \(\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2\). Squaring prevents signed cancellation and preserves the order of nonnegative lengths, so minimizing either gives the same answer.</p>
''', ['W7 Q3(a); T'], ['Noisy queries form a matrix equation whose residual can be minimized'], 'Build the coefficient table from queries and explain one row calculation. Explicitly drop the preceding fractional box constraints for unconstrained least squares, then define Euclidean length to express the squared prediction-error objective.')

card('multiply-matrices', 'Combine and reverse matrix operations', r'''
<p>To combine two matrix operations, suppose \(\mathbf C\) acts before \(\mathbf M\). Input \(x_j\) contributes \(C_{\ell j}x_j\) at intermediate position \(\ell\), and hence \(M_{i\ell}C_{\ell j}x_j\) at output \(i\). Adding over \(\ell\) gives the combined coefficient</p>
\[(\mathbf M\mathbf C)_{ij}
=\sum_\ell M_{i\ell}C_{\ell j}.\]
<p>This is the row–column multiplication rule: multiply matching entries from row \(i\) of \(\mathbf M\) and column \(j\) of \(\mathbf C\), then add. It gives \(\mathbf M(\mathbf C\boldsymbol x)=(\mathbf M\mathbf C)\boldsymbol x\), with the rightmost operation acting first. An \(m\)-by-\(k\) table times a \(k\)-by-\(n\) table consequently gives an \(m\)-by-\(n\) table.</p>
<p>We will also need to compare a matrix's columns with each other. Its <strong>transpose</strong>, \(\mathbf M^\top\), makes each original column a row:</p>
\[\begin{gathered}\mathbf M=\begin{pmatrix}1&2\\0&1\end{pmatrix},\\
\mathbf M^\top=\begin{pmatrix}1&0\\2&1\end{pmatrix}.\end{gathered}\]
<p>Thus entry \((1,2)\) of \(\mathbf M^\top\mathbf M\) is the columns' dot product \(1\cdot2+0\cdot1=2\). In general, this product contains all column dot products.</p>
<p>A reversed computation should return its input. The <strong>identity matrix</strong> \(\mathbf I_n\) does this: diagonal ones and zeros elsewhere give \(\mathbf I_n\boldsymbol x=\boldsymbol x\). An <strong>inverse</strong>, when it exists, reverses a matrix operation, so their product is the identity.</p>
''', ['W7 Q3(b,c); T'], ['Matrix products record consecutive operations and their reversals'], 'Derive the product coefficient through intermediate coordinates, motivate transpose through column comparisons, calculate one product entry, and explain why identity detects a reversed computation.')

card('orthogonal-transformations', 'Preserve the amount of error', r'''
<p>When we rearrange the noisy equations, it will help to use operations that preserve vector length. Two vectors are called <strong>perpendicular</strong> when their dot product is zero. An <strong>orthogonal</strong> square matrix \(\mathbf O\) has perpendicular columns and rows, all of length one. Its column dot products give</p>
\[\mathbf O^\top\mathbf O=\mathbf I.\]
<p>Row dot products give \(\mathbf O\mathbf O^\top=\mathbf I\), so transposing reverses the transformation.</p>
<p>Squaring each output coordinate and adding shows why length is preserved. As with \((a+b)^2\), each squared sum includes every pair of terms:</p>
\[\begin{gathered}
\|\mathbf O\boldsymbol x\|_2^2\\
=\sum_i\left(\sum_j O_{ij}x_j\right)^2\\
=\sum_{j,k}x_jx_k
\left(\sum_i O_{ij}O_{ik}\right).
\end{gathered}\]
<p>The inner sum compares columns \(j\) and \(k\). Different columns give zero, eliminating every cross term; a column compared with itself gives one. What remains is</p>
\[\|\mathbf O\boldsymbol x\|_2^2
=\sum_j x_j^2=\|\boldsymbol x\|_2^2.\]
<p>Taking square roots gives equal lengths, allowing us to analyze error in the transformed coordinates.</p>
''', ['W7 Q3(b,c); T'], ['Orthogonal coordinate changes preserve the squared error'], 'Connect perpendicular unit columns to the identity product, explicitly expand coordinate squares into all pairs, and explain cancellation of cross terms before taking square roots.')

card('singular-values', 'Separate mixing from stretching', r'''
<p>Reversing the query matrix \(\mathbf A\) can enlarge errors. The supplied <strong>singular value decomposition</strong> theorem, or SVD, explains how: every real \(m\)-by-\(n\) matrix with \(m\ge n\) can be written</p>
\[\mathbf A=\mathbf P\boldsymbol\Sigma\mathbf Q^\top.\]
<p>The rightmost factor acts first. Here \(\mathbf Q\) is an orthogonal \(n\)-by-\(n\) matrix, so \(\mathbf Q^\top\) changes the input coordinates without changing length. The \(m\)-by-\(n\) matrix \(\boldsymbol\Sigma\) then multiplies coordinate \(j\) by a nonnegative number \(\sigma_j\), with zeros off its diagonal. These numbers are the <strong>singular values</strong>. Finally, the orthogonal \(m\)-by-\(m\) matrix \(\mathbf P\) changes output coordinates, again preserving length.</p>
<p>Scales \(3\) and \(1/2\), for example, change \((2,4)\) to \((6,2)\) between the orthogonal transformations. When \(m>n\), this step also appends zeros. Only the scales change length, so they control how inversion magnifies noise.</p>
<p>We assume <strong>full column rank</strong>: \(\mathbf A\boldsymbol x=\boldsymbol0\) is possible only for \(\boldsymbol x=\boldsymbol0\). Thus no input direction disappears, which requires all \(n\) scales to be positive. Ordering them as \(\sigma_1\ge\cdots\ge\sigma_n>0\), we write \(\sigma_{\min}=\sigma_n\). Dividing by a small scale can magnify noise.</p>
''', ['W7 Q3(b,c)'], ['The singular values are the only length-changing part of the query matrix'], 'Read the source P Sigma Q-transpose decomposition in operation order, specify every dimension, explain diagonal scaling through a numerical example, and connect full column rank to reversible positive scales.')

card('pseudoinverse-least-squares', 'Undo the scales for a best fit', r'''
<p>In SVD coordinates, reversing a scale \(\sigma_j>0\) means multiplying by \(1/\sigma_j\). Put these reciprocals on the diagonal of an \(n\)-by-\(m\) matrix \(\boldsymbol\Sigma^\dagger\), with zero elsewhere. Reversing the surrounding coordinate changes gives the <strong>pseudoinverse</strong></p>
\[\mathbf A^\dagger
=\mathbf Q\boldsymbol\Sigma^\dagger\mathbf P^\top.\]
<p>For exact answers, these factors cancel:</p>
\[\begin{gathered}
\mathbf A^\dagger\mathbf A
=\mathbf Q\boldsymbol\Sigma^\dagger
(\mathbf P^\top\mathbf P)
\boldsymbol\Sigma\mathbf Q^\top\\
=\mathbf Q\mathbf I_n\mathbf Q^\top=\mathbf I_n.
\end{gathered}\]
<p>We used \(\mathbf P^\top\mathbf P=\mathbf I_m\) and \(\boldsymbol\Sigma^\dagger\boldsymbol\Sigma=\mathbf I_n\), since each positive scale multiplies its reciprocal.</p>
<p>For noisy answers, write \(\boldsymbol z=\mathbf P^\top\boldsymbol y\) and \(\boldsymbol v=\mathbf Q^\top\boldsymbol x\). Transforming the mismatch by length-preserving \(\mathbf P^\top\) makes its squared length</p>
\[\begin{gathered}
\|\mathbf A\boldsymbol x-\boldsymbol y\|_2^2\\
=\sum_{j=1}^{n}(\sigma_jv_j-z_j)^2\\
+\sum_{j=n+1}^{m}z_j^2.
\end{gathered}\]
<p>The last sum is fixed, or zero when there are no extra coordinates. Every other square can be made zero by choosing \(v_j=z_j/\sigma_j\). These choices correspond to \(\boldsymbol x=\mathbf Q\boldsymbol v\), so the least-squares estimate is \(\widehat{\boldsymbol s}=\mathbf A^\dagger\boldsymbol y\). The extra output coordinates cannot be fitted, which is why the pseudoinverse discards them.</p>
''', ['W7 Q3(b); T'], ['The pseudoinverse minimizes the squared mismatch by fitting each available transformed coordinate'], 'Construct reciprocal scales with rectangular dimensions, prove the left inverse by factor cancellation, and derive least-squares optimality by splitting the residual into adjustable squares and a fixed remainder.')

card('general-reconstruction-error', 'How inversion enlarges noise', r'''
<p>We can now evaluate the reconstruction error asked for in HW7 Q3(b,c). Applying the pseudoinverse to \(\boldsymbol y=\mathbf A\boldsymbol s+\boldsymbol e\), and using the identity just proved, gives</p>
\[\begin{gathered}
\widehat{\boldsymbol s}
=\mathbf A^\dagger(\mathbf A\boldsymbol s+\boldsymbol e)\\
=\boldsymbol s+\mathbf A^\dagger\boldsymbol e.
\end{gathered}\]
<p>Thus the error is the original reply noise after applying \(\mathbf A^\dagger\). To follow that operation, call \(\boldsymbol w=\mathbf P^\top\boldsymbol e\) the noise in the changed output coordinates. Its length is still \(\|\boldsymbol e\|_2\). The reciprocal scales divide its entries by \(\sigma_j\), and the final \(\mathbf Q\) preserves length, yielding</p>
\[\begin{gathered}
\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
=\sum_{j=1}^{n}\frac{w_j^2}{\sigma_j^2}\\
\le\frac1{\sigma_{\min}^2}\sum_{j=1}^{m}w_j^2.
\end{gathered}\]
<p>Replacing each denominator by the smallest one can only increase the terms. Including the remaining nonnegative squares also increases the sum. Taking square roots therefore proves</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\|\boldsymbol e\|_2}{\sigma_{\min}}.\]
<p>With \(m\) errors bounded by \(E\), their squares sum to at most \(mE^2\). The estimate consequently has error length at most \(\sqrt mE/\sigma_{\min}\). This calculation used magnitudes, so errors do not need to be random or independent.</p>
''', ['W7 Q3(b,c)'], ['The smallest positive singular value bounds the worst noise enlargement'], 'Substitute the noisy equation and left inverse, track noise through all three pseudoinverse factors, justify both inequalities in squared coordinates, and convert the coordinate error bound to a length bound.')

card('normalization-correction', 'Keep the query units consistent', r'''
<p>The error bound needs the singular values of the matrix producing our answers. HW7 Q3(d) assumes that a square random binary matrix has smallest singular value of order \(1/\sqrt n\). For our raw selection matrix \(\mathbf B\), this condition means</p>
\[c/\sqrt n\le\sigma_{\min}(\mathbf B)\le C/\sqrt n,\]
<p>with fixed positive constants \(c,C\). We retain this as a conditional premise, not an unqualified high-probability fact. Our normalized answers instead use \(\mathbf A=\mathbf B/n\). Dividing every output by \(n\) divides each singular value by \(n\), so</p>
\[\begin{gathered}\sigma_{\min}(\mathbf A)
=\sigma_{\min}(\mathbf B)/n\\
\ge c/(n\sqrt n).\end{gathered}\]
<p>Substituting this with \(m=n\) into the proved bound gives</p>
\[\|\widehat{\boldsymbol s}-\boldsymbol s\|_2
\le\frac{\sqrt nE}{c/(n\sqrt n)}
=\frac{n^2E}{c}.\]
<p>The homework's \(E=o(1/\sqrt n)\) does not make this \(o(\sqrt n)\): \(E=1/n\) satisfies that premise but leaves \(n/c\). Dividing by \(\sqrt n\) shows that this bound instead needs \(n^{3/2}E\to0\), or \(E=o(n^{-3/2})\).</p>
<p>The supplied solution drops the normalization factor, so its calculation cannot establish the stated theorem. We next choose queries with exactly calculable scales.</p>
''', ['W7 Q3(d); T'], ['Normalizing query counts also normalizes the matrix singular values'], 'Treat the random-matrix premise conditionally, preserve the 1/n scaling in A, substitute it in the already-derived error bound, and show with E=1/n why the written homework conclusion does not follow.')

card('orthogonal-signs', 'Build perpendicular sign patterns', r'''
<p>For a power-of-two size \(n\), we can construct perpendicular sign patterns with exactly known scales. This <strong>Hadamard construction</strong> is a teaching addition beyond HW7.</p>
<p>Starting from \(\mathbf H_1=(1)\), we double the size using four copies, reversing signs in the lower-right copy:</p>
\[\mathbf H_{2m}=\begin{pmatrix}
\mathbf H_m&\mathbf H_m\\
\mathbf H_m&-\mathbf H_m
\end{pmatrix}.\]
<p>The first doubling gives rows \((1,1)\) and \((1,-1)\), whose dot product is zero. More generally, suppose \(\mathbf H_m^\top\mathbf H_m=m\mathbf I_m\). The row–column rule adds two identical products on each diagonal and subtracts identical products off the diagonal:</p>
\[\begin{gathered}
\mathbf H_{2m}^\top\mathbf H_{2m}\\
=\begin{pmatrix}2m\mathbf I_m&\mathbf0\\
\mathbf0&2m\mathbf I_m\end{pmatrix}\\
=2m\mathbf I_{2m}.
\end{gathered}\]
<p>The property holds at size one, so repeated doubling proves \(\mathbf H_n^\top\mathbf H_n=n\mathbf I_n\). The equal off-diagonal blocks preserve symmetry from size one, giving \(\mathbf H_n^\top=\mathbf H_n\), so the rows satisfy the same relation. Dividing by \(\sqrt n\) gives an orthogonal matrix, so every singular value of \(\mathbf H_n\) is \(\sqrt n\). We still need to implement its negative coefficients using the curator's permitted subset questions.</p>
''', ['T; W7 Q3'], ['Recursive sign patterns produce exactly orthogonal rows and columns'], 'Motivate a controllable query scale, derive the block products inductively from size one, establish symmetry and the resulting singular values, and identify query legality as the remaining obstacle.')

section('Hadamard reconstruction')

card('legal-subset-queries', 'Signed sums from subset questions', r'''
<p>A Hadamard row uses both \(+1\) and \(-1\), but the curator only accepts selections with coefficients zero or one. We can obtain the signed sum by asking for its positive positions and also using the population total. Doubling a positive-position count and subtracting the total leaves coefficient \(2-1=1\) there, and coefficient \(0-1=-1\) everywhere else.</p>
<p>For row \(j\), call the noisy normalized positive-subset reply \(y_j\). The first row contains only \(+1\), because every doubling copies that row beside itself. Thus \(y_1\) supplies the total. We keep \(r_1=y_1\) and calculate \(r_j=2y_j-y_1\) for \(j>1\). This uses exactly \(n\) permitted queries.</p>
<p>The subtraction also transforms the errors. If reply \(j\) has error \(e_j\), then the first signed error is \(\eta_1=e_1\), while the others are</p>
\[\eta_j=2e_j-e_1.\]
<p>Because \(|e_j|\le E\), the triangle inequality gives \(|\eta_j|\le2|e_j|+|e_1|\le3E\). Collecting the signed replies now yields the equation we wanted:</p>
\[\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta.\]
<p>Because the replies reuse the total, their errors can be dependent. The magnitude bound is enough for the proof.</p>
''', ['T; L p. 8'], ['A shared total converts legal subset counts into signed measurements'], 'Check the two coefficients produced by doubling and subtraction, count the total among the n legal queries, and carry the shared error through the conversion to derive the three-E bound.')

card('invert-the-answers', 'Undo the signed measurements', r'''
<p>After converting the replies, we have \(\boldsymbol r=\mathbf H_n\boldsymbol s/n+\boldsymbol\eta\). The column relation \(\mathbf H_n^\top\mathbf H_n=n\mathbf I_n\) suggests multiplying by \(\mathbf H_n^\top\): its factor \(n\) will cancel the denominator of the query answers. This gives the estimate</p>
\[\widehat{\boldsymbol s}=\mathbf H_n^\top\boldsymbol r.\]
<p>Distributing that multiplication across the true-answer and error terms shows exactly what it recovers:</p>
\[\begin{gathered}
\widehat{\boldsymbol s}
=\frac{\mathbf H_n^\top\mathbf H_n\boldsymbol s}{n}
+\mathbf H_n^\top\boldsymbol\eta\\
=\boldsymbol s+\mathbf H_n^\top\boldsymbol\eta.
\end{gathered}\]
<p>Without reply errors, the second term is zero and every private value is recovered. With errors, the formula isolates their entire effect as \(\mathbf H_n^\top\boldsymbol\eta\). The resulting coordinates may be fractional or fall outside \([0,1]\); we will round them after bounding their distance from the true bits.</p>
<p>This also gives an actual computation instead of a search over guesses. Each estimated coordinate requires one dot product involving \(n\) terms, and there are \(n\) coordinates. The arithmetic work is therefore proportional to \(n^2\), a polynomial in \(n\), rather than the \(2^n\) possibilities examined by exhaustive binary search.</p>
''', ['T; W7 Q3(b)'], ['The known column products reverse the normalized query map'], 'Use the query denominator to motivate the exact inverse factor, substitute and distribute the equation, and identify both the residual error and the actual dot-product computation cost.')

card('reconstruction-error', 'Control the total error', r'''
<p>The estimated vector differs from the truth by \(\boldsymbol w=\mathbf H_n^\top\boldsymbol\eta\). Each coordinate is \(w_i=\sum_j H_{ji}\eta_j\). Although the errors can be dependent, we can still calculate their squared effect using the row relations already proved.</p>
<p>Squaring each coordinate creates products for every pair of row indices \(j,k\). Adding over coordinates gives</p>
\[\begin{gathered}\|\boldsymbol w\|_2^2\\
=\sum_{j,k}\eta_j\eta_k
\left(\sum_i H_{ji}H_{ki}\right).\end{gathered}\]
<p>The inner sum compares Hadamard rows \(j\) and \(k\). It vanishes when they differ and equals \(n\) when they are the same. All cross terms disappear, leaving</p>
\[\|\boldsymbol w\|_2^2
=n\sum_{j=1}^{n}\eta_j^2.\]
<p>Each of the \(n\) transformed errors has magnitude at most \(3E\), so its square is at most \(9E^2\). Summing those squares and multiplying by the remaining factor \(n\) yields</p>
\[\begin{gathered}\|\boldsymbol w\|_2^2\le9n^2E^2,\\
\|\boldsymbol w\|_2\le3nE.\end{gathered}\]
<p>The length inequality follows by taking the nonnegative square root. Cancellation occurred because the query rows are perpendicular, not because the noise happened to average to zero. The bound consequently covers every error vector satisfying the allowed magnitudes.</p>
''', ['T; W7 Q3(c)'], ['Orthogonal row products remove cross terms even for dependent errors'], 'Expand the error coordinates, identify the row dot products within the pair sum, eliminate unequal-row terms, and count bounded squares before taking the square root.')

card('round-to-bits', 'Count the mistakes after rounding', r'''
<p>The estimate is real-valued, but the original private values are bits. We output \(\widetilde s_i=1\) when \(\widehat s_i\ge1/2\), and \(\widetilde s_i=0\) otherwise. This chooses the nearer bit, assigning an exact tie to \(1\).</p>
<p>To understand how often rounding can be wrong, examine the distance it requires. A true zero is misclassified only if its estimate reaches at least \(1/2\). A true one is misclassified only if its estimate falls below \(1/2\). In either case, the distance from the true value is at least \(1/2\), contributing at least \(1/4\) to squared error.</p>
<p>If \(b\) bits are wrong, those contributions alone consume at least \(b/4\) of the total squared error. The previous calculation therefore gives</p>
\[\frac b4
\le\|\widehat{\boldsymbol s}-\boldsymbol s\|_2^2
\le9n^2E^2.\]
<p>Multiplying by four and dividing by \(n\) bounds the wrong fraction:</p>
\[\frac bn\le36nE^2=36(E\sqrt n)^2.\]
<p>Under \(E=o(1/\sqrt n)\), the product \(E\sqrt n\) approaches zero, so this fraction does too. We have proved \(o(n)\) mistakes. For these power-of-two database sizes, the attack works for every allowed error vector, so its recovery guarantee has probability one.</p>
''', ['W7 Q3(d); T'], ['Every incorrect rounded bit accounts for at least one quarter of squared error'], 'Analyze both rounding directions and the tie, count their minimum squared contributions, and explicitly turn the squared-length inequality into a vanishing mistake fraction.')

card('padding-general-sizes', 'Handle other database sizes', r'''
<p>For a size \(n\) that is not a power of two, choose the next power \(N\). Because the preceding power satisfies \(N/2<n\), we have \(n\le N<2n\). Appending \(N-n\) known zeros creates a vector \(\boldsymbol s^{\mathrm{pad}}\) to which the larger Hadamard matrix applies, without adding any unknown private values.</p>
<p>For each of its \(N\) rows, we ask only about the real patient positions carrying positive signs. The zero entries contribute nothing. Crucially, the curator still divides by the original \(n\), so after the same signed conversion,</p>
\[\boldsymbol r
=\mathbf H_N\boldsymbol s^{\mathrm{pad}}/n+\boldsymbol\eta.\]
<p>Since \(\mathbf H_N^\top\mathbf H_N=N\mathbf I_N\), multiplying by \((n/N)\mathbf H_N^\top\) cancels the factor \(N/n\). Its squared error is therefore</p>
\[\begin{gathered}
(n/N)^2N\|\boldsymbol\eta\|_2^2\\
\le(n^2/N)\,N(3E)^2\\
=9n^2E^2.
\end{gathered}\]
<p>Here the factor \(N\) comes from row orthogonality, and the sum has \(N\) errors of magnitude at most \(3E\). Restricting to the original coordinates cannot increase squared error, so the same rounding guarantee holds for all \(n\) real patients. We used fewer than \(2n\) queries, written \(O(n)\) because a fixed constant times \(n\) bounds the count; it is not exactly \(n\) for every size.</p>
''', ['T'], ['Known zero padding preserves the original normalized error bound'], 'Explain why padded positions contribute no count, retain the original denominator, derive the compensating n/N factor, and bound the padded error before restricting to real coordinates.')

card('reconstruction-experiment', 'Follow four actual replies', r'''
<p>For \(\boldsymbol s=(1,0,1,0)\), the Hadamard rows select everyone, then \(\{1,3\}\), \(\{1,2\}\), and \(\{1,4\}\). Dividing the counts by \(n=4\) gives \(0.5,0.5,0.25,0.25\).</p>
<p>With the initial error choice \((-E,E,E,E)\) and \(E=0.05\), the replies become \(\boldsymbol y=(0.45,0.55,0.30,0.30)\). Keeping the first reply and applying \(r_j=2y_j-y_1\) to the others gives \(\boldsymbol r=(0.45,0.65,0.15,0.15)\). The first Hadamard column is all positive, so its dot product adds these four values to produce the first estimate, \(1.40\).</p>
''' + hadamard_lab() + r'''
<p>The controls apply the same calculation to other bounded errors. Compare the resulting error length with \(3nE\). These selected patterns illustrate the bound; they are not random trials measuring an attack's success probability.</p>
''', ['T'], ['Legal queries, signed conversion, inversion and rounding form one numerical calculation'], 'Carry a fixed secret vector through all true replies, specified errors and signed conversion; work the first reconstructed coordinate and explain exactly what the interactive comparison measures.')

section('Practical consequences')

card('reconstruction-in-practice', 'Reconstruction through real interfaces', r'''
<p>The lecture describes an <strong>Aircloak attack</strong> on a query system that increased noise when questions used more attributes. Attackers formed roughly random subsets using few attributes, retaining low noise while obtaining many constraints on the same hidden records.</p>
<p><strong>Census reconstruction</strong> obtains constraints from overlapping published statistics. A solver seeks individual records satisfying them, extending our three-age example to many groups and attributes. Although general constraint problems can be difficult in the worst case, particular released collections can be solvable.</p>
<p>To assess the disclosure, compare recovered records with what could be guessed from population frequencies alone. Recovering a row's attributes is also different from attaching that row to a name, which requires outside information. These practical questions connect the mathematical attack to what a particular release actually exposes.</p>
''', ['L pp. 6–7, 11–12'], ['A practical reconstruction must obtain informative constraints through the available interface'], 'Connect Aircloak to subset selection and error control, Census to overlapping constraints, and evaluation to baseline guessing and subsequent named-person linkage.')

card('large-noise-counterexample', 'Large error can reveal exact bits', r'''
<p>The reconstruction theorems give error levels at which attacks succeed, without guaranteeing privacy at larger errors. HW7 Q1(a) supplies a direct counterexample: ask about one person in <strong>count units</strong>, so the true answer is \(s_i\) rather than \(s_i/n\).</p>
<p>The mechanism adds \(Z=2\) or \(Z=-2\), each with probability \(1/2\), and returns \(s_i+Z\). The error magnitude is always two, even though the true answer is only zero or one. Nevertheless, enumerating the possible replies gives</p>
\[\begin{array}{c|c}
s_i&\text{possible replies}\\\hline
0&\{-2,2\}\\
1&\{-1,3\}
\end{array}\]
<p>A reply in the first row can never occur for a private one, and a reply in the second row can never occur for a private zero. Equivalently, even replies reveal zero and odd replies reveal one. Asking one such query per person therefore recovers all \(n\) bits exactly.</p>
<p>Differential privacy will compare output probabilities when one person's data changes. It constrains the releasing algorithm, whereas \(k\)-anonymity describes a released table. This distinction answers HW7 Q1(c); large numerical error alone provides neither guarantee.</p>
''', ['W7 Q1(a,c)'], ['Disjoint reply possibilities can reveal a bit despite large added noise'], 'State the unnormalized singleton setting, enumerate both conditional output sets, derive the parity decoder, and explain why a reconstruction lower bound is not a sufficient privacy condition.')

card('individual-privacy', 'Protecting each person', r'''
<p>In HW7 Q1(d), every question receives the first patient's bit \(s_1\). That patient is fully exposed, yet the mechanism does not enable blatant non-privacy's near-total recovery.</p>
<p>Compare two databases sharing the first bit but having opposite bits everywhere else. Their identical releases force an attacker to use the same distribution of guesses in both cases, even if it is randomized.</p>
<p>For any guess, each of the \(n-1\) differing positions is wrong in exactly one database. The two mistake counts therefore sum to at least \(n-1\); a mistake at the shared first position adds two more. No guess can have fewer than \((n-1)/2\) errors in both databases.</p>
<p>Eventually an \(o(n)\) mistake count is below that threshold. The two sets of successful guesses are then disjoint, so their probabilities under the common distribution sum to at most one. At least one database has success probability at most \(1/2\), ruling out success approaching one for every database.</p>
<p>Preventing near-total reconstruction therefore leaves room for complete disclosure about one person.</p>
''', ['W7 Q1(d)'], ['A mechanism can expose one private bit without enabling near-total recovery'], 'Use indistinguishable first-bit releases from opposite remaining databases, prove the combined-error lower bound, then use disjoint accurate-guess sets to rule out the required every-database success probability.')
