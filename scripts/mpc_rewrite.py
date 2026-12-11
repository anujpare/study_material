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


card('mpc-goal', 'Compute together privately', 'Privacy model', r'''<p>Alice, Bob and Cara hold private numbers \(x_1,x_2,x_3\). They want everyone to receive the result \(y\) of the agreed calculation</p>
\[\begin{aligned}y&=f(x_1,x_2,x_3)\\&=(x_1+x_2)x_3.\end{aligned}\]
<p>The function \(f\) first adds Alice's and Bob's numbers, then multiplies by Cara's. Sending their inputs to one another would make this easy, but would reveal more than the answer.</p>
<p>A trusted helper could instead collect the inputs privately and return only \(y\). <strong>Secure multi-party computation</strong> (MPC) asks whether the participants can obtain this protection by exchanging messages among themselves. Those messages should reveal no more than their own inputs and the agreed result already disclose.</p>
<p>That permission matters. If two people request the sum \(y=x_1+x_2\), Alice can subtract her input to obtain \(x_2=y-x_1\), even with the trusted helper. MPC cannot remove information contained in the answer. We therefore judge a protocol by comparing its messages with this permitted information.</p>''', ('L pp. 1–3,5,9',), ('private joint computation', 'trusted-helper comparison', 'allowed output inference'), (),
boxes=(),
reasoning=(('MPC allows information implied by the answer', 'The visible subtraction recovers the other input from the exact sum, even with a trusted helper.'),),
check=('With \\(x_1=4\\) and agreed sum \\(9\\), may Alice learn Bob’s input?', 'Yes. Her permitted information already gives \\(x_2=9-4=5\\), even with a trusted helper.'))

card('mpc-models', 'When participants combine their knowledge', 'Privacy model', r'''<p>Suppose Alice's messages reveal nothing to Bob alone, but Bob and Cara recover her input by comparing their messages. Privacy must therefore protect against their combined knowledge.</p>
<p>For participants \(P_1,\ldots,P_n\), the set \(C\) identifies those cooperating with the attacker. Thus \(C=\{2,3\}\) represents Bob and Cara. This is the <strong>corrupted coalition</strong>; \(|C|\) counts its members. The attacker has all their inputs, messages and calculations.</p>
<p>We first require these participants to follow the prescribed steps, including random-choice rules. They may analyze their saved records together afterwards. This is the <strong>semi-honest model</strong>.</p>
<p>False messages and withheld cooperation belong to the <strong>malicious model</strong>, studied after the basic construction. Initially we protect every coalition with \(|C|<n\): even everyone except one participant should learn no more than their combined inputs and the result disclose.</p>''', ('L pp. 2–3,6–8', 'W Q2 setup, p. 1'), ('pooled observer knowledge', 'coalition notation', 'semi-honest and malicious behavior'), ('mpc-goal',),
boxes=(),
reasoning=(('A coalition combines its members’ information', 'The text identifies C as controlled indices and makes private versus public message visibility explicit.'),),
check=('May semi-honest Bob analyze saved messages with Cara?', 'Yes. The model permits them to pool their knowledge after following the prescribed protocol.'))

card('random-choices', 'How one random message hides a secret', 'Privacy model', r'''<p>Before building the full calculation, consider one message from Alice to Bob. Her private input \(x_1\) is either \(0\) or \(1\). To hide it, she selects a random value \(R\): either \(0\) or \(1\), each with probability \(1/2\), whichever input she holds.</p>
<p>When \(R=0\), she sends her input unchanged. When \(R=1\), she sends the opposite value. The message \(M\) is therefore</p>
\[M=\begin{cases}x_1,&R=0,\\1-x_1,&R=1.\end{cases}\]
<p>If Bob receives \(M=1\), Alice could have input \(1\) and selected \(R=0\), or input \(0\) and selected \(R=1\). For either fixed input, the required selection has probability \(1/2\). Receiving \(M=0\) is also equally likely for either input, so this message cannot favor one input over the other.</p>
<p>The procedure is <strong>randomized</strong> because its selection can change the message for a fixed input. Selecting equally likely values is called <strong>uniform</strong>. The probabilities assigned to all possible messages form their <strong>distribution</strong>; here each message has probability \(1/2\) for either secret.</p>''', ('L p. 3; prerequisite',), ('one-bit masking example', 'randomized procedure', 'uniform selection and message distribution'), ('mpc-models',),
boxes=(),
reasoning=(('The single message has identical probabilities for either bit', 'Each input has exactly one of the two equally likely random selections leading to message one, and one leading to message zero.'),),
check=('If \\(x_1=0\\), when does Alice send \\(M=1\\)?', 'She sends it when \\(R=1\\), which occurs with probability \\(1/2\\).'))

card('simulation-test', 'What a second message can reveal', 'Privacy model', r'''<p>Suppose Alice also sends Bob her selected \(R\). This second message is equally likely to be \(0\) or \(1\) for either input, so examining either message alone suggests no leak.</p>
<p>Together, they disclose her input. When \(R=0\), Bob knows \(x_1=M\); when \(R=1\), he obtains \(x_1=1-M\). Thus \((M,R)=(1,0)\) identifies input \(1\), while \((1,1)\) identifies input \(0\).</p>
<p>This can exceed permitted information. If Bob and Cara have input \(0\), the agreed result \(y=(x_1+0)0=0\) cannot distinguish Alice's secrets, but the message pair can.</p>
<p>We therefore compare the observer's <strong>view</strong>: its complete record of known inputs, random selections, received messages and output. A <strong>joint distribution</strong> assigns probabilities to whole records, including relationships such as \((M,R)\). Separate message probabilities would miss this attack.</p>''', ('L pp. 3,5', 'W Q1(b), p. 1'), ('joint-message counterexample', 'allowed-information comparison', 'complete view and joint distribution'), ('random-choices',),
boxes=(),
reasoning=(('Separately uniform messages can jointly disclose a secret', 'The recipient uses the revealed selection to decide whether M is the input or its complement, while the agreed output remains zero for either input.'),),
check=('HW6 Q1(b): may every protocol also reveal whether inputs match?', 'No. For the constant function \\(f=0\\), Alice’s permitted information cannot distinguish equal from unequal inputs. An extra match indication would reveal more.'))

card('simulation-definition', 'Reproduce the complete record', 'Privacy model', r'''<p>Could a program reproduce the coalition's complete record using only its inputs and the agreed answer? This is the task of a <strong>simulator</strong>, written \(\operatorname{Sim}\).</p>
<p>The vector \(\boldsymbol x=(x_1,\ldots,x_n)\) is the ordered list of inputs, and \(\boldsymbol x_C\) contains only coalition inputs. For protocol \(\Pi\), the real coalition record is \(\operatorname{View}_C^\Pi(\boldsymbol x)\).</p>
<section class="statement"><h2>Definition 1 · Semi-honest MPC</h2><p>One efficient randomized simulator must work for every input list and allowed coalition, with</p>
\[\begin{gathered}\operatorname{Sim}(C,\boldsymbol x_C,y)\approx\operatorname{View}_C^\Pi(\boldsymbol x),\\y=f(\boldsymbol x).\end{gathered}\]</section>
<p>The left side uses only permitted information. The symbol \(\approx\) compares their distributions in the security senses explained next, along with the efficiency requirement.</p>
<p>In the previous example, identical simulator inputs cannot produce records identifying different secrets, explaining the failure. Correctness separately requires the protocol to return \(f(\boldsymbol x)\).</p>''', ('L Definition 1, p. 3',), ('exact simulation definition', 'simulator inputs', 'correctness versus privacy'), ('simulation-test',),
boxes=('def-mpc',),
reasoning=(('Simulation bounds the information in the whole record', 'The displayed simulator gets only C, the coalition inputs and the intended result, and must reproduce the real joint distribution.'),),
check=('May the simulator receive honest inputs?', 'No. It must reproduce the record from the coalition’s permitted information; honest inputs would remove that restriction.'))

