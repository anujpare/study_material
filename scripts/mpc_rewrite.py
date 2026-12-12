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
<p class="mpc-r-readout">Only the unseen share changes with \(\alpha\) in \(\mathbb F_{17}\).</p></div>'''


def input_diagram():
    return r'''<figure class="figure mpc-r-protocol" aria-label="Alice keeps one share and privately sends one share to Bob and one to Cara">
<div class="mpc-r-parties"><div><strong>Alice \(P_1\)</strong><span>Owns \(x_1\)</span><span>Keeps \(s_{11}\)</span></div><div><strong>Bob \(P_2\)</strong><span>Receives \(s_{12}\)</span></div><div><strong>Cara \(P_3\)</strong><span>Receives \(s_{13}\)</span></div></div>
<div class="mpc-r-message"><span class="mpc-r-half-label">\(s_{12}\)</span><svg class="mpc-r-arrow" viewBox="0 0 300 44" role="img" aria-label="Alice privately sends one share to Bob"><defs><marker id="mpc-r-input-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z"/></marker></defs><path d="M48 30H148" marker-end="url(#mpc-r-input-arrow)"/></svg></div>
<div class="mpc-r-message"><span class="mpc-r-full-label">\(s_{13}\)</span><svg class="mpc-r-arrow" viewBox="0 0 300 44" role="img" aria-label="Alice privately sends one share to Cara"><path d="M48 30H248" marker-end="url(#mpc-r-input-arrow)"/></svg></div>
<figcaption>Bob and Cara distribute their inputs in the same way.</figcaption></figure>'''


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
<p class="mpc-r-readout">Observed \(f(1)=4\) requires \(a_1=\) <output data-value="slope">1</output> in \(\mathbb F_{17}\).</p>
<div class="mpc-r-plot-label">Value \(f(X)\)</div><div class="mpc-r-fieldplot"><div class="mpc-r-y-ticks"><span>\(16\)</span><span>\(0\)</span></div><svg viewBox="0 0 280 150" class="mpc-r-shamir-plot" role="img" aria-label="Five discrete field evaluations. The observed point at one remains fixed."><path class="mpc-r-axis" d="M12 8V136H268"/><circle data-point="0" cx="20" cy="112.75" r="5"/><circle data-point="1" class="known" cx="80" cy="105" r="6"/><circle data-point="2" cx="140" cy="97.25" r="5"/><circle data-point="3" cx="200" cy="89.5" r="5"/><circle data-point="4" cx="260" cy="81.75" r="5"/></svg></div>
<div class="mpc-r-x-ticks"><span>\(0\)</span><span>\(1\)</span><span>\(2\)</span><span>\(3\)</span><span>\(4\)</span></div><div class="mpc-r-plot-label mpc-r-right">Position \(X\)</div>
</div>'''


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


card('mpc-goal', 'Calculate without collecting inputs', 'Privacy model', r'''<p>Alice, Bob and Cara want to calculate with their private numbers. Alice has \(x_1\), Bob has \(x_2\), and Cara has \(x_3\). They agree to add the first two numbers and multiply by the third:</p>
\[y=(x_1+x_2)x_3.\]
<p>For example, inputs \(4,3,2\) give \(y=14\). Everyone should learn this answer. They do not want to send one another their original numbers.</p>
<p>A trusted helper could collect the three inputs privately, calculate the answer, and return only \(y\). <strong>Secure multi-party computation</strong>, or MPC, aims to do the same job through messages between the participants.</p>
<p>The protection is precise: <strong>the messages must reveal no more than a participant's own input and the agreed answer already reveal.</strong> It does not mean learning nothing about anyone else.</p>
<p>If Alice and Bob request their sum, Alice can subtract her input and recover Bob's. A trusted helper reveals this too. MPC prevents disclosure beyond what the agreed answer reveals.</p>''', ('L pp. 1–3,5,9',), ('private joint computation', 'trusted-helper comparison', 'allowed output inference'), (),
boxes=(),
reasoning=(('MPC allows information implied by the answer', 'The visible subtraction recovers the other input from the exact sum, even with a trusted helper.'),),
check=('Can Alice recover Bob’s input from their sum?', 'Yes. If her input is \\(4\\) and the agreed sum is \\(9\\), subtraction gives Bob’s \\(5\\).'))

card('mpc-models', 'When people compare messages', 'Privacy model', r'''<p>Bob might recover Alice's input by comparing his messages with Cara's. MPC must therefore protect against <strong>participants who cooperate</strong>.</p>
<p>We name the participants \(P_1,\ldots,P_n\), where \(n\) is their number. The set \(C\) lists those controlled by the attacker, called <strong>corrupted</strong> participants. For Bob and Cara together, \(C=\{2,3\}\). This group is a <strong>coalition</strong>; \(|C|\) is its size. The attacker can combine everything its members know.</p>
<p>We first study <strong>semi-honest</strong> participants. They send the prescribed messages and choose random values as instructed, but save and analyze everything they see. Bob and Cara may compare their records afterwards.</p>
<p>We protect any coalition with \(|C|<n\), even \(n-1\) cooperating participants. Their combined inputs and the answer define what they may learn.</p>
<p>A participant who sends false values or refuses to continue is <strong>malicious</strong>. Preventing those attacks requires extra checks, which we introduce after building the basic protocol.</p>''', ('L pp. 2–3,6–8', 'W Q2 setup, p. 1'), ('pooled observer knowledge', 'coalition notation', 'semi-honest and malicious behavior'), ('mpc-goal',),
boxes=(),
reasoning=(('A coalition combines its members’ information', 'The text defines C as the controlled participants and explains that privacy must cover their combined records, including Bob and Cara comparing messages.'),),
check=('May semi-honest people compare records?', 'Yes. They may analyze everything they saved, provided they followed the protocol when generating messages.'))

card('random-choices', 'A random choice can hide one bit', 'Privacy model', r'''<p>Before calculating anything, let us see how Alice can hide a single bit \(x_1\), which is either \(0\) or \(1\). She privately chooses \(R\), with equal probability of \(0\) and \(1\). She sends her bit unchanged when \(R=0\), and flips it when \(R=1\).</p>
<p>Her message \(M\) is therefore</p>
\[M=\begin{cases}x_1,&R=0,\\1-x_1,&R=1.\end{cases}\]
<p>Suppose Bob receives \(M=1\). If Alice's bit is \(1\), this happens when she chooses \(R=0\). If her bit is \(0\), it happens when she chooses \(R=1\). Both choices have probability \(1/2\). Receiving \(0\) is equally likely for either bit as well.</p>
<p><strong>The message gives Bob no way to favor one possible input over the other.</strong> Its probabilities are the same in both cases.</p>
<p>This is a <strong>randomized</strong> procedure: repeating it with the same input can produce a different message. An equally likely choice is called <strong>uniform</strong>. A <strong>distribution</strong> simply lists the possible outcomes and their probabilities; here the messages \(0\) and \(1\) each have probability \(1/2\).</p>''', ('L p. 3; prerequisite',), ('one-bit masking example', 'randomized procedure', 'uniform selection and message distribution'), ('mpc-models',),
boxes=(),
reasoning=(('The single message has identical probabilities for either bit', 'Each input has exactly one of the two equally likely random selections leading to message one, and one leading to message zero.'),),
check=('With input \\(x_1=0\\), how often does Alice send \\(M=1\\)?', 'Half the time. This message occurs exactly when she chooses \\(R=1\\), which has probability \\(1/2\\).'))

card('simulation-test', 'Two messages can reveal a secret', 'Privacy model', r'''<p>The first message hides Alice's bit only while her choice \(R\) stays private. Suppose she now sends \(R\) to Bob too.</p>
<p>Bob can undo the procedure. If \(R=0\), he reads the original bit directly from \(M\). If \(R=1\), he flips \(M\) back. For example, \((M,R)=(1,0)\) reveals input \(1\), whereas \((1,1)\) reveals input \(0\).</p>
<p><strong>The relationship between the two random messages reveals the secret.</strong></p>
<p>This disclosure can exceed the allowed answer. In our calculation, let Bob and Cara both contribute zero. Then \(y=(x_1+0)0=0\), whatever Alice's bit is. The answer does not identify her bit, but the two messages do.</p>
<p>We must therefore check a participant's complete record: its input, random choices, received messages and output. Cryptographers call this its <strong>view</strong>. The <strong>joint distribution</strong> records the probabilities of complete combinations, such as \((M,R)\), instead of examining each message separately.</p>''', ('L pp. 3,5', 'W Q1(b), p. 1'), ('joint-message counterexample', 'allowed-information comparison', 'complete view and joint distribution'), ('random-choices',),
boxes=(),
reasoning=(('Separately uniform messages can jointly disclose a secret', 'The recipient uses the revealed selection to decide whether M is the input or its complement, while the agreed output remains zero for either input.'),),
check=('HW6 Q1(b): may every protocol also reveal equality?', 'No. A function always returning \\(0\\) reveals nothing about equality. An extra equality report would disclose more.'))

