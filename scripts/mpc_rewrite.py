"""A connected, proof-explicit Secure MPC course for the compact reader.

The final release includes a clearly labelled independent zero-sharing refresh.
That small addition permits an exact simulator for every proper coalition.
The legacy HW6 reader and its source records remain independent.
"""

SOURCES = {
    'L': 'Lectures 17–19 — Secure Multi-Party Computation, FS2026, typed notes, 11 PDF pages.',
    'W': 'Exercise Sheet 6 solutions, FS2025, version 1, 6 PDF pages.',
}
BOX_LABELS = {
    'def-mpc': 'Definition 1 · Secure semi-honest MPC · L p. 3',
    'def-additive': 'Definition 2 · Additive secret sharing · L p. 4',
    'lemma-additive': 'Lemma 1 · Sharing privacy · L p. 4',
    'gmw-gates': 'Boxed GMW observation · Secure addition and multiplication suffice · L p. 4',
    'def-threshold': 'Definition 3 · Threshold secret sharing · L p. 9',
    'def-shamir': 'Definition 4 · Shamir secret sharing · L p. 10',
    'lemma-interpolation': 'Lemma 2 · Interpolation · L p. 10',
    'lemma-shamir': 'Lemma 3 · Shamir correctness and privacy · L p. 11',
    'def-bls': 'HW6 Definition 1 · BLS signature scheme · W p. 5',
}
SOURCE_INTRO = r'''<p>This 40-card course follows the 11-page typed MPC lecture and all HW6 exercise topics. It maps all eight boxed lecture items and the homework's BLS definition. The separate HW6 reader retains the complete assignment. The supplied 2025 endterm contains differential privacy, so no question here is attributed to that exam.</p>
<p>For a complete simulation argument, the demonstrated protocol adds an independent sharing of zero before opening its final result. This explicitly labelled addition preserves the answer and makes the joint final transcript easy to simulate for every coalition. The lecture's original release step did not include this refresh. No fresh review of the unavailable handwritten MPC notes is claimed.</p>'''
SOURCE_CONTEXT = r'''<p>Throughout the online construction, parties are semi-honest, channels for distributing shares are private and authenticated, and public openings use consistent authenticated broadcast. Preprocessing supplies correct, independently randomized, fresh triples and a fresh zero-sharing. These are assumptions of the online proof, not consequences of the fact that shares are hidden.</p>'''
SOURCE_ISSUES = [
    r"The contextual revision restores the lecture’s gate inputs \(x,y\), openings \(\delta,\varepsilon\), Shamir polynomial \(f(X)\) and coefficients \(a_j\), and HW6’s authentication key \(a\), tags \(t,u\), interpolation weights \(\lambda_i(X)\), encoded base \(h\) and polynomial \(\omega\). Reused letters are introduced at the transition between their roles.",
    r'The main formal source is the typed 11-page lecture. Earlier repository references to handwritten notes are not evidence of a fresh review in this rewrite.',
    r'The supplied HS2025 endterm contains DP rather than MPC. HW6 applications keep their actual homework identifiers; the complete assignment remains in the separate HW6 reader.',
    r'Lecture p. 4 proves additive privacy too briefly: a uniform sum is not a proof about a coalition’s full vector. The course counts every possible coalition view.',
    r'Lecture p. 8 says the online view can be simulated by uniform shares. The rewrite instead preserves corrupt input constraints, local arithmetic, opening correlations, and the prescribed output. Individual uniform messages do not imply joint privacy.',
    r'The demonstrated protocol adds a fresh, independent additive sharing of zero before final reconstruction. This is a proof-friendly addition to the lecture: it leaves the answer unchanged and makes honest final opening shares uniform subject to the supplied output.',
    r'A proof for a coalition of all but one party does not by itself prove simulation for smaller coalitions, whose allowed inputs differ. The conditional gate argument and output refresh here handle every proper coalition directly.',
    r'A trusted dealer must not expose its masks or obtain online openings. Knowing a mask and its opened difference reveals the private wire. Correctness, independent random sharing, one-time use, and channel assumptions are explicit.',
    r'Information-theoretic online privacy is conditional on ideal preprocessing. Encryption-based generation of triples requires a secure joint-key and decryption-to-shares protocol; semantic security alone does not establish that whole protocol.',
    r'Communication counts distinguish field elements, broadcasts, point-to-point deliveries, multiplication layers, input distribution, final opening and preprocessing. Toy arithmetic in the field of order 17 is not a secure parameter choice.',
    r'HW6 2(b): hiding and binding commitments fix messages before cleartext opening but do not alone establish non-malleability, fully independent committed inputs, or guaranteed completion. Commitments also do not validate a share.',
    r'HW6 2(d–e): tag algebra is not a complete malicious-security proof. Tags must have the stated randomized distribution and be maintained by protected preprocessing and multiplication. Individual check shares need not be zero.',
    r'HW6 2(e): check messages must be fixed before honest checks are visible. A blind correction for a nonzero offset succeeds with probability \(1/p\) for a uniform hidden key; successful acceptance does not logically prove key knowledge.',
    r'Shamir positions \(1,\ldots,n\) require \(p>n\). The polynomial degree is at most \(t-1\); a random leading coefficient may be zero. Too few shares being insufficient to reconstruct is weaker than perfect privacy, which requires the full distribution argument.',
    r'The interpolation lemma is proved by explicit Lagrange basis polynomials and the root bound. This proves the same statement as the source’s Vandermonde argument with a separate explanation of the lecture’s Vandermonde matrix formulation.',
    r'HW6 BLS uses an assumed efficient DDH-relation checker, implemented in an appropriate pairing setting. The course defines the tested relation without presenting a general efficient discrete-log algorithm.',
    r'Threshold BLS uses trusted key generation and established public-key shares. Shamir scalar-share privacy does not establish perfect secrecy of public group encodings or a complete threshold unforgeability proof. Detecting an invalid partial signature does not ensure enough valid shares arrive.',
]


def statement(label, body):
    return '<section class="statement"><h2>' + label + '</h2>' + body + '</section>'


def shares_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="shares" aria-label="Keep a coalition's two observed shares fixed and change the candidate secret">
<label class="mpc-r-control">Candidate secret \(\alpha\): <output data-value="secret">3</output><input type="range" min="0" max="16" value="3" step="1" data-param="secret" aria-label="Candidate secret"></label>
<table><thead><tr><th>Observed \(s_1\)</th><th>Observed \(s_2\)</th><th>Unseen \(s_3\)</th></tr></thead><tbody><tr><td>4</td><td>9</td><td data-value="third">7</td></tr></tbody></table>
<p class="mpc-r-readout">In \(\mathbb F_{17}\), every candidate secret has exactly one completion. The observed pair stays fixed.</p></div>'''


def input_diagram():
    return r'''<figure class="figure mpc-r-protocol" aria-label="Alice keeps one share and privately sends one share to Bob and one to Cara">
<div class="mpc-r-parties"><div><strong>Alice \(P_1\)</strong><span>Owns \(x_1\)</span><span>Keeps \(s_{11}\)</span></div><div><strong>Bob \(P_2\)</strong><span>Receives \(s_{12}\)</span></div><div><strong>Cara \(P_3\)</strong><span>Receives \(s_{13}\)</span></div></div>
<div class="mpc-r-message"><span class="mpc-r-half-label">\(s_{12}\)</span><svg class="mpc-r-arrow" viewBox="0 0 300 44" role="img" aria-label="Alice privately sends one share to Bob"><defs><marker id="mpc-r-input-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z"/></marker></defs><path d="M48 30H148" marker-end="url(#mpc-r-input-arrow)"/></svg></div>
<div class="mpc-r-message"><span class="mpc-r-full-label">\(s_{13}\)</span><svg class="mpc-r-arrow" viewBox="0 0 300 44" role="img" aria-label="Alice privately sends one share to Cara"><path d="M48 30H248" marker-end="url(#mpc-r-input-arrow)"/></svg></div>
<figcaption>Bob and Cara repeat this pattern for their own inputs. The first index names the input owner; the second names the holder.</figcaption></figure>'''


def local_gate_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="localgates" aria-label="Compare local addition with local multiplication of shares">
<label class="mpc-r-control">Apply locally <select data-param="operation" aria-label="Local gate operation"><option value="addition">Addition</option><option value="multiplication">Multiplication</option></select></label>
<table><thead><tr><th>Holder</th><th>\(x_i\)</th><th>\(y_i\)</th><th>Result</th></tr></thead><tbody><tr><th>\(P_1\)</th><td>3</td><td>8</td><td data-value="first">11</td></tr><tr><th>\(P_2\)</th><td>4</td><td>11</td><td data-value="second">15</td></tr></tbody></table>
<div class="mpc-r-pair"><span>Reconstructed: <output data-value="actual">9</output></span><span>Required: <output data-value="target">9</output></span></div>
<p class="mpc-r-readout" data-value="verdict" aria-live="polite">Addition reconstructs the required sum.</p></div>'''