card('security-notions', 'How close must records be?', 'Privacy model', r'''<p>The strongest simulation guarantee assigns every complete record exactly its real probability. This is <strong>perfect security</strong>. A test adds the probabilities of the records it accepts, so its success probability is also identical.</p>
<p>For weaker guarantees, a <strong>security parameter</strong> \(\lambda\) controls a size such as key length. A test tries to recognize real records; we compare its acceptance probabilities on real and simulated records.</p>
<p><strong>Statistical security</strong> requires a negligible difference for every test, even with unlimited computation. A function \(\nu(\lambda)\) is <strong>negligible</strong> if it eventually falls below \(1/\lambda^d\) for every fixed positive integer \(d\). Merely decreasing to zero is insufficient: \(1/\lambda^2\) stays above \(1/\lambda^3\) for \(\lambda>1\).</p>
<p><strong>Computational security</strong> considers only efficient tests, whose work grows at most as a fixed power of the input length and cryptographic size. The simulator must also be efficient. Our first sharing construction will achieve perfect privacy.</p>''', ('L pp. 3,7–8',), ('security parameter', 'efficient computation', 'perfect statistical computational security'), ('simulation-definition',),
boxes=(),
reasoning=(('Perfect equality defeats every test', 'Equal record probabilities give the same total probability to every set of records on which a test accepts.'),),
check=('Which guarantee restricts the observer’s computational power?', 'Computational security considers only efficient tests. Perfect and statistical security protect against unrestricted tests.'))

card('field-arithmetic', 'Calculate with field remainders', 'Privacy model', r'''<p>To distribute a secret using random values, we need a finite set from which each value can be selected equally often. The lecture uses \(\mathbb F_p=\{0,1,\ldots,p-1\}\), where \(p\) is prime.</p>
<p>Calculations keep the remainder after division by \(p\), called arithmetic <strong>modulo</strong> \(p\). With \(p=17\), the sum \(14+8=22\) becomes \(5\), and \(3-9=-6\) becomes \(11\). Adding \(17\) does not change the represented value.</p>
<p>To solve \(2q=5\), we need an <strong>inverse</strong>: a value multiplying \(2\) to \(1\). Since \(2\cdot9\equiv1\pmod{17}\), multiplying both sides by \(9\) gives</p>
\[\begin{gathered}q=9\cdot5=45\\\equiv11\pmod{17}.\end{gathered}\]
<p>Indeed, \(2\cdot11\equiv5\). Primality guarantees an inverse for every nonzero value, making this set a <strong>field</strong>; the notes also call it \(\mathbb Z_p\). Zero has no inverse because its products remain zero. Our sharing calculations use this arithmetic.</p>''', ('L pp. 4,10',), ('finite field', 'modular arithmetic', 'multiplicative inverse'), ('security-notions',),
boxes=(),
reasoning=(('Modular division reverses multiplication', 'The worked inverse 2·9=1 modulo 17 produces a quotient whose product with 2 is the original value.'),),
check=('Solve \\(2q=8\\) in \\(\\mathbb F_{17}\\).', 'Multiply by inverse \\(9\\): \\(q=72\\equiv4\\). Substituting gives \\(2\\cdot4=8\\).'))

card('additive-sharing', 'Distribute pieces that add to a secret', 'Shared arithmetic', r'''<p>To distribute secret \(\alpha=3\) among three holders, Alice selects two random field values, say \(4,9\), then makes the third complete the total: \(3-4-9\equiv7\pmod{17}\). Each holder receives one component, called a <strong>share</strong>. Combining them recovers \(4+9+7\equiv3\).</p>
<section class="statement"><h2>Definition 2 · Additive sharing</h2><p>For \(n\) holders, select \(s_1,\ldots,s_{n-1}\) uniformly and independently in \(\mathbb F_p\), then compute</p>
\[s_n=\alpha-\sum_{i=1}^{n-1}s_i.\]
<p>The sum adds shares indexed \(1\) through \(n-1\). Write \([\alpha]=(s_1,\ldots,s_n)\); holder \(P_i\) receives only \(s_i\).</p></section>
<p><strong>Independence</strong> means that each random selection still gives every value probability \(1/p\), whatever earlier selections occurred. The final share is different: its value completes the total. If the random shares sum to \(S\), reconstruction gives \(S+(\alpha-S)=\alpha\). This proves recovery; we must next examine what fewer shares reveal.</p>''', ('L Definition 2, p. 4',), ('additive sharing construction', 'share-vector notation', 'reconstruction'), ('field-arithmetic',),
boxes=('def-additive',),
reasoning=(('The last component forces the required total', 'Substitution visibly cancels the sum of all randomly chosen components.'),),
check=('Complete secret \\(6\\) after shares \\(4,9\\).', 'The last share is \\(6-4-9\\equiv10\\), making the total \\(23\\equiv6\\).'))

card('additive-privacy', 'Count the possible observations', 'Shared arithmetic', r'''<p>A missing share could complete any secret. Privacy also requires that observations occur equally often for every secret.</p>
<section class="statement"><h2>Lemma 1 · Sharing privacy</h2><p>Any group holding fewer than \(n\) shares has identical observation probabilities for every secret.</p></section>
<p>For a fixed secret, the \(n-1\) independent selections generate \(p^{n-1}\) equally likely full lists. Suppose a coalition holds \(k<n\) shares and observes a particular list \(\boldsymbol z\). Of the \(n-k\) missing components, all but one are free; the last completes the required total. Thus \(p^{n-k-1}\) full lists give this observation:</p>
\[\Pr[\boldsymbol s_C=\boldsymbol z]=\frac{p^{n-k-1}}{p^{n-1}}=\frac1{p^k}.\]
<p>The event that observed list \(\boldsymbol s_C\) equals \(\boldsymbol z\) has secret-independent probability.</p>
''' + shares_lab() + r'''''', ('L Lemma 1, p. 4', 'W Q1(a.i), p. 1'), ('coalition-view counting proof', 'information-theoretic sharing'), ('additive-sharing',),
boxes=('lemma-additive',),
reasoning=(('Every coalition tuple has secret-independent probability', 'Counting freely chosen missing components gives the displayed favorable-to-total ratio for every proposed tuple.'),),
check=('HW6 Q1(a.i): would unlimited computation break sharing?', 'No. Even if \\(P=NP\\) makes efficiently checked solutions efficiently findable, identical observation probabilities remain indistinguishable.'))

card('input-sharing', 'Give everyone part of each input', 'Shared arithmetic', r'''<p>Alice now distributes her input, and Bob and Cara independently distribute theirs. Each participant ends up with one component of each input.</p>
<p>In \(s_{ij}\), \(i\) identifies the owner and \(j\) the receiving holder. Alice's input satisfies \(x_1=s_{11}+s_{12}+s_{13}\). She keeps \(s_{11}\) and privately sends the others:</p>
''' + input_diagram() + r'''
<p>These are <strong>private authenticated channels</strong>: outsiders cannot read a delivery, and its recipient knows the sender. Bob holds \(s_{12},s_{22},s_{32}\), one share from each owner, rather than Alice's complete sharing.</p>
<p>For each honest owner, a proper coalition sees a subset whose probabilities do not depend on that owner's input. Independent sharing preserves this across owners. Corrupted owners also know their own outgoing lists.</p>''', ('L pp. 4–5',), ('owner-holder indexing', 'input distribution protocol', 'known-input simulation constraint'), ('additive-privacy',),
boxes=(),
reasoning=(('Input simulation must respect different kinds of knowledge', 'Honest-owner visible components are uniform, but corrupted owners also know their outgoing total and full generated tuple.'),),
check=('Who receives \\(s_{31}\\), and whose input does it share?', 'Alice receives it as her component of Cara’s input: the first index identifies the owner, the second the holder.'))