card('simulation-definition', 'Recreate the attacker’s record', 'Privacy model', r'''<p>Could a program recreate the attacker's record using only coalition inputs and the agreed answer? <strong>That would show the other inputs are unnecessary to explain what the attacker saw.</strong></p>
<p>This program is the <strong>simulator</strong>, \(\operatorname{Sim}\). Write \(\boldsymbol x=(x_1,\ldots,x_n)\) for all inputs, and \(\boldsymbol x_C\) for the coalition's inputs. The function \(f\) is the agreed calculation. The protocol is named \(\Pi\); its real record is \(\operatorname{View}_C^\Pi(\boldsymbol x)\).</p>
<section class="statement"><h2>Definition 1 · Semi-honest MPC</h2><p>There must be one efficient randomized simulator that works for every input list and every allowed coalition:</p>
\[\begin{gathered}\operatorname{Sim}(C,\boldsymbol x_C,y)\approx\operatorname{View}_C^\Pi(\boldsymbol x),\\y=f(\boldsymbol x).\end{gathered}\]</section>
<p>The symbol \(\approx\) means that real and simulated records cannot be distinguished in the required security sense. We explain those senses next.</p>
<p>Our leaking example fails: identical simulator inputs would need to produce records identifying different Alice bits. Separately, <strong>correctness</strong> requires the protocol to return \(f(\boldsymbol x)\).</p>''', ('L Definition 1, p. 3',), ('exact simulation definition', 'simulator inputs', 'correctness versus privacy'), ('simulation-test',),
boxes=('def-mpc',),
reasoning=(('Simulation bounds the information in the whole record', 'The displayed simulator gets only C, the coalition inputs and the intended result, and must reproduce the real joint distribution.'),),
check=('May the simulator receive honest inputs?', 'No. It must generate the record using only coalition inputs and the agreed answer.'))

card('security-notions', 'Three kinds of privacy', 'Privacy model', r'''<p><strong>Perfect security</strong> means every complete record has exactly the same probability in the real and simulated experiments. Even unlimited computation cannot distinguish them.</p>
<p>To allow a tiny mismatch, introduce a <strong>security parameter</strong> \(\lambda\), controlling a size such as key length. Compare how often an observer accepts real and simulated records.</p>
<p><strong>Statistical security</strong> requires the difference to be negligible for every observer, even one with unlimited computing power.</p>
<p>Here “negligible” has a precise meaning. A function \(\nu(\lambda)\) must eventually be smaller than \(1/\lambda^d\) for every fixed positive integer \(d\). Simply approaching zero is insufficient: \(1/\lambda^2\) never drops below \(1/\lambda^3\) when \(\lambda>1\).</p>
<p><strong>Computational security</strong> requires this tiny difference only for efficient observers. “Efficient” means their work grows no faster than a fixed power of the input length and security parameter. The simulator must be efficient too.</p>
<p>Our first sharing construction achieves perfect privacy.</p>''', ('L pp. 3,7–8',), ('security parameter', 'efficient computation', 'perfect statistical computational security'), ('simulation-definition',),
boxes=(),
reasoning=(('Perfect equality defeats every test', 'Equal record probabilities give the same total probability to every set of records on which a test accepts.'),),
check=('Which guarantee limits the attacker’s computing power?', 'Computational security. Perfect and statistical security cover unlimited computing power too.'))

card('field-arithmetic', 'Our calculations keep remainders', 'Privacy model', r'''<p>For secret sharing, we need a finite set of numbers that can be chosen uniformly. We use \(\mathbb F_p=\{0,1,\ldots,p-1\}\), where \(p\) is prime, and keep the remainder after each calculation. This is arithmetic <strong>modulo \(p\)</strong>.</p>
<p>Our examples use \(p=17\). Then \(14+8=22\) becomes \(5\), because \(22=17+5\). Similarly, \(3-9=-6\) becomes \(11\): adding \(17\) gives the same remainder. The symbol \(\equiv\) records equality of remainders.</p>
<p>Division means undoing multiplication. To solve \(2q=5\), find the value that multiplies \(2\) to \(1\). Since \(2\cdot9\equiv1\pmod{17}\), multiply both sides by \(9\):</p>
\[q=9\cdot5\equiv11\pmod{17}.\]
<p>Checking gives \(2\cdot11=22\equiv5\), as required. The number \(9\) is the <strong>multiplicative inverse</strong> of \(2\).</p>
<p>A prime modulus guarantees an inverse for every nonzero number. This makes \(\mathbb F_p\) a <strong>field</strong>; the lecture also writes \(\mathbb Z_p\). Zero has no inverse, since multiplying it by anything still gives zero.</p>''', ('L pp. 4,10',), ('finite field', 'modular arithmetic', 'multiplicative inverse'), ('security-notions',),
boxes=(),
reasoning=(('Modular division reverses multiplication', 'The worked inverse 2·9=1 modulo 17 produces a quotient whose product with 2 is the original value.'),),
check=('Solve \\(2q=8\\) in \\(\\mathbb F_{17}\\).', 'Multiply both sides by \\(9\\), the inverse of \\(2\\). This gives \\(q=72\\equiv4\\). Indeed, \\(2\\cdot4=8\\).'))

card('additive-sharing', 'Choose random shares, then complete the sum', 'Shared arithmetic', r'''<p>Alice wants to distribute secret \(\alpha=3\) among three people. In \(\mathbb F_{17}\), she chooses two random numbers, say \(4\) and \(9\), and chooses the last number to make their sum equal \(3\):</p>
\[3-4-9\equiv7\pmod{17}.\]
<p>She gives each person one number, called a <strong>share</strong>. Putting all three together recovers \(4+9+7\equiv3\).</p>
<section class="statement"><h2>Definition 2 · Additive sharing</h2><p>For \(n\) holders, choose \(s_1,\ldots,s_{n-1}\) uniformly and independently in \(\mathbb F_p\), then set</p>
\[s_n=\alpha-\sum_{i=1}^{n-1}s_i.\]
<p>Write \([\alpha]=(s_1,\ldots,s_n)\). Holder \(P_i\) receives only \(s_i\).</p></section>
<p>The summation sign adds the first \(n-1\) shares. <strong>Independent</strong> choices mean that knowing earlier random choices does not change the probabilities of the next one.</p>
<p>Only the last share is calculated from the others. If they sum to \(S\), all shares sum to \(S+(\alpha-S)=\alpha\). So recovery works. Next we must show that fewer shares do not reveal the secret.</p>''', ('L Definition 2, p. 4',), ('additive sharing construction', 'share-vector notation', 'reconstruction'), ('field-arithmetic',),
boxes=('def-additive',),
reasoning=(('The last component forces the required total', 'Substitution visibly cancels the sum of all randomly chosen components.'),),
check=('Share secret \\(6\\) when the first two shares are \\(4\\) and \\(9\\).', 'The last share must be \\(6-4-9\\equiv10\\). Adding the three gives \\(23\\equiv6\\), the intended secret.'))

card('additive-privacy', 'Why incomplete shares reveal nothing', 'Shared arithmetic', r'''<p>Bob and Cara see shares \(4,9\). Secret \(3\) requires missing share \(7\); secret \(6\) requires \(10\). We must show these secrets are <strong>equally likely to produce the observed shares</strong>.</p>
<section class="statement"><h2>Lemma 1 · Sharing privacy</h2><p>Any group with fewer than \(n\) shares has the same observation probabilities for every secret.</p></section>
<p>Each secret has \(p^{n-1}\) equally likely full share lists. Fix the list \(\boldsymbol z\) seen by \(k<n\) holders. Of the \(n-k\) missing shares, all but one are free; the last completes the sum. This gives \(p^{n-k-1}\) compatible lists.</p>
<p>Thus the probability of observing \(\boldsymbol z\) is</p>
\[\Pr[\boldsymbol s_C=\boldsymbol z]=\frac{p^{n-k-1}}{p^{n-1}}=\frac1{p^k}.\]
<p>Here \(\boldsymbol s_C\) lists the coalition's shares. The answer does not involve the secret, which proves privacy.</p>
''' + shares_lab(), ('L Lemma 1, p. 4', 'W Q1(a.i), p. 1'), ('coalition-view counting proof', 'information-theoretic sharing'), ('additive-sharing',),
boxes=('lemma-additive',),
reasoning=(('Every coalition tuple has secret-independent probability', 'Counting freely chosen missing components gives the displayed favorable-to-total ratio for every proposed tuple.'),),
check=('HW6 Q1(a.i): does \\(P=NP\\) break sharing?', 'No. Even unlimited computation cannot distinguish observations whose probabilities are identical for every secret.'))