def beaver_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="beaver" aria-label="Follow one complete Beaver multiplication with three named parties">
<div class="mpc-r-controls"><label class="mpc-r-control">Wire \(x\): <output data-value="left">7</output><input type="range" min="0" max="16" value="7" step="1" data-param="left" aria-label="First private wire"></label><label class="mpc-r-control">Wire \(y\): <output data-value="right">2</output><input type="range" min="0" max="16" value="2" step="1" data-param="right" aria-label="Second private wire"></label></div>
<div class="mpc-r-parties"><div><strong>Alice \(P_1\)</strong><span>\((x_1,y_1)\): <b data-value="wire0">3, 8</b></span><span>\((\delta_1,\varepsilon_1)\): <b data-value="opening0">1, 5</b></span></div><div><strong>Bob \(P_2\)</strong><span>\((x_2,y_2)\): <b data-value="wire1">4, 11</b></span><span>\((\delta_2,\varepsilon_2)\): <b data-value="opening1">0, 3</b></span></div><div><strong>Cara \(P_3\)</strong><span>\((x_3,y_3)\): <b data-value="wire2">0, 0</b></span><span>\((\delta_3,\varepsilon_3)\): <b data-value="opening2">1, 5</b></span></div></div>
<svg class="mpc-r-arrow mpc-r-down" viewBox="0 0 300 38" role="img" aria-label="Each party broadcasts its two opening components to everyone"><defs><marker id="mpc-r-beaver-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z"/></marker></defs><path d="M50 2V31M150 2V31M250 2V31" marker-end="url(#mpc-r-beaver-arrow)"/></svg>
<div class="mpc-r-board">Everyone sums the broadcasts:<br>\(\delta=\) <output data-value="d">2</output>, \(\varepsilon=\) <output data-value="e">13</output></div>
<svg class="mpc-r-arrow mpc-r-down" viewBox="0 0 300 38" role="img" aria-label="Each party uses the public differences in its local output calculation"><path d="M50 2V31M150 2V31M250 2V31" marker-end="url(#mpc-r-beaver-arrow)"/></svg>
<div class="mpc-r-parties"><div>\(z_1=\) <output data-value="z0">8</output></div><div>\(z_2=\) <output data-value="z1">7</output></div><div>\(z_3=\) <output data-value="z2">16</output></div></div>
<p class="mpc-r-readout">Their sum is <output data-value="product">14</output> in \(\mathbb F_{17}\). Toy masks \(a=5,b=6\) are exposed here only to check arithmetic.</p></div>'''


def reuse_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="reuse" aria-label="Observe the difference revealed when one mask is used for two private values">
<label class="mpc-r-control">Second secret \(x^{(2)}\): <output data-value="second">11</output><input type="range" min="0" max="16" value="11" step="1" data-param="second" aria-label="Second value using the same mask"></label>
<div class="mpc-r-pair"><span>First opening: <output data-value="firstOpening">2</output></span><span>Second opening: <output data-value="secondOpening">6</output></span></div>
<p class="mpc-r-readout">Subtracting the openings reveals a secret difference of <strong data-value="difference">4</strong>. Here \(x^{(1)}=7\), \(a=5\), and arithmetic is in \(\mathbb F_{17}\).</p></div>'''