card('local-addition', 'Calculate the first sum privately', 'Shared arithmetic', r'''<p>Our first operation adds Alice's and Bob's inputs. Each holder adds its own two components; for example, Bob calculates \(s_{12}+s_{22}\). The new components share \(x_1+x_2\) without revealing it.</p>
<p>For shared inputs \(x,y\), \(x_i,y_i\) now denote holder \(i\)'s components, not owners' inputs; \(y\) is not the final answer. Computing \(w_i=x_i+y_i\) gives</p>
\[\begin{aligned}\sum_i w_i&=\sum_i(x_i+y_i)\\&=\sum_i x_i+\sum_i y_i\\&=x+y.\end{aligned}\]
<p>Regrouping recovers the original two totals. No messages are sent, so the coalition learns nothing beyond its existing components.</p>
<section class="statement"><h2>The GMW observation</h2><p>Secure addition and multiplication on shares let us evaluate any public calculation built from those operations.</p></section>
<p>Such a calculation is an <strong>arithmetic circuit</strong>. Each operation is a <strong>gate</strong>; a value passed between operations is a <strong>wire value</strong>. The next gate multiplies this sum by Cara's input.</p>''', ('L pp. 4–5', 'W Q1(a.ii), p. 1'), ('componentwise addition correctness', 'arithmetic circuit and wire', 'gate composition', 'local information'), ('input-sharing',),
boxes=('gmw-gates',),
reasoning=(('Adding components reconstructs the sum', 'Regrouping their sum gives the two original secret reconstruction sums.'),),
check=('HW6 Q1(a.ii): is a two-person sum secure if \\(P=NP\\)?', 'Yes. Exchanging inputs is secure for that output: each is recoverable from the other input and the agreed sum.'))

card('public-constants', 'Calculate with known constants', 'Shared arithmetic', r'''<p>Multiplication is easy when one factor is already known to everyone. For public \(k\) and shared \(x\), multiplying each component by \(k\) gives</p>
\[\sum_i kx_i=k\sum_i x_i=kx.\]
<p>The common factor can be taken outside the sum, so doubling every component doubles the reconstructed value without revealing it.</p>
<p>Adding \(k\) needs a different rule. If all \(n\) holders added it, the total would increase by \(nk\). Instead, only Alice adds it:</p>
\[\begin{gathered}[x+k]\\=(x_1+k,x_2,\ldots,x_n).\end{gathered}\]
<p>Reconstruction now includes exactly one copy of \(k\). Any designated holder could do this. These rules will supply the local operations needed for multiplication.</p>
''', ('L §2.4, p. 6',), ('public scaling', 'one-copy public addition', 'local arithmetic'), ('local-addition',),
boxes=(),
reasoning=(('Public addition changes the reconstructed total only once', 'The displayed sum contains one added k; adding k everywhere would instead add nk.'),),
check=('What if three holders each add \\(2\\)?', 'The total increases by \\(6\\). Only one holder should add \\(2\\) to increase the total by \\(2\\).'))

card('multiplication-obstacle', 'The missing multiplication terms', 'Shared arithmetic', r'''<p>Our next operation multiplies two hidden values. With two holders, \(x=x_1+x_2\) and \(y=y_1+y_2\), so</p>
\[\begin{aligned}xy&=(x_1+x_2)(y_1+y_2)\\&=x_1y_1+x_1y_2\\&\quad+x_2y_1+x_2y_2.\end{aligned}\]
<p>Multiplying only each holder's own components produces \(x_1y_1\) and \(x_2y_2\). It misses the cross terms involving different holders. Compare the reconstructed answer when you switch from addition to multiplication:</p>
''' + local_gate_lab() + r'''
<p>Unlike public constants, these factors are hidden. We need the cross terms without revealing the inputs. A prepared random product will make this possible.</p>''', ('L §2.5, p. 6',), ('missing cross terms', 'hidden versus public factors', 'local-gate counterexample'), ('public-constants',),
boxes=(),
reasoning=(('Local products omit necessary arithmetic', 'The full expansion and numerical reconstruction both identify the missing cross terms.'),),
check=('Which cross terms does local multiplication miss?', 'It misses \\(x_1y_2\\) and \\(x_2y_1\\), each involving components held by different people.'))

card('beaver-triple', 'Prepare a random product', 'Beaver multiplication', r'''<p>First allow a trusted preparer, called a <strong>dealer</strong>, to distribute randomness before the private inputs arrive. It selects independent uniform field values \(a,b\), computes \(c=ab\), and distributes additive sharings \([a],[b],[c]\). This prepared shared product is a <strong>Beaver triple</strong>.</p>
<p>Holder \(P_i\) receives only \(a_i,b_i,c_i\). Although the totals satisfy \(c=ab\), each total receives a separately randomized sharing. The values \(a,b\) will hide the multiplication inputs, so they are called <strong>masks</strong>. Each multiplication will consume a fresh triple.</p>
<p>The dealer must not observe later differences: knowing \(a\) and \(x-a\) would reveal \(x\). We assume correct triples and private delivery. Later we replace this trusted preparation cryptographically.</p><p>The coming example uses \([a]=(2,4,16)\), \([b]=(3,8,12)\), and \([c]=(1,7,5)\) in \(\mathbb F_{17}\). We display every component for checking; real holders receive only their own.</p>''', ('L pp. 6–7',), ('Beaver triple', 'dealer and preprocessing', 'mask secrecy assumptions'), ('multiplication-obstacle',),
boxes=(),
reasoning=(('An observing dealer could undo the masking', 'The displayed rearrangement x=δ+a recovers the private value from the dealer’s known mask and public difference.'),),
check=('Should the three sharings reuse identical random selections?', 'No. Their totals satisfy \\(c=ab\\), but separately randomized components prevent unintended relations between the observed shares.'))

card('beaver-identity', 'Rewrite the product using differences', 'Beaver multiplication', r'''<p>Suppose we can safely reveal the differences \(\delta=x-a\) and \(\varepsilon=y-b\). Then \(x=a+\delta\) and \(y=b+\varepsilon\), so</p>
\[\begin{aligned}xy&=(a+\delta)(b+\varepsilon)\\&=ab+a\varepsilon+\delta b+\delta\varepsilon\\&=c+\varepsilon a+\delta b+\delta\varepsilon.\end{aligned}\]
<p>The expansion multiplies each term in one bracket by each term in the other. Replacing \(ab\) with the prepared \(c\) is the crucial step: the only product of two hidden masks is already shared.</p>
<p>The remaining operations use our earlier rules. Start with \([c]\), add public \(\varepsilon\) times \([a]\), then public \(\delta\) times \([b]\). One designated holder adds the public correction \(\delta\varepsilon\).</p>
<p>This identity explains how two differences would turn private multiplication into local arithmetic. It proves which result the steps produce. We still need to specify the messages and justify why revealing the differences is safe.</p>''', ('L p. 6',), ('Beaver expansion', 'available local operations', 'correctness versus privacy'), ('beaver-triple',),
boxes=(),
reasoning=(('The identity converts secret multiplication into available operations', 'Expansion replaces xy by a prepared shared product, two public multiples of shared masks and one public correction.'),),
check=('Which term needs the prepared product?', 'The hidden product \\(ab\\) is supplied as \\([c]\\). All remaining products have a public factor.'))

card('beaver-protocol', 'Use the product identity', 'Beaver multiplication', r'''<p>Holder \(P_i\) broadcasts \(\delta_i=x_i-a_i\) and \(\varepsilon_i=y_i-b_i\). Adding everyone's first messages reconstructs \(\delta=x-a\); adding the second reconstructs \(\varepsilon=y-b\). Authenticated broadcast gives everyone the same message and sender identity.</p>
<p>Each holder then calculates</p>
\[z_i=c_i+\varepsilon a_i+\delta b_i+q_i,\]
<p>where Alice uses \(q_1=\delta\varepsilon\) and the others use zero. Summing gives \(c+\varepsilon a+\delta b+\delta\varepsilon=xy\), the identity just proved.</p>
''' + beaver_lab() + r'''
''', ('L p. 7', 'W Q3(a), p. 3'), ('Beaver messages', 'local output components', 'ordinary secret squaring'), ('beaver-identity',),
boxes=(),
reasoning=(('The message sums give the needed differences', 'Summing componentwise subtractions reconstructs x−a and y−b.'), ('The output sums to the product', 'Its component formula adds c, εa, δb and exactly one δε.')),
check=('HW6 Q3(a): obtain a shared square.', 'Use \\([x]\\) as both inputs with independent masks \\(a,b\\). The same identity gives \\(x^2\\).'))