card('input-sharing', 'One share from each owner', 'Shared arithmetic', r'''<p>Alice, Bob and Cara each distribute their own input using separate random choices. <strong>Each person receives one share of every input.</strong></p>
<p>We write \(s_{ij}\) for a share: \(i\) names the input's owner, and \(j\) names its recipient. Alice's shares satisfy \(x_1=s_{11}+s_{12}+s_{13}\). She keeps \(s_{11}\) and sends the others privately:</p>
''' + input_diagram() + r'''
<p>A <strong>private authenticated channel</strong> hides a delivery from outsiders and identifies its sender to the recipient. Bob ends up holding \(s_{12},s_{22},s_{32}\), one share from each owner.</p>
<p>The coalition receives incomplete sharings of honest inputs. Our privacy proof protects these, and independent sharing preserves that protection across owners. A corrupted owner also knows its complete outgoing list.</p>''', ('L pp. 4–5',), ('owner-holder indexing', 'input distribution protocol', 'known-input simulation constraint'), ('additive-privacy',),
boxes=(),
reasoning=(('Input simulation must respect different kinds of knowledge', 'Honest-owner visible components are uniform, but corrupted owners also know their outgoing total and full generated tuple.'),),
check=('Who receives \\(s_{31}\\)?', 'Alice receives it as her share of Cara’s input: owner first, recipient second.'))

card('local-addition', 'Add shares without messages', 'Shared arithmetic', r'''<p>To add Alice's and Bob's inputs, each participant adds its two shares. Bob, for example, calculates \(s_{12}+s_{22}\). Together, the new shares add to the desired sum.</p>
<p>Let us check this for any shared values \(x\) and \(y\). From here, \(x_i\) and \(y_i\) mean holder \(i\)'s shares of these values; they no longer name owners' inputs. Holder \(i\) computes \(w_i=x_i+y_i\). Adding the new shares gives</p>
\[\begin{aligned}\sum_i w_i&=\sum_i(x_i+y_i)\\&=\sum_i x_i+\sum_i y_i\\&=x+y.\end{aligned}\]
<p>We only regrouped the terms. <strong>No messages are needed</strong>, so nobody receives new information.</p>
<section class="statement"><h2>The GMW observation</h2><p>If we can securely add and multiply shared values, we can evaluate any public calculation built from those operations.</p></section>
<p>This is an <strong>arithmetic circuit</strong>. Each operation is a <strong>gate</strong>; its inputs and outputs are <strong>wire values</strong>. Our next gate multiplies the sum by Cara's input.</p>''', ('L pp. 4–5', 'W Q1(a.ii), p. 1'), ('componentwise addition correctness', 'arithmetic circuit and wire', 'gate composition', 'local information'), ('input-sharing',),
boxes=('gmw-gates',),
reasoning=(('Adding components reconstructs the sum', 'Regrouping their sum gives the two original secret reconstruction sums.'),),
check=('HW6 Q1(a.ii): is a two-person sum secure if \\(P=NP\\)?', 'Yes. Each input already follows from the other input and the sum, so even exchanging inputs reveals nothing extra.'))

card('public-constants', 'Calculate with a known number', 'Shared arithmetic', r'''<p>Suppose everyone knows the number \(k\), while \(x\) stays shared. To calculate \(kx\), each holder multiplies its share by \(k\). The new total is</p>
\[\sum_i kx_i=k\sum_i x_i=kx.\]
<p>For example, doubling every share doubles their sum. The secret itself is never opened.</p>
<p>Adding a known number works differently. If all three holders added \(2\), the total would increase by \(6\). To increase it by only \(2\), exactly one holder must add \(2\).</p>
<p>For general \(k\), designate Alice to add it:</p>
\[\begin{gathered}[x+k]\\=(x_1+k,x_2,\ldots,x_n).\end{gathered}\]
<p>Reconstructing now adds exactly one copy of \(k\). Any agreed holder could do Alice's job.</p>
<p><strong>Multiply every share by a public factor; add a public constant to one share.</strong> Both operations stay local. We will use these rules to finish private multiplication once the necessary public values are available.</p>''', ('L §2.4, p. 6',), ('public scaling', 'one-copy public addition', 'local arithmetic'), ('local-addition',),
boxes=(),
reasoning=(('Public addition changes the reconstructed total only once', 'The displayed sum contains one added k; adding k everywhere would instead add nk.'),),
check=('Should all four holders add public \\(3\\)?', 'No. That would add \\(12\\) to the total. Exactly one holder should add \\(3\\).'))

card('multiplication-obstacle', 'Why local multiplication fails', 'Shared arithmetic', r'''<p>Could multiplying corresponding shares give the correct product?</p>
<p>With two holders, the hidden values are \(x=x_1+x_2\) and \(y=y_1+y_2\). Expanding the product shows what we need:</p>
\[\begin{aligned}xy&=(x_1+x_2)(y_1+y_2)\\&=x_1y_1+x_1y_2\\&\quad+x_2y_1+x_2y_2.\end{aligned}\]
<p>Local multiplication produces only \(x_1y_1\) and \(x_2y_2\). <strong>It misses the cross terms</strong>, \(x_1y_2\) and \(x_2y_1\), which involve different holders.</p>
''' + local_gate_lab() + r'''
<p>Switch to multiplication and compare the totals. To fix this without exposing missing shares, we will use a prepared random product.</p>''', ('L §2.5, p. 6',), ('missing cross terms', 'hidden versus public factors', 'local-gate counterexample'), ('public-constants',),
boxes=(),
reasoning=(('Local products omit necessary arithmetic', 'The full expansion and numerical reconstruction both identify the missing cross terms.'),),
check=('Which terms are missing?', 'The cross terms \\(x_1y_2\\) and \\(x_2y_1\\), involving shares from different holders.'))

card('beaver-triple', 'Prepare a random product', 'Beaver multiplication', r'''<p>Our multiplication protocol first needs a prepared random product. Temporarily assume a trusted helper, called the <strong>dealer</strong>, supplies it before participants use their inputs.</p>
<p>The dealer chooses independent uniform numbers \(a,b\), calculates \(c=ab\), and gives out additive sharings \([a],[b],[c]\). Together these are a <strong>Beaver triple</strong>. Holder \(P_i\) receives just \(a_i,b_i,c_i\).</p>
<p>The totals are related by \(c=ab\), but each total is shared using separate random choices. The hidden numbers \(a,b\) will hide the two multiplication inputs; we call them <strong>masks</strong>.</p>
<p>In the coming example, the sharings in \(\mathbb F_{17}\) are \([a]=(2,4,16)\), \([b]=(3,8,12)\), and \([c]=(1,7,5)\). Their totals are \(5,6,13\), and \(5\cdot6\equiv13\).</p>
<p><strong>The dealer must not see the later messages.</strong> If it learned \(x-a\), it could add its known \(a\) and recover \(x\). We assume correct preparation and private delivery. A later card explains how cryptographic protocols can replace this dealer.</p>''', ('L pp. 6–7',), ('Beaver triple', 'dealer and preprocessing', 'mask secrecy assumptions'), ('multiplication-obstacle',),
boxes=(),
reasoning=(('An observing dealer could undo the masking', 'The displayed rearrangement x=δ+a recovers the private value from the dealer’s known mask and public difference.'),),
check=('May the dealer observe the openings?', 'No. Knowing \\(a\\) and the opening \\(x-a\\) would let it recover \\(x\\).'))

card('beaver-identity', 'Rewrite the hidden product', 'Beaver multiplication', r'''<p>Suppose we reveal only the differences \(\delta=x-a\) and \(\varepsilon=y-b\). These give \(x=a+\delta\) and \(y=b+\varepsilon\). Substitute them into the product:</p>
\[\begin{aligned}xy&=(a+\delta)(b+\varepsilon)\\&=ab+a\varepsilon+\delta b+\delta\varepsilon.\end{aligned}\]
<p>We multiplied each term in the first bracket by each term in the second. The dealer already prepared the hidden product \(ab=c\), so</p>
\[xy=c+\varepsilon a+\delta b+\delta\varepsilon.\]
<p><strong>Every remaining multiplication has a public factor.</strong> We can multiply shares of \(a\) by the known \(\varepsilon\), and shares of \(b\) by the known \(\delta\). Then we add those results to the shares of \(c\). One holder adds the public constant \(\delta\varepsilon\).</p>
<p>This is why the prepared triple helps: it replaces the difficult multiplication of two secrets with operations we already know how to perform.</p>
<p>The algebra proves correctness. It does not yet prove that revealing the differences is safe. We will first write the protocol, then check exactly what its messages disclose.</p>''', ('L p. 6',), ('Beaver expansion', 'available local operations', 'correctness versus privacy'), ('beaver-triple',),
boxes=(),
reasoning=(('The identity converts secret multiplication into available operations', 'Expansion replaces xy by a prepared shared product, two public multiples of shared masks and one public correction.'),),
check=('Which product was prepared in advance?', 'The dealer supplied \\([c]\\), where \\(c=ab\\). Every other product has a public factor.'))