def shamir_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="shamir" aria-label="Different candidate secrets produce the same observed Shamir share">
<label class="mpc-r-control">Candidate \(\alpha\): <output data-value="secret">3</output><input type="range" min="0" max="16" value="3" step="1" data-param="secret" aria-label="Candidate Shamir secret"></label>
<p class="mpc-r-readout">Keep \(f(1)=4\) fixed. Choose slope \(a_1=\) <output data-value="slope">1</output> in \(\mathbb F_{17}\).</p>
<div class="mpc-r-plot-label">Value \(f(X)\)</div><div class="mpc-r-fieldplot"><div class="mpc-r-y-ticks"><span>\(16\)</span><span>\(0\)</span></div><svg viewBox="0 0 280 150" class="mpc-r-shamir-plot" role="img" aria-label="Five discrete field evaluations. The observed point at one remains fixed."><path class="mpc-r-axis" d="M12 8V136H268"/><circle data-point="0" cx="20" cy="112.75" r="5"/><circle data-point="1" class="known" cx="80" cy="105" r="6"/><circle data-point="2" cx="140" cy="97.25" r="5"/><circle data-point="3" cx="200" cy="89.5" r="5"/><circle data-point="4" cx="260" cy="81.75" r="5"/></svg></div>
<div class="mpc-r-x-ticks"><span>\(0\)</span><span>\(1\)</span><span>\(2\)</span><span>\(3\)</span><span>\(4\)</span></div><div class="mpc-r-plot-label mpc-r-right">Position \(X\)</div>
<p class="mpc-r-readout">All \(17\) secrets remain compatible with that one share. The dots are field values, not a continuous curve.</p></div>'''


CARDS = []
REASONING_AUDIT = {}


def practice(question, answer):
    return ('<details class="answer"><summary>' + question + '</summary>'
            '<p><strong>Answer.</strong> ' + answer + '</p></details>')


def card(id, title, section, body, sources, concepts, requires=(), boxes=(), reasoning=(), check=None):
    assert check and len(check) == 2, id
    CARDS.append(dict(id=id, title=title, section=section, body=body + practice(*check),
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = [{'claim': claim, 'explanation': explanation}
                         for claim, explanation in reasoning]


card('mpc-goal', 'What may the answer reveal?', 'Privacy model', r'''
<p>Alice, Bob and Cara hold private numbers \(x_1,x_2,x_3\). They want everyone to learn the result \(y\) of the public function</p>
\[\begin{aligned}y&=f(x_1,x_2,x_3)\\&=(x_1+x_2)x_3.\end{aligned}\]
<p>The calculation has two steps: add Alice's and Bob's numbers, then multiply by Cara's number. Such a sequence is an <strong>arithmetic circuit</strong>. Each operation is a <strong>gate</strong>; a value passed between operations is a <strong>wire value</strong>.</p>
<p>A trusted helper could collect the inputs privately and return only \(y\). <strong>Secure multi-party computation</strong> (MPC) lets the owners obtain the same result by exchanging messages, while learning no more than their own inputs and that agreed result reveal.</p>
<p>This permission matters. For a two-person sum \(y=x_1+x_2\), Alice can subtract her input to obtain \(x_2=y-x_1\). Even the trusted helper permits that inference. MPC protects the computation; it cannot remove information already contained in its answer.</p>
''', ('L pp. 1–3,5,9',), ('MPC goal', 'arithmetic circuit and wire', 'allowed output inference'),
reasoning=(('MPC allows information implied by the answer', 'The visible subtraction recovers the other input from the exact sum, even with a trusted helper.'),),
check=(r'''With \(x_1=4\) and agreed sum \(y=9\), may Alice learn Bob’s input?''', r'''Yes. Her permitted information already gives \(x_2=9-4=5\), even with a trusted helper.'''))

card('mpc-models', 'Define the attacker’s powers.', 'Privacy model', r'''<p>Let \(P_1,\ldots,P_n\) be the participants. The attacker controls an index set \(C\subseteq\{1,\ldots,n\}\), the <strong>corrupted coalition</strong>. Its members combine their information; \(|C|\) counts them.</p>
<p>A <strong>semi-honest</strong> participant follows the protocol, including its random-choice rules, but saves messages and analyzes them afterwards. A <strong>malicious</strong> participant may send false values, change the steps or stop cooperating.</p>
<p>We first protect every semi-honest coalition with \(|C|<n\), so at least one participant remains honest. Shares use <strong>private authenticated channels</strong>: outsiders cannot read them, and recipients know the sender. <strong>Authenticated broadcast</strong> gives everyone the same announced value and sender identity.</p>
<p>These assumptions determine which messages the attacker sees. Authentication identifies the sender; it does not guarantee truthful content.</p>''', ('L pp. 2–3,6–8', 'W Q2 setup, p. 1'), ('semi-honest and malicious behavior', 'coalition notation', 'channel assumptions'), ('mpc-goal',),
reasoning=(('A coalition combines its members’ information', 'The text identifies C as controlled indices and makes private versus public message visibility explicit.'),),
check=(r'''Bob follows the rules, then analyzes saved messages with Cara. Which model permits this?''', r'''Semi-honest security permits combining knowledge and later calculations. It must protect the combined view.'''))

card('random-choices', 'Understand random execution records.', 'Privacy model', r'''
<p>A <strong>randomized algorithm</strong> makes random choices, so the same inputs can produce different messages. A <strong>probability distribution</strong> lists the possible outcomes and their probabilities.</p>
<p>For example, if \(R\) is chosen uniformly from \(\{0,1,2,3\}\), every value has probability \(1/4\). We write</p>
\[\Pr[R=2]=\frac14.\]
<p>The brackets name the event: here, choosing \(2\). Uniform means equally likely. With independent choices, knowing one does not change the other's probabilities: if \(S\) is a second independent uniform choice, the probability of \(R=2\) and \(S=1\) is \((1/4)(1/4)=1/16\).</p>
<p>A protocol's <strong>view</strong> is the observer's complete execution record: known inputs, random choices, received messages and output. A <strong>joint distribution</strong> describes these items together. Two individual messages can each look random while their relationship reveals a secret. The privacy definition must therefore compare whole records.</p>
''', ('L p. 3; prerequisite',), ('randomized execution', 'uniform probability', 'independence and joint distribution'), ('mpc-models',),
reasoning=(('Independent uniform pairs have multiplied probabilities', 'The first choice has four possibilities and each permits four equally likely second choices, making sixteen pairs.'),),
check=(r'''If \(S=R\), are the two values independent?''', r'''No. Knowing \(R=2\) makes \(S=2\) certain. Separate uniform distributions do not guarantee independence.'''))

card('simulation-definition', 'Simulate the observer’s record.', 'Privacy model', r'''
<p>Let \(\boldsymbol x=(x_1,\ldots,x_n)\) collect the inputs. The vector \(\boldsymbol x_C\) contains only coalition members' inputs. Protocol \(\Pi\) produces their complete joint record \(\operatorname{View}_C^\Pi(\boldsymbol x)\).</p>
''' + statement('Definition 1 · Semi-honest MPC', r'''
<p>There must be one efficient randomized algorithm \(\operatorname{Sim}\), the <strong>simulator</strong>, such that for every input vector and allowed coalition,</p>
\[\begin{gathered}
\operatorname{Sim}(C,\boldsymbol x_C,y)\\
\approx\operatorname{View}_C^\Pi(\boldsymbol x),\\
y=f(\boldsymbol x).
\end{gathered}\]
''') + r'''
<p>The left side invents a record using only coalition inputs and the allowed output. It does not receive honest participants' inputs. The right side is the real record. The symbol \(\approx\) requires the two distributions to agree in the security sense explained next.</p>
<p>Privacy follows because simulated records use only permitted information. If real records can be distinguished, that difference may expose more. Correctness separately requires the real result to equal \(f(\boldsymbol x)\).</p>
''', ('L Definition 1, p. 3',), ('exact simulation definition', 'simulator inputs', 'correctness versus privacy'), ('random-choices',), ('def-mpc',),
reasoning=(('Simulation bounds the information in the whole record', 'The displayed simulator gets only C, the coalition inputs and the intended result, and must reproduce the real joint distribution.'),),
check=(r'''May the simulator ask for an honest party’s input?''', r'''No. That would remove the information restriction on which the privacy definition depends.'''))

card('security-notions', 'Compare security guarantees.', 'Privacy model', r'''<p><strong>Perfect security</strong> requires equal probabilities for every record. Any test examining a record therefore behaves identically in the real and simulated cases, even with unlimited computation.</p>
<p>A <strong>security parameter</strong> \(\lambda\) controls cryptographic size, such as key length. Efficient computation takes time bounded by a fixed power of \(\lambda\) and the input length.</p>
<p>A <strong>negligible</strong> error \(\nu(\lambda)\) eventually becomes smaller than \(1/\lambda^d\) for every fixed positive integer \(d\). For example, \(1/\lambda^2\) fails the requirement at \(d=3\): merely decreasing to zero is insufficient.</p>
<p>Let a test accept when it guesses that a record is real. <strong>Statistical security</strong> bounds the difference between its real and simulated acceptance probabilities by a negligible error, for every test. <strong>Computational security</strong> requires this only for efficient tests.</p>
<p>Our online proof achieves perfect simulation with correctly generated preprocessing. Implementing that preprocessing without a trusted dealer introduces computational assumptions.</p>''', ('L pp. 3,7–8',), ('security parameter', 'efficient computation', 'perfect statistical computational security'), ('simulation-definition',),
reasoning=(('Perfect equality defeats every test', 'Equal record probabilities give the same total probability to every set of records on which a test accepts.'),),
check=(r'''Does computational security cover unlimited computation?''', r'''No. Only perfect equality and statistical closeness compare distributions against unrestricted tests.'''))

card('field-arithmetic', 'Calculate with field remainders.', 'Privacy model', r'''
<p>The lecture computes in \(\mathbb F_p\), the numbers \(0,\ldots,p-1\), where \(p\) is prime. Addition and multiplication keep the remainder after division by \(p\). This is arithmetic <strong>modulo</strong> \(p\); the notes also write this field as \(\mathbb Z_p\).</p>
<p>We will use \(p=17\) for examples. Thus \(14+8=22\) becomes \(5\), and \(3-9=-6\) becomes \(11\), since adding \(17\) does not change the remainder.</p>
<p>Division needs a different explanation. The <strong>multiplicative inverse</strong> of a nonzero value is the value that multiplies it to \(1\) in this arithmetic. For example,</p>
\[2\cdot9=18=1\pmod {17}.\]
<p>Therefore dividing by \(2\) means multiplying by \(9\): \(5/2=5\cdot9=45=11\) modulo \(17\). Checking \(2\cdot11=22=5\) confirms the division.</p>
<p>Primality guarantees an inverse for every nonzero value. This is the field property we will need for interpolation. Zero has no inverse because multiplying zero by anything remains zero. From now on, all sharing calculations use this field unless another setting is stated.</p>
''', ('L pp. 4,10',), ('finite field', 'modular arithmetic', 'multiplicative inverse'), ('security-notions',),
reasoning=(('Modular division reverses multiplication', 'The worked inverse 2·9=1 modulo 17 produces a quotient whose product with 2 is the original value.'),),
check=(r'''Calculate \(8/2\) in \(\mathbb F_{17}\).''', r'''Multiply by inverse \(9\): \(8\cdot9=72=4\). Checking \(2\cdot4=8\) confirms it.'''))

card('simulation-test', 'Inspect messages together.', 'Privacy model', r'''
<p>For our running function, let \(u=x_1+x_2\). Suppose a flawed protocol chooses uniform \(R\in\mathbb F_{17}\) and publishes both \(R\) and \(R+u\). Each second-message value corresponds to exactly one choice of \(R\), so it too is uniform. Yet together they reveal</p>
\[(R+u)-R=u.\]
<p>Corrupt Cara and set her input \(x_3=0\). The permitted answer is \(y=(x_1+x_2)0=0\), regardless of the other inputs.</p>
<table><thead><tr><th>Honest inputs</th><th>Allowed \(y\)</th><th>Leaked \(u\)</th></tr></thead><tbody><tr><td>\((4,5)\)</td><td>0</td><td>9</td></tr><tr><td>\((1,2)\)</td><td>0</td><td>3</td></tr></tbody></table>
<p>The simulator receives the same input 0 and output 0 in both cases. It must therefore produce the same distribution in both. The real records distinguish them perfectly by subtraction, so no simulator can match both cases.</p>
''', ('L pp. 3,5', 'W Q1(b), p. 1'), ('whole-view counterexample', 'identical permitted information'), ('field-arithmetic', 'simulation-definition'),
reasoning=(('Uniform individual messages do not prove privacy', 'Subtracting two individually uniform messages reveals a quantity that changes while all simulator inputs stay fixed.'),),
check=(r'''HW6 Q1(b): can every function reveal the other input when inputs match?''', r'''No. For constant \(f=0\), fixing Alice’s input gives identical permitted information for equal and unequal Bob inputs. Secure records cannot reliably identify which case holds.'''))

card('additive-sharing', 'Share a secret additively.', 'Shared arithmetic', r'''
<p>A <strong>share</strong> is one component of a distributed representation. We want their sum to be the secret \(\alpha\), while each participant receives only one component.</p>
''' + statement('Definition 2 · Additive secret sharing', r'''
<p>Choose \(s_1,\ldots,s_{n-1}\) independently and uniformly in \(\mathbb F_p\). Set the final share to</p>
\[s_n=\alpha-\sum_{i=1}^{n-1}s_i.\]
<p>The sum symbol adds the terms with indices 1 through \(n-1\). Write \([\alpha]=\boldsymbol s=(s_1,\ldots,s_n)\); participant \(P_i\) receives only \(s_i\).</p>
''') + r'''
<p>Let \(S=\sum_{i=1}^{n-1}s_i\) be the sum of the random shares. Reconstruction adds every component; substituting the last share gives</p>
\[\begin{aligned}\sum_{i=1}^{n}s_i&=S+(\alpha-S)\\&=\alpha.\end{aligned}\]
<p>For example, choose shares 4 and 9 for secret 3 in \(\mathbb F_{17}\). The last is \(3-4-9=-10=7\). Their sum \(4+9+7=20=3\) recovers the secret. Brackets describe a value shared across holders; no holder receives the whole bracketed list.</p>
''', ('L Definition 2, p. 4',), ('additive sharing construction', 'share-vector notation', 'reconstruction'), ('simulation-test',), ('def-additive',),
reasoning=(('The last component forces the required total', 'Substitution visibly cancels the sum of all randomly chosen components.'),),
check=(r'''Complete secret \(6\) with first shares \(4,9\).''', r'''The last share is \(6-4-9=-7=10\) modulo 17; the total is \(23=6\).'''))

card('additive-privacy', 'Prove additive sharing privacy.', 'Shared arithmetic', r'''
''' + statement('Lemma 1 · Sharing privacy', r'''
<p>Any coalition holding at most \(n-1\) shares has the same observation probabilities for every secret.</p>
''') + r'''
<p>Fix secret \(\alpha\). Each of the first \(n-1\) shares has \(p\) choices, giving \(p^{n-1}\) equally likely complete vectors.</p>
<p>Fix the \(k<n\) components observed by coalition \(C\), calling this list \(\boldsymbol z\). Of the \(n-k\) missing components, all but one are free; the last completes total \(\alpha\). Hence</p>
\[\Pr[\boldsymbol s_C=\boldsymbol z]
=\frac{p^{n-k-1}}{p^{n-1}}=\frac1{p^k}.\]
<p>The fraction divides compatible-vector count by total-vector count. Its value excludes \(\alpha\): changing the secret cannot change this observation's probability.</p>
''' + shares_lab(), ('L Lemma 1, p. 4', 'W Q1(a.i), p. 1'), ('coalition-view counting proof', 'information-theoretic sharing'), ('additive-sharing',), ('lemma-additive',),
reasoning=(('Every coalition tuple has secret-independent probability', 'Counting freely chosen missing components gives the displayed favorable-to-total ratio for every proposed tuple.'),),
check=(r'''HW6 Q1(a.i): would \(P=NP\), making efficiently checked solutions efficiently findable, break sharing?''', r'''No. The proof limits no attacker computation. More computing power cannot change these observation probabilities.'''))

card('input-sharing', 'Distribute each input.', 'Shared arithmetic', r'''
<p>Alice, Bob and Cara each share their own input independently. Let \(s_{ij}\) mean the share of owner \(i\)'s input sent to holder \(j\). Thus \(x_i=s_{i1}+s_{i2}+s_{i3}\).</p>
''' + input_diagram() + r'''
<p>After all three owners do this, Bob holds \(s_{12},s_{22},s_{32}\): one component of each input. He does not hold Alice's complete sharing. This arrangement lets every participant perform the same circuit operation on their own components.</p>
<p>For an honest owner's input, a proper coalition sees fewer than all shares, whose joint distribution we just proved independent of the secret. Independent sharing choices preserve that conclusion across owners. A corrupted owner knows its own input and all the shares it generated; a simulator must preserve that known sum when reproducing its outgoing messages.</p>
''', ('L pp. 4–5',), ('owner-holder indexing', 'input distribution protocol', 'known-input simulation constraint'), ('additive-privacy',),
reasoning=(('Input simulation must respect different kinds of knowledge', 'Honest-owner visible components are uniform, but corrupted owners also know their outgoing total and full generated tuple.'),),
check=(r'''What does \(s_{31}\) represent?''', r'''It is the share of Cara’s input (owner 3) delivered to Alice (holder 1).'''))

card('local-addition', 'Add shared values.', 'Shared arithmetic', r'''<p>For one gate, the lecture writes its inputs as \(x,y\); here \(y\) is a gate input, not the final answer. Holder \(P_i\) has components \(x_i,y_i\) of \([x],[y]\) and computes \(w_i=x_i+y_i\). Reconstruction gives</p>
\[\begin{aligned}\sum_iw_i&=\sum_i(x_i+y_i)\\&=\sum_i x_i+\sum_i y_i\\&=x+y.\end{aligned}\]
<p>Regrouping produces the two original reconstruction sums, so the new components share the correct answer. No message is sent. The coalition can compute its updates from existing knowledge, so no additional information arrives.</p>
<section class="statement"><h2>GMW observation</h2><p>Secure addition and multiplication of shared values let us evaluate a public arithmetic circuit one gate at a time.</p></section>
<p>Our first gate produces \([x_1+x_2]\); its components become inputs to multiplication. Privacy of that conversation remains to be proved.</p>''', ('L pp. 4–5', 'W Q1(a.ii), p. 1'), ('local addition correctness', 'circuit composition', 'local information'), ('input-sharing',), ('gmw-gates',),
reasoning=(('Adding components reconstructs the sum', 'Regrouping their sum gives the two original secret reconstruction sums.'),),
check=(r'''HW6 Q1(a.ii): is the exact sum securely computable if \(P=NP\)?''', r'''Yes. Simply exchange inputs: either input is already recoverable from the other input and the agreed sum, so a simulator can reproduce that exchange.'''))

card('public-constants', 'Apply public constants.', 'Shared arithmetic', r'''
<p>A <strong>public</strong> value is known to everyone. If \(k\in\mathbb F_p\) is public and \(x\) is shared, each participant can multiply its component by \(k\). Distributing the common factor proves correctness:</p>
\[\sum_i kx_i=k\sum_i x_i=kx.\]
<p>Adding \(k\) requires a different rule. If everyone added it, reconstruction would add \(n\) copies. Instead Alice adds it to her component and everyone else keeps theirs:</p>
\[\begin{gathered}
w_1=x_1+k,\\
w_i=x_i\ (i>1),\\
\sum_iw_i=\left(\sum_ix_i\right)+k,\\\sum_iw_i=x+k.
\end{gathered}\]
<p>The public value therefore has share vector \((k,0,\ldots,0)\). In \(\mathbb F_{17}\), \([x]=(4,9,7)\) shares \(3\). Adding public \(2\) gives \((6,9,7)\), whose sum is \(5\).</p>
<p>These operations use each holder's existing components and public information. They need no communication. For two shared values, the complete multiplier may be unknown to each holder.</p>
''', ('L §2.4, p. 6',), ('public scaling', 'one-copy public addition'), ('local-addition',),
reasoning=(('Public addition changes the reconstructed total only once', 'The displayed sum contains one added k; adding k everywhere would instead add nk.'),),
check=(r'''Why not let three holders each add public \(2\)?''', r'''The total would increase by \(3\cdot2=6\), instead of 2. Add the correction once.'''))

card('multiplication-obstacle', 'Why local multiplication fails.', 'Shared arithmetic', r'''
<p>With two holders, write \(x=x_1+x_2\) and \(y=y_1+y_2\). Expanding the desired product gives</p>
\[\begin{aligned}
xy&=(x_1+x_2)(y_1+y_2)\\
&=x_1y_1+x_1y_2\\&\quad+x_2y_1+x_2y_2.
\end{aligned}\]
<p>Local products supply only \(x_1y_1+x_2y_2\). Each missing cross term multiplies components held by different participants; neither knows both factors.</p>
''' + local_gate_lab() + r'''
<p>These shares give \(x=7,y=2\). Local products sum to \(68=0\), while the required product is \(14\), modulo \(17\).</p>
<p>Simply sending \(x_2\) to holder \(P_1\) exposes \(x=x_1+x_2\). We need the missing arithmetic without revealing the inputs.</p>
''', ('L §2.5, p. 6',), ('cross terms', 'failure of componentwise products'), ('public-constants',),
reasoning=(('Local products omit necessary arithmetic', 'The full expansion and numerical reconstruction both identify the missing cross terms.'),),
check=(r'''Why is multiplying by public \(k\) easier?''', r'''Everyone knows the complete multiplier \(k\), so the locally computable \(kx_i\) sum to \(kx\).'''))

card('beaver-triple', 'Prepare a Beaver triple.', 'Beaver multiplication', r'''<p>The missing products must involve information from different holders. We prepare shared random products in advance so the later messages can hide the private inputs. A trusted <strong>dealer</strong>, separate from the input owners, performs this <strong>preprocessing</strong>.</p>
<p>For one multiplication it chooses independent uniform \(a,b\in\mathbb F_p\), computes \(c=ab\), and creates additive sharings</p>
\[[a],\qquad[b],\qquad[c].\]
<p>This is a <strong>Beaver triple</strong>. Its random values \(a,b\) will hide the inputs and are called <strong>masks</strong>. Holder \(P_i\) receives only \(a_i,b_i,c_i\). The totals obey \(c=ab\), but each sharing uses separate random choices.</p>
<p>We assume correct triples, private delivery and a fresh triple per multiplication. The dealer must not see the later public differences: its mask \(a\) and an opening \(\delta=x-a\) would reveal \(x=\delta+a\).</p>
<p>We will use the triple to obtain the missing product terms, then prove why the differences reveal no extra information.</p>''', ('L pp. 6–7',), ('Beaver triple', 'dealer and preprocessing', 'mask secrecy assumptions'), ('multiplication-obstacle',),
reasoning=(('An observing dealer could undo the masking', 'The displayed rearrangement x=δ+a recovers the private value from the dealer’s known mask and public difference.'),),
check=(r'''Should the three share lists use identical random choices?''', r'''No. Their totals obey \(c=ab\), but each total needs a separately randomized sharing to avoid unintended component relations.'''))

card('beaver-identity', 'Derive the product identity.', 'Beaver multiplication', r'''
<p>We want to replace multiplication of the private values \(x,y\) with operations that holders can perform on their own shares. Define the lecture's public differences \(\delta=x-a\) and \(\varepsilon=y-b\). Then \(x=a+\delta\) and \(y=b+\varepsilon\), giving</p>
\[\begin{aligned}
xy&=(a+\delta)(b+\varepsilon)\\
&=ab+a\varepsilon+\delta{}b+\delta{}\varepsilon\\
&=c+\varepsilon{}a+\delta{}b+\delta{}\varepsilon.
\end{aligned}\]
<p>The last line uses the dealer's relation \(c=ab\). If the participants can safely reveal \(\delta,\varepsilon\), every term becomes available through operations already taught.</p>
<p>They already hold \([c]\). They can multiply \([a]\) by public \(\varepsilon\) and \([b]\) by public \(\delta\). Finally, they add public \(\delta{}\varepsilon\) to one component. No participant needs to recover \(a\), \(b\), \(x\) or \(y\).</p>
<p>This identity explains what the messages will accomplish; it establishes arithmetic correctness. It does not yet justify revealing the differences. That privacy question depends on which masks and components the coalition already knows.</p>
''', ('L p. 6',), ('Beaver expansion', 'available local operations', 'correctness versus privacy'), ('beaver-triple',),
reasoning=(('The identity converts secret multiplication into available operations', 'Expansion replaces xy by a prepared shared product, two public multiples of shared masks and one public correction.'),),
check=(r'''Which term must be added by one participant only?''', r'''The public correction \(\delta{}\varepsilon\). Otherwise the reconstructed sum would contain several copies.'''))

card('beaver-protocol', 'Run Beaver multiplication.', 'Beaver multiplication', r'''
<p>Holder \(P_i\) broadcasts \(\delta_i=x_i-a_i\) and \(\varepsilon_i=y_i-b_i\). Adding everyone's broadcasts gives \(\delta=x-a\) and \(\varepsilon=y-b\). Each holder then computes</p>
\[z_i=c_i+\varepsilon{}a_i+\delta{}b_i+q_i,\]
<p>where \(q_1=\delta{}\varepsilon\) and the other \(q_i\) are zero. Summing this formula gives \(c+\varepsilon{}a+\delta{}b+\delta{}\varepsilon=xy\), the identity just proved.</p>
''' + beaver_lab() + r'''
<p>The toy triple is \([a]=(2,4,16)\), \([b]=(3,8,12)\), \([c]=(1,7,5)\). Real participants receive only their own components.</p>
''', ('L p. 7', 'W Q3(a), p. 3'), ('Beaver messages', 'local output components', 'ordinary secret squaring'), ('beaver-identity',),
reasoning=(('The message sums give the needed differences', 'Summing componentwise subtractions reconstructs x−a and y−b.'), ('The output sums to the product', 'Its component formula adds c, εa, δb and exactly one δε.')),
check=(r'''HW6 Q3(a): how do ordinary triples compute \([x^2]\)?''', r'''Use \([x]\) for both wires with independent masks \(a,b\), then follow the same protocol. The product identity gives \(x^2\).'''))

card('masked-value-privacy', 'Why the observer’s prior knowledge matters.', 'Beaver multiplication', r'''<p>To check privacy, fix \(x\) and choose mask \(a\) uniformly from \(\mathbb F_p\). Each proposed difference \(\delta\) requires exactly one mask, \(a=x-\delta\), so \(\Pr[x-a=\delta]=1/p\).</p>
<p>Every possible difference is equally likely for every secret. Observing the difference cannot favor one secret over another.</p>
<p>This argument must still hold after earlier messages are known. <strong>Conditioning</strong> means considering only executions consistent with an observation. Thus \(\Pr[E\mid V=v_0]\) is the probability of event \(E\) among runs whose previous record \(V\) equals \(v_0\).</p>
<p>If every mask remains equally likely in those runs, the same count proves privacy. If the record reveals \(a\), the observer instead recovers \(x=\delta+a\). We must therefore check the coalition's complete prior information, including its shares of the triple.</p>
<p>There are \(p\) mask choices and \(p^{n-1}\) sharings per mask, giving \(p^n\) equally likely component lists. Fixing some components leaves the remaining components independent and uniform.</p>''', ('L pp. 7–8',), ('masking count', 'conditional probability', 'prior-knowledge requirement'), ('beaver-protocol',),
reasoning=(('A hidden uniform mask makes every difference equally likely', 'Reversing the subtraction gives exactly one equally likely mask per proposed difference; the same count must hold among executions compatible with prior knowledge.'),),
check=(r'''If the previous record reveals \(a=5\), is \(\delta=x-a\) safe?''', r'''No. The conditioned mask is fixed, and the observer recovers \(x=\delta+5\).'''))

card('mask-privacy', 'Prove joint opening privacy.', 'Beaver multiplication', r'''
<p>We now check all broadcasts from a multiplication gate. Fix the coalition's earlier record and its current wire and triple components. Write \(H\) for the honest holders and \(|H|\) for their number.</p>
<p>The previous count makes all missing components of \([a]\) uniform and independent. The independently generated sharing \([b]\) has the same property.</p>
<p>The relation \(c=ab\) also needs checking. Each observed list of \(c\)-shares has probability \(p^{-|C|}\) for every total \(ab\), by additive privacy. Knowing that list therefore favors no mask pair.</p>
<p>For fixed honest wire components, each proposed pair of opening vectors</p>
\[\begin{aligned}
\boldsymbol \delta_H&=\boldsymbol x_H-\boldsymbol a_H,\\
\boldsymbol \varepsilon_H&=\boldsymbol y_H-\boldsymbol b_H.
\end{aligned}\]
<p>determines exactly one missing mask pair. There are \(p^{2|H|}\) equally likely pairs, so every proposal has probability \(p^{-2|H|}\), for every hidden wire state. Not knowing that state cannot change this common probability. Fresh triples make the count valid after earlier messages.</p>
''', ('L pp. 7–8',), ('conditional complete-message privacy', 'uniform missing masks', 'correlated triple totals'), ('masked-value-privacy',),
reasoning=(('Visible product shares do not bias hidden mask components', 'Their tuple probability is constant for every product total, while complete mask vectors are uniformly generated.'), ('All honest opening components have the correct joint distribution', 'Reversing coordinatewise subtraction gives one of p^(2|H|) equally likely mask pairs for every proposed message pair.')),
check=(r'''Why prove privacy of components rather than only their sums?''', r'''The attacker receives individual broadcasts. Their relationships could leak information even if the sums alone did not.'''))

card('online-simulator', 'Simulate the computation.', 'Beaver multiplication', r'''<p>The simulator receives \(C,\boldsymbol x_C,y\) and builds the required record in protocol order.</p>
<p>For a corrupted owner, it generates a complete sharing with the known input total, including the owner's random choices. For an honest owner, it samples only coalition-visible components uniformly, as justified by additive privacy. It also samples coalition preprocessing components from their proved distribution.</p>
<p>At local gates, it performs the real arithmetic. At multiplication, it calculates corrupted holders' broadcasts from their stored components and samples honest broadcasts from the uniform joint distribution just proved. Summing them gives \(\delta,\varepsilon\); the genuine output-share formula then updates corrupted holders' components.</p>
<p>Each step uses the previous record, preserving the relationships between messages and local calculations. The final opening remains: its components must sum to the supplied answer \(y\), which the next card handles.</p>''', ('L pp. 3,8',), ('constructive input and gate simulator', 'correlated state preservation'), ('mask-privacy',),
reasoning=(('The simulated history obeys all known arithmetic constraints', 'Input totals and corrupted broadcasts are computed from the known inputs and state, while only proven-uniform unseen messages are sampled.'),),
check=(r'''Why not sample every share independently?''', r'''A corrupted owner knows its input and full outgoing list, whose sum must match that input.'''))

card('output-refresh', 'Simulate the final opening.', 'Beaver multiplication', r'''<p>The final broadcasts must reveal the answer \(y\). To reproduce them without honest inputs, we add a step to the lecture: prepare an independent sharing \([0]=\boldsymbol r\), then holder \(i\) announces</p>
\[\widehat z_i=z_i+r_i.\]
<p>The answer stays unchanged because the added components sum to zero:</p>
\[\begin{aligned}\sum_i\widehat z_i&=\sum_i z_i+\sum_i r_i\\&=y+0=y.\end{aligned}\]
<p>Fix the coalition's refresh components. Honest refresh components are uniform subject to their sum. Adding fixed honest output components shifts these possibilities one-to-one. Thus honest announcements are uniform subject to totaling</p>
\[y-\sum_{i\in C}\widehat z_i.\]
<p>The simulator knows this total. It samples all but one honest announcement uniformly and sets the last to complete the sum. This distribution is the same for every hidden output state, completing the full-view simulation.</p>
<p>If everyone is corrupted, the simulator runs the protocol with all known inputs.</p>''', ('L pp. 4,8; teaching addition',), ('independent zero-sharing refresh', 'output-conditioned simulation'), ('online-simulator',),
reasoning=(('The output refresh leaves the answer unchanged', 'The added components sum to zero.'), ('Final honest announcements are simulatable from the allowed output', 'A one-to-one shift of the uniform zero-sharing completions gives uniform announcements with a total fixed by y and corrupted announcements.')),
check=(r'''Two announcements must sum to \(8\); the first is \(12\). What is the second?''', r'''It is \(8-12=-4=13\) modulo \(17\). The last choice must preserve the required total.'''))

card('mask-reuse', 'Why masks cannot be reused.', 'Beaver multiplication', r'''<p>Suppose one mask \(a\) hides private values \(x^{(1)},x^{(2)}\), where superscripts label two uses. Subtracting their public openings gives</p>
\[\begin{gathered}\delta^{(2)}-\delta^{(1)}\\=(x^{(2)}-a)-(x^{(1)}-a)\\=x^{(2)}-x^{(1)}.\end{gathered}\]
<p>The mask cancels. If either secret is known, addition recovers the other.</p>
''' + reuse_lab() + r'''
<p>As in the earlier zero-output example, this private difference can vary while the permitted result stays fixed. Each opening alone is uniform, but the second is not independent after the first is known.</p>
<p>Every multiplication therefore consumes a fresh independently generated triple. Redistributing the same mask into new shares cannot help: subtracting the openings would still cancel that mask.</p>''', ('L p. 7', 'W Q3, pp. 3–4'), ('mask-reuse attack', 'fresh independent triples'), ('output-refresh',),
reasoning=(('Reused masking exposes a private difference', 'Subtracting the two openings cancels the identical random term, leaving a quantity that need not follow from the intended output.'),),
check=(r'''What do openings 2 and 6 reveal?''', r'''The second secret minus the first is \(6-2=4\) modulo 17, even without recovering the mask.'''))

card('offline-and-cost', 'Prepare triples; count messages.', 'Beaver multiplication', r'''<p>The lecture replaces the dealer through <strong>homomorphic encryption</strong>: calculations on encrypted inputs produce an encrypted result. Parties encrypt their mask components and evaluate an encryption of \(ab\). A shared decryption key lets a separate protocol return shares of \(ab\), without exposing it. Security of this setup requires additional computational assumptions.</p>
<p>Let \(G\) count all gates, \(M\) secret multiplications, and \(n\) holders. Two opening components per holder per multiplication give \(2nM\) field-element broadcasts. Delivering each to \(n-1\) recipients costs \(2n(n-1)M\) field elements.</p>
<p>One element needs \(\lceil\log_2p\rceil\) bits: the smallest integer \(b\) with \(2^b\ge p\). These counts exclude input sharing, final opening and preprocessing.</p>
<p>For fixed \(n\), local work grows linearly with \(G\). Independent multiplication gates can share an opening round; a gate needing an earlier result must wait. Message volume and number of sequential rounds therefore measure different costs.</p>''', ('L pp. 7–8', 'W Q3(b), pp. 3–4'), ('homomorphic preprocessing outline', 'online cost units', 'multiplication rounds'), ('mask-reuse',),
reasoning=(('Each multiplication contributes two broadcasts per holder', 'The Beaver protocol opens two shared differences, yielding 2nM components and n−1 separate deliveries per broadcast.'),),
check=(r'''For three holders and two independent multiplications, count the opening costs.''', r'''They broadcast \(2\cdot3\cdot2=12\) components in one round; independent gates can open together.'''))

card('beaver-square', 'Square using one opening.', 'Beaver multiplication', r'''<p><strong>HW6 Q3(b).</strong> To compute \([x^2]\), let the dealer supply independently randomized sharings \([a]\) and \([a^2]\) of one uniform mask and its square. Holder \(i\) receives components \(a_i,w_i\).</p>
<p>Each holder broadcasts \(\delta_i=x_i-a_i\). Their sum gives public \(\delta=x-a\). Then</p>
\[\begin{gathered}\delta(x+a)+a^2\\=(x-a)(x+a)+a^2\\=x^2-a^2+a^2=x^2.\end{gathered}\]
<p>Compute \(z_i=\delta(x_i+a_i)+w_i\) locally. Summing these components gives the left side, hence the desired square.</p>
<p>For every total \(a^2\), additive privacy makes the observed square-sharing tuple equally likely. It therefore does not bias the mask, and our masked-opening argument applies.</p>
<p>Opening one value instead of two halves payload from \(2n\) to \(n\) field elements. Both protocols already open their values simultaneously, so each needs one opening round.</p>''', ('W Q3(b), pp. 3–4',), ('specialized Beaver square', 'one-opening derivation', 'payload versus rounds'), ('offline-and-cost',),
reasoning=(('One masked opening suffices to share x squared', 'Expanding (x−a)(x+a)+a² cancels a², and summing the proposed components gives that expression.'),),
check=(r'''Does HW6 Q3(b) halve the number of rounds?''', r'''No. It halves opening payload, from \(2n\) to \(n\) components. Both versions already need only one opening round.'''))

card('polynomial-preprocessing', 'Evaluate a polynomial privately.', 'Beaver multiplication', r'''
<p>A <strong>polynomial</strong> adds powers of a variable multiplied by numbers called <strong>coefficients</strong>. Its <strong>degree</strong> is the highest power with a nonzero coefficient.</p>
<p><strong>HW6 Q3(c).</strong> Let \(f(X)=\sum_{k=0}^{d}\beta_kX^k\) have public coefficients \(\beta_k\) and degree \(d\). The dealer chooses uniform \(a\), then independently shares \(a,a^2,\ldots,a^d\): exactly \(d\) components per holder.</p>
<p>Open only \(\delta=x-a\), so \(x=\delta+a\). Expanding \(k\) copies of this sum gives</p>
\[x^k=\sum_{j=0}^{k}\binom{k}{j}\delta^{k-j}a^j.\]
<p>The integer \(\binom{k}{j}\) counts ways to select \(a\) from \(j\) of the \(k\) factors; the others contribute \(\delta\). For \(k=2\), this is \(\delta^2+2\delta{}a+a^2\).</p>
<p>Every multiplier of \([a^j]\) is now public. Holders combine their preprocessed components locally to form \([x^k]\), then compute</p>
\[[f(x)]=\sum_{k=0}^{d}\beta_k[x^k].\]
<p>Share public \([a^0]=[1]\) as \((1,0,\ldots,0)\). Independent sharings give the coalition the same observation probabilities for every \(a\); those shares therefore preserve masking.</p>
''', ('W Q3(c), p. 4',), ('polynomial preprocessing', 'binomial expansion', 'public constant term'), ('beaver-square',),
reasoning=(('Preprocessed powers replace secret multiplications after one opening', 'Binomial expansion expresses every needed x power as a public linear combination of the supplied a powers.'),),
check=(r'''What happens for degree \(d=0\)?''', r'''The public constant \(\beta_0\) needs no dealer components or opening. Share it as \((\beta_0,0,\ldots,0)\).'''))

card('malicious-guarantees', 'Understand malicious attacks.', 'Malicious behavior', r'''<p>Suppose the correct output components are \(z_1,\ldots,z_n\). In <strong>HW6 Q2(a)</strong>, a malicious holder sees the other openings and wants result \(b\). It announces</p>
\[\widehat z_i=b-\sum_{j\ne i}z_j.\]
<p>The reconstructed sum is then \(b\). Authentication identifies the liar but does not make its message correct. Even without waiting, an offset \(z_i+\Delta\) changes the answer by nonzero \(\Delta\).</p>
<p>Malicious MPC distinguishes <strong>privacy</strong> (no extra information), <strong>correctness</strong> (valid accepted answers), <strong>input independence</strong> (no choosing inputs from hidden honest inputs), and <strong>fairness</strong> (no learning the result alone).</p>
<p>The last sender can reconstruct from others' shares and its own, then withhold its share. Others cannot reconstruct. HW6 Q2 excludes this abort; the lecture discusses it.</p>
<p>Under suitable assumptions, general MPC protects the first three properties against \(n-1\) corrupt parties. Its general fairness guarantee needs an honest majority.</p>''', ('L pp. 8–9', 'W Q2(a,c), pp. 1–2'), ('output manipulation', 'malicious security goals', 'fairness and abort scope'), ('polynomial-preprocessing',),
reasoning=(('A last sender can force a chosen result', 'Substituting its selected component makes the sum equal b.'), ('Fixing message time alone does not ensure correctness', 'A predetermined nonzero component offset also changes the reconstructed result.')),
check=(r'''HW6 Q2(c): can a message fixed in advance still corrupt the answer?''', r'''Yes. Fixing \(z_i+\Delta\), with \(\Delta\ne0\), changes the total from \(y\) to \(y+\Delta\).'''))

card('commitments-channel', 'Fix messages before revealing them.', 'Malicious behavior', r'''<p>A <strong>commitment</strong> fixes a hidden message. To open it, reveal the message and the random choices used to construct it; recipients check consistency. <strong>Hiding</strong> conceals the message; <strong>binding</strong> prevents opening a different message.</p>
<p><strong>HW6 Q2(b)</strong> proposes <strong>Push</strong>, which privately records a message, and <strong>Pull</strong>, which releases it after everyone pushes. Its proposed implementation is:</p>
<table><thead><tr><th>Stage</th><th>Each participant</th></tr></thead><tbody><tr><th>Push</th><td>Broadcast a message commitment.</td></tr><tr><th>Pull</th><td>After everyone commits, reveal and check all openings.</td></tr></tbody></table>
<p>This fixes choices before messages become visible, but does not validate their values. For example, copying another commitment may force matching messages; hiding and binding alone do not rule this out. A sender may refuse to open unless cooperation is assumed, as in HW6.</p>''', ('W Q2(b,c), p. 2', 'L pp. 8–9'), ('commitment properties', 'Push Pull schedule', 'fixed messages versus independent messages'), ('malicious-guarantees',),
reasoning=(('Commitment scheduling prevents a later cleartext choice', 'Binding fixes the message before the opening phase, while hiding withholds honest cleartexts during commitment.'),),
check=(r'''Does a commitment prove that its share is correct?''', r'''No. It proves consistency with a fixed message; that message may have been wrong from the beginning.'''))

card('authenticated-shares', 'Authenticate shared values.', 'Malicious behavior', r'''<p>Fixed messages can still contain false shares. <strong>HW6 Q2(d)</strong> therefore introduces a uniform shared secret key \(a\), distinct from the earlier Beaver mask. Each shared value \([x]\) has a shared <strong>authentication tag</strong> \([t]\) satisfying</p>
\[t=a x.\]
<p>Holder \(i\) receives only components \(x_i,t_i,a_i\). Correct, randomly shared setup is assumed. The relation will let us check an opened value without revealing the key.</p>
<p>If \([y]\) has tag \([u]\), adding tag components authenticates addition because</p>
\[\begin{aligned}t+u&=a x+a y\\&=a(x+y).\end{aligned}\]
<p>The product needs tag \(a xy\). Securely multiplying \([t]\) by \([y]\) supplies it because \(t y=(a x)y\); alternatively multiply \([x]\) by \([u]\).</p>
<p>This algebra specifies the required checks. A complete malicious protocol must also enforce correct setup and multiplication despite false messages; the identities alone do not prove that security.</p>''', ('W Q2(d), pp. 2–3', 'L p. 9'), ('global key and authentication tag', 'tag addition', 'product-tag requirements'), ('commitments-channel',),
reasoning=(('Tag addition authenticates the sum', 'Distributivity converts t+u into a(x+y).' ), ('A product tag needs protected multiplication', 'The required identity ty=axy involves two shared values and cannot be computed by local component multiplication.')),
check=(r'''HW6 Q2(d): why not use \(tu\) as the product tag?''', r'''It equals \(a^2xy\), with an extra key factor. Use \(t y\) or \(xu\) instead.'''))

card('mac-security', 'Check the opened value.', 'Malicious behavior', r'''
<p>The tag relation \(t=ax\) gives a way to test an opening. Let \(\widehat x\) be its announced value. Each holder fixes and then reveals one check component</p>
\[z_i=\widehat xa_i-t_i.\]
<p>Accept when their sum is zero. For an honest opening \(\widehat x=x\), the tag relation gives</p>
\[\begin{aligned}
\sum_i z_i&=x\sum_ia_i-\sum_it_i\\
&=xa-t=0.
\end{aligned}\]
<p>This does not require each component to be zero. We must therefore explain the privacy of the whole revealed vector.</p>
<p>Fix the key components and suppose the tag components were chosen uniformly subject to total \(a x\). For every proposed zero-sum check vector \(\boldsymbol z\), there is exactly one compatible tag vector:</p>
\[t_i=xa_i-z_i.\]
<p>These vectors are equally likely, so the check vector is uniform among zero-sum vectors, regardless of the key. If a coalition already knows its key and tag components, its own checks are fixed; the remaining checks are still uniform subject to completing the required sum. They give no further key information.</p>
''', ('W Q2(e), p. 3',), ('authenticated opening check', 'joint check-vector privacy'), ('authenticated-shares',),
reasoning=(('Honest openings pass the sum check', 'The component sum equals xa−t, which vanishes by authentication.'), ('The revealed vector adds no key information', 'Reversing the component equation maps every proposed zero-sum check vector to exactly one equally likely tag vector, including after known components are fixed.')),
check=(r'''Must each check component be zero?''', r'''No. Modulo 17, \((3,5,9)\) sums to zero. The privacy proof must cover the whole visible vector.'''))

card('mac-forgery', 'Analyze a forged opening.', 'Malicious behavior', r'''
<p>Suppose an attacker changes an output component by \(\Delta\ne0\). The reconstructed value becomes \(x+\Delta\). If everyone computes the prescribed checks, their sum is</p>
\[\begin{gathered}
(x+\Delta)a-t\\
=xa+\Delta a-a x\\
=\Delta a.
\end{gathered}\]
<p>To make the sum zero, the attacker must subtract a correction \(\gamma=\Delta a\) from its check. For each fixed guess \(\gamma\), division by nonzero \(\Delta\) identifies exactly one compatible key:</p>
\[a=\gamma/\Delta.\]
<p>Assume the hidden key is still uniform given the prior record. Exactly one of its \(p\) equally likely values matches the fixed correction, so the blind forgery succeeds with probability \(1/p\).</p>
<p>The schedule matters. If the attacker first sees all honest check messages, it can simply announce the negative of their sum, without knowing the key. This is why check messages must be fixed before honest checks are revealed.</p>
<p>The source says “must know the key,” but a correct blind guess remains possible.</p>
''', ('W Q2(e), p. 3',), ('MAC forgery relation', 'one-over-field-size probability', 'fixed-before-reveal assumption'), ('mac-security',),
reasoning=(('One fixed correction succeeds for exactly one key', 'The nonzero offset has an inverse, so γ=Δa has the unique solution a=γ/Δ.'), ('Late check selection defeats the intended test', 'After honest checks are known, their negative sum is an accepting corrupted contribution.')),
check=(r'''With \(p=17,\Delta=2,\gamma=6\), which key permits forgery?''', r'''Only \(a=6/2=3\). The fixed guess therefore succeeds for one of 17 uniform keys.'''))

card('threshold-definition', 'Define threshold sharing.', 'Threshold sharing', r'''<p>A <strong>threshold scheme</strong> permits recovery from any \(t\) of \(n\) shares, while hiding the secret from smaller groups.</p>
<section class="statement"><h2>Definition 3 · Threshold sharing</h2><p>For \(1\le t\le n\), randomized \(\operatorname{Gen}(n,t,\alpha)\) returns indexed shares of \(\alpha\) from secret set \(\mathcal Z\). Efficient \(\operatorname{Recons}\) recovers \(\alpha\) from every choice of \(t\) generated shares.</p>
<p>For every two secrets \(\alpha,\alpha'\) and every fixed set \(S\) of \(t-1\) indices, perfect privacy requires</p>
\[\begin{gathered}\operatorname{Gen}(n,t,\alpha)[S]\\\equiv\operatorname{Gen}(n,t,\alpha')[S].\end{gathered}\]</section>
<p>The bracketed set selects observed components; \(\equiv\) means identical whole distributions. Generation randomness therefore gives every proposed observation the same probability for either secret.</p>
<p>A smaller group's view discards components from such an observation. Equal distributions stay equal after the same deletion, so privacy extends to smaller groups. Merely leaving several possible secrets is insufficient: narrowing their possibilities could already leak information.</p>''', ('L Definition 3, p. 9',), ('threshold algorithms', 'correctness quantifiers', 'perfect distributional privacy'), ('mac-forgery',), ('def-threshold',),
reasoning=(('Privacy extends to smaller coalitions', 'Their observations are fixed projections of larger observations whose distributions already agree.'),),
check=(r'''What does 3-out-of-5 require?''', r'''Every three valid shares reconstruct. Every pair has secret-independent observation probabilities, which also protects individual shares.'''))

card('shamir-generation', 'Construct Shamir shares.', 'Threshold sharing', r'''
<p>Recovering a polynomial from enough points will let some holders reconstruct without requiring everyone. Shamir uses the lecture's \(f(X)\) for this polynomial: its constant coefficient is the secret, and its other coefficients are random.</p>
''' + statement('Definition 4 · Shamir sharing', r'''
<p>Choose prime \(p>n\) and secret \(\alpha\in\mathbb F_p\). Independently choose uniform \(a_1,\ldots,a_{t-1}\), then define</p>
\[f(X)=\alpha+\sum_{j=1}^{t-1}a_jX^j.\]
<p>Holder \(P_i\) receives \(s_i=(i,y_i)\), where \(y_i=f(i)\). From any \(t\) shares, recover the polynomial and return \(f(0)\).</p>
''') + r'''
<p>The variable \(X\) names an evaluation position. At zero, all positive powers vanish, leaving \(f(0)=\alpha\). Shares use positions \(1,\ldots,n\); \(p>n\) keeps them distinct and nonzero modulo \(p\).</p>
<p>For threshold \(t=2\), secret \(\alpha=3\), and sampled slope \(a_1=1\), we get \(f(X)=3+X\). The first shares are \((1,4)\) and \((2,5)\). The degree is <strong>at most</strong> \(t-1\), since sampled coefficients may be zero. We now need to prove that enough points determine the polynomial uniquely.</p>
''', ('L Definition 4, p. 10',), ('polynomial coefficients and degree', 'Shamir generation', 'distinct nonzero positions'), ('threshold-definition',), ('def-shamir',),
reasoning=(('The secret is the polynomial value at zero', 'All positive powers vanish at X=0, leaving the fixed constant coefficient.'), ('Specified share positions stay valid', 'p>n keeps positions 1 through n distinct and excludes the secret position zero.')),
check=(r'''Why exclude position zero?''', r'''The share \((0,f(0))=(0,\alpha)\) would directly reveal the secret.'''))

card('interpolation-lemma', 'Prove polynomial interpolation.', 'Threshold sharing', r'''
''' + statement('Lemma 2 · Interpolation', r'''
<p>Any \(t\) points \((x_i,y_i)\) with distinct field positions determine exactly one polynomial of degree at most \(t-1\).</p>
''') + r'''
<p>Let \(I\) index the known points \((x_i,y_i)\). The <strong>Lagrange basis polynomial</strong> for point \(i\) equals \(1\) there and \(0\) at the others:</p>
\[\lambda_i(X)=\prod_{j\in I\setminus\{i\}}
\frac{X-x_j}{x_i-x_j}.\]
<p>Each other position contributes a factor. Distinct positions make denominators nonzero, so division is valid. At \(X=x_i\), every factor is \(1\); at another known position, one is \(0\). Therefore</p>
\[f(X)=\sum_{i\in I}y_i\lambda_i(X)\]
<p>takes every required value and has degree at most \(t-1\): each product has that many linear factors.</p>
<p>For uniqueness, subtract two proposed polynomials. The difference vanishes at all \(t\) positions. By the polynomial factor rule, each zero at \(x_i\) contributes a factor \(X-x_i\). A nonzero difference would have degree at least \(t\), contradicting the bound; therefore it is zero.</p>
''', ('L p. 10', 'W Q4(a), Q1(c)'), ('Lagrange construction', 'interpolation uniqueness', 'polynomial root factor rule'), ('shamir-generation',), ('lemma-interpolation',),
reasoning=(('The Lagrange sum matches each specified value', 'Exactly one basis value is 1 and all the others are 0 at each sample position.'), ('The interpolant is unique', 'A nonzero difference would have t distinct linear root factors but degree at most t−1.')),
check=(r'''HW6 Q1(c): do arbitrary points guarantee degree exactly \(d\)?''', r'''No. Repeated positions may conflict; distinct points may determine a lower-degree polynomial, such as a constant.'''))

card('vandermonde-system', 'Read the matrix formulation.', 'Threshold sharing', r'''<p>The lecture also recovers the coefficients through simultaneous equations. A <strong>matrix</strong> arranges their numbers in rows and columns. For \(f(X)=a_0+a_1X\), the observations \((1,4),(2,5)\) give</p>
\[\begin{pmatrix}1&1\\1&2\end{pmatrix}\begin{pmatrix}a_0\\a_1\end{pmatrix}=\begin{pmatrix}4\\5\end{pmatrix}.\]
<p>Matrix multiplication multiplies each row by the coefficient column and adds its products. The rows mean \(a_0+a_1=4\) and \(a_0+2a_1=5\). Subtracting these equations gives \(a_1=1\), then \(a_0=3\).</p>
<p>For \(t\) points, row \(i\) is \((1,x_i,\ldots,x_i^{t-1})\). This <strong>Vandermonde matrix</strong> \(\boldsymbol V\) gives \(\boldsymbol V\boldsymbol a=\boldsymbol y\), with coefficient vector \(\boldsymbol a\) and observed-value vector \(\boldsymbol y\).</p>
<p>For a square matrix, a nonzero <strong>determinant</strong> guarantees unique solutions. The lecture supplies</p>
\[\begin{gathered}\det(\boldsymbol V)\\=\prod_{1\le i<j\le t}(x_j-x_i).\end{gathered}\]
<p>Distinct positions make every factor nonzero. The coefficients are therefore unique: \(\boldsymbol a=\boldsymbol V^{-1}\boldsymbol y\), where the inverse reverses multiplication by \(\boldsymbol V\).</p>''', ('L p. 10',), ('matrix-vector multiplication', 'Vandermonde system', 'supplied determinant criterion'), ('interpolation-lemma',),
reasoning=(('Distinct positions give a unique coefficient solution', 'The stated Vandermonde determinant is a product of nonzero field differences, so the supplied uniqueness criterion applies.'),),
check=(r'''What does a repeated position do?''', r'''It repeats a row and makes a determinant factor zero. Equations may then repeat or conflict, so uniqueness can fail.'''))

card('shamir-reconstruction', 'Reconstruct the secret.', 'Threshold sharing', r'''
<p>The secret is \(f(0)\), so we can evaluate the interpolation formula at zero without recovering every coefficient. For Shamir positions named by their indices, let \(I\) be the chosen \(t\) holders and define public weights</p>
\[\lambda_i(0)=
\prod_{j\in I\setminus\{i\}}\frac{-j}{i-j}.\]
<p>Substituting zero into the interpolation sum gives</p>
\[\begin{aligned}\alpha&=f(0)\\&=\sum_{i\in I}\lambda_i(0)f(i).\end{aligned}\]
<p>For \(I=\{1,2\}\), the first weight is \((-2)/(1-2)=2\), and the second is \((-1)/(2-1)=-1\). With shares \((1,4),(2,5)\), reconstruction is \(2\cdot4-5=3\).</p>
<p>The weights use only public positions. The uniqueness lemma proves this works for every valid threshold set: the interpolated polynomial must be the one used to generate those shares, so its value at zero must be the original secret.</p>
<p>A share's position is therefore essential. Ordinary Shamir sharing does not check whether a malicious participant supplied the correct value at that position.</p>
''', ('L pp. 10–11', 'W Q4(a), p. 4'), ('public reconstruction weights', 'Shamir correctness', 'valid indexed shares'), ('vandermonde-system',),
reasoning=(('The reconstruction weights recover the secret', 'Evaluating the already proved interpolation identity at zero gives the stated weighted sum.'),),
check=(r'''Reconstruct from \((1,7),(2,11)\).''', r'''The same positional weights give \(2\cdot7-11=3\).'''))

card('shamir-privacy', 'Prove Shamir privacy.', 'Threshold sharing', r'''<section class="statement"><h2>Lemma 3 · Shamir privacy</h2><p>Reconstruction proves correctness. Every coalition of \(t-1\) holders also has perfect privacy.</p></section>
<p>Fix secret \(\alpha\) and \(t-1\) distinct nonzero positions \(S\). Any proposed observed tuple \(\boldsymbol z\), with \((0,\alpha)\), specifies \(t\) distinct points.</p>
<p>Interpolation fixes one polynomial, hence one coefficient list \((a_1,\ldots,a_{t-1})\). Each of the \(p^{t-1}\) lists is equally likely. For observed values \(\boldsymbol y_S\),</p>
\[\Pr[\boldsymbol y_S=\boldsymbol z]=1/p^{t-1}.\]
<p>This probability does not depend on the secret, so observations favor no candidate secret over another.</p>
''' + shamir_lab() + r'''''', ('L Lemma 3, p. 11',), ('full Shamir privacy proof', 'equally likely coefficient lists'), ('shamir-reconstruction',), ('lemma-shamir',),
reasoning=(('The full observation distribution is secret-independent', 'A proposed observation and secret select exactly one equally likely coefficient list for every candidate secret.'),),
check=(r'''For \(t=2\), why is \(f(1)=4\) equally likely for every secret?''', r'''Each secret needs exactly one slope, \(a_1=4-\alpha\), among 17 uniform possibilities. Its probability is therefore \(1/17\).'''))

card('group-operations', 'Understand cyclic groups.', 'Threshold signatures', r'''
<p>A <strong>group</strong> has a multiplication operation that stays inside its set and allows regrouping. Its identity leaves other elements unchanged; each element has an inverse whose product with it gives that identity. A <strong>cyclic</strong> group is generated by repeatedly multiplying one element \(g\), its <strong>generator</strong>. Its <strong>order</strong> is the number of elements.</p>
<p>For a concrete example, use multiplication modulo 11 and generator 3. Its successive powers are</p>
\[\begin{gathered}
3^0=1,\quad3^1=3,\\3^2=9,\quad3^3\equiv5,\\
3^4\equiv4\pmod {11}.
\end{gathered}\]
<p>Next, \(3^5=1\) modulo 11, and the pattern repeats. These values form a group of prime order \(p=5\). Exponents wrap modulo 5. The representation modulus 11 differs from the group order 5.</p>
<p>In general, write \(G\) for a prime-order group and \(g\) for its generator. Recovering the exponent \(a\) from \(g^a\) is the <strong>discrete logarithm problem</strong>. This tiny example is easy; cryptographic systems assume appropriately large groups make recovery difficult while multiplication remains efficient.</p>
''', ('W Q4(b,c), p. 5',), ('cyclic group', 'generator and prime order', 'exponent domain', 'discrete logarithm'), ('shamir-privacy',),
reasoning=(('Exponents repeat modulo the group order', 'The concrete five-element cycle returns to identity at the fifth power, distinguishing exponent modulus from representation modulus.'),),
check=(r'''Why is \(3^7=3^2\) in this group?''', r'''Because \(3^5=1\), so \(3^7=3^5\cdot3^2=9\) modulo 11. Exponents repeat modulo the order 5.'''))

card('exponent-interpolation', 'Interpolate values in exponents.', 'Threshold signatures', r'''
<p>Use a group whose order \(p\) matches Shamir's field \(\mathbb F_p\). For group element \(h\), powers obey \(h^ah^b=h^{a+b}\) and \((h^a)^k=h^{ak}\). Thus public exponentiation multiplies a hidden exponent by a known weight, and group multiplication adds the resulting exponents.</p>
<p><strong>HW6 Q4(b).</strong> Suppose \(\omega\) has degree at most \(t-1\), and we know \(h^{\omega(i)}\) at \(t\) distinct positions \(i\in I\). We want \(h^{\omega(i^\ast)}\) at another public position \(i^\ast\). The superscript star merely marks the requested position.</p>
<p>Interpolation gives \(\omega(i^\ast)=\sum_{i\in I}\lambda_i(i^\ast)\omega(i)\), using the basis polynomials already defined. Apply the exponent rules:</p>
\[\begin{gathered}
\prod_{i\in I}\bigl(h^{\omega(i)}\bigr)^{\lambda_i(i^\ast)}\\
=h^{\sum_{i\in I}\lambda_i(i^\ast)\omega(i)}\\
=h^{\omega(i^\ast)}.
\end{gathered}\]
<p>Weights depend only on public positions. Calculations use encoded values without finding discrete logarithms. For Shamir polynomial \(\omega\) with \(\omega(0)=\alpha\), choosing \(i^\ast=0\) gives \(h^\alpha\), without reconstructing the secret.</p>
''', ('W Q4(b), p. 5',), ('interpolation in exponents', 'arbitrary target position', 'public weights'), ('group-operations',),
reasoning=(('Public group operations implement the weighted exponent sum', 'Exponentiation applies each interpolation weight and multiplication adds those weighted exponents, yielding the interpolation identity.'),),
check=(r'''Combine encoded values at positions 1 and 2 to recover position zero.''', r'''Compute \((h^{\omega(1)})^2(h^{\omega(2)})^{-1}\), using the group inverse for the negative weight. This gives \(h^{2\omega(1)-\omega(2)}=h^{\omega(0)}\).'''))

card('bls-interface', 'Define BLS signatures.', 'Threshold signatures', r'''
<p>A <strong>digital signature</strong> lets a key owner authorize a message so anyone with its public key can verify it. Here a hash function \(H\) maps messages to group elements. HW6 assumes an efficient relation checker \(O_{\mathrm{DDH}}\): given \(g^a,g^b,g^c\), it accepts exactly when \(c=ab\) modulo the group order.</p>
''' + statement('HW6 Definition 1 · BLS signatures', r'''
<p><strong>KeyGen:</strong> choose uniform \(\alpha\in\mathbb F_p\). The secret key is \(\alpha\); the public key is \(\operatorname{pk}=g^\alpha\).</p>
<p><strong>Sign:</strong> for message \(m\), return \(\sigma=H(m)^\alpha\).</p>
<p><strong>Verify:</strong> accept when \(O_{\mathrm{DDH}}(\operatorname{pk},H(m),\sigma)=1\).</p>
''') + r'''
<p>For correctness, write \(H(m)=g^b\). A genuine signature is then \(g^{\alpha b}\), exactly the relation checked above. Neither signer nor verifier needs to recover \(b\).</p>
<p>The homework assumes a suitable pairing-based group that supplies this checker; its internal construction is outside the course. <strong>Unforgeability</strong> additionally means an efficient attacker cannot sign a new message with more than negligible probability, even after seeing signatures on chosen other messages. Correct verification alone does not prove that security property.</p>
''', ('W Definition 1, p. 5',), ('BLS algorithms', 'DDH relation checker', 'signature correctness and unforgeability'), ('exponent-interpolation',), ('def-bls',),
reasoning=(('An honestly produced signature passes verification', 'Expressing the hashed group element as g^b turns its signature into g^(αb), the exact relation tested.'),),
check=(r'''Must the relation checker reveal the exponents?''', r'''No. Its interface tests their relation without solving the general discrete-log problem.'''))

card('threshold-signatures', 'Combine partial signatures.', 'Threshold signatures', r'''
<p><strong>HW6 Q4(c).</strong> With \(N<p\) signers, any \(t\) should produce one ordinary BLS signature.</p>
<p><strong>KeyGen:</strong> a trusted generator chooses \(\alpha\), shares it with Shamir polynomial \(f\), and gives signer \(i\) secret component \(\alpha_i=f(i)\). Publish \(\operatorname{pk}=g^\alpha\) and indexed public components \(\operatorname{pk}_i=g^{\alpha_i}\).</p>
<p><strong>Sign:</strong> each signer returns \(\sigma_i=H(m)^{\alpha_i}\) for the same message \(m\).</p>
<p><strong>Combine:</strong> for a threshold set \(I\) of valid components, compute the public weights for those indices and return</p>
\[\begin{aligned}
\sigma&=\prod_{i\in I}\sigma_i^{\lambda_i(0)}\\
&=H(m)^{\sum_{i\in I}\lambda_i(0)\alpha_i}\\
&=H(m)^\alpha.
\end{aligned}\]
<p>The second line applies exponent rules; the third uses Shamir reconstruction. <strong>Verify</strong> therefore uses the ordinary BLS verification algorithm under \(\operatorname{pk}\).</p>
<p>The final key and signature each remain one group element, regardless of signer count. This assumes an honest key generator and authentic public components.</p>
''', ('W Q4(c), pp. 5–6',), ('threshold BLS four algorithms', 'combination correctness', 'constant final size'), ('bls-interface',),
reasoning=(('Threshold combination yields an ordinary BLS signature', 'The weighted group product sums secret exponents exactly as Shamir reconstruction recovers α.'),),
check=(r'''May the combiner reuse weights from different signer indices?''', r'''No. Interpolation weights depend on the selected positions. Wrong weights generally produce the wrong exponent.'''))

card('checking-signature-shares', 'Check partial signatures.', 'Threshold signatures', r'''<p><strong>HW6 Q4(d).</strong> Check each partial signature under that signer's established public component:</p>
\[O_{\mathrm{DDH}}(\operatorname{pk}_i,H(m),\sigma_i)=1.\]
<p>This is ordinary BLS verification with secret exponent \(\alpha_i\). It accepts precisely \(\sigma_i=H(m)^{\alpha_i}\). Reject invalid contributions, then combine \(t\) valid, distinctly indexed contributions for the same message.</p>
<p>Fewer than \(t\) scalar Shamir components reveal nothing about \(\alpha\), but an attacker also sees public group encodings and signing interactions. Those encodings require computational protection: sufficiently powerful computation could recover their exponents.</p>
<p>Full security therefore needs BLS hardness and a threshold-signature argument covering this entire public view. HW6 gives an informal argument, not that complete proof. Shamir's scalar privacy alone does not establish unforgeability.</p>
<p>Rejecting faulty contributions does not replace them: producing a signature still requires enough valid contributions to arrive.</p>''', ('W Q4(c,d), p. 6',), ('partial signature verification', 'public-view security qualification', 'threshold availability'), ('threshold-signatures',),
reasoning=(('Partial verification enforces the signer-specific exponent', 'Substituting pk_i=g^(α_i) into ordinary BLS verification tests the required contribution.'), ('Scalar privacy alone is not threshold unforgeability', 'The actual public view also contains group encodings and signing interactions absent from the scalar-sharing statement.')),
check=(r'''Can two valid contributions complete a 3-out-of-5 signature?''', r'''No. Detecting the faulty contributions does not supply the missing third valid one.'''))

ALIASES = {
    'mpc-goal': 'mpc-goal', 'mpc-models': 'mpc-models',
    'simulation-definition': 'simulation-definition', 'simulation-test': 'simulation-test',
    'additive-sharing': 'additive-sharing', 'additive-privacy': 'additive-privacy',
    'input-sharing': 'input-sharing', 'shared-circuit': 'local-addition',
    'local-addition': 'local-addition', 'public-constants': 'public-constants',
    'multiplication-obstacle': 'multiplication-obstacle', 'beaver-triple': 'beaver-triple',
    'beaver-identity': 'beaver-identity', 'beaver-opening': 'beaver-protocol',
    'beaver-combine': 'beaver-protocol', 'mask-privacy': 'mask-privacy',
    'mask-reuse': 'mask-reuse', 'remove-dealer': 'offline-and-cost',
    'mpc-cost': 'offline-and-cost', 'threshold-definition': 'threshold-definition',
    'shamir-generation': 'shamir-generation', 'interpolation-lemma': 'interpolation-lemma',
    'hw6-1c': 'interpolation-lemma', 'vandermonde': 'vandermonde-system',
    'shamir-reconstruction': 'shamir-reconstruction', 'shamir-privacy': 'shamir-privacy',
    'shamir-linearity': 'shamir-reconstruction', 'hw6-4a': 'interpolation-lemma',
    'exponent-interpolation': 'exponent-interpolation', 'hw6-4b': 'exponent-interpolation',
    'bls-interface': 'bls-interface', 'hw6-4c': 'threshold-signatures',
    'hw6-4d': 'checking-signature-shares', 'hw6-1b': 'simulation-test',
    'hw6-1ai': 'additive-privacy', 'hw6-1aii': 'local-addition',
    'hw6-3a': 'beaver-protocol', 'hw6-3b': 'beaver-square',
    'hw6-3c': 'polynomial-preprocessing', 'malicious-guarantees': 'malicious-guarantees',
    'hw6-2a': 'malicious-guarantees', 'commitments-channel': 'commitments-channel',
    'hw6-2b': 'commitments-channel', 'hw6-2c': 'malicious-guarantees',
    'authenticated-shares': 'authenticated-shares', 'hw6-2d': 'authenticated-shares',
    'mac-security': 'mac-security', 'hw6-2e': 'mac-security',
}