card('masked-value-privacy', 'Account for earlier observations', 'Beaver multiplication', r'''<p>For a fixed input \(x\), each proposed difference \(\delta=x-a\) requires exactly one mask, \(a=x-\delta\). A uniform unknown mask therefore makes every difference occur with probability \(1/p\), whichever input is hidden.</p>
<p>The word “unknown” matters. If an earlier message revealed \(a=5\), observing \(\delta\) would give \(x=\delta+5\). Privacy must account for the observer's earlier knowledge, as our two-message example demonstrated.</p>
<p><strong>Conditional probability</strong> expresses this restriction. The notation \(\Pr[E\mid V=v]\) asks how often event \(E\) occurs among executions with earlier record \(V=v\). The vertical bar means that observation is held fixed.</p>
<p>If every mask remains equally likely within those executions, the same count proves privacy. In Beaver multiplication, the coalition already knows some components of \([a],[b],[c]\). We must therefore check whether those observations leave the missing mask components appropriately random.</p>''', ('L pp. 7–8',), ('masking count', 'conditional probability', 'prior-knowledge requirement'), ('beaver-protocol',),
boxes=(),
reasoning=(('A hidden uniform mask makes every difference equally likely', 'Reversing the subtraction gives exactly one equally likely mask per proposed difference; the same count must hold among executions compatible with prior knowledge.'),),
check=('Why consider the earlier record?', 'Earlier messages may disclose the mask. Privacy needs it to remain uniform after those observations are taken into account.'))

card('mask-privacy', 'Protect the whole opening record', 'Beaver multiplication', r'''<p>Write \(H\) for the honest holders, and hold fixed the coalition's earlier record and fresh triple components. A uniform mask \(a\) has \(p\) totals, each with \(p^{n-1}\) equally likely sharings. Thus all \(p^n\) component lists are equally likely; fixing the observed components leaves every missing list \(\boldsymbol a_H\) equally likely. The independent mask \(b\) behaves the same way.</p>
<p>The observed \(c\)-components do not favor a mask pair: additive privacy assigns their list probability \(1/p^{|C|}\) for every product total \(c=ab\).</p>
<p>Now fix any honest wire components. Each proposed broadcast pair requires exactly one missing mask pair:</p>
\[\begin{aligned}\boldsymbol a_H&=\boldsymbol x_H-\boldsymbol\delta_H,\\\boldsymbol b_H&=\boldsymbol y_H-\boldsymbol\varepsilon_H.\end{aligned}\]
<p>Of the \(p^{2|H|}\) equally likely pairs, exactly one produces these broadcasts. Their probability is therefore \(p^{-2|H|}\) for every hidden wire state. Averaging over unknown states leaves this same probability. Fresh independent triples make the count valid after earlier messages, proving privacy of the complete opening list.</p>''', ('L pp. 7–8',), ('conditional complete-message privacy', 'uniform missing masks', 'correlated triple totals'), ('masked-value-privacy',),
boxes=(),
reasoning=(('Visible product shares do not bias hidden mask components', 'Their tuple probability is constant for every product total, while complete mask vectors are uniformly generated.'), ('All honest opening components have the correct joint distribution', 'Reversing coordinatewise subtraction gives one of p^(2|H|) equally likely mask pairs for every proposed message pair.')),
check=('Why examine individual broadcasts as well as their sums?', 'The coalition sees every broadcast. Relations among them might disclose information that the summed differences alone hide.'))

card('online-simulator', 'Construct the simulated execution', 'Beaver multiplication', r'''<p>The simulator receives \(C,\boldsymbol x_C,y\) and must recreate a complete record without honest inputs. </p>
<p>For a corrupted owner, it runs the sharing rule on that owner's known input, retaining the random selections and outgoing components. For an honest owner, it samples the coalition-visible subset uniformly, as additive privacy permits. It samples the coalition's triple components uniformly and independently, as the opening proof permits.</p>
<p>At local gates, it performs the corrupted holders' actual arithmetic. At multiplication, it calculates their broadcasts from their stored components, then samples the honest broadcasts from the uniform whole-list distribution just proved. The summed messages give \(\delta,\varepsilon\), which it uses in the genuine product-share formula.</p>
<p>This preserves the record's arithmetic relationships. Only messages proved uniform are sampled freely. One step remains: final announcements must add to the answer \(y\) supplied to the simulator.</p>''', ('L pp. 3,8',), ('constructive input and gate simulator', 'correlated state preservation'), ('mask-privacy',),
boxes=(),
reasoning=(('The simulated history obeys all known arithmetic constraints', 'Input totals and corrupted broadcasts are computed from the known inputs and state, while only proven-uniform unseen messages are sampled.'),),
check=('Why preserve a corrupted owner’s outgoing sum?', 'That owner knows both its input and its full share list. A wrong sum would immediately expose the simulated record.'))

card('output-refresh', 'Make the final messages agree', 'Beaver multiplication', r'''<p>The final messages must add to the permitted answer \(y\). Our demonstrated protocol adds a step to the lecture: prepare a fresh independent sharing \([0]=(r_1,\ldots,r_n)\), then replace each output announcement \(z_i\) by \(\widehat z_i=z_i+r_i\). The answer stays unchanged:</p>
\[\begin{aligned}\sum_i\widehat z_i&=\sum_i z_i+\sum_i r_i\\&=y+0=y.\end{aligned}\]
<p>The simulator samples the coalition's refresh components uniformly, using additive privacy. Given these components, honest ones are uniform over lists completing zero. Adding the honest output components shifts these lists one-to-one. The honest announcements are therefore uniform subject to totaling</p>
\[y-\sum_{i\in C}\widehat z_i.\]
<p>The simulator knows this total. It samples all but one honest announcement uniformly and chooses the last to complete it. This matches every hidden output state, completing the simulation. With everyone corrupted, it runs the protocol on their known inputs.</p>''', ('L pp. 4,8; teaching addition',), ('independent zero-sharing refresh', 'output-conditioned simulation'), ('online-simulator',),
boxes=(),
reasoning=(('The output refresh leaves the answer unchanged', 'The added components sum to zero.'), ('Final honest announcements are simulatable from the allowed output', 'A one-to-one shift of the uniform zero-sharing completions gives uniform announcements with a total fixed by y and corrupted announcements.')),
check=('Two announcements total \\(8\\); the first is \\(12\\). Find the second.', 'It must be \\(8-12\\equiv13\\pmod{17}\\), rather than an independent random value.'))

card('mask-reuse', 'Why a mask needs one use', 'Beaver multiplication', r'''<p>Suppose two multiplications reuse mask \(a\) for inputs \(x^{(1)},x^{(2)}\), where superscripts label the uses. The openings are \(\delta^{(1)}=x^{(1)}-a\) and \(\delta^{(2)}=x^{(2)}-a\). Subtracting them gives</p>
\[\begin{gathered}\delta^{(2)}-\delta^{(1)}\\=(x^{(2)}-a)-(x^{(1)}-a)\\=x^{(2)}-x^{(1)}.\end{gathered}\]
<p>The mask cancels, revealing the private difference. Knowing either input then recovers the other.</p>
''' + reuse_lab() + r'''
<p>As in our first example, separately uniform messages can leak through their relationship. Reusing the mask makes the second opening depend on the first. Redistributing that same mask into new shares cannot help: subtraction still cancels its total. Every multiplication therefore needs a fresh independently generated triple.</p>''', ('L p. 7', 'W Q3, pp. 3–4'), ('mask-reuse attack', 'fresh independent triples'), ('output-refresh',),
boxes=(),
reasoning=(('Reused masking exposes a private difference', 'Subtracting the two openings cancels the identical random term, leaving a quantity that need not follow from the intended output.'),),
check=('What do reused-mask openings \\(2\\) and \\(6\\) reveal?', 'The second secret minus the first is \\(6-2=4\\) in the field.'))