card('beaver-protocol', 'Open differences, then calculate', 'Beaver multiplication', r'''<p>Holder \(P_i\) subtracts its mask shares from its input shares and broadcasts \(\delta_i=x_i-a_i\) and \(\varepsilon_i=y_i-b_i\). Adding everyone's messages gives the two public differences \(\delta=x-a\) and \(\varepsilon=y-b\).</p>
<p><strong>Authenticated broadcast</strong> gives everyone the same message and identifies its sender. Each holder calculates</p>
\[z_i=c_i+\varepsilon a_i+\delta b_i+q_i.\]
<p>Alice uses \(q_1=\delta\varepsilon\); all other holders use \(q_i=0\). Thus the shares add to \(c+\varepsilon a+\delta b+\delta\varepsilon=xy\), exactly as proved.</p>
''' + beaver_lab(), ('L p. 7', 'W Q3(a), p. 3'), ('Beaver messages', 'local output components', 'ordinary secret squaring'), ('beaver-identity',),
boxes=(),
reasoning=(('The message sums give the needed differences', 'Summing componentwise subtractions reconstructs x−a and y−b.'), ('The output sums to the product', 'Its component formula adds c, εa, δb and exactly one δε.')),
check=('HW6 Q3(a): how do we calculate \\(x^2\\)?', 'Use \\([x]\\) for both inputs, with independent masks \\(a,b\\). The formula then gives \\(x\\cdot x\\).'))

card('masked-value-privacy', 'The mask must remain unknown', 'Beaver multiplication', r'''<p>Consider an observed difference \(\delta=x-a=2\). Secret \(7\) requires mask \(5\); secret \(11\) requires mask \(9\). Uniform masks make this observation equally likely for both secrets.</p>
<p>Generally, any proposed difference \(\delta\) requires exactly one mask:</p>
\[a=x-\delta.\]
<p>Each mask has probability \(1/p\), so the difference also has probability \(1/p\), whichever secret is used.</p>
<p><strong>This argument fails if an earlier message already revealed the mask.</strong> Knowing \(a=5\) and then seeing \(\delta=2\) reveals \(x=7\).</p>
<p>To account for earlier knowledge, we use <strong>conditional probability</strong>. The notation \(\Pr[E\mid V=v]\) means the probability of event \(E\) among executions whose earlier record \(V\) equals \(v\). The vertical bar means “given this observation.”</p>
<p>The coalition already holds some shares of \(a,b,c\). Next we check that these leave the missing masks equally likely, and protect all broadcasts together.</p>''', ('L pp. 7–8',), ('masking count', 'conditional probability', 'prior-knowledge requirement'), ('beaver-protocol',),
boxes=(),
reasoning=(('A hidden uniform mask makes every difference equally likely', 'Reversing the subtraction gives exactly one equally likely mask per proposed difference; the same count must hold among executions compatible with prior knowledge.'),),
check=('Why consider earlier messages?', 'They might reveal the mask. Uniform generation helps only if earlier observations leave that uncertainty intact.'))

card('mask-privacy', 'Check every broadcast together', 'Beaver multiplication', r'''<p>Let \(H\) be the honest holders. Fix the coalition's earlier record and fresh triple shares. We must protect <strong>the entire list of honest broadcasts</strong>.</p>
<p>A uniform mask \(a\) has \(p\) totals, each with \(p^{n-1}\) equally likely sharings. All \(p^n\) lists are therefore equally likely. Fixing the coalition's shares leaves every missing list \(\boldsymbol a_H\) equally likely. Independent mask \(b\) works the same way.</p>
<p>Additive privacy gives any observed \(c\)-share list probability \(1/p^{|C|}\) for every total \(c=ab\). It therefore favors no mask pair.</p>
<p>Now fix the honest input shares. A proposed list of broadcasts requires exactly these missing masks:</p>
\[\begin{aligned}\boldsymbol a_H&=\boldsymbol x_H-\boldsymbol\delta_H,\\\boldsymbol b_H&=\boldsymbol y_H-\boldsymbol\varepsilon_H.\end{aligned}\]
<p>Bold symbols list the honest holders' values. Exactly one of \(p^{2|H|}\) equally likely mask pairs produces the proposed broadcasts, giving probability \(p^{-2|H|}\). This is the same for every hidden input-share list, so not knowing that list changes nothing. Fresh triples preserve this argument after earlier gates.</p>''', ('L pp. 7–8',), ('conditional complete-message privacy', 'uniform missing masks', 'correlated triple totals'), ('masked-value-privacy',),
boxes=(),
reasoning=(('Visible product shares do not bias hidden mask components', 'Their tuple probability is constant for every product total, while complete mask vectors are uniformly generated.'), ('All honest opening components have the correct joint distribution', 'Reversing coordinatewise subtraction gives one of p^(2|H|) equally likely mask pairs for every proposed message pair.')),
check=('Why not check only the sums?', 'The attacker sees individual broadcasts too. Their relationships could reveal information hidden by the sums.'))

card('online-simulator', 'Recreate an execution', 'Beaver multiplication', r'''<p>The simulator knows \(C\), coalition inputs \(\boldsymbol x_C\), and answer \(y\). It must recreate their complete record without honest inputs.</p>
<p>For a corrupted owner, it runs the sharing procedure on the known input, retaining its random choices and outgoing shares. For an honest owner, it chooses the coalition's received shares uniformly, as our sharing proof permits.</p>
<p>It chooses the coalition's triple shares uniformly and independently, using the previous proof.</p>
<p>For addition and public constants, it carries out the coalition's actual arithmetic. For multiplication, it calculates the coalition's broadcasts from its stored shares, then generates honest broadcasts uniformly. Their sums supply \(\delta,\varepsilon\), which it uses in the actual product-share formula.</p>
<p><strong>Only proven-uniform messages are generated freely.</strong> The remaining step is making the final announcements add to \(y\).</p>''', ('L pp. 3,8',), ('constructive input and gate simulator', 'correlated state preservation'), ('mask-privacy',),
boxes=(),
reasoning=(('The simulated history obeys all known arithmetic constraints', 'Input totals and corrupted broadcasts are computed from the known inputs and state, while only proven-uniform unseen messages are sampled.'),),
check=('Can every message be chosen randomly?', 'No. For example, a corrupted owner knows whether its outgoing shares add to its input.'))

card('output-refresh', 'Release only the final answer', 'Beaver multiplication', r'''<p>To finish the proof, our protocol adds a step to the lecture: prepare a fresh independent zero-sharing \([0]=(r_1,\ldots,r_n)\).</p>
<p>Replace final output shares \(z_i\) by announcements \(\widehat z_i=z_i+r_i\). <strong>The answer stays unchanged:</strong></p>
\[\begin{aligned}\sum_i\widehat z_i&=\sum_i z_i+\sum_i r_i\\&=y+0=y.\end{aligned}\]
<p>Suppose the coalition's \(r_i\) values are fixed. Every honest list completing a zero sum is equally likely. Adding fixed honest output shares moves these lists one-to-one onto all announcement lists with the required total.</p>
<p>That honest total must be the full answer minus the coalition's announcements:</p>
\[y-\sum_{i\in C}\widehat z_i.\]
<p>The simulator chooses all but one honest announcement uniformly, then completes this known total. This matches the real distribution for every hidden output state.</p>
<p>If everyone is corrupted, their known inputs let the simulator run the protocol directly.</p>''', ('L pp. 4,8; teaching addition',), ('independent zero-sharing refresh', 'output-conditioned simulation'), ('online-simulator',),
boxes=(),
reasoning=(('The output refresh leaves the answer unchanged', 'The added components sum to zero.'), ('Final honest announcements are simulatable from the allowed output', 'A one-to-one shift of the uniform zero-sharing completions gives uniform announcements with a total fixed by y and corrupted announcements.')),
check=('A total is \\(8\\), and one announcement is \\(12\\). Find the other.', 'It must be \\(8-12\\equiv13\\pmod{17}\\), so the announcements give the correct total.'))

