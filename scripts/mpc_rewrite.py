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
    'lemma-additive': 'Lemma 1 · Additive coalition privacy · L p. 4',
    'gmw-gates': 'Boxed GMW observation · Secure addition and multiplication suffice · L p. 4',
    'def-threshold': 'Definition 3 · Threshold secret sharing · L p. 9',
    'def-shamir': 'Definition 4 · Shamir secret sharing · L p. 10',
    'lemma-interpolation': 'Lemma 2 · Polynomial interpolation · L p. 10',
    'lemma-shamir': 'Lemma 3 · Shamir correctness and privacy · L p. 11',
    'def-bls': 'HW6 Definition 1 · BLS signature scheme · W p. 5',
}
SOURCE_INTRO = r'''<p>This 30-card course follows the 11-page typed MPC lecture and selected HW6 applications. It maps all eight boxed lecture items and the homework's BLS definition. The separate HW6 reader retains the complete assignment. The supplied 2025 endterm contains differential privacy, so no question here is attributed to that exam.</p>
<p>For a complete simulation argument, the demonstrated protocol adds an independent sharing of zero before opening its final result. This explicitly labelled addition preserves the answer and makes the joint final transcript easy to simulate for every coalition. The lecture's original release step did not include this refresh. No fresh review of the unavailable handwritten MPC notes is claimed.</p>'''
SOURCE_CONTEXT = r'''<p>Throughout the online construction, parties are semi-honest, channels for distributing shares are private and authenticated, and public openings use consistent authenticated broadcast. Preprocessing supplies correct, independently randomized, fresh triples and a fresh zero-sharing. These are assumptions of the online proof, not consequences of the fact that shares are hidden.</p>'''
SOURCE_ISSUES = [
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
    r'The interpolation lemma is proved by explicit Lagrange basis polynomials and the root bound. This proves the same statement as the source’s Vandermonde argument without assuming unexplained matrix inversion.',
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
<table><thead><tr><th>Holder</th><th>\(u_i\)</th><th>\(v_i\)</th><th>Result</th></tr></thead><tbody><tr><th>\(P_1\)</th><td>3</td><td>8</td><td data-value="first">11</td></tr><tr><th>\(P_2\)</th><td>4</td><td>11</td><td data-value="second">15</td></tr></tbody></table>
<div class="mpc-r-pair"><span>Reconstructed: <output data-value="actual">9</output></span><span>Required: <output data-value="target">9</output></span></div>
<p class="mpc-r-readout" data-value="verdict" aria-live="polite">Addition reconstructs the required sum.</p></div>'''


def beaver_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="beaver" aria-label="Follow one complete Beaver multiplication with three named parties">
<div class="mpc-r-controls"><label class="mpc-r-control">Wire \(u\): <output data-value="left">7</output><input type="range" min="0" max="16" value="7" step="1" data-param="left" aria-label="First private wire"></label><label class="mpc-r-control">Wire \(v\): <output data-value="right">2</output><input type="range" min="0" max="16" value="2" step="1" data-param="right" aria-label="Second private wire"></label></div>
<div class="mpc-r-parties"><div><strong>Alice \(P_1\)</strong><span>\((u_1,v_1)\): <b data-value="wire0">3, 8</b></span><span>\((d_1,e_1)\): <b data-value="opening0">1, 5</b></span></div><div><strong>Bob \(P_2\)</strong><span>\((u_2,v_2)\): <b data-value="wire1">4, 11</b></span><span>\((d_2,e_2)\): <b data-value="opening1">0, 3</b></span></div><div><strong>Cara \(P_3\)</strong><span>\((u_3,v_3)\): <b data-value="wire2">0, 0</b></span><span>\((d_3,e_3)\): <b data-value="opening2">1, 5</b></span></div></div>
<svg class="mpc-r-arrow mpc-r-down" viewBox="0 0 300 38" role="img" aria-label="Each party broadcasts its two opening components to everyone"><defs><marker id="mpc-r-beaver-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z"/></marker></defs><path d="M50 2V31M150 2V31M250 2V31" marker-end="url(#mpc-r-beaver-arrow)"/></svg>
<div class="mpc-r-board">Everyone sums the broadcasts:<br>\(d=\) <output data-value="d">2</output>, \(e=\) <output data-value="e">13</output></div>
<svg class="mpc-r-arrow mpc-r-down" viewBox="0 0 300 38" role="img" aria-label="Each party uses the public differences in its local output calculation"><path d="M50 2V31M150 2V31M250 2V31" marker-end="url(#mpc-r-beaver-arrow)"/></svg>
<div class="mpc-r-parties"><div>\(z_1=\) <output data-value="z0">8</output></div><div>\(z_2=\) <output data-value="z1">7</output></div><div>\(z_3=\) <output data-value="z2">16</output></div></div>
<p class="mpc-r-readout">Their sum is <output data-value="product">14</output> in \(\mathbb F_{17}\). Toy masks \(a=5,b=6\) are exposed here only to check arithmetic.</p></div>'''


def reuse_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="reuse" aria-label="Observe the difference revealed when one mask is used for two private values">
<label class="mpc-r-control">Second secret \(u^{(2)}\): <output data-value="second">11</output><input type="range" min="0" max="16" value="11" step="1" data-param="second" aria-label="Second value using the same mask"></label>
<div class="mpc-r-pair"><span>First opening: <output data-value="firstOpening">2</output></span><span>Second opening: <output data-value="secondOpening">6</output></span></div>
<p class="mpc-r-readout">Subtracting the openings reveals a secret difference of <strong data-value="difference">4</strong>. Here \(u^{(1)}=7\), \(a=5\), and arithmetic is in \(\mathbb F_{17}\).</p></div>'''


def shamir_lab():
    return r'''<div class="lab mpc-r-lab" data-course-lab="shamir" aria-label="Different candidate secrets produce the same observed Shamir share">
<label class="mpc-r-control">Candidate \(\alpha\): <output data-value="secret">3</output><input type="range" min="0" max="16" value="3" step="1" data-param="secret" aria-label="Candidate Shamir secret"></label>
<p class="mpc-r-readout">Keep \(q(1)=4\) fixed. Choose slope \(r_1=\) <output data-value="slope">1</output> in \(\mathbb F_{17}\).</p>
<div class="mpc-r-plot-label">Value \(q(X)\)</div><div class="mpc-r-fieldplot"><div class="mpc-r-y-ticks"><span>\(16\)</span><span>\(0\)</span></div><svg viewBox="0 0 280 150" class="mpc-r-shamir-plot" role="img" aria-label="Five discrete field evaluations. The observed point at one remains fixed."><path class="mpc-r-axis" d="M12 8V136H268"/><circle data-point="0" cx="20" cy="112.75" r="5"/><circle data-point="1" class="known" cx="80" cy="105" r="6"/><circle data-point="2" cx="140" cy="97.25" r="5"/><circle data-point="3" cx="200" cy="89.5" r="5"/><circle data-point="4" cx="260" cy="81.75" r="5"/></svg></div>
<div class="mpc-r-x-ticks"><span>\(0\)</span><span>\(1\)</span><span>\(2\)</span><span>\(3\)</span><span>\(4\)</span></div><div class="mpc-r-plot-label mpc-r-right">Position \(X\)</div>
<p class="mpc-r-readout">All \(17\) secrets remain compatible with that one share. The dots are field values, not a continuous curve.</p></div>'''


CARDS = []
REASONING_AUDIT = {}


def card(id, title, section, body, sources, concepts, requires=(), boxes=(), reasoning=()):
    CARDS.append(dict(id=id, title=title, section=section, body=body,
                      sources=list(sources), concepts=list(concepts),
                      requires=list(requires), boxes=list(boxes)))
    REASONING_AUDIT[id] = [{'claim': claim, 'explanation': explanation}
                         for claim, explanation in reasoning]


card('mpc-goal', 'Compute together without pooling inputs.', 'Define the promised information', r'''
<p>Alice, Bob and Cara hold private values \(x_1,x_2,x_3\). They agree to compute</p>
\[\begin{aligned}
y&=f(x_1,x_2,x_3)\\
 &=(x_1+x_2)x_3.
\end{aligned}\]
<p>The function \(f\) is public; its inputs belong to different people. This small circuit contains the addition and multiplication operations that also build larger computations.</p>
<p>A trusted party could receive the inputs privately, compute \(y\), and return only \(y\). <strong>Secure multi-party computation</strong>, or MPC, replaces that trusted computation with a conversation among the input owners.</p>
<p>What should that conversation reveal? Each participant already knows their own input and is entitled to the agreed output. They should gain no additional information from the computation. For example, an exact two-party sum necessarily reveals the other input: from \(y=x_1+x_2\), Alice obtains \(x_2=y-x_1\). The trusted party would permit the same inference.</p>
<p>We will protect the execution of the chosen function. Whether its output is appropriate to release is a separate question, answered differently by differential privacy.</p>
''', ('L pp. 1–3,9',), ('MPC goal', 'allowed output leakage', 'running circuit'),
     reasoning=(('MPC permits inferences from the intended output', 'Subtracting a known input from the exact sum recovers the other input even in the trusted execution.'),))

card('mpc-models', 'Which behavior must the protocol withstand?', 'Define the promised information', r'''
<p>Let \(P_1,\ldots,P_n\) be the parties. An adversary controls a set \(C\subseteq\{1,\ldots,n\}\), called the <strong>corrupted coalition</strong>. Its members combine their information.</p>
<p>A <strong>semi-honest</strong> coalition follows every message and randomness rule. It may keep its complete history and perform additional calculations afterwards. A <strong>malicious</strong> coalition may also change messages, choose incorrect shares, or stop participating.</p>
<p>Our first construction assumes semi-honest behavior and protects every coalition with \(|C|<n\). Share delivery uses private, authenticated channels: outsiders cannot read those messages, and recipients know their sender. Public openings use authenticated broadcast so everyone receives the same announced values.</p>
<p>Some cryptographic protocols restrict attackers to efficient algorithms, whose runtime is polynomial in a cryptographic size parameter. Our online privacy proof will also cover unlimited computation. We will state its preprocessing assumptions when we reach multiplication.</p>
''', ('L pp. 2–3,6–8', 'W Q2 setup, p. 1'), ('semi-honest model', 'malicious model', 'coalition and channels'), ('mpc-goal',),
     reasoning=(('Extra local inference is a semi-honest attack', 'The model constrains prescribed actions, not retention or later analysis of the complete history.'), ('Channel assumptions affect the adversary view', 'Private delivery conceals honest-to-honest shares; authenticated broadcast supplies one consistent public opening.')))

card('simulation-definition', 'Describe exactly what the adversary sees.', 'Define the promised information', r'''
<p>Write \(\boldsymbol x=(x_1,\ldots,x_n)\). Protocol \(\Pi\)'s joint view \(\operatorname{View}_C^\Pi(\boldsymbol x)\) contains the coalition's inputs, coins, setup shares, messages and output: its complete execution record.</p>
''' + statement('Definition 1 · Semi-honest MPC', r'''
<p>There must exist one efficient randomized simulator \(\operatorname{Sim}\) such that, for every input vector and every allowed coalition,</p>
\[\begin{gathered}
\operatorname{Sim}(C,\boldsymbol x_C,y)\\
\approx\operatorname{View}_C^\Pi(\boldsymbol x),\\
y=f(\boldsymbol x).
\end{gathered}\]
<p>Here \(\boldsymbol x_C\) contains only corrupted parties' inputs. The function and protocol are public.</p>
''') + r'''
<p>The simulator invents the record from allowed information alone. Matching its full distribution means the real transcript cannot supply an additional distinguishable fact.</p>
<p>Perfect simulation means equal distributions. Statistical security permits negligible differences for any test; computational security restricts tests to efficient ones. Negligible means eventually smaller than every inverse power of the size parameter.</p>
<p>Our online proof establishes exact equality. Correctness also requires the actual output to equal \(f(\boldsymbol x)\).</p>
''', ('L Definition 1, p. 3',), ('full simulation definition', 'joint adversary view', 'security notions'), ('mpc-models',), ('def-mpc',),
     reasoning=(('The simulation input captures permitted information', 'The simulator receives the coalition inputs and the function output but no honest input; its entire output record must match the real joint distribution.'),))

card('simulation-test', 'Why is a uniform-looking message not enough?', 'Define the promised information', r'''
<p>For this example, arithmetic wraps modulo \(17\). A uniform value \(R\) chooses each of \(0,\ldots,16\) with probability \(1/17\). Consider a flawed protocol publishing \(R\) and \(R+u\), where \(u=x_1+x_2\). Each possible second answer comes from exactly one \(R\), so it too has probability \(1/17\). Together the messages reveal</p>
\[(R+u)-R=u.\]
<p>To prove a privacy failure, corrupt Cara and set \(x_3=0\). The permitted output is then \(y=0\) for every choice of Alice and Bob's inputs.</p>
<table><thead><tr><th>\((x_1,x_2)\)</th><th>Output \(y\)</th><th>Sum \(u\)</th></tr></thead><tbody><tr><td>\((4,5)\)</td><td>\(0\)</td><td>\(9\)</td></tr><tr><td>\((1,2)\)</td><td>\(0\)</td><td>\(3\)</td></tr></tbody></table>
<p>The simulator receives the same corrupted input \(0\) and output \(0\) in both cases. It therefore has the same output distribution. The real pair of messages distinguishes the cases with certainty, so no such simulator can match both.</p>
<p>This is why every later privacy proof concerns the <strong>whole joint view, conditioned on what the coalition already knows</strong>.</p>
''', ('L Definition 1, p. 3', 'L circuit example, p. 5'), ('joint versus marginal privacy', 'same-ideal-input counterexample'), ('simulation-definition',),
     reasoning=(('Uniform marginals do not establish joint privacy', 'Subtracting the two uniformly distributed messages reveals the intermediate sum; two inputs with identical ideal information produce distinguishable real views.'),))

card('additive-sharing', 'Represent a secret by components whose sum is correct.', 'Compute on shared wires', r'''
<p>We compute in \(\mathbb F_p\), the numbers \(0,\ldots,p-1\) with arithmetic modulo a prime \(p\). For example, \(14+8=5\) in \(\mathbb F_{17}\). A nonzero field element has an inverse, so division by it is defined.</p>
''' + statement('Definition 2 · Additive secret sharing', r'''
<p>For a secret \(\alpha\in\mathbb F_p\), independently sample \(s_1,\ldots,s_{n-1}\) uniformly and set</p>
\[s_n=\alpha-\sum_{i=1}^{n-1}s_i.\]
<p>The notation \([\alpha]\) denotes the distributed share vector \(\boldsymbol s=(s_1,\ldots,s_n)\). Party \(P_i\) receives only \(s_i\).</p>
''') + r'''
<p>Reconstruction adds all components. Substituting the chosen last share cancels the random terms:</p>
\[\sum_{i=1}^n s_i=\alpha.\]
<p>For instance, \((4,9,7)\) shares \(3\) in \(\mathbb F_{17}\), since \(4+9+7=20=3\) modulo \(17\). The brackets do not mean that each party knows the secret; they describe a value distributed across different holders.</p>
''', ('L Definition 2, p. 4',), ('finite-field arithmetic', 'additive sharing definition', 'share-vector notation'), ('simulation-test',), ('def-additive',),
     reasoning=(('Reconstruction returns the secret', 'The last component is defined as the secret minus the preceding components, so their total cancels to the secret.'),))

card('additive-privacy', 'Prove privacy for the entire observed tuple.', 'Compute on shared wires', r'''
''' + statement('Lemma 1 · Additive coalition privacy', r'''
<p>Every coalition of at most \(n-1\) parties has the same share distribution for every secret \(\alpha\).</p>
''') + r'''
<p>There are \(p^{n-1}\) complete share vectors with total \(\alpha\), and generation samples them equally. Fix a coalition \(C\) of \(k<n\) holders and any proposed observed tuple \(\boldsymbol z\).</p>
<p>After those \(k\) components are fixed, choose all but one of the missing components freely. The final missing component is uniquely determined by the required total. Thus the number of completions is \(p^{n-k-1}\), giving</p>
\[\begin{gathered}
\Pr[\boldsymbol s_C=\boldsymbol z]\\
=\frac{p^{n-k-1}}{p^{n-1}}=p^{-k}.
\end{gathered}\]
<p>This probability does not depend on \(\alpha\), and it covers the full tuple rather than just its sum. A simulator can therefore sample the coalition's components uniformly.</p>
''' + shares_lab(), ('L Lemma 1, p. 4',), ('full additive privacy proof', 'counting completions', 'uniform coalition view'), ('additive-sharing',), ('lemma-additive',),
     reasoning=(('Every coalition view is independent of the secret', 'Each fixed k-component tuple has p^(n−k−1) equally likely completions out of p^(n−1), giving p^(−k) for every secret.'),))

card('input-sharing', 'Separate the input owner from each share holder.', 'Compute on shared wires', r'''
<p>Each owner now shares their input independently. Let \(s_{ij}\) be the component of input \(x_i\) sent to holder \(P_j\). The two indices answer different questions: whose input, and who stores this component?</p>
\[x_i=\sum_{j=1}^n s_{ij}.\]
''' + input_diagram() + r'''
<p>After this exchange, each party holds one component of <em>every</em> input. For example, Bob holds \(s_{12},s_{22},s_{32}\), not Alice's complete sharing.</p>
<p>For an honest owner's input, a proper coalition receives only its own components. The preceding counting argument gives their joint distribution, and independent sharing randomness makes different owners' sharings independent. For a corrupted owner's input, its entire outgoing tuple and random choices must instead be simulated with the correct known total.</p>
''', ('L pp. 4–5',), ('input sharing exchange', 'owner-holder indices', 'input constraints in simulation'), ('additive-privacy',),
     reasoning=(('Input sharing has a simulatable coalition view', 'Honest-owner components are uniformly distributed by the coalition lemma; corrupt-owner outgoing vectors are sampled with their known input sum.'),))

card('local-addition', 'Keep the circuit invariant one gate at a time.', 'Compute on shared wires', r'''
<p>The invariant is that each wire value remains shared. Suppose a gate receives shared values \([u]\) and \([v]\), with holder \(P_i\) storing \(u_i,v_i\). For addition, that party computes \(w_i=u_i+v_i\). Then</p>
\[\begin{aligned}
\sum_i w_i&=\sum_i u_i+\sum_i v_i\\
&=u+v.
\end{aligned}\]
<p>Thus \(\boldsymbol w\) is a sharing of the correct next wire. No messages are sent. The coalition's new local state is a deterministic function of its existing state, so it supplies no new information.</p>
''' + statement('Boxed GMW observation · Gates suffice', r'''
<p>If addition and multiplication of shared wires can be performed securely, a public arithmetic circuit can be evaluated gate by gate and its final output reconstructed.</p>
''') + r'''
<p>For our circuit, the first gate produces \([x_1+x_2]\), which becomes an input to multiplication. Correctness follows inductively because each gate preserves its specified value. Privacy additionally requires a simulator that preserves the relationships among gates; we will construct it after explaining multiplication.</p>
''', ('L boxed GMW observation, p. 4', 'L pp. 5,8'), ('wire invariant', 'local addition correctness', 'gate composition'), ('input-sharing',), ('gmw-gates',),
     reasoning=(('Local addition produces the required sharing', 'Summing componentwise additions separates into the two input sums.'), ('A local gate creates no additional view information', 'The updated corrupted state is computed from its prior state without receiving new messages.')))

card('public-constants', 'A public constant needs only local arithmetic.', 'Compute on shared wires', r'''
<p>Let \(k\in\mathbb F_p\) be public. To multiply a secret value \(u\) by \(k\), every party multiplies its component by \(k\). Distributivity gives</p>
\[\sum_i ku_i=k\sum_i u_i=ku.\]
<p>Adding the same constant requires a different rule. If every party added \(k\), the reconstructed total would increase by \(nk\). Instead, designate one party, say \(P_1\), to add it:</p>
\[\begin{gathered}
w_1=u_1+k,\\
w_i=u_i\quad(i>1),\\
\sum_i w_i=u+k.
\end{gathered}\]
<p>This convention represents the public value \(k\) by \((k,0,\ldots,0)\). It will be crucial when Beaver multiplication produces a public correction term.</p>
<p>Both operations are functions of existing shares and a public value. They require no messages and add no information to the coalition's view. By contrast, multiplying two <em>secret</em> wires cannot use this argument because neither multiplier is publicly known.</p>
''', ('L §2.4, p. 6',), ('public scaling', 'public addition', 'single correction component'), ('local-addition',),
     reasoning=(('Public scaling is local and correct', 'Distributivity moves the public factor outside the sum of components.'), ('A public additive correction must be counted once', 'Adding it to all n components reconstructs n copies, while the designated component adds exactly one.')))

card('multiplication-obstacle', 'Local products miss the cross terms.', 'Compute on shared wires', r'''
<p>Why not ask each party to multiply its two components? With two holders, the correct product expands as</p>
\[\begin{aligned}
uv&=(u_1+u_2)(v_1+v_2)\\
&=u_1v_1+u_1v_2\\
&\quad+u_2v_1+u_2v_2.
\end{aligned}\]
<p>Local multiplication produces only \(u_1v_1+u_2v_2\). The missing terms combine components held by different parties, so they cannot be obtained by that local rule.</p>
''' + local_gate_lab() + r'''
<p>Here the input totals are \(u=7\) and \(v=2\) in \(\mathbb F_{17}\). Switch the operation: addition works, whereas multiplying corresponding components reconstructs \(0\) rather than \(14\).</p>
<p>Sending \(u_2\) to \(P_1\) would reveal \(u=u_1+u_2\). We instead need interaction that accounts for the cross terms while hiding the private wires.</p>
''', ('L §2.5, p. 6',), ('multiplication cross terms', 'need for interaction'), ('public-constants',),
     reasoning=(('Componentwise multiplication is not multiplication of shared values', 'The expansion exhibits the omitted cross terms, and the field example gives an explicit unequal reconstructed result.'),))

card('beaver-triple', 'Prepare correlated randomness before seeing the inputs.', 'Multiply with fresh masks', r'''
<p>A trusted preprocessing service supplies one <strong>Beaver triple</strong> for this multiplication. It samples independent uniform masks \(a,b\in\mathbb F_p\), computes \(c=ab\), and independently randomizes additive sharings</p>
\[[a],\qquad[b],\qquad[c].\]
<p>Holder \(P_i\) receives only \(a_i,b_i,c_i\). A complete mask vector fixes its uniform total and its \(n-1\) random sharing choices. Its probability is therefore \((1/p)p^{-(n-1)}=p^{-n}\); fixing coalition components leaves all missing components uniform.</p>
<p>Although \(c=ab\), any visible tuple of \([c]\) has probability \(p^{-|C|}\) for every \(a,b\), by additive privacy. Conditioning on it therefore does not change the mask distribution.</p>
<p>The dealer must not see online openings: knowing \(a\) and \(d=u-a\) reveals \(u=d+a\). Correct triples, secret delivery, independent sharing randomness and one-time use are assumptions of the online proof. Replacing the dealer needs a separate cryptographic protocol.</p>
''', ('L pp. 6–8',), ('Beaver triple setup', 'independent sharing randomness', 'dealer observation assumption'), ('multiplication-obstacle',),
     reasoning=(('The coalition triple shares do not disclose the masks', 'For each fixed a,b,c the independently randomized sharing components have the same coalition-view probabilities.'), ('An observing dealer can recover a masked input', 'Adding its known mask to the public difference reconstructs the input exactly.')))

card('beaver-identity', 'Rewrite the product around quantities we can open.', 'Multiply with fresh masks', r'''
<p>Define differences \(d=u-a\) and \(e=v-b\). If these differences become public, we can substitute \(u=a+d\) and \(v=b+e\) into the product:</p>
\[\begin{aligned}
uv&=(a+d)(b+e)\\
&=ab+ae+bd+de\\
&=c+ae+bd+de.
\end{aligned}\]
<p>The final line uses the prepared equality \(c=ab\). It is useful because every remaining operation on a shared value has a public multiplier: \(e[a]\), \(d[b]\), and the already shared \([c]\). The final \(de\) is public and is added to one component.</p>
<p>Thus we have reduced secret multiplication to two openings followed by local operations. The next card specifies those messages. Afterwards we must justify that their <em>joint</em> distribution is safe even when the adversary already holds some components of the masks.</p>
<p>The identity proves correctness of the arithmetic; it does not prove privacy. Privacy will depend on the independent fresh masks and the coalition's exact conditional view.</p>
''', ('L pp. 6–7',), ('Beaver product identity', 'purpose of public differences', 'correctness versus privacy'), ('beaver-triple',),
     reasoning=(('The rewritten product uses only available operations', 'Substitution and expansion produce shared c, public multiples of shared a and b, and one public correction de.'),))

card('beaver-protocol', 'Open the differences, then assemble the output shares.', 'Multiply with fresh masks', r'''
<p>Each holder broadcasts \(d_i=u_i-a_i\) and \(e_i=v_i-b_i\). Everyone adds the received components to obtain \(d,e\), then computes</p>
\[z_i=c_i+ea_i+db_i+q_i,\]
<p>where \(q_1=de\) and \(q_i=0\) for \(i>1\). Summing these output shares gives \(c+ea+db+de=uv\), by the preceding identity.</p>
''' + beaver_lab() + r'''
<p>Each party uses its own triple components. The demonstration uses \([a]=(2,4,16)\), \([b]=(3,8,12)\), and \([c]=(1,7,5)\). The actual protocol reveals the differences, never these full mask sharings.</p>
''', ('L Beaver steps 1–3, p. 7',), ('Beaver message protocol', 'output share formula', 'single public correction'), ('beaver-identity',),
     reasoning=(('The broadcast differences reconstruct the intended masks', 'Summing u_i−a_i and v_i−b_i produces u−a and v−b.'), ('The local output shares reconstruct the product', 'Summing their c, a and b components and exactly one de yields the expanded product identity.')))

card('mask-privacy', 'Prove privacy conditional on the coalition’s existing view.', 'Multiply with fresh masks', r'''
<p>Fix a proper coalition \(C\), and write \(H\) for the honest holders. Condition on the coalition's complete previous view, including its current wire components and this gate's \(a_i,b_i,c_i\).</p>
<p>The triple-generation argument proved that the missing mask components remain independently uniform after fixing these visible components. Freshness makes them independent of the preceding transcript.</p>
<p>For any fixed honest wire components, the full opening vectors are</p>
\[\begin{gathered}
\boldsymbol d_H=\boldsymbol u_H-\boldsymbol a_H,\\
\boldsymbol e_H=\boldsymbol v_H-\boldsymbol b_H.
\end{gathered}\]
<p>Every proposed opening pair determines exactly one mask pair by reversing these subtractions. Its probability is \(p^{-2|H|}\) for every hidden wire state, so it remains the same when those states are correlated.</p>
<p>A simulator computes corrupted opening components from their existing state, samples the honest components jointly as above, and sums them. It then applies the real output-share formula. This reproduces the full gate transcript and the correlated new corrupted state.</p>
''', ('L pp. 6–8',), ('conditional joint Beaver privacy', 'fresh-sharing invariant', 'gate simulator'), ('beaver-protocol',),
     reasoning=(('Conditioning on corrupted triple shares leaves honest masks uniform', 'Uniform masks together with independent additive sharings give uniformly random missing mask components; the visible c components have constant probability for every mask pair.'), ('The simulator matches all opening messages, not only their sums', 'Coordinatewise subtraction is a bijection on both complete honest mask vectors, while corrupted contributions and updated shares are computed from the existing simulated state.')))

card('online-simulator', 'Simulate the complete view.', 'Multiply with fresh masks', r'''
<p>Given \(C,\boldsymbol x_C,y\), simulate the input exchange as proved earlier: respect corrupted owners' known totals, and sample honest owners' visible components uniformly. Sample corrupted preprocessing components using the established sharing distributions.</p>
<p>Compute local gates exactly. At multiplication, apply the conditional gate simulator and retain its state. This matches the joint record up to the final opening.</p>
<p><strong>A small addition to the lecture's release step</strong> makes that opening explicit. Preprocessing also supplies an independent sharing \([0]=\boldsymbol r\). If \(z_i\) shares the final result, open refreshed components</p>
\[\begin{gathered}
\widehat z_i=z_i+r_i,\\
\sum_i\widehat z_i=y+0=y.
\end{gathered}\]
<p>Given \(\boldsymbol r_C\), the honest refresh components are uniform subject to their sum. Adding any hidden \(\boldsymbol z_H\) makes honest final broadcasts uniform subject to totaling \(y-\sum_{i\in C}\widehat z_i\). Sample all but one uniformly; set the last to this total minus their sum.</p>
<p>This simulates the full view from \(C,\boldsymbol x_C,y\). When all parties are corrupted, run the protocol using the known inputs.</p>
''', ('L Definition 1, p. 3', 'L analysis, p. 8; explicit output-refresh addition'), ('complete online simulator', 'output conditioning', 'zero-sharing refresh', 'all proper coalitions'), ('mask-privacy',),
     reasoning=(('The input simulation preserves corrupted owners’ constraints', 'Their coins and full outgoing tuples are generated from the known inputs, while only honest-owner components visible to the coalition are sampled uniformly.'), ('The output refresh does not change the result', 'Its added vector sums to zero.'), ('Final opening is simulatable for every proper coalition', 'Independent honest zero-sharing components translate any hidden output vector into the uniform distribution with the total determined by y and corrupted final components.')))

card('mask-reuse', 'Reusing a mask creates a relation between private wires.', 'Multiply with fresh masks', r'''
<p>The privacy proof required this gate's masks to be fresh after conditioning on the previous transcript. Suppose the same mask \(a\) hides two values \(u^{(1)}\) and \(u^{(2)}\); the superscripts name two uses. The public openings satisfy</p>
\[\begin{gathered}
d^{(2)}-d^{(1)}\\
=(u^{(2)}-a)-(u^{(1)}-a)\\
=u^{(2)}-u^{(1)}.
\end{gathered}\]
<p>The mask cancels. This can reveal information absent from the permitted output: a circuit ending in multiplication by zero outputs \(0\), while this private difference can vary. If one input is known, the other follows by addition.</p>
''' + reuse_lab() + r'''
<p>The second opening is not uniform conditional on the first, so the simulator's freshness argument fails. Every secret multiplication must consume a distinct independently generated triple whose masks remain secret.</p>
''', ('L p. 7', 'W Q3, pp. 3–4'), ('mask reuse attack', 'conditional freshness', 'one-time preprocessing'), ('online-simulator',),
     reasoning=(('Reusing a mask leaks a secret relation', 'Subtracting the two public openings cancels the reused mask and exposes the difference of the secret wires.'),))

card('offline-and-cost', 'Separate the online proof from preprocessing and cost.', 'Multiply with fresh masks', r'''
<p>To remove the dealer, the notes outline joint-key homomorphic encryption and decryption to shares. This needs its own secure protocol: encryption secrecy alone does not ensure correct triples or protected decryption. The complete construction therefore inherits computational assumptions, even though its online phase has a perfect simulator.</p>
<p>Let \(M\) be the number of secret multiplication gates. Each consumes one triple and each party broadcasts two opening components, giving \(2nM\) field-element broadcasts.</p>
<p>If each broadcast is delivered separately to \(n-1\) recipients, this becomes \(2n(n-1)M\) transmitted field elements. One field element needs about \(\log_2 p\) bits.</p>
<p>These counts exclude input sharing, the final opening and preprocessing. Additions and public scaling need no online messages. Independent multiplication gates can open in the same round; gates depending on an earlier product must wait. Communication volume therefore depends on the number of products, while latency depends on their sequential layers.</p>
''', ('L pp. 7–8', 'W Q3(b), pp. 3–4'), ('offline versus online assumptions', 'communication accounting', 'rounds versus volume'), ('mask-reuse',),
     reasoning=(('Broadcast count is proportional to secret multiplication gates', 'Each of M gates requires two field components from each of n parties.'), ('Information-theoretic online privacy does not remove setup assumptions', 'The simulation begins with ideal correlated randomness; its cryptographic realization is a separate protocol whose security must be established.')))

card('malicious-guarantees', 'A hidden share can still be a false share.', 'Identify malicious attacks', r'''
<p>Suppose the correct output shares are \(z_1,\ldots,z_n\). A malicious last speaker observes every other opening and wants the reconstructed value to be \(b\). It announces</p>
\[\widehat z_i=b-\sum_{j\ne i}z_j.\]
<p>The total is then \(b\), regardless of the computation. Authenticated broadcast identifies the attacker as the sender; it does not make the announced value correct.</p>
<p>Even a message fixed in advance can be wrong: sending \(z_i+\Delta\) with \(\Delta\ne0\) shifts the reconstructed sum by \(\Delta\).</p>
<p>Malicious MPC must address several distinct goals. <strong>Privacy</strong> restricts extra information. <strong>Correctness</strong> requires honest accepted outputs to match the agreed computation. <strong>Input independence</strong> limits choosing an input from hidden honest inputs. <strong>Fairness</strong> prevents the attacker alone from receiving the result.</p>
<p>For a fairness attack, the last sender combines the others' openings with its own share to learn \(y\), then withholds that share. Honest parties lack the complete sum. When they could not already infer \(y\), the attacker has learned the result alone.</p>
''', ('L pp. 8–9', 'W Q2(a,c), pp. 1–2'), ('malicious output manipulation', 'security properties', 'fairness versus abort'), ('offline-and-cost',),
     reasoning=(('A rushing sender can force an arbitrary reconstructed value', 'Choosing its component as the target minus all other components makes the total exactly the target.'), ('Fixed-before-opening messages can still be incorrect', 'A predetermined nonzero offset shifts the reconstructed answer even without seeing the other messages.')))

card('commitments-channel', 'Fixing a message does not establish its correctness.', 'Identify malicious attacks', r'''
<p>A commitment hides a message before opening and binds its sender to that message. HW6 uses commitments to stop choosing a cleartext message after reading everyone else's openings.</p>
<table><thead><tr><th>Phase</th><th>Each party \(P_i\)</th></tr></thead><tbody><tr><th>Commit</th><td>Broadcast a commitment to \(m_i\).</td></tr><tr><th>Open</th><td>After receiving all commitments, broadcast \(m_i\) and its opening randomness; verify every opening.</td></tr></tbody></table>
<p>Hiding prevents learning an honest committed message from the commitment alone. Binding prevents changing a fixed commitment after cleartext openings appear. However, a party can commit to a wrong share from the beginning, so this does not repair the fixed-offset attack.</p>
<p>The assumptions also need care. Generic commitments may be copied or transformed, so hiding and binding alone do not prove fully independent chosen messages. A sender may refuse to open, so this procedure may abort. A stronger ideal channel or suitable commitment construction is required when the proof needs all messages fixed independently before any revelation.</p>
''', ('L pp. 8–9', 'W Q2(b,c), p. 2'), ('commit-before-opening', 'hiding and binding scope', 'non-malleability and abort limits'), ('malicious-guarantees',),
     reasoning=(('Commitment scheduling blocks a specific rushing choice', 'Messages are bound before honest cleartexts are available, assuming correct hiding and binding.'), ('This is not a full fair-channel or validity proof', 'Committing to an incorrect value, copying commitments, and withholding an opening remain separate possible behaviors.')))

card('authenticated-shares', 'Attach a hidden algebraic check to each value.', 'Identify malicious attacks', r'''
<p>HW6 introduces a global secret field key \(\kappa\), chosen uniformly and itself additively shared. Alongside every shared value \([u]\), maintain a shared authentication tag \([\tau]\) satisfying</p>
\[\tau=\kappa u.\]
<p>Each participant receives only its key and tag components; the global key must remain hidden. The setup must establish this relation with appropriately randomized sharings, and later computation must preserve it.</p>
<p>If \([v]\) has tag \([\rho]\), addition preserves the relation locally:</p>
\[\begin{aligned}
\tau+\rho&=\kappa u+\kappa v\\
&=\kappa(u+v).
\end{aligned}\]
<p>For a product, the desired tag is \(\kappa uv\). Algebraically, multiplying the shared tag \([\tau]\) by \([v]\) produces it because \(\tau v=\kappa uv\). This requires a secure multiplication procedure, including protected preprocessing and openings.</p>
<p>These equations specify the authentication invariant. They do not prove malicious security: preprocessing, multiplication and openings must enforce that invariant. The next check addresses whether an opened value matches its tag.</p>
''', ('L p. 9', 'W Q2(d), p. 2'), ('authenticated-share invariant', 'linear tag operations', 'product-tag scope'), ('commitments-channel',),
     reasoning=(('Tag addition authenticates the sum', 'Distributivity preserves the relation between the common key and the sum.'), ('Computing a product tag is only an algebraic requirement', 'The identity requires protected multiplication and setup, whose malicious security does not follow from the identity.')))

card('mac-security', 'Check the joint transcript and the forgery condition.', 'Identify malicious attacks', r'''
<p>After opening \(\widehat u\), each party fixes then reveals \(v_i=\widehat u\kappa_i-\tau_i\). Accept if their sum is zero. For an honest opening,</p>
\[\sum_i v_i=u\kappa-\tau=0.\]
<p>The components need not individually be zero. To justify key privacy, assume the tag is uniformly shared subject to total \(\kappa u\). For fixed key shares and any zero-sum check vector, there is exactly one compatible tag vector:</p>
\[\tau_i=u\kappa_i-v_i.\]
<p>Thus the whole check vector is uniform over zero-sum vectors, independently of the key. Conditioning on a coalition's own key and tag components fixes its own checks; the remaining checks are uniform subject to their required sum. They reveal no additional key information.</p>
<p>If the opening changes by \(\Delta\ne0\), the checks sum to \(\Delta\kappa\). The attacker must subtract \(\gamma=\Delta\kappa\). Since \(\Delta\) has an inverse, each correction determines one key. For a key uniform given the prior view, a guess fixed before honest checks appear succeeds with probability \(1/p\).</p>
<p>Without fixed-before-reveal scheduling, a rushing sender could simply cancel the observed honest checks.</p>
''', ('W Q2(e), p. 3',), ('MAC check correctness', 'joint zero-sum check privacy', 'forgery probability', 'scheduling assumption'), ('authenticated-shares',),
     reasoning=(('Correct openings pass', 'Summing the check shares yields the authenticated relation uκ−τ=0.'), ('Honest checks add no information about the key', 'Every fixed zero-sum check tuple corresponds to exactly one equally likely tag tuple, and conditioning on known components preserves the uniform completion argument.'), ('Forgery probability needs a scheduling assumption', 'For nonzero Δ, exactly one hidden key matches a fixed guessed γ; if honest messages are visible first, their sum can instead be cancelled.')))

card('threshold-definition', 'How many shares should recovery require?', 'Recover from a threshold', r'''
<p>Additive sharing hides a secret from any \(n-1\) holders, but losing one component prevents reconstruction. A threshold scheme trades some of that privacy threshold for availability.</p>
''' + statement('Definition 3 · Threshold secret sharing', r'''
<p>For \(1\le t\le n\), randomized \(\operatorname{Gen}(n,t,\alpha)\) produces \(n\) indexed shares of \(\alpha\) in a secret space \(\mathcal Z\). Efficient \(\operatorname{Recons}\) recovers \(\alpha\) from every set of \(t\) generated shares.</p>
<p>For every two secrets \(\alpha,\beta\) and every fixed set \(C\) of \(t-1\) indices, perfect privacy requires</p>
\[\begin{gathered}
\operatorname{Gen}(n,t,\alpha)_C\\
\equiv\operatorname{Gen}(n,t,\beta)_C.
\end{gathered}\]
''') + r'''
<p>The symbol \(\equiv\) means identical distributions of the entire observed tuple. The probability comes from generation randomness. Smaller coalitions inherit privacy by discarding components of such a tuple.</p>
<p>This condition is stronger than “the secret cannot be uniquely reconstructed.” A short list of possible secrets could already reveal substantial information. We need the probability of <em>every view</em> to be unchanged when the secret changes.</p>
''', ('L Definition 3, p. 9',), ('threshold-sharing definition', 'correctness for every subset', 'perfect distributional privacy'), ('mac-security',), ('def-threshold',),
     reasoning=(('Non-reconstructibility alone is weaker than privacy', 'The formal requirement compares every tuple probability for every pair of secrets, excluding partial narrowing that still leaves several possibilities.'),))

card('shamir-generation', 'Hide the secret as a polynomial’s value at zero.', 'Recover from a threshold', r'''
<p>A polynomial of degree at most \(t-1\) can be determined from \(t\) suitably positioned values. Shamir sharing uses this fact while randomizing all coefficients except the secret.</p>
''' + statement('Definition 4 · Shamir sharing', r'''
<p>Choose a prime \(p>n\) and secret \(\alpha\in\mathbb F_p\). Independently sample uniform coefficients \(r_1,\ldots,r_{t-1}\), and define</p>
\[q(X)=\alpha+\sum_{j=1}^{t-1}r_jX^j.\]
<p>Give party \(P_i\) the indexed share \(s_i=(i,q(i))\). Reconstruct from any \(t\) shares by interpolating \(q\) and returning \(q(0)\).</p>
''') + r'''
<p>The secret is \(q(0)=\alpha\). The variable \(X\) is an evaluation position, not a participant's secret. We use distinct nonzero positions \(1,\ldots,n\); \(p>n\) ensures they remain distinct and nonzero in the field.</p>
<p>Zero coefficients are allowed, so the degree is <strong>at most</strong> \(t-1\). For example, with \(t=2\), \(\alpha=3\), and slope \(r_1=1\) in \(\mathbb F_{17}\), the first two shares are \((1,4)\) and \((2,5)\).</p>
''', ('L Definition 4, p. 10',), ('Shamir generation', 'distinct nonzero positions', 'degree at most threshold minus one'), ('threshold-definition',), ('def-shamir',),
     reasoning=(('Shares avoid directly publishing the secret point', 'All evaluation positions are nonzero, while the fixed constant coefficient is q(0).' ), ('The field-size and degree conditions matter', 'p>n keeps the specified positions distinct and nonzero; sampled leading coefficients may equal zero.')))

card('interpolation-lemma', 'Construct the polynomial, then prove it is unique.', 'Recover from a threshold', r'''
''' + statement('Lemma 2 · Polynomial interpolation', r'''
<p>Any \(t\) points \((x_i,y_i)\) with distinct field positions determine exactly one polynomial of degree at most \(t-1\).</p>
''') + r'''
<p>For indices \(i\in I\), where \(|I|=t\), construct a basis polynomial that equals one at \(x_i\) and zero at every other specified position. The product multiplies one factor for each other position:</p>
\[\ell_i(X)=\prod_{j\in I\setminus\{i\}}
\frac{X-x_j}{x_i-x_j}.\]
<p>All denominators are nonzero because positions are distinct. At \(X=x_i\), every factor is one. At \(X=x_j\) for another index, one numerator is zero. Therefore</p>
\[q(X)=\sum_{i\in I}y_i\ell_i(X)\]
<p>has degree at most \(t-1\) and takes every required value.</p>
<p>For uniqueness, subtract two proposed polynomials. Their difference would have \(t\) distinct roots. A nonzero polynomial with those roots has their \(t\) linear factors and hence degree at least \(t\), contradicting the degree bound. The difference must be zero.</p>
''', ('L Lemma 2, p. 10', 'W Q4(a), p. 4'), ('interpolation existence', 'Lagrange basis', 'nonzero denominators', 'uniqueness by roots'), ('shamir-generation',), ('lemma-interpolation',),
     reasoning=(('The displayed polynomial takes all required values', 'At one sample position only its corresponding basis polynomial is one; all others are zero.'), ('The interpolant is unique', 'A nonzero difference of degree at most t−1 cannot contain t distinct linear root factors.')))

card('shamir-reconstruction', 'Recover the value at zero directly.', 'Recover from a threshold', r'''
<p>We need the secret \(q(0)\), not every coefficient. Evaluate the interpolation formula at zero. For Shamir positions named by their indices, define the public weights</p>
\[\lambda_i=\prod_{j\in I\setminus\{i\}}
\frac{-j}{i-j}.\]
<p>Then \(\alpha=\sum_{i\in I}\lambda_iq(i)\). The weights depend only on the chosen indices, so they can be computed without any secret.</p>
<p>For positions \(I=\{1,2\}\), the weights are \(\lambda_1=2\) and \(\lambda_2=-1\). Using shares \((1,4)\) and \((2,5)\) gives</p>
\[\alpha=2\cdot4-5=3.\]
<p>For arbitrary \(t\) valid shares, the interpolation lemma reconstructs the very polynomial used in generation, because it is the unique polynomial with the required degree and values. Its value at zero is therefore the original secret.</p>
<p>The positions are part of each share. Mixing indices with unrelated values changes the interpolation problem. Ordinary Shamir sharing supplies privacy and reconstruction from valid shares; it does not itself authenticate a participant who sends a false value.</p>
''', ('L pp. 10–11', 'W Q4(a), p. 4'), ('Shamir reconstruction', 'public Lagrange weights', 'correctness proof', 'valid-share assumption'), ('interpolation-lemma',),
     reasoning=(('Any valid threshold set reconstructs the original secret', 'Uniqueness forces the reconstructed polynomial to equal the generated one, and evaluating at zero returns its constant term.'), ('Weights do not need secrets', 'Their formula uses only the distinct public positions.')))

card('shamir-privacy', 'Count the probability of every coalition view.', 'Recover from a threshold', r'''
''' + statement('Lemma 3 · Shamir is a threshold scheme', r'''
<p>Reconstruction above proves correctness. Perfect privacy holds for every set of \(t-1\) shares.</p>
''') + r'''
<p>Fix a secret \(\alpha\) and a coalition \(C\) of \(t-1\) distinct nonzero positions. Write \(\boldsymbol V_C\) for its observed values. Any proposed tuple \(\boldsymbol z\), together with \((0,\alpha)\), specifies \(t\) points at distinct positions.</p>
<p>Interpolation gives exactly one compatible polynomial and therefore exactly one coefficient list \((r_1,\ldots,r_{t-1})\). Generation samples all \(p^{t-1}\) lists equally, so</p>
\[\begin{gathered}
\Pr[\boldsymbol V_C=\boldsymbol z]\\
=p^{-(t-1)}.
\end{gathered}\]
<p>Every possible tuple has the same probability for every secret, so the coalition's complete distribution is independent of the secret.</p>
''' + shamir_lab(), ('L Lemma 3, p. 11',), ('full Shamir privacy proof', 'unique coefficient completion', 'perfect threshold security'), ('shamir-reconstruction',), ('lemma-shamir',),
     reasoning=(('The full coalition distribution is independent of the secret', 'Adding the secret point to t−1 observed points fixes exactly one of the p^(t−1) equally sampled coefficient lists, for every secret.'),))

card('exponent-interpolation', 'Apply interpolation when the values remain in exponents.', 'Sign with a threshold', r'''
<p>HW6 applies sharing to digital signatures. We first need the relevant group operations. Let \(G\) be a cyclic group of prime order \(p\), with generator \(g\). Every element is a power \(g^a\), and exponents are field values modulo \(p\).</p>
<p>Group multiplication adds exponents, and raising a group element to a public exponent multiplies them:</p>
\[\begin{gathered}
g^ag^b=g^{a+b},\\
(g^a)^k=g^{ak}.
\end{gathered}\]
<p>These operations can be efficient even when recovering \(a\) from \(g^a\), called a discrete logarithm, is computationally difficult.</p>
<p>Suppose we know the group elements \(B^{q(i)}\) at a threshold set \(I\), but not the scalar shares \(q(i)\). Using the public interpolation weights gives</p>
\[\begin{aligned}
\prod_{i\in I}(B^{q(i)})^{\lambda_i}
&=B^{\sum_{i\in I}\lambda_iq(i)}\\
&=B^\alpha.
\end{aligned}\]
<p>Thus interpolation can combine encoded shares without reconstructing the scalar secret. This is an algebraic correctness argument; difficulty of forging a signature will require a cryptographic assumption beyond Shamir's information-theoretic privacy.</p>
''', ('W Q4(b), p. 5',), ('cyclic group operations', 'interpolation in the exponent', 'algebra versus hardness'), ('shamir-privacy',),
     reasoning=(('Encoded shares can be interpolated without taking logarithms', 'Public exponentiation applies each weight and group multiplication sums the weighted hidden exponents.'),))

card('bls-interface', 'Specify the signature that the parties will share.', 'Sign with a threshold', r'''
<p>Let \(H\) map messages to elements of \(G\). The homework assumes an efficient checker \(O_{\mathrm{DDH}}\) that, on \((g^a,g^b,g^c)\), accepts exactly when \(c=ab\) modulo \(p\). Suitable pairing groups provide this relation test; it does not require revealing the exponents.</p>
''' + statement('HW6 Definition 1 · BLS signatures', r'''
<p><strong>Key generation:</strong> choose uniform \(\alpha\in\mathbb F_p\); the secret key is \(\alpha\) and public key is \(\operatorname{pk}=g^\alpha\).</p>
<p><strong>Signing:</strong> on message \(m\), return \(\sigma=H(m)^\alpha\).</p>
<p><strong>Verification:</strong> accept when</p>
\[O_{\mathrm{DDH}}(\operatorname{pk},H(m),\sigma)=1.\]
''') + r'''
<p>To check correctness, write \(H(m)=g^b\) for the argument. A genuine signature is \(g^{\alpha b}\), exactly the relation checked above. Neither signer nor verifier needs to compute \(b\).</p>
<p>Unforgeability means an efficient attacker cannot produce a valid signature on a new message, even after obtaining signatures on other chosen messages. HW6 assumes a group and hash setting with this property. The checker specifies correctness; its existence alone does not prove unforgeability.</p>
''', ('W Definition 1, p. 5',), ('BLS definition', 'DDH relation checker', 'signature correctness', 'unforgeability assumptions'), ('exponent-interpolation',), ('def-bls',),
     reasoning=(('A genuine BLS signature passes the supplied checker', 'Writing the hashed group element as g^b turns the signature exponent into αb, which is exactly the tested relation.'),))

card('threshold-signatures', 'Combine valid partial signatures without reconstructing the key.', 'Sign with a threshold', r'''
<p>A trusted key generator chooses the BLS secret \(\alpha\) and a Shamir polynomial \(q\) with \(q(0)=\alpha\). Signer \(P_i\) receives \(\alpha_i=q(i)\). Publish the overall key \(g^\alpha\) and each indexed key share \(\operatorname{pk}_i=g^{\alpha_i}\).</p>
<p>On the same message \(m\), signer \(P_i\) returns the partial signature</p>
\[\sigma_i=H(m)^{\alpha_i}.\]
<p>For any threshold set \(I\) of valid shares, the combiner computes public weights for those indices and returns</p>
\[\begin{aligned}
\sigma&=\prod_{i\in I}\sigma_i^{\lambda_i}\\
&=H(m)^{\sum_{i\in I}\lambda_i\alpha_i}\\
&=H(m)^\alpha.
\end{aligned}\]
<p>The second line applies the exponent rules, and the third applies Shamir reconstruction. Hence the final result is an ordinary valid BLS signature. Its public key and signature each remain one group element, independently of the number of signers.</p>
<p>The combiner learns the partial group elements and the final signature, not the scalar signing shares. Correct setup is assumed here; this is trusted key generation, not a construction of distributed key generation.</p>
''', ('W Q4(c), pp. 5–6',), ('threshold BLS key generation', 'partial signatures', 'combination correctness', 'constant final size'), ('bls-interface',),
     reasoning=(('Combining a valid threshold set produces an ordinary BLS signature', 'Group operations sum the Lagrange-weighted exponents, and their sum is the shared secret key.'), ('Final key and signature size do not grow with the threshold', 'The combined output is a single group power rather than a list of shares.')))

card('checking-signature-shares', 'Verify each contribution and state what security still assumes.', 'Sign with a threshold', r'''
<p>A malicious signer may send an arbitrary group element. Before combining it, verify the partial signature against that signer's <em>established</em> public key share:</p>
\[O_{\mathrm{DDH}}(\operatorname{pk}_i,H(m),\sigma_i)=1.\]
<p>The test accepts precisely the relation \(\sigma_i=H(m)^{\alpha_i}\). Reject invalid shares, then interpolate a set of at least \(t\) valid, distinctly indexed shares for the same message. The weights must correspond to the actual selected indices.</p>
<p>What about fewer than \(t\) corrupted signers? Their scalar Shamir shares alone have a distribution independent of \(\alpha\), as proved earlier. But the public key and key-share encodings are also visible. They are computational objects, so Shamir's scalar privacy does not by itself prove that the complete signature system is unforgeable.</p>
<p>A full threshold-unforgeability proof must handle that public view and signing requests. HW6 gives an informal argument rather than that reduction; correct key generation and established public keys remain assumptions.</p>
<p>Finally, detecting a bad contribution does not force its sender to cooperate. Producing a signature still requires enough valid shares to arrive.</p>
''', ('W Q4(c,d), p. 6',), ('partial signature verification', 'full public view', 'conditional threshold security', 'availability limit'), ('threshold-signatures',),
     reasoning=(('A partial signature is checked under its own public share', 'The same BLS relation test enforces the signer-specific exponent before weighted interpolation.'), ('Scalar-share privacy is not a full threshold-unforgeability proof', 'The attacker also sees public group encodings and signing interactions, which the Shamir distribution statement does not cover.'), ('Verification does not guarantee completion', 'Rejecting a bad share supplies no replacement and cannot force a noncooperating signer to send one.')))


# Every original MPC bookmark is accounted for. Identity entries are harmless;
# the shared builder may omit them when materializing redirect anchors.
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
    'hw6-1c': 'interpolation-lemma', 'vandermonde': 'interpolation-lemma',
    'shamir-reconstruction': 'shamir-reconstruction', 'shamir-privacy': 'shamir-privacy',
    'shamir-linearity': 'shamir-reconstruction', 'hw6-4a': 'interpolation-lemma',
    'exponent-interpolation': 'exponent-interpolation', 'hw6-4b': 'exponent-interpolation',
    'bls-interface': 'bls-interface', 'hw6-4c': 'threshold-signatures',
    'hw6-4d': 'checking-signature-shares', 'hw6-1b': 'simulation-test',
    'hw6-1ai': 'additive-privacy', 'hw6-1aii': 'mpc-goal',
    'hw6-3a': 'beaver-protocol', 'hw6-3b': 'offline-and-cost',
    'hw6-3c': 'beaver-identity', 'malicious-guarantees': 'malicious-guarantees',
    'hw6-2a': 'malicious-guarantees', 'commitments-channel': 'commitments-channel',
    'hw6-2b': 'commitments-channel', 'hw6-2c': 'malicious-guarantees',
    'authenticated-shares': 'authenticated-shares', 'hw6-2d': 'authenticated-shares',
    'mac-security': 'mac-security', 'hw6-2e': 'mac-security',
}