card('offline-and-cost', 'Preprocessing and communication', 'Beaver multiplication', r'''<p>Replacing the dealer means preparing shared random products. The lecture uses <strong>homomorphic encryption</strong>, which allows calculations on encrypted values. Participants encrypt mask components and calculate an encryption of \(ab\). A joint decryption procedure returns shares of that product. Securing this setup requires additional cryptographic assumptions.</p>
<p>This <strong>preprocessing</strong> precedes the private inputs. The later <strong>online phase</strong> opens two components per holder per multiplication. With \(M\) multiplications and \(n\) holders, that gives \(2nM\) field-element broadcasts. Delivering each to \(n-1\) recipients costs \(2n(n-1)M\) field elements.</p>
<p>One element needs \(\lceil\log_2p\rceil\) bits, the smallest integer \(b\) satisfying \(2^b\ge p\). This excludes input sharing, final release and preprocessing. For fixed \(n\), local work grows with total gate count \(G\). Gates with available inputs can open together; others must wait. Hence data volume and sequential rounds are different costs.</p>''', ('L pp. 7–8', 'W Q3(b), pp. 3–4'), ('homomorphic preprocessing outline', 'online cost units', 'multiplication rounds'), ('mask-reuse',),
boxes=(),
reasoning=(('Each multiplication contributes two broadcasts per holder', 'The Beaver protocol opens two shared differences, yielding 2nM components and n−1 separate deliveries per broadcast.'),),
check=('Three holders, two multiplications with available inputs: what is sent?', 'They broadcast \\(2\\cdot3\\cdot2=12\\) components together in one round.'))

card('beaver-square', 'Use the structure of a square', 'Beaver multiplication', r'''<p>When both inputs are the same, we can exploit the square's structure. In HW6 Q3(b), the dealer independently shares a uniform mask \(a\) and its square \(a^2\). The holders open only \(\delta=x-a\), then use</p>
\[\begin{gathered}\delta(x+a)+a^2\\=(x-a)(x+a)+a^2\\=x^2-a^2+a^2=x^2.\end{gathered}\]
<p>The cross terms cancel when the brackets are multiplied, and the prepared square cancels \(-a^2\). Because \(\delta\) is public, these operations are local.</p>
<p>If holder \(i\) has components \(a_i,w_i\) of \([a],[a^2]\), it produces \(z_i=\delta(x_i+a_i)+w_i\). Their sum is the expression above. The observed square components have identical probabilities for every total, so they do not bias the mask; our opening-privacy argument applies.</p>
<p>Opening one value instead of two halves volume from \(2n\) to \(n\) components. Both versions already open their values simultaneously, so each needs one opening round.</p>''', ('W Q3(b), pp. 3–4',), ('specialized Beaver square', 'one-opening derivation', 'payload versus rounds'), ('offline-and-cost',),
boxes=(),
reasoning=(('One masked opening suffices to share x squared', 'Expanding (x−a)(x+a)+a² cancels a², and summing the proposed components gives that expression.'),),
check=('What is halved in the specialized square protocol?', 'Opening volume falls from \\(2n\\) to \\(n\\) field elements. Both versions already need only one opening round.'))

card('polynomial-preprocessing', 'Prepare powers for a polynomial', 'Beaver multiplication', r'''<p>The square trick extends to calculations such as \(f(x)=2+3x+x^2\). More generally, a <strong>polynomial</strong> adds powers multiplied by public coefficients:</p>
\[f(X)=\sum_{k=0}^{d}\beta_kX^k.\]
<p>Its degree \(d\) is the highest nonzero-coefficient power. HW6 Q3(c) prepares independently randomized sharings of \(a,a^2,\ldots,a^d\) for uniform mask \(a\), giving each holder \(d\) components.</p>
<p>Opening \(\delta=x-a\) gives \(x=\delta+a\). Expanding \(k\) copies yields</p>
\[x^k=\sum_{j=0}^{k}\binom{k}{j}\delta^{k-j}a^j.\]
<p>The coefficient \(\binom{k}{j}\) counts ways to select \(a\) from \(j\) factors; the others contribute \(\delta\). For a square this is \(\delta^2+2\delta a+a^2\). Every multiplier of a prepared \([a^j]\) is public, so holders calculate the powers locally, then form</p>
\[[f(x)]=\sum_{k=0}^{d}\beta_k[x^k].\]
<p>The term \(a^0=1\) uses shares \((1,0,\ldots,0)\). Separately randomized power sharings do not favor any mask value in the coalition's view, preserving the opening's privacy.</p>''', ('W Q3(c), p. 4',), ('polynomial preprocessing', 'binomial expansion', 'public constant term'), ('beaver-square',),
boxes=(),
reasoning=(('Preprocessed powers replace secret multiplications after one opening', 'Binomial expansion expresses every needed x power as a public linear combination of the supplied a powers.'),),
check=('Does degree \\(d=0\\) require an opening?', 'No. Share the public constant directly as \\((\\beta_0,0,\\ldots,0)\\).'))

card('malicious-guarantees', 'When a holder sends false values', 'Malicious behavior', r'''<p>A dishonest holder can wait for the other output shares, then force its chosen answer \(\widehat b\) by announcing</p>
\[\widehat z_i=\widehat b-\sum_{j\ne i}z_j.\]
<p>The sum becomes \(\widehat b\): identifying the sender does not validate its message (HW6 Q2(a)).</p>
<p><strong>Privacy</strong> protects hidden inputs; <strong>correctness</strong> requires accepted answers to match the agreed function. Preventing input choices based on hidden honest inputs is <strong>input independence</strong>.</p>
<p>Delivery poses another problem. The last sender can reconstruct using its own share, then withhold that share from others. <strong>Fairness</strong> requires honest participants to learn the answer whenever the attacker does. HW6 Q2 excludes such withholding.</p>
<p>Under suitable assumptions, general MPC achieves the first three protections against \(n-1\) corrupted participants. General fairness additionally requires an honest majority. We next fix messages before disclosure, then check them.</p>''', ('L pp. 8–9', 'W Q2(a,c), pp. 1–2'), ('output manipulation', 'malicious security goals', 'fairness and abort scope'), ('polynomial-preprocessing',),
boxes=(),
reasoning=(('A last sender can force a chosen result', 'Substituting its selected component makes the sum equal b.'), ('Fixing message time alone does not ensure correctness', 'A predetermined nonzero component offset also changes the reconstructed result.')),
check=('Can a message fixed early still corrupt the answer?', 'Yes. Announcing \\(z_i+\\Delta\\) changes the total by \\(\\Delta\\), even if chosen before other messages arrive.'))

card('commitments-channel', 'Fix messages before revealing them', 'Malicious behavior', r'''<p>HW6 Q2(b) uses a <strong>commitment</strong> to fix each message before anyone reveals its contents.</p>
<p>The sender calculates a commitment from its message and random selections, then broadcasts it. Later it reveals the message and selections so recipients can check consistency. <strong>Hiding</strong> conceals the message before opening; <strong>binding</strong> prevents opening that commitment to a different message.</p>
<p>Here <strong>Push</strong> broadcasts the commitment. <strong>Pull</strong> releases and verifies the opening after everyone pushes; a failed check causes an abort. Binding therefore prevents changing a message after reading honest cleartexts.</p>
<p>A committed share may still be incorrect. Hiding and binding also permit some relationships: copying another commitment may permit a matching opening once revealed. Nor do they force a sender to open. HW6 assumes continued participation; stronger guarantees need further justification.</p>''', ('W Q2(b,c), p. 2', 'L pp. 8–9'), ('commitment properties', 'Push Pull schedule', 'fixed messages versus independent messages'), ('malicious-guarantees',),
boxes=(),
reasoning=(('Commitment scheduling prevents a later cleartext choice', 'Binding fixes the message before the opening phase, while hiding withholds honest cleartexts during commitment.'),),
check=('HW6 Q2(c): does a commitment prove a share is valid?', 'No. It fixes a chosen message, which may have contained an incorrect share from the beginning.'))