card('mask-reuse', 'A reused mask reveals a difference', 'Beaver multiplication', r'''<p>A fresh mask hides one value. What if we use the same mask \(a\) again for a different value?</p>
<p>Write the secrets as \(x^{(1)}\) and \(x^{(2)}\), where the superscripts label the two uses. The public openings are \(\delta^{(1)}=x^{(1)}-a\) and \(\delta^{(2)}=x^{(2)}-a\). Anyone can subtract them:</p>
\[\begin{gathered}\delta^{(2)}-\delta^{(1)}\\=(x^{(2)}-a)-(x^{(1)}-a)\\=x^{(2)}-x^{(1)}.\end{gathered}\]
<p><strong>The mask cancels, exposing the difference between the secrets.</strong> If one secret is known, the other follows too.</p>
''' + reuse_lab() + r'''
<p>Giving out new shares of the same mask does not fix the problem: its total still cancels. Every new multiplication therefore needs independently generated masks, supplied through a fresh Beaver triple.</p>''', ('L p. 7', 'W Q3, pp. 3–4'), ('mask-reuse attack', 'fresh independent triples'), ('output-refresh',),
boxes=(),
reasoning=(('Reused masking exposes a private difference', 'Subtracting the two openings cancels the identical random term, leaving a quantity that need not follow from the intended output.'),),
check=('What do openings \\(2\\) and \\(6\\) reveal?', 'The second secret minus the first is \\(4\\) in the field.'))

card('offline-and-cost', 'Prepare randomness before computing', 'Beaver multiplication', r'''<p>Participants can replace the dealer using <strong>homomorphic encryption</strong>, which permits calculation on encrypted values. They encrypt mask shares, calculate encrypted \(ab\), then jointly decrypt into product shares. This requires secure joint-key and decryption protocols.</p>
<p>This <strong>preprocessing</strong> can happen before inputs arrive. The later <strong>online phase</strong> opens two values per multiplication, with two components sent per holder.</p>
<p>For \(M\) multiplications and \(n\) holders, that means \(2nM\) field-element broadcasts. Sending each broadcast separately to \(n-1\) recipients costs \(2n(n-1)M\) delivered elements. An element needs \(\lceil\log_2p\rceil\) bits: the smallest integer \(b\) with \(2^b\ge p\).</p>
<p>These counts exclude input sharing, final release and preprocessing. For fixed \(n\), local work grows with total gate count \(G\). Ready multiplications run together; dependent ones wait. <strong>Data volume differs from waiting rounds.</strong></p>''', ('L pp. 7–8', 'W Q3(b), pp. 3–4'), ('homomorphic preprocessing outline', 'online cost units', 'multiplication rounds'), ('mask-reuse',),
boxes=(),
reasoning=(('Each multiplication contributes two broadcasts per holder', 'The Beaver protocol opens two shared differences, yielding 2nM components and n−1 separate deliveries per broadcast.'),),
check=('Three holders, two ready multiplications: what is sent?', 'They broadcast \\(2\\cdot3\\cdot2=12\\) components in one round, since both multiplications are ready.'))

card('beaver-square', 'A square needs one opening', 'Beaver multiplication', r'''<p>HW6 Q3(b) calculates \(x^2\) more cheaply. The dealer prepares shares of a uniform \(a\) and its square \(a^2\), using separate sharing randomness.</p>
<p>The participants open just \(\delta=x-a\). The useful identity is</p>
\[\begin{gathered}\delta(x+a)+a^2\\=(x-a)(x+a)+a^2\\=x^2-a^2+a^2=x^2.\end{gathered}\]
<p>Multiplying the brackets cancels the two cross terms. Adding the prepared square then cancels \(-a^2\).</p>
<p>If holder \(i\) has shares \(a_i,w_i\) of \(a,a^2\), it calculates \(z_i=\delta(x_i+a_i)+w_i\). Their sum is the expression above. Since \(\delta\) is public, these calculations need no more messages.</p>
<p>The coalition's square shares have the same probabilities for every square total. They do not narrow the possible mask, so the earlier masking proof applies.</p>
<p><strong>Opening one value instead of two halves the opening volume</strong>, from \(2n\) to \(n\) field elements. It does not halve the rounds: ordinary multiplication already opens both values together in one round.</p>''', ('W Q3(b), pp. 3–4',), ('specialized Beaver square', 'one-opening derivation', 'payload versus rounds'), ('offline-and-cost',),
boxes=(),
reasoning=(('One masked opening suffices to share x squared', 'Expanding (x−a)(x+a)+a² cancels a², and summing the proposed components gives that expression.'),),
check=('Does this halve the number of rounds?', 'No. It halves the opening volume, from \\(2n\\) to \\(n\\) elements. Both methods need one round.'))

card('polynomial-preprocessing', 'Prepare powers of one mask', 'Beaver multiplication', r'''<p>The same idea handles a polynomial such as \(2+3x+x^2\). A <strong>polynomial</strong> adds powers multiplied by fixed coefficients. In general, write</p>
\[f(X)=\sum_{k=0}^{d}\beta_kX^k,\]
<p>where \(\beta_k\) are public coefficients and \(d\) is the highest power with a nonzero coefficient.</p>
<p>In HW6 Q3(c), the dealer prepares separately randomized sharings of \(a,a^2,\ldots,a^d\) for a uniform mask \(a\). Each holder receives \(d\) numbers. Open \(\delta=x-a\), so \(x=a+\delta\). Expanding a power gives</p>
\[x^k=\sum_{j=0}^{k}\binom{k}{j}\delta^{k-j}a^j.\]
<p>The number \(\binom{k}{j}\) counts ways to select \(a\) from \(j\) of the \(k\) brackets. For a square, this gives \(\delta^2+2\delta a+a^2\).</p>
<p><strong>Every prepared power now has a public multiplier.</strong> Holders form each shared \(x^k\) locally, then add \(\beta_k[x^k]\) to obtain \([f(x)]\). Use \((1,0,\ldots,0)\) for the public power \(a^0=1\).</p>
<p>The separate power sharings do not favor any possible \(a\) in the coalition's record, so the single masked opening stays private.</p>''', ('W Q3(c), p. 4',), ('polynomial preprocessing', 'binomial expansion', 'public constant term'), ('beaver-square',),
boxes=(),
reasoning=(('Preprocessed powers replace secret multiplications after one opening', 'Binomial expansion expresses every needed x power as a public linear combination of the supplied a powers.'),),
check=('What if the polynomial has degree zero?', 'Use \\((\\beta_0,0,\\ldots,0)\\) to share the public constant. No opening is needed.'))

card('malicious-guarantees', 'A known sender can still cheat', 'Malicious behavior', r'''<p>In HW6 Q2(a), a dishonest last sender reads the other output shares, chooses its desired answer \(\widehat b\), then sends</p>
\[\widehat z_i=\widehat b-\sum_{j\ne i}z_j.\]
<p>Adding all announced shares now gives \(\widehat b\). <strong>Authenticated broadcast identifies the attacker, but does not detect this false value.</strong></p>
<p>Besides <strong>privacy</strong>, we need <strong>correctness</strong>: accepted answers must match the function. <strong>Input independence</strong> prevents attackers from choosing inputs using hidden honest inputs.</p>
<p>There is also a delivery problem. The last sender can calculate the result using its own share, then withhold that share from everyone else. <strong>Fairness</strong> requires honest participants to receive the answer whenever the attacker does. HW6 Q2 excludes this withholding.</p>
<p>Under suitable cryptographic assumptions, general MPC achieves the first three protections against \(n-1\) corruptions. General fairness needs an honest majority.</p>''', ('L pp. 8–9', 'W Q2(a,c), pp. 1–2'), ('output manipulation', 'malicious security goals', 'fairness and abort scope'), ('polynomial-preprocessing',),
boxes=(),
reasoning=(('A last sender can force a chosen result', 'Substituting its selected component makes the sum equal b.'), ('Fixing message time alone does not ensure correctness', 'A predetermined nonzero component offset also changes the reconstructed result.')),
check=('Can an early message still be false?', 'Yes. Adding \\(\\Delta\\) to a share changes the answer by \\(\\Delta\\), even if chosen early.'))