card('authenticated-shares', 'Attach a hidden consistency relation', 'Malicious behavior', r'''<p>To reject false openings, HW6 Q2(d) attaches a hidden consistency relation to each value. It uses a uniform shared secret key \([a]\) and gives shared value \([x]\) an <strong>authentication tag</strong> \([t]\) satisfying</p>
\[t=ax.\]
<p>This \(a\) is the authentication key, distinct from the earlier multiplication mask. Holder \(i\) knows only components \(a_i,x_i,t_i\). The relation must survive every calculation.</p>
<p>If \([y]\) has tag \([u]\), adding tags works because</p>
\[\begin{aligned}t+u&=ax+ay\\&=a(x+y).\end{aligned}\]
<p>Thus local tag addition authenticates the sum. A product needs tag \(axy\), obtained by securely multiplying \([t]\) by \([y]\), since \(ty=(ax)y\). Multiplying \([x]\) by \([u]\) also works.</p>
<p>These equations specify what a maliciously secure implementation must maintain. Correct randomized setup and protected multiplication are assumptions here; the identities alone do not force dishonest holders to follow them. The next step checks the resulting opening.</p>''', ('W Q2(d), pp. 2–3', 'L p. 9'), ('global key and authentication tag', 'tag addition', 'product-tag requirements'), ('commitments-channel',),
boxes=(),
reasoning=(('Tag addition authenticates the sum', 'Distributivity converts t+u into a(x+y).'), ('A product tag needs protected multiplication', 'The required identity ty=axy involves two shared values and cannot be computed by local component multiplication.')),
check=('Why not use \\(tu\\) as the product tag?', 'It equals \\(a^2xy\\), with an extra key factor. The desired tag is \\(axy\\).'))

card('mac-security', 'Check without revealing the key', 'Malicious behavior', r'''<p>For an announced value \(\widehat x\), holders test the tag relation using one check component each:</p>
\[z_i=\widehat x a_i-t_i.\]
<p>They fix these messages before revealing them. An honest opening has \(\widehat x=x\), giving</p>
\[\begin{aligned}\sum_i z_i&=x\sum_i a_i-\sum_i t_i\\&=xa-t=0.\end{aligned}\]
<p>The test accepts a zero sum and otherwise aborts. Individual components need not vanish, so privacy must cover their whole list.</p>
<p>Fix the key components and assume tag components are uniform subject to total \(ax\). Any proposed zero-sum check list \(\boldsymbol z\) requires exactly one tag list, \(t_i=xa_i-z_i\), with the correct total. These lists are equally likely, so the check distribution is the same for every key.</p>
<p>If a coalition already knows some key and tag components, its own checks are fixed. The remaining checks are still uniform subject to completing zero. Under this randomized-tag assumption, the opening adds no key information.</p>''', ('W Q2(e), p. 3',), ('authenticated opening check', 'joint check-vector privacy'), ('authenticated-shares',),
boxes=(),
reasoning=(('Honest openings pass the sum check', 'The component sum equals xa−t, which vanishes by authentication.'), ('The revealed vector adds no key information', 'Reversing the component equation maps every proposed zero-sum check vector to exactly one equally likely tag vector, including after known components are fixed.')),
check=('Can honest checks be \\((3,5,9)\\) modulo \\(17\\)?', 'Yes. Their sum is zero in the field; individual check components need not vanish.'))

card('mac-forgery', 'When can a false opening pass?', 'Malicious behavior', r'''<p>If an attacker changes a value component by \(\Delta\ne0\), reconstruction gives \(x+\Delta\). The prescribed checks then sum to</p>
\[\begin{gathered}(x+\Delta)a-t\\=xa+\Delta a-ax=\Delta a.\end{gathered}\]
<p>To force zero, the attacker must subtract a correction \(\gamma=\Delta a\). Assume it fixes its guess before honest checks appear, and the key remains uniform given its earlier knowledge. A fixed guess works for exactly one key:</p>
\[a=\gamma/\Delta.\]
<p>The nonzero divisor has an inverse, so only one of the \(p\) equally likely keys works. A blind forgery therefore succeeds with probability \(1/p\). The homework's phrase “must know the key” overlooks this possible lucky guess.</p>
<p>If the attacker could first read all honest checks, it could instead announce their negative sum and force acceptance without the key. Thus the fixed-before-reveal schedule and the uniform hidden key are both essential to this probability argument.</p>''', ('W Q2(e), p. 3',), ('MAC forgery relation', 'one-over-field-size probability', 'fixed-before-reveal assumption'), ('mac-security',),
boxes=(),
reasoning=(('One fixed correction succeeds for exactly one key', 'The nonzero offset has an inverse, so γ=Δa has the unique solution a=γ/Δ.'), ('Late check selection defeats the intended test', 'After honest checks are known, their negative sum is an accepting corrupted contribution.')),
check=('For \\(p=17,\\Delta=2,\\gamma=6\\), which key permits forgery?', 'Only \\(a=6/2=3\\) works, so the fixed guess succeeds for one of the \\(17\\) uniform keys.'))

card('threshold-definition', 'Recover without every holder', 'Threshold sharing', r'''<p>Additive sharing needs every component: one unavailable holder prevents recovery. We might prefer any three of five holders to recover the secret, while any two learn nothing. <strong>Threshold sharing</strong> generalizes this requirement to \(t\) of \(n\) holders.</p>
<section class="statement"><h2>Definition 3 · Threshold sharing</h2><p>For \(1\le t\le n\), efficient randomized \(\operatorname{Gen}(n,t,\alpha)\) returns indexed shares of \(\alpha\) from secret set \(\mathcal Z\). Efficient \(\operatorname{Recons}\) must recover \(\alpha\) from every choice of \(t\) generated shares. For any secrets \(\alpha,\alpha'\) and any set \(S\) of \(t-1\) holders, perfect privacy requires</p>
\[\begin{gathered}\operatorname{Gen}(n,t,\alpha)[S]\\\equiv\operatorname{Gen}(n,t,\alpha')[S].\end{gathered}\]</section>
<p>The brackets select the observed shares; \(\equiv\) means identical complete distributions. Every observed list must therefore have the same probability for either secret. A smaller group sees only part of such a list, inheriting privacy. Merely leaving several possible secrets is insufficient if their probabilities differ.</p>''', ('L Definition 3, p. 9',), ('threshold algorithms', 'correctness quantifiers', 'perfect distributional privacy'), ('mac-forgery',),
boxes=('def-threshold',),
reasoning=(('Privacy extends to smaller coalitions', 'Their observations are fixed projections of larger observations whose distributions already agree.'),),
check=('What must 3-out-of-5 sharing provide?', 'Every three valid shares reconstruct; every two have secret-independent observation probabilities, which also protects individual shares.'))

card('shamir-generation', 'Place the secret in a polynomial', 'Threshold sharing', r'''<p>For threshold two, place the secret at position zero of \(f(X)=\alpha+a_1X\), using random coefficient \(a_1\). Two distinct points determine this line. With \(\alpha=3,a_1=1\) modulo \(17\), the first holders receive \((1,4)\) and \((2,5)\). Higher thresholds use more random coefficients.</p>
<section class="statement"><h2>Definition 4 · Shamir sharing</h2><p>Choose prime \(p>n\) and independent uniform coefficients \(a_1,\ldots,a_{t-1}\in\mathbb F_p\). For secret \(\alpha\), form</p>
\[f(X)=\alpha+\sum_{j=1}^{t-1}a_jX^j.\]
<p>Holder \(P_i\) receives \(s_i=(i,y_i)\), with \(y_i=f(i)\). Reconstruct the polynomial from any \(t\) shares and return \(f(0)\).</p></section>
<p>At zero, all positive powers vanish, leaving \(\alpha\). The condition \(p>n\) keeps positions \(1,\ldots,n\) distinct and nonzero. The degree is at most \(t-1\), because selected coefficients may be zero. We must now prove recovery from enough points and privacy from too few.</p>''', ('L Definition 4, p. 10',), ('polynomial coefficients and degree', 'Shamir generation', 'distinct nonzero positions'), ('threshold-definition',),
boxes=('def-shamir',),
reasoning=(('The secret is the polynomial value at zero', 'All positive powers vanish at X=0, leaving the fixed constant coefficient.'), ('Specified share positions stay valid', 'p>n keeps positions 1 through n distinct and excludes the secret position zero.')),
check=('Why exclude evaluation position zero?', 'It would directly disclose \\(f(0)=\\alpha\\), the secret.'))