card('commitments-channel', 'Commit before revealing messages', 'Malicious behavior', r'''<p>HW6 Q2(b) uses <strong>commitments</strong> to fix messages before revealing them.</p>
<p>The sender publishes a value calculated from its message and private randomness. Later it reveals both, allowing recipients to verify the opening. <strong>Hiding</strong> conceals the message before opening; <strong>binding</strong> prevents opening to a different message.</p>
<p>The homework calls the first stage <strong>Push</strong>: broadcast the commitment. <strong>Pull</strong> opens it only after everyone has pushed. Recipients check every opening and abort if a check fails.</p>
<p><strong>The sender cannot change its message after reading honest cleartexts.</strong></p>
<p>The fixed message may still be false. Hiding and binding do not rule out every dependency: someone might copy another commitment and its eventual opening. They cannot force cooperation either. The homework assumes continued participation; stronger independence and completion guarantees need further justification.</p>''', ('W Q2(b,c), p. 2', 'L pp. 8–9'), ('commitment properties', 'Push Pull schedule', 'fixed messages versus independent messages'), ('malicious-guarantees',),
boxes=(),
reasoning=(('Commitment scheduling prevents a later cleartext choice', 'Binding fixes the message before the opening phase, while hiding withholds honest cleartexts during commitment.'),),
check=('HW6 Q2(c): can a committed share be false?', 'Yes. Binding fixes the message; it does not prove that the share is correct.'))

card('authenticated-shares', 'Give each value a secret tag', 'Malicious behavior', r'''<p>Fixing a message early is insufficient: we also need to detect false values. HW6 Q2(d) attaches a hidden <strong>authentication tag</strong> to each shared value.</p>
<p>Let \(a\) be a uniform shared secret key. This reuses the lecture's letter \(a\), now for the authentication key rather than a Beaver mask. A shared value \(x\) has a shared tag \(t\) satisfying</p>
\[t=ax.\]
<p>Holder \(i\) knows only its shares \(a_i,x_i,t_i\). <strong>The totals must satisfy the relation throughout the calculation.</strong></p>
<p>If \(y\) has tag \(u=ay\), then the tag for the sum is easy:</p>
\[\begin{aligned}t+u&=ax+ay\\&=a(x+y).\end{aligned}\]
<p>Thus holders add their tag shares locally. For the product \(xy\), the required tag is \(axy\). Securely multiplying \([t]\) by \([y]\) gives it, since \(ty=(ax)y\). Multiplying \([x]\) by \([u]\) also works.</p>
<p>These identities describe the relation the implementation must maintain. Correct randomized setup and protected multiplication are still required; an equation alone cannot force a dishonest holder to follow it.</p>''', ('W Q2(d), pp. 2–3', 'L p. 9'), ('global key and authentication tag', 'tag addition', 'product-tag requirements'), ('commitments-channel',),
boxes=(),
reasoning=(('Tag addition authenticates the sum', 'Distributivity converts t+u into a(x+y).'), ('A product tag needs protected multiplication', 'The required identity ty=axy involves two shared values and cannot be computed by local component multiplication.')),
check=('Is \\(tu\\) the tag for \\(xy\\)?', 'No. It equals \\(a^2xy\\). The required tag is \\(axy\\), with the key appearing once.'))

card('mac-security', 'Check the tag privately', 'Malicious behavior', r'''<p>Suppose the participants announce value \(\widehat x\). Holder \(i\) forms a check component using its key and tag shares:</p>
\[z_i=\widehat x a_i-t_i.\]
<p>They fix all check components before revealing them. An honest opening has \(\widehat x=x\), so</p>
\[\begin{aligned}\sum_i z_i&=x\sum_i a_i-\sum_i t_i\\&=xa-t=0.\end{aligned}\]
<p>The check accepts when the sum is zero. <strong>Individual check components need not be zero.</strong> For example, \(3,5,9\) sum to zero modulo \(17\).</p>
<p>Assume tag shares are uniform subject to total \(ax\). For any fixed key shares, a proposed zero-sum check list requires exactly these tag shares:</p>
\[t_i=xa_i-z_i.\]
<p>Those tags have the right total, and every such tag list is equally likely. Consequently, every zero-sum check list is equally likely for every key.</p>
<p>Known coalition components fix its checks. The rest remain uniform among lists completing zero, so this randomized-tag construction adds no key information.</p>''', ('W Q2(e), p. 3',), ('authenticated opening check', 'joint check-vector privacy'), ('authenticated-shares',),
boxes=(),
reasoning=(('Honest openings pass the sum check', 'The component sum equals xa−t, which vanishes by authentication.'), ('The revealed vector adds no key information', 'Reversing the component equation maps every proposed zero-sum check vector to exactly one equally likely tag vector, including after known components are fixed.')),
check=('Must each check component be zero?', 'No. Honest components \\((3,5,9)\\) sum to zero modulo \\(17\\), although none is zero.'))

card('mac-forgery', 'A forgery needs a correct guess', 'Malicious behavior', r'''<p>Suppose an attacker adds a nonzero offset \(\Delta\) to its announced share. The opened value becomes \(x+\Delta\). With the original tag \(t=ax\), the checks sum to</p>
\[\begin{gathered}(x+\Delta)a-t\\=xa+\Delta a-ax=\Delta a.\end{gathered}\]
<p>To make the sum zero again, the attacker must subtract exactly \(\gamma=\Delta a\) from its check.</p>
<p>Assume it fixes its correction \(\gamma\) before seeing honest checks, and its earlier knowledge leaves the key uniform. The equation \(\gamma=\Delta a\) holds for exactly one key:</p>
\[a=\gamma/\Delta.\]
<p>Division is valid because \(\Delta\ne0\) has a field inverse. Only one of the \(p\) equally likely keys works, so <strong>a blind forgery succeeds with probability \(1/p\)</strong>. The homework's “must know the key” wording misses this possible lucky guess.</p>
<p>The timing is essential. After seeing all honest check components, an attacker could simply announce their negative sum and force acceptance without guessing the key. This is why check messages must be fixed before they are revealed.</p>''', ('W Q2(e), p. 3',), ('MAC forgery relation', 'one-over-field-size probability', 'fixed-before-reveal assumption'), ('mac-security',),
boxes=(),
reasoning=(('One fixed correction succeeds for exactly one key', 'The nonzero offset has an inverse, so γ=Δa has the unique solution a=γ/Δ.'), ('Late check selection defeats the intended test', 'After honest checks are known, their negative sum is an accepting corrupted contribution.')),
check=('For \\(\\Delta=2,\\gamma=6\\), which key makes the guess work?', 'Only \\(a=3\\). For a uniform key in \\(\\mathbb F_{17}\\), that happens with probability \\(1/17\\).'))

card('threshold-definition', 'Recover with fewer holders', 'Threshold sharing', r'''<p>Additive sharing fails when one share is lost. <strong>Threshold sharing</strong> instead lets any \(t\) of \(n\) holders recover: for example, any three of five recover while any two learn nothing.</p>
<section class="statement"><h2>Definition 3 · Threshold sharing</h2><p>For \(1\le t\le n\), an efficient randomized algorithm \(\operatorname{Gen}(n,t,\alpha)\) creates indexed shares of secret \(\alpha\in\mathcal Z\). Here \(\mathcal Z\) is the allowed secret set. An efficient reconstruction algorithm \(\operatorname{Recons}\) must recover \(\alpha\) from every choice of \(t\) generated shares.</p>
<p>For every two secrets \(\alpha,\alpha'\) and every set \(S\) of \(t-1\) holders, perfect privacy requires</p>
\[\begin{gathered}\operatorname{Gen}(n,t,\alpha)[S]\\\equiv\operatorname{Gen}(n,t,\alpha')[S].\end{gathered}\]</section>
<p>The brackets select those holders' shares. The symbol \(\equiv\) says their complete distributions are identical: <strong>every observed list occurs equally often for either secret</strong>. Merely leaving both secrets possible would not be enough.</p>
<p>Smaller groups see only part of a protected list, so they inherit privacy.</p>''', ('L Definition 3, p. 9',), ('threshold algorithms', 'correctness quantifiers', 'perfect distributional privacy'), ('mac-forgery',),
boxes=('def-threshold',),
reasoning=(('Privacy extends to smaller coalitions', 'Their observations are fixed projections of larger observations whose distributions already agree.'),),
check=('What does 3-out-of-5 sharing promise?', 'Any three valid shares reconstruct. Any two give identical observation probabilities for every secret.'))