card('interpolation-lemma', 'Recover a polynomial from points', 'Threshold sharing', r'''<p>Shamir uses <strong>interpolation</strong>, recovering a polynomial from observed values:</p>
<section class="statement"><h2>Lemma 2 · Interpolation</h2><p>Any \(t\) points \((x_i,y_i)\) at distinct field positions determine one polynomial of degree at most \(t-1\).</p></section>
<p>For these \(t\) point indices \(I\), the <strong>Lagrange polynomial</strong> selecting point \(i\) is</p>
\[\lambda_i(X)=\prod_{j\in I\setminus\{i\}}\frac{X-x_j}{x_i-x_j}.\]
<p>The product multiplies one factor per other position. At \(X=x_i\), all are \(1\); at another observed position, one is zero. Distinct positions make division valid. Hence</p>
\[f(X)=\sum_{i\in I}y_i\lambda_i(X)\]
<p>matches each required value: exactly one multiplier survives. Each product has \(t-1\) linear factors, giving the degree bound.</p>
<p>For uniqueness, subtract two proposed solutions. A zero at \(x_i\) supplies factor \(X-x_i\), so \(t\) distinct zeros require degree at least \(t\) unless the difference is identically zero. Its degree is at most \(t-1\), so the solutions coincide.</p>''', ('L p. 10', 'W Q4(a), Q1(c)'), ('Lagrange construction', 'interpolation uniqueness', 'polynomial root factor rule'), ('shamir-generation',),
boxes=('lemma-interpolation',),
reasoning=(('The Lagrange sum matches each specified value', 'Exactly one basis value is 1 and all the others are 0 at each sample position.'), ('The interpolant is unique', 'A nonzero difference would have t distinct linear root factors but degree at most t−1.')),
check=('HW6 Q1(c): why not arbitrary points and exact degree?', 'Repeated positions may conflict. Distinct positions can determine a lower-degree polynomial. The lemma requires distinct positions and degree at most \\(t-1\\).'))

card('vandermonde-system', 'Read the coefficient equations', 'Threshold sharing', r'''<p>The lecture solves for coefficients, writing the constant as \(a_0=\alpha\). Our points \((1,4),(2,5)\) require \(a_0+a_1=4\) and \(a_0+2a_1=5\). Subtraction gives \(a_1=1\), then \(a_0=3\).</p>
<p>A <strong>matrix</strong> arranges those equation coefficients in rows and columns:</p>
\[\begin{pmatrix}1&1\\1&2\end{pmatrix}\begin{pmatrix}a_0\\a_1\end{pmatrix}=\begin{pmatrix}4\\5\end{pmatrix}.\]
<p>Each row multiplies the coefficient list and adds the products, producing one equation. For \(t\) points, row \(i\) is \((1,x_i,\ldots,x_i^{t-1})\). This <strong>Vandermonde matrix</strong> \(\boldsymbol V\) gives \(\boldsymbol V\boldsymbol a=\boldsymbol y\), with coefficient and observed-value vectors.</p>
<p>The lecture uses a matrix criterion: a nonzero <strong>determinant</strong> guarantees unique solutions. Here that number is</p>
\[\begin{gathered}\det(\boldsymbol V)\\=\prod_{1\le i<j\le t}(x_j-x_i).\end{gathered}\]
<p>Distinct positions make every factor nonzero. Thus \(\boldsymbol a=\boldsymbol V^{-1}\boldsymbol y\), where the inverse reverses the matrix operation. This confirms the uniqueness already proved by our explicit interpolation construction.</p>''', ('L p. 10',), ('matrix-vector multiplication', 'Vandermonde system', 'supplied determinant criterion'), ('interpolation-lemma',),
boxes=(),
reasoning=(('Distinct positions give a unique coefficient solution', 'The stated Vandermonde determinant is a product of nonzero field differences, so the supplied uniqueness criterion applies.'),),
check=('What happens if two positions coincide?', 'The matrix repeats a row and its determinant becomes zero, so the uniqueness guarantee fails.'))

card('shamir-reconstruction', 'Recover the value at zero', 'Threshold sharing', r'''<p>We need only \(f(0)\), rather than every coefficient. Shamir uses positions \(x_i=i\). Evaluating at zero gives weights for selected holders \(I\):</p>
\[\lambda_i(0)=\prod_{j\in I\setminus\{i\}}\frac{-j}{i-j}.\]
<p>Using their received values, reconstruction becomes</p>
\[\begin{aligned}\alpha&=f(0)\\&=\sum_{i\in I}\lambda_i(0)f(i).\end{aligned}\]
<p>For \(I=\{1,2\}\), the weights are \((-2)/(1-2)=2\) and \((-1)/(2-1)=-1\). Our shares \((1,4),(2,5)\) therefore recover \(2\cdot4-5=3\).</p>
<p>The weights depend on positions, not secret values. For any \(t\) valid shares, the uniqueness lemma says the interpolated polynomial must be the one that generated them. Its value at zero is therefore the original secret, proving correctness for every threshold set.</p>
<p>For \(t=1\), the product has no factors and equals \(1\). This proof assumes genuine values; ordinary Shamir sharing does not detect a holder who submits a false one.</p>''', ('L pp. 10–11', 'W Q4(a), p. 4'), ('public reconstruction weights', 'Shamir correctness', 'valid indexed shares'), ('vandermonde-system',),
boxes=(),
reasoning=(('The reconstruction weights recover the secret', 'Evaluating the already proved interpolation identity at zero gives the stated weighted sum.'),),
check=('Reconstruct from points \\((1,7),(2,11)\\).', 'The position-dependent weights give \\(2\\cdot7-11=3\\).'))

card('shamir-privacy', 'Compare observation probabilities', 'Threshold sharing', r'''<p>We now need to prove privacy for \(t-1\) holders.</p>
<section class="statement"><h2>Lemma 3 · Shamir security</h2><p>Shamir sharing is correct and perfectly private against \(t-1\) holders.</p></section>
<p>For fixed nonzero positions \(S\), consider any proposed observed values \(\boldsymbol z\). Adding \((0,\alpha)\) for a candidate secret gives \(t\) distinct points. Interpolation determines exactly one polynomial, hence one random coefficient list \((a_1,\ldots,a_{t-1})\).</p>
<p>All \(p^{t-1}\) lists are equally likely. The actual observed list \(\boldsymbol y_S\) therefore satisfies</p>
\[\Pr[\boldsymbol y_S=\boldsymbol z]=\frac1{p^{t-1}}.\]
<p>This probability is identical for every candidate secret, proving the required privacy.</p>
''' + shamir_lab() + r'''''', ('L Lemma 3, p. 11',), ('full Shamir privacy proof', 'equally likely coefficient lists'), ('shamir-reconstruction',),
boxes=('lemma-shamir',),
reasoning=(('The full observation distribution is secret-independent', 'A proposed observation and secret select exactly one equally likely coefficient list for every candidate secret.'),),
check=('Why probability \\(1/17\\) in the example?', 'Each secret needs exactly one coefficient, \\(a_1=4-\\alpha\\), among \\(17\\) uniform choices.'))

card('group-operations', 'Calculate with encoded values', 'Threshold signatures', r'''<p>A <strong>digital signature</strong> lets a key owner authorize a message that others verify using its public key. We want several holders to sign together without disclosing their key shares to the combiner. Powers in a mathematical group will supply the needed calculation.</p>
<p>Repeatedly multiply by \(3\), keeping remainders modulo \(11\):</p>
\[3^0=1,\quad3^1=3,\quad3^2=9,\]
\[3^3\equiv5,\quad3^4\equiv4,\quad3^5\equiv1.\]
<p>These five values repeat. They form a <strong>cyclic group</strong>: products can be regrouped and stay in the set, \(1\) leaves a value unchanged, and each value has an inverse multiplying it to \(1\). The element \(3\) is a <strong>generator</strong>, producing the set through powers. Its order is \(5\), meaning five elements.</p>
<p>Generally we use a group \(G\) of prime order \(p\) with generator \(g\). Exponents repeat modulo \(p\); here that is \(5\), although values were represented modulo \(11\). This distinction will let field arithmetic operate on exponents.</p>''', ('W Q4(b,c), p. 5',), ('cyclic group', 'generator and prime order', 'exponent domain', 'discrete logarithm'), ('shamir-privacy',),
boxes=(),
reasoning=(('Exponents repeat modulo the group order', 'The concrete five-element cycle returns to identity at the fifth power, distinguishing exponent modulus from representation modulus.'),),
check=('Why is \\(3^7=3^2\\) in this group?', 'Because \\(3^5\\equiv1\\pmod{11}\\). Exponents repeat modulo the group order \\(5\\).'))