card('shamir-generation', 'Put the secret at position zero', 'Threshold sharing', r'''<p>For a threshold of two, start with the line \(f(X)=\alpha+a_1X\). Its value at zero is the secret \(\alpha\), and its slope \(a_1\) is random. Give each holder a different point on this line. Two points recover it; one point still leaves the slope unknown.</p>
<p>For example, \(\alpha=3,a_1=1\) gives shares \((1,4)\) and \((2,5)\) in \(\mathbb F_{17}\). Higher thresholds use more random coefficients.</p>
<section class="statement"><h2>Definition 4 · Shamir sharing</h2><p>Choose prime \(p>n\) and independent uniform coefficients \(a_1,\ldots,a_{t-1}\in\mathbb F_p\). Form</p>
\[f(X)=\alpha+\sum_{j=1}^{t-1}a_jX^j.\]
<p>Holder \(P_i\) receives \(s_i=(i,y_i)\), where \(y_i=f(i)\). Any \(t\) holders reconstruct the polynomial and return \(f(0)\).</p></section>
<p><strong>At zero, all the positive-power terms disappear, leaving the secret.</strong> The condition \(p>n\) keeps positions \(1,\ldots,n\) distinct and away from zero.</p>
<p>The degree is <em>at most</em> \(t-1\), because a random coefficient may be zero. We still owe two proofs: enough points recover the secret, and too few reveal nothing.</p>''', ('L Definition 4, p. 10',), ('polynomial coefficients and degree', 'Shamir generation', 'distinct nonzero positions'), ('threshold-definition',),
boxes=('def-shamir',),
reasoning=(('The secret is the polynomial value at zero', 'All positive powers vanish at X=0, leaving the fixed constant coefficient.'), ('Specified share positions stay valid', 'p>n keeps positions 1 through n distinct and excludes the secret position zero.')),
check=('Why never give out the zero-position point?', 'It would directly disclose \\(f(0)=\\alpha\\), the secret.'))

card('interpolation-lemma', 'Recover a polynomial from points', 'Threshold sharing', r'''<p>Shamir recovery uses <strong>interpolation</strong>: reconstructing a polynomial from its values.</p>
<section class="statement"><h2>Lemma 2 · Interpolation</h2><p>Any \(t\) points \((x_i,y_i)\) with distinct field positions determine exactly one polynomial of degree at most \(t-1\).</p></section>
<p>Let \(I\) list those points. For point \(i\), construct</p>
\[\lambda_i(X)=\prod_{j\in I\setminus\{i\}}\frac{X-x_j}{x_i-x_j}.\]
<p>The product includes one factor per other point. At \(X=x_i\), all factors are \(1\); at another observed position, one is zero. Distinct positions keep denominators nonzero. Therefore</p>
\[f(X)=\sum_{i\in I}y_i\lambda_i(X).\]
<p><strong>At each observed point, only its own value survives.</strong> Each multiplier contains \(t-1\) linear factors, giving the degree bound.</p>
<p>For uniqueness, use the polynomial factor rule: a zero at \(r\) supplies a factor \(X-r\). Two solutions would have a difference with \(t\) distinct zeros. A nonzero difference would need degree at least \(t\), but has degree at most \(t-1\). Hence they coincide.</p>''', ('L p. 10', 'W Q4(a), Q1(c)'), ('Lagrange construction', 'interpolation uniqueness', 'polynomial root factor rule'), ('shamir-generation',),
boxes=('lemma-interpolation',),
reasoning=(('The Lagrange sum matches each specified value', 'Exactly one basis value is 1 and all the others are 0 at each sample position.'), ('The interpolant is unique', 'A nonzero difference would have t distinct linear root factors but degree at most t−1.')),
check=('HW6 Q1(c): why “distinct” and “at most”?', 'Repeated positions may conflict; distinct points may determine a lower-degree polynomial, such as a constant.'))

card('vandermonde-system', 'Read the matrix as equations', 'Threshold sharing', r'''<p>The lecture also recovers the polynomial by solving for its coefficients. For our points \((1,4),(2,5)\), write \(f(X)=a_0+a_1X\), where \(a_0=\alpha\). Substitution gives</p>
\[\begin{gathered}a_0+a_1=4,\\a_0+2a_1=5.\end{gathered}\]
<p>Subtracting the first equation from the second gives \(a_1=1\), then \(a_0=3\).</p>
<p>A <strong>matrix</strong> puts the equation coefficients into a rectangular table:</p>
\[\begin{pmatrix}1&1\\1&2\end{pmatrix}\begin{pmatrix}a_0\\a_1\end{pmatrix}=\begin{pmatrix}4\\5\end{pmatrix}.\]
<p>Each row multiplies the coefficient list and adds the products. <strong>These are the same two equations.</strong></p>
<p>For \(t\) points, row \(i\) is \((1,x_i,\ldots,x_i^{t-1})\). This is the <strong>Vandermonde matrix</strong> \(\boldsymbol V\), giving \(\boldsymbol V\boldsymbol a=\boldsymbol y\) for coefficient and value lists.</p>
<p>The lecture supplies a matrix criterion: a nonzero <strong>determinant</strong> guarantees a unique solution. Here</p>
\[\det(\boldsymbol V)=\prod_{i<j}(x_j-x_i).\]
<p>Distinct positions make every factor nonzero. The inverse \(\boldsymbol V^{-1}\) reverses the equation, giving \(\boldsymbol a=\boldsymbol V^{-1}\boldsymbol y\). This agrees with our interpolation proof.</p>''', ('L p. 10',), ('matrix-vector multiplication', 'Vandermonde system', 'supplied determinant criterion'), ('interpolation-lemma',),
boxes=(),
reasoning=(('Distinct positions give a unique coefficient solution', 'The stated Vandermonde determinant is a product of nonzero field differences, so the supplied uniqueness criterion applies.'),),
check=('What if two positions coincide?', 'The matrix repeats a row. Its determinant becomes zero, so uniqueness is no longer guaranteed.'))

card('shamir-reconstruction', 'Recover the value at zero', 'Threshold sharing', r'''<p>Shamir holders want \(\alpha=f(0)\), not necessarily every polynomial coefficient. We can therefore evaluate the interpolation formula directly at zero.</p>
<p>Holder positions are \(x_i=i\). For a selected set \(I\) of \(t\) holders, their public weights become</p>
\[\lambda_i(0)=\prod_{j\in I\setminus\{i\}}\frac{-j}{i-j}.\]
<p>Multiply each received value by its weight, then add:</p>
\[\begin{aligned}\alpha&=f(0)\\&=\sum_{i\in I}\lambda_i(0)f(i).\end{aligned}\]
<p>With positions \(I=\{1,2\}\), the first weight is \((-2)/(1-2)=2\), and the second is \((-1)/(2-1)=-1\). Our values \(4,5\) therefore recover \(2\cdot4-5=3\).</p>
<p><strong>The weights depend only on who contributes, not on their secret values.</strong> Every set of \(t\) valid shares works: interpolation recovers the unique polynomial that generated them, and its value at zero is the secret.</p>
<p>If \(t=1\), the product has no factors and is defined to equal \(1\). These guarantees assume genuine shares. Ordinary Shamir sharing does not detect a holder who submits a false value.</p>''', ('L pp. 10–11', 'W Q4(a), p. 4'), ('public reconstruction weights', 'Shamir correctness', 'valid indexed shares'), ('vandermonde-system',),
boxes=(),
reasoning=(('The reconstruction weights recover the secret', 'Evaluating the already proved interpolation identity at zero gives the stated weighted sum.'),),
check=('Reconstruct from \\((1,7),(2,11)\\).', 'The public weights are \\(2,-1\\), giving \\(2\\cdot7-11=3\\).'))

card('shamir-privacy', 'Why too few points reveal nothing', 'Threshold sharing', r'''<p>At threshold two, observed share \(f(1)=4\) requires slope \(a_1=4-\alpha\). Every secret needs one of the \(17\) equally likely slopes.</p>
<section class="statement"><h2>Lemma 3 · Shamir security</h2><p>Any \(t\) valid shares recover the secret, while any \(t-1\) holders have perfect privacy.</p></section>
<p>Generally, fix \(t-1\) nonzero positions \(S\) and observed values \(\boldsymbol z\). Adding candidate secret \((0,\alpha)\) gives \(t\) distinct points. Interpolation determines one polynomial, requiring one random coefficient list out of \(p^{t-1}\) equally likely lists:</p>
\[\Pr[\boldsymbol y_S=\boldsymbol z]=\frac1{p^{t-1}}.\]
<p>Here \(\boldsymbol y_S\) is the holders' actual observed list. <strong>The probability is the same for every candidate secret.</strong> That establishes privacy, not just uncertainty.</p>
''' + shamir_lab(), ('L Lemma 3, p. 11',), ('full Shamir privacy proof', 'equally likely coefficient lists'), ('shamir-reconstruction',),
boxes=('lemma-shamir',),
reasoning=(('The full observation distribution is secret-independent', 'A proposed observation and secret select exactly one equally likely coefficient list for every candidate secret.'),),
check=('Why probability \\(1/17\\) in this example?', 'Each secret needs exactly one slope, \\(a_1=4-\\alpha\\), among the \\(17\\) equally likely choices.'))

card('group-operations', 'Calculate with hidden exponents', 'Threshold signatures', r'''<p>A <strong>digital signature</strong> authorizes a message, verifiably under a public key. To sign together without disclosing key shares, holders will combine powers in a mathematical group.</p>
<p>For a small example, repeatedly multiply by \(3\), keeping remainders modulo \(11\):</p>
\[3^0=1,\quad3^1=3,\quad3^2=9,\]
\[3^3\equiv5,\quad3^4\equiv4,\quad3^5\equiv1.\]
<p>These values form a <strong>cyclic group</strong>: products stay in the set and can be regrouped; \(1\) changes nothing; each element has an inverse. The <strong>generator</strong> \(3\) reaches every element through powers.</p>
<p>The group's <strong>order</strong> is its number of elements, here \(5\). More generally, we use group \(G\) of prime order \(p\) with generator \(g\).</p>
<p><strong>Exponents repeat modulo the group order.</strong> In our example that is \(5\), even though the displayed group elements use remainders modulo \(11\). This is why the exponent arithmetic can match Shamir's field arithmetic.</p>''', ('W Q4(b,c), p. 5',), ('cyclic group', 'generator and prime order', 'exponent domain', 'discrete logarithm'), ('shamir-privacy',),
boxes=(),
reasoning=(('Exponents repeat modulo the group order', 'The concrete five-element cycle returns to identity at the fifth power, distinguishing exponent modulus from representation modulus.'),),
check=('Why does \\(3^7=3^2\\) here?', 'Because \\(3^5\\equiv1\\pmod{11}\\). The exponents repeat modulo the group order, \\(5\\).'))

card('exponent-interpolation', 'Apply weights inside exponents', 'Threshold signatures', r'''<p>Multiplying powers adds their exponents: \(h^a h^b=h^{a+b}\). Raising a power to a known number multiplies its exponent: \((h^a)^k=h^{ka}\).</p>
<p><strong>These two rules let us calculate a weighted sum inside an exponent.</strong> We do not need to know the exponent values themselves.</p>
<p>HW6 Q4(b) gives a polynomial \(\omega\) of degree at most \(t-1\), but supplies only the group elements \(h^{\omega(i)}\) at \(t\) distinct positions \(i\in I\). We want \(h^{\omega(i^\ast)}\), where \(i^\ast\) is the target position. The group has order \(p\), matching the polynomial's field \(\mathbb F_p\).</p>
<p>Calculate the public interpolation weights, then apply them:</p>
\[\begin{gathered}\prod_{i\in I}\bigl(h^{\omega(i)}\bigr)^{\lambda_i(i^\ast)}\\=h^{\sum_{i\in I}\lambda_i(i^\ast)\omega(i)}\\=h^{\omega(i^\ast)}.\end{gathered}\]
<p>Exponentiation applies each weight; multiplying the results adds the weighted exponents. The final equality is the interpolation identity we already proved.</p>
<p>When \(\omega(0)=\alpha\), target position zero gives \(h^\alpha\) without reconstructing the number \(\alpha\). This is the operation threshold signatures need.</p>''', ('W Q4(b), p. 5',), ('interpolation in exponents', 'arbitrary target position', 'public weights'), ('group-operations',),
boxes=(),
reasoning=(('Public group operations implement the weighted exponent sum', 'Exponentiation applies each interpolation weight and multiplication adds those weighted exponents, yielding the interpolation identity.'),),
check=('Combine positions one and two at zero.', 'Use weights \\(2,-1\\): \\((h^{\\omega(1)})^2(h^{\\omega(2)})^{-1}\\) gives \\(h^{\\omega(0)}\\).'))

card('bls-interface', 'Sign with a secret exponent', 'Threshold signatures', r'''<p>In the BLS scheme, the secret key is a number \(\alpha\), and a signature on message \(m\) is \(H(m)^\alpha\). Here \(H\) maps messages to elements of the group.</p>
<p>HW6 assumes a checker \(O_{\mathrm{DDH}}\). Given \(g^a,g^b,g^c\), it reports whether \(c=ab\) modulo the group order. It checks this relation without revealing the exponents.</p>
<section class="statement"><h2>HW6 Definition 1 · BLS</h2><p><strong>KeyGen</strong> chooses uniform \(\alpha\in\mathbb F_p\) and publishes \(\operatorname{pk}=g^\alpha\). <strong>Sign</strong> returns \(\sigma=H(m)^\alpha\). <strong>Verify</strong> accepts when</p>
\[O_{\mathrm{DDH}}(\operatorname{pk},H(m),\sigma)=1.\]</section>
<p>A genuine signature passes: writing \(H(m)=g^b\) gives \(\sigma=g^{\alpha b}\), the tested relationship.</p>
<p>Recovering \(a\) from \(g^a\) is the <strong>discrete logarithm problem</strong>; suitable cryptographic groups make it computationally difficult.</p>
<p><strong>Unforgeability needs additional assumptions.</strong> It requires negligible success in signing a new message, even for efficient attackers who obtained signatures on other chosen messages.</p>''', ('W Definition 1, p. 5',), ('BLS algorithms', 'DDH relation checker', 'signature correctness and unforgeability'), ('exponent-interpolation',),
boxes=('def-bls',),
reasoning=(('An honestly produced signature passes verification', 'Expressing the hashed group element as g^b turns its signature into g^(αb), the exact relation tested.'),),
check=('Does the checker reveal the key?', 'No. It only reports whether the group elements satisfy the required exponent relationship.'))

card('threshold-signatures', 'Combine partial signatures', 'Threshold signatures', r'''<p>HW6 Q4(c) lets \(t\) of \(N\) holders produce <strong>one ordinary BLS signature</strong>.</p>
<p>During <strong>KeyGen</strong>, a trusted generator shares key \(\alpha\) using Shamir polynomial \(f\). Holder \(i\) receives signing share \(\alpha_i=f(i)\). The generator publishes overall key \(\operatorname{pk}=g^\alpha\) and each indexed key \(\operatorname{pk}_i=g^{\alpha_i}\). As before, \(N<p\) keeps holder positions valid.</p>
<p>To <strong>Sign</strong> message \(m\), holder \(i\) sends partial signature \(\sigma_i=H(m)^{\alpha_i}\). Given valid contributions from a set \(I\) of \(t\) holders, <strong>Combine</strong> uses their interpolation weights:</p>
\[\begin{aligned}\sigma&=\prod_{i\in I}\sigma_i^{\lambda_i(0)}\\&=H(m)^{\sum_{i\in I}\lambda_i(0)\alpha_i}\\&=H(m)^\alpha.\end{aligned}\]
<p>The second line uses exponent rules. The third uses Shamir reconstruction: the weighted key shares add to \(\alpha\). <strong>Verify</strong> can therefore run the ordinary BLS check under \(\operatorname{pk}\).</p>
<p>The overall public key and signature each remain one group element. This assumes correct trusted generation and authentic indexed public keys.</p>''', ('W Q4(c), pp. 5–6',), ('threshold BLS four algorithms', 'combination correctness', 'constant final size'), ('bls-interface',),
boxes=(),
reasoning=(('Threshold combination yields an ordinary BLS signature', 'The weighted group product sums secret exponents exactly as Shamir reconstruction recovers α.'),),
check=('May we reuse another set’s weights?', 'Generally no. Weights depend on the actual contributing positions; different weights need not recover the key.'))

card('checking-signature-shares', 'Verify before combining signatures', 'Threshold signatures', r'''<p>HW6 Q4(d) checks each contribution under its holder's public key:</p>
\[O_{\mathrm{DDH}}(\operatorname{pk}_i,H(m),\sigma_i)=1.\]
<p>This is BLS verification for key \(\alpha_i\), since \(\operatorname{pk}_i=g^{\alpha_i}\). Reject invalid values, then combine \(t\) valid contributions from distinct holders for the same message.</p>
<p><strong>Checking a bad contribution does not replace it.</strong> If fewer than \(t\) valid contributions arrive, signing still cannot finish.</p>
<p>Shamir proves perfect privacy for fewer than \(t\) numerical shares. The signature system additionally publishes powers such as \(g^{\alpha_i}\) and allows signing interactions.</p>
<p>Unlimited computation could recover exponents from public powers, so these need computational protection. A full unforgeability proof must cover the extra public information and signing interactions. HW6 supplies an informal argument; Shamir privacy alone does not establish it.</p>''', ('W Q4(c,d), p. 6',), ('partial signature verification', 'public-view security qualification', 'threshold availability'), ('threshold-signatures',),
boxes=(),
reasoning=(('Partial verification enforces the signer-specific exponent', 'Substituting pk_i=g^(α_i) into ordinary BLS verification tests the required contribution.'), ('Scalar privacy alone is not threshold unforgeability', 'The actual public view also contains group encodings and signing interactions absent from the scalar-sharing statement.')),
check=('Can two valid shares finish a 3-out-of-5 signature?', 'No. Rejecting a bad share does not replace the missing third valid contribution.'))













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