card('exponent-interpolation', 'Apply weights to encoded values', 'Threshold signatures', r'''<p>For a known group element \(h\), multiplying \(h^a,h^b\) gives \(h^{a+b}\). Raising \(h^a\) to known power \(k\) gives \(h^{ka}\). These exponent rules implement a weighted sum without reading the exponents—the operations needed for reconstruction.</p>
<p>In HW6 Q4(b), polynomial \(\omega\) has degree at most \(t-1\). We know \(h^{\omega(i)}\) at \(t\) distinct positions \(i\in I\), and request the encoding at position \(i^\ast\). The star marks that target. The group's order \(p\) matches the polynomial field \(\mathbb F_p\).</p>
<p>Applying the interpolation weights through exponentiation gives</p>
\[\begin{gathered}\prod_{i\in I}\bigl(h^{\omega(i)}\bigr)^{\lambda_i(i^\ast)}\\=h^{\sum_{i\in I}\lambda_i(i^\ast)\omega(i)}\\=h^{\omega(i^\ast)}.\end{gathered}\]
<p>The powers multiply each hidden value by its weight; the product adds the exponents. All weights depend only on public positions, so these operations are available. For a Shamir polynomial with \(\omega(0)=\alpha\), choosing target zero gives \(h^\alpha\) without reconstructing scalar \(\alpha\).</p>''', ('W Q4(b), p. 5',), ('interpolation in exponents', 'arbitrary target position', 'public weights'), ('group-operations',),
boxes=(),
reasoning=(('Public group operations implement the weighted exponent sum', 'Exponentiation applies each interpolation weight and multiplication adds those weighted exponents, yielding the interpolation identity.'),),
check=('Combine positions one and two to recover the encoding at zero.', 'Use weights \\(2,-1\\): \\((h^{\\omega(1)})^2(h^{\\omega(2)})^{-1}=h^{\\omega(0)}\\).'))

card('bls-interface', 'Verify a hidden exponent', 'Threshold signatures', r'''<p>BLS uses a secret exponent as its signing key. A hash-to-group function \(H\) maps message \(m\) to group element \(H(m)\).</p>
<p>HW6 supplies a relation checker \(O_{\mathrm{DDH}}\): given \(g^a,g^b,g^c\), it accepts exactly when \(c=ab\) modulo the group order. This checker is an assumed capability, not a way to recover the exponents.</p>
<section class="statement"><h2>HW6 Definition 1 · BLS</h2><p><strong>KeyGen</strong> selects uniform secret \(\alpha\in\mathbb F_p\) and publishes \(\operatorname{pk}=g^\alpha\). <strong>Sign</strong> returns \(\sigma=H(m)^\alpha\). <strong>Verify</strong> accepts when</p>
\[O_{\mathrm{DDH}}(\operatorname{pk},H(m),\sigma)=1.\]</section>
<p>Writing \(H(m)=g^b\), a genuine signature is \(g^{\alpha b}\), the exact relation checked. This proves correctness.</p>
<p>Recovering \(a\) from \(g^a\) is the <strong>discrete logarithm problem</strong>. Selected cryptographic groups assume it is difficult, while multiplication is efficient.</p><p><strong>Unforgeability</strong> additionally requires negligible success in signing a new message for efficient attackers, even after obtaining signatures on chosen other messages. Correct verification alone does not prove this security guarantee.</p>''', ('W Definition 1, p. 5',), ('BLS algorithms', 'DDH relation checker', 'signature correctness and unforgeability'), ('exponent-interpolation',),
boxes=('def-bls',),
reasoning=(('An honestly produced signature passes verification', 'Expressing the hashed group element as g^b turns its signature into g^(αb), the exact relation tested.'),),
check=('Must the relation checker reveal the exponents?', 'No. It only reports whether their stated multiplication relation holds.'))

card('threshold-signatures', 'Produce a signature together', 'Threshold signatures', r'''<p>Because BLS places the key in an exponent, encoded interpolation lets \(t\) of \(N\) holders sign without reconstructing secret key \(\alpha\). HW6 Q4(c) constructs it as follows.</p>
<p>During <strong>KeyGen</strong>, a trusted generator shares secret \(\alpha\) with Shamir polynomial \(f\), giving holder \(i\) the key \(\alpha_i=f(i)\). It publishes \(\operatorname{pk}=g^\alpha\) and indexed keys \(\operatorname{pk}_i=g^{\alpha_i}\). We require \(N<p\) as before.</p>
<p>To <strong>Sign</strong> message \(m\), each holder sends \(\sigma_i=H(m)^{\alpha_i}\). For \(t\) valid contributions at positions \(I\), <strong>Combine</strong> calculates</p>
\[\begin{aligned}\sigma&=\prod_{i\in I}\sigma_i^{\lambda_i(0)}\\&=H(m)^{\sum_{i\in I}\lambda_i(0)\alpha_i}\\&=H(m)^\alpha.\end{aligned}\]
<p>Exponent rules give the second line; Shamir reconstruction gives the third. The result is ordinary BLS, so <strong>Verify</strong> uses the original check under \(\operatorname{pk}\).</p>
<p>The public key and signature each remain one group element. This assumes correct trusted generation and authentic indexed public keys. We next verify the contributions.</p>''', ('W Q4(c), pp. 5–6',), ('threshold BLS four algorithms', 'combination correctness', 'constant final size'), ('bls-interface',),
boxes=(),
reasoning=(('Threshold combination yields an ordinary BLS signature', 'The weighted group product sums secret exponents exactly as Shamir reconstruction recovers α.'),),
check=('May weights from different holder positions be reused?', 'No. The interpolation weights depend on the actual contributing positions; different weights generally give a different exponent.'))

card('checking-signature-shares', 'Check each contribution', 'Threshold signatures', r'''<p>A holder might submit an incorrect partial signature. HW6 Q4(d) checks it under that holder's established public key:</p>
\[O_{\mathrm{DDH}}(\operatorname{pk}_i,H(m),\sigma_i)=1.\]
<p>Because \(\operatorname{pk}_i=g^{\alpha_i}\), this is ordinary BLS verification for exponent \(\alpha_i\). The combiner rejects invalid values and combines \(t\) valid contributions from distinct positions for the same message.</p>
<p>Shamir privacy says fewer than \(t\) scalar shares reveal nothing about \(\alpha\). However, this system also publishes powers such as \(g^{\alpha_i}\) and exposes signing interactions. Those observations lie outside the scalar-sharing statement. Unlimited computation could recover exponents from public powers, so their protection is computational.</p>
<p>Unforgeability must therefore cover that public information using cryptographic assumptions. HW6 gives an informal argument; scalar privacy alone does not establish the full claim. Verification also cannot force cooperation: rejecting a bad contribution does not replace it, and signing still requires \(t\) valid contributions to arrive.</p>''', ('W Q4(c,d), p. 6',), ('partial signature verification', 'public-view security qualification', 'threshold availability'), ('threshold-signatures',),
boxes=(),
reasoning=(('Partial verification enforces the signer-specific exponent', 'Substituting pk_i=g^(α_i) into ordinary BLS verification tests the required contribution.'), ('Scalar privacy alone is not threshold unforgeability', 'The actual public view also contains group encodings and signing interactions absent from the scalar-sharing statement.')),
check=('Can two valid contributions finish a 3-out-of-5 signature?', 'No. Detecting a bad contribution does not replace the missing third valid contribution.'))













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
