"""CS279 applied revision: protein design, docking and experimental structure.

All figures are original teaching schematics. Mathematical examples are illustrative,
not measured molecular data. Sources refer to supplied 2026 PDF page numbers and
recorded class transcript numbers, which do not match the lecture-deck numbers.
"""
from html import escape
import math

QUESTIONS = []
SOURCE_ISSUES = [
    'Lecture 13 describes spot brightness as giving Fourier magnitude. More precisely, measured intensity is proportional to squared magnitude; its square root provides magnitude. The questions distinguish these without requiring a scattering derivation.',
    'Lecture 10 page 16 writes pair interactions with an i != j summation. The teaching formula uses i < j, explicitly counting each unordered pair once.',
    'The supplied lecture 14 PDF ends at particle picking (page 27). Reconstruction, initialization, half-map validation, heterogeneity and model building are sourced to transcript 18; the Fourier slice theorem and continuous latent-space methods are explicitly optional there and are not required questions.',
    'Protein language models are taught in transcript 13 and revisited in transcript 19, although their detailed slides are absent from the supplied lecture 10 PDF.',
]


def svg(label, body, height=170):
    return f'<svg viewBox="0 0 360 {height}" role="img" aria-label="{escape(label)}" style="width:100%;height:auto;max-height:230px"><title>{escape(label)}</title><g font-family="system-ui,sans-serif" font-size="16" fill="#263a32">{body}</g></svg>'


def figure(label, body, caption, height=170):
    return f'<figure class="figure">{svg(label, body, height)}<figcaption>{caption}</figcaption></figure>'


def table(headers, rows, caption=''):
    head = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    cells = ''.join('<tr>'+''.join(f'<td>{x}</td>' for x in row)+'</tr>' for row in rows)
    return '<div class="table-wrap"><table>'+ (f'<caption>{caption}</caption>' if caption else '')+f'<thead><tr>{head}</tr></thead><tbody>{cells}</tbody></table></div>'


def plot(points, color='#256b59', width=2.5):
    return '<polyline fill="none" stroke="'+color+'" stroke-width="'+str(width)+'" points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+'"/>'


def lab(kind, controls, label, body, caption, status, height=175):
    return f'<div class="lab" data-exp-lab="{kind}"><div class="lab-controls">{controls}</div><div class="lab-visual">{svg(label,body,height)}</div><p class="lab-output" aria-live="polite">{status}</p><p class="lab-caption">{caption}</p></div>'


def q(lecture, n, title, question, answer, pages, transcripts, concepts, requires=()):
    QUESTIONS.append(dict(id=f'l{lecture:02d}-q{n:02d}',lecture=lecture,title=title,
        question=question,answer=answer,sources=[dict(lecture=lecture,pages=pages,transcripts=transcripts)],
        concepts=concepts,requires=list(requires)))


# Lecture 10 — Protein design -------------------------------------------------
q(10,1,'Predicting a fold versus designing one',
 r'''<p>You want a new protein to hold three catalytic residues in a chosen arrangement. A colleague proposes running a structure predictor on every possible 100-residue sequence and keeping the best match. What makes this impractical, and how would a structure-based design workflow divide the task?</p>''',
 r'''<p><strong>Structure prediction</strong> starts with a sequence and asks which structure it adopts. <strong>Protein design</strong> starts with a desired property and searches for a sequence that achieves it. These directions are related, but a good predictor does not automatically make exhaustive design feasible.</p>
 <p>With 20 ordinary amino acid choices at each of 100 positions, there are \(20^{100}\) sequences: multiply 20 by itself once for each independently chosen position. Even very fast prediction cannot examine that set. Moreover, prediction errors could make a bad sequence appear to be the best candidate.</p>'''+figure('Protein design workflow distinguishes backbone generation from sequence selection',
 '<rect x="12" y="12" width="156" height="50" rx="8" fill="#e3efe8"/><text x="22" y="33">1. Requirements</text><text x="22" y="51">Catalytic geometry</text><path d="M172 37H187" stroke="#527769" stroke-width="2"/><rect x="191" y="12" width="157" height="50" rx="8" fill="#e8edf7"/><text x="201" y="33">2. Backbone</text><text x="201" y="51">Achievable fold</text><path d="M271 67V82" stroke="#527769" stroke-width="2"/><rect x="191" y="87" width="157" height="50" rx="8" fill="#e3efe8"/><text x="201" y="108">3. Sequence</text><text x="201" y="126">Residue choices</text><path d="M187 112H172" stroke="#527769" stroke-width="2"/><rect x="12" y="87" width="156" height="50" rx="8" fill="#f4ead7"/><text x="22" y="108">4. Experiments</text><text x="22" y="126">Folding; activity</text>',
 'A plausible backbone and a sequence that prefers it are separate design problems.',145)+r'''
 <p>First specify the <strong>structural requirements</strong> for the catalytic site. Then generate a backbone that holds those residues correctly and is <strong>designable</strong>: some real sequence should be able to adopt it. An arbitrary drawing of a backbone need not be physically achievable.</p>
 <p>Next perform <strong>sequence design</strong>, also called inverse folding, to choose amino acid identities compatible with that backbone. Structure prediction can now check a manageable set of candidates. Finally make selected proteins and measure folding and catalytic activity. A correct-looking structure alone does not establish that the intended chemistry occurs.</p>''',
 '5–13',['12','19'],['design versus prediction','designability','sequence space','design workflow'])

q(10,2,'Why favorable side chains can clash together',
 r'''<p>On a fixed backbone, rotamer A is the best choice at position 1 and rotamer B is the best at position 2 when each is scored separately. Together, they overlap. Why can you not design the sequence by independently choosing the best residue at every position?</p>''',
 r'''<p>A <strong>rotamer</strong> is a commonly observed side-chain geometry, described mainly by rotations around bonds. In sequence design, choosing a rotamer means choosing both an amino acid identity and one of its allowed side-chain geometries. Keeping the backbone fixed and using a finite rotamer library makes the search smaller.</p>
 <p>But positions interact. A side chain can fit its local backbone well while clashing with a neighboring side chain. Conversely, two individually ordinary choices may form a favorable hydrogen bond together.</p>'''+table(['Choice','Local terms','Pair term','Total'],[
 ['A + B','−3 − 3','+10 clash','+4'],['A + C','−3 − 1','−1 contact','−5']],
 'Illustrative energy scores: lower is better; each pair is counted once.')+r'''
 <p>A useful approximate score is</p><div class="math">\[E=\sum_i E_i(r_i)+\sum_{i&lt;j}E_{ij}(r_i,r_j).\]</div>
 <p>Here \(r_i\) is the selected rotamer at position \(i\). The first sum adds each rotamer's individual contribution. The second adds interactions between pairs, with \(i&lt;j\) ensuring each pair is counted once. In the table, A + B wins on local scores but loses after its clash is included.</p>
 <p>For design, this score approximately represents the target structure's free energy relative to the unfolded state; it is not just the potential energy of one arrangement of all protein and water atoms. The search must therefore choose a <strong>compatible combination</strong> across positions. Fixing the backbone and discretizing side chains reduce the possibilities, but they do not remove this dependence between choices.</p>''',
 '15–16',['12'],['rotamers','fixed backbone','pairwise energy','coupled choices'],['l10-q01'])

q(10,3,'When accepting a worse design helps',
 r'''<p>A sequence-design search changes one rotamer at a time and rejects every increase in its score. It stops at a mediocre design. Why might accepting some unfavorable changes help, and why should those changes become less common as simulated annealing proceeds?</p>''',
 r'''<p>A <strong>local minimum</strong> is a design that is better than its nearby alternatives, even though a distant combination may be better. If reaching that combination requires two coordinated changes, the first change alone can look unfavorable. Always rejecting it traps the search.</p>
 <p><strong>Metropolis Monte Carlo</strong> proposes a change, evaluates its score, and sometimes accepts an increase. For a symmetric proposal rule, an increase \(\Delta E&gt;0\) is accepted with probability</p><div class="math">\[p_{\mathrm{accept}}=e^{-\Delta E/\tau}.\]</div>
 <p>Here \(\Delta E\) is the new score minus the old score. The positive parameter \(\tau\) is an energy-scaled search temperature; for physical energy units it corresponds to \(k_{\mathrm B}T\). Decreasing moves are accepted in this basic rule. A higher temperature makes a given uphill move less strongly penalized.</p>'''+lab('anneal',
 '<label>Search temperature τ <input type="range" name="tau" min="0.25" max="4" step="0.25" value="1"/></label>',
 'Probability of accepting an uphill score change decreases with the size of the change',
 '<path d="M42 20V135H338" fill="none" stroke="#789386"/><text x="8" y="23">p</text><text x="18" y="39">1</text><text x="20" y="139">0</text><text x="120" y="158">Score increase ΔE</text>'+plot([(42+58*x,135-110*math.exp(-x)) for x in [i/20 for i in range(101)]]),
 'Move the control to see how willing the search is to cross a worse intermediate design. This is a toy score scale.',
 'At τ = 1, an uphill change of 2 units is accepted about 13.5% of the time.')+r'''
 <p><strong>Simulated annealing</strong> gradually lowers this temperature. Early exploration can cross score barriers; later search increasingly favors improvements and settles into promising regions. This is an optimization strategy, not a claim that the designed protein physically follows the sequence of proposed mutations.</p>
 <p>With finite computation, neither accepting uphill moves nor cooling guarantees the global best design. They are useful heuristics because they explore coupled choices much more effectively than exhaustive enumeration or purely greedy selection.</p>''',
 '15–17',['12'],['Metropolis Monte Carlo','local minima','simulated annealing'],['l10-q02'])

q(10,4,'Why a sequence designer sees noisy backbones',
 r'''<p>Two models learn to recover natural sequences from their known backbone structures. Model A sees exact coordinates; model B sees slightly perturbed coordinates. A recovers more training sequences correctly, but B designs better proteins. How can this happen, and why should residue choices depend on earlier choices?</p>''',
 r'''<p><strong>ProteinMPNN</strong> learns a conditional task: given a backbone, assign plausible amino acids to its positions. Its training examples pair experimentally determined structures with the sequences that produced them. During design, however, the backbone is only an approximate target, not a perfectly measured structure of an existing protein.</p>
 <p>Exact coordinates contain small geometric clues about the original side chains. A model can exploit those clues to reconstruct a known sequence unusually well without learning to handle an imperfect, newly designed backbone. Adding small coordinate noise during training makes those fragile clues less dependable and encourages tolerance of realistic geometric variation.</p>'''+figure('Sequential conditional residue sampling on the same backbone',
 '<path d="M34 60L109 32L189 75L281 42" fill="none" stroke="#82978d" stroke-width="8"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="19" fill="{c}"/><text x="{x}" y="{y+4}" text-anchor="middle">{t}</text>' for x,y,c,t in [(34,60,'#d7e9dd','?'),(109,32,'#dce5f6','Leu'),(189,75,'#d7e9dd','?'),(281,42,'#eadfbf','Val')])+ '<path d="M109 56Q130 113 181 94" fill="none" stroke="#527769" stroke-dasharray="4 3"/><text x="20" y="135">Next choice uses both inputs.</text>',
 'Spatial neighbors can be distant in the sequence. Compatibility matters throughout the fold.',150)+r'''
 <p>The model visits positions in a random order. At each position it predicts probabilities over amino acid identities using the backbone geometry <em>and the identities already selected elsewhere</em>. Choosing a bulky hydrophobic side chain at one position can change which neighboring choices pack well.</p>
 <p>Sampling these probabilities lets repeated runs produce different candidate sequences for the same backbone. They are proposals, not independent guarantees of successful folding. Each candidate can be checked with structure prediction and ultimately experiment. Thus training-sequence recovery and successful design measure different things: copying an exact known example is easier than proposing a robust sequence for a new approximate structure.</p>''',
 '21–23',['12','19'],['ProteinMPNN','backbone noise','conditional sampling','design generalization'],['l10-q02'])

q(10,5,'Why RFdiffusion needs a design goal',
 r'''<p>You want a protein that fits a particular surface on another protein. Why is giving that surface to RFdiffusion different from giving a known sequence to AlphaFold 3, even though both methods use denoising diffusion?</p>''',
 r'''<p><strong>Denoising diffusion</strong> generates coordinates through repeated refinement of a noisy starting arrangement. A trained model uses the current arrangement and supplied information to suggest a less noisy, more plausible arrangement. These steps are a computational generation procedure, not molecular dynamics.</p>
 <p>The difference lies in what the model is <strong>conditioned on</strong>: the information that constrains what it should generate. AlphaFold 3 predicts a structure for specified molecular inputs, using information such as sequence, related sequences and templates. RFdiffusion receives requirements for a protein that does not yet have a fully chosen sequence.</p>'''+figure('Specified target contacts constrain a generated protein backbone',
 '<path d="M220 28Q328 8 338 80Q325 145 230 133L207 100L243 78L204 52Z" fill="#dfe7ef" stroke="#8197b3"/><text x="262" y="81">Target</text><path d="M28 34Q82 12 111 53Q137 89 179 56Q195 83 180 104Q123 140 94 98Q55 67 30 126" fill="none" stroke="#35775b" stroke-width="6"/><circle cx="179" cy="56" r="7" fill="#b6812c"/><circle cx="180" cy="104" r="7" fill="#b6812c"/><path d="M186 56L211 57M187 102L211 101" stroke="#b6812c" stroke-dasharray="4 3"/><text x="15" y="156">Generated backbone</text><text x="207" y="156">Required interface</text>',
 'Schematic: the target constrains the contact region; the rest of the generated fold must support it.',170)+r'''
 <p>For binder design, the supplied target surface can constrain the interface. In other applications, conditioning can preserve a catalytic motif or require symmetry. The model must generate a backbone satisfying those requirements while remaining achievable by a real protein sequence.</p>
 <p>The original RFdiffusion formulation explicitly represents backbone geometry because the side-chain identities are not yet known. A tuned structure predictor repeatedly estimates a final backbone, while each generation step moves only partway toward that estimate. Sequence design then chooses residues for the proposed backbone.</p>
 <p>Consequently, a backbone that looks compatible with a target is a candidate design, not proof of binding. Sequence design, structure-based checks and experimental measurements still connect the generated geometry to an actual functioning molecule.</p>''',
 '25–31',['13','19'],['RFdiffusion','conditioning','backbone generation','prediction versus generation'],['l10-q01','l10-q04'])

q(10,6,'Why low target energy is not enough',
 r'''<p>A designed sequence has an excellent score when forced into the intended backbone. A structure predictor instead gives a different fold with high confidence. Why is that a serious warning, and how would you use prediction confidence and structural similarity together when filtering designs?</p>''',
 r'''<p>A protein is free to adopt many conformations. A good score for the intended backbone tells us that this arrangement is favorable under the scoring model; it does not establish that the sequence prefers it over all alternatives.</p>
 <p>Traditional sequence design simplifies the problem by stabilizing the desired fold relative to an unfolded reference. ProteinMPNN also proposes sequences compatible with a given backbone. Neither procedure exhaustively checks every competing folded state. A different fold could be even more favorable.</p>'''+table(['Candidate','Predicted fold vs target','Confidence','Interpretation'],[
 ['A','Close','High','Promising candidate'],['B','Different','High','Strong warning'],['C','Close','Low','Agreement is uncertain']],
 'Prediction is a filter, not an experimental folding assay.')+r'''
 <p><strong>RMSD</strong>, the root mean squared distance between corresponding atoms after alignment, measures geometric disagreement. A low backbone RMSD says the predicted and intended backbones match closely. The structures must first be rotated and translated into their best alignment, so an arbitrary viewing angle does not count as a structural error.</p>
 <p><strong>Confidence measures</strong> answer a different question: how reliable does the predictor consider its output? High local confidence alone need not establish that two domains have the right relative arrangement; measures of global arrangement or predicted aligned error help assess that issue.</p>
 <p>Prefer candidates with both close structural agreement and appropriate confidence. High confidence in a different fold is a warning that the sequence may not achieve the design objective. Low confidence in a matching fold provides weak reassurance. Even candidate A still requires experimental validation, because predictor confidence is not a measured folding probability or a guarantee of function.</p>''',
 '13,15–16,23',['12','19'],['competing folds','design filtering','RMSD','confidence'],['l10-q04'])

q(10,7,'An enzyme folds correctly but works poorly',
 r'''<p>Your designed enzyme folds into the intended structure but catalyzes its reaction slowly. How could directed evolution improve it without requiring a more accurate structure model, and why would a successful design paper usually test many candidates?</p>''',
 r'''<p>A correct fold is necessary for many design goals, but it does not by itself guarantee the required <strong>function</strong>. Catalysis can depend on precise local geometry, molecular flexibility, substrate interactions and chemical steps that a structural design score captures only approximately.</p>
 <p><strong>Directed evolution</strong> uses measured performance to guide a repeated experimental search. Make variants of a starting sequence with a small number of mutations, measure the desired property, select better variants, and repeat.</p>'''+figure('Measured catalytic activity selects the next generation of protein variants',
 '<text x="10" y="21">Starting design</text><text x="220" y="21">Activity</text><circle cx="59" cy="70" r="22" fill="#dcebdc"/><text x="59" y="75" text-anchor="middle">1.0</text><path d="M86 70H127M127 70L155 43M127 70L155 75M127 70L155 108" fill="none" stroke="#82988c" stroke-width="2"/>'+''.join(f'<circle cx="169" cy="{y}" r="13" fill="#dcebdc"/><rect x="211" y="{y-8}" width="{w}" height="16" fill="{col}"/><text x="{218+w}" y="{y+4}">{v}</text>' for y,w,v,col in [(43,25,'0.5','#a7b5af'),(75,60,'1.2','#a7b5af'),(108,105,'2.1','#35775b')])+ '<text x="127" y="149">Select the next generation.</text>',
 'Illustrative activities relative to the starting enzyme; selection uses experiments.',162)+r'''
 <p>The useful measurement might be reaction rate or binding affinity. It must reflect the intended goal and be practical to obtain for many variants. Selection does not need to know why a mutation improves the result: the experiment supplies information that the computational model missed.</p>
 <p>Computational design and directed evolution therefore complement one another. Computation can provide a useful starting molecule; experimental mutation and selection can improve it. Selection for the wrong assay condition or an incomplete property can, however, optimize something different from the ultimate goal.</p>
 <p>Testing multiple computational candidates is also essential because individual proposals frequently fail. A published success demonstrates that the workflow can find a functioning protein under those conditions. It does not show that every generated sequence works, or that one visually convincing candidate would have been sufficient. Compare methods using their goals, numbers tested and measured outcomes.</p>''',
 '34–36',['13','19'],['directed evolution','experimental validation','function versus structure','selection'],['l10-q01','l10-q06'])

q(10,8,'Designing from sequences and activity measurements',
 r'''<p>You have sequences and activity measurements for many related enzymes, but no structures. Could a protein language model help propose improved variants? Explain what it learns from sequence data and what extra evidence is needed to prefer high-activity designs.</p>''',
 r'''<p>A <strong>protein language model</strong> learns patterns in amino acid sequences. In a common training task, some residues are hidden and the model predicts their identities from the remaining sequence. The model learns which combinations tend to occur in real proteins; it does not need a structure for every training example.</p>'''+figure('Protein language model fills masked residue positions then uses activity feedback',
 '<text x="14" y="24">Sequence context</text><rect x="14" y="38" width="332" height="37" rx="7" fill="#e5eee7"/><text x="27" y="62" font-family="monospace">A L ? G V ? D K L</text><text x="15" y="102">Predict missing residues</text><path d="M175 110V125" stroke="#68897a" stroke-width="2"/><text x="15" y="145">Generate → test → propose again</text>',
 'Learning plausible sequence patterns and learning the desired experimental property are related but different tasks.',160)+r'''
 <p>Its internal numerical representation can also provide useful features for predicting properties. With your activity measurements, a model can learn which sequence patterns are associated with better activity in this enzyme family. Proposed variants can then be biased toward that property rather than merely toward natural-looking sequences.</p>
 <p>The resulting loop is: propose candidates, measure them, and use the new measurements to improve subsequent proposals. This resembles directed evolution, but computational proposals replace some undirected mutation. Experimental feedback remains necessary because activity predictions are imperfect, especially outside the range of sequences already measured.</p>
 <p>A major advantage is that you can work directly from <strong>sequence to measured function</strong> without first specifying a target backbone. The limitation is equally important: a model trained to reconstruct typical sequences has not automatically learned how to perform an entirely new function. When a new design depends on a precise geometric arrangement, structure-based design offers a direct way to impose that requirement. Sequence models and structural methods can therefore be combined rather than treated as interchangeable.</p>''',
 'Transcript only',['13','19'],['protein language models','masked prediction','sequence-function learning','experimental feedback'],['l10-q07'])

# Lecture 12 — Ligand docking -------------------------------------------------
q(12,1,'A plausible pose is not a measured affinity',
 r'''<p>A program places a small molecule neatly into a protein pocket. The image shows several apparently favorable contacts. Does this establish that the molecule binds tightly? Distinguish the two questions that a docking calculation tries to answer.</p>''',
 r'''<p>A <strong>ligand</strong> is a molecule that binds, or is being considered as a possible binder, to a target such as a protein. Small-molecule docking addresses two related questions: <em>where and how would the ligand bind?</em> and <em>how strongly would it bind?</em></p>
 <p>The first concerns the <strong>binding pose</strong>: the ligand's position, orientation and internal conformation in the bound complex. Together these specify the positions of its atoms. The second concerns <strong>binding affinity</strong>: how strongly equilibrium favors binding at a specified ligand concentration.</p>'''+figure('Pose shows geometry while affinity compares populations of bound and unbound states',
 '<path d="M22 30H117V60H85V104H117V134H22Z" fill="#dfe7ef" stroke="#7692ac"/><path d="M102 80L135 56L158 80" fill="none" stroke="#3b7c5c" stroke-width="6"/><text x="19" y="157">One bound geometry</text><text x="207" y="27">Equilibrium</text>'+''.join(f'<circle cx="{212+28*(i%5)}" cy="{57+38*(i//5)}" r="10" fill="{color}"/>' for i,color in enumerate(['#3b7c5c']*4+['#bec9d0']*6))+'<text x="205" y="133">Green: bound</text><text x="205" y="151">Gray: unbound</text>',
 'The population shown is illustrative. A pose alone supplies no bound fraction.',175)+r'''
 <p>A convincing picture of contacts examines only the bound arrangement. The free ligand and protein also interact with water, and both can explore many conformations. Binding changes these interactions and freedoms. Favorable contacts must compensate for the relevant costs before tight binding follows.</p>
 <p>Pose predictions are still useful: they suggest how changing a chemical group might improve contacts or alter the target's activity. Approximate affinity scores help prioritize which molecules to test. But neither a visually attractive pose nor a computer-generated structure is an experimental binding measurement.</p>
 <p>For a known binder, pose prediction asks a conditional structural question. For an untested candidate, establishing binding strength requires evidence about the relative preference for bound and unbound states, including the surrounding solution.</p>''',
 '7–13',['14','19'],['ligand','binding pose','binding affinity','pose versus population'])

q(12,2,'Which ligand occupies more targets?',
 r'''<p>Ligand A has a dissociation constant of 1 nM; ligand B has 10 nM. At the same free concentration of 1 nM, which occupies more target molecules? Why is comparing occupancy at two different ligand concentrations potentially misleading?</p>''',
 r'''<p>The <strong>dissociation constant</strong> \(K_D\) is the free ligand concentration at which half the target's sites are occupied, for a simple one-ligand, one-site binding system at equilibrium. A smaller \(K_D\) means that less ligand is needed to achieve the same occupancy, so binding is tighter.</p>
 <p>Let \(\theta\) be the fraction of target molecules with ligand bound and let \([L]\) be the concentration of free ligand. The simple binding relation is</p><div class="math">\[\theta=\frac{[L]}{K_D+[L]}.\]</div>
 <p>The numerator is free ligand concentration; the denominator includes the concentration scale \(K_D\). Substituting \([L]=K_D\) gives one-half. At 1 nM, A has occupancy \(1/(1+1)=1/2\), whereas B has \(1/(10+1)=1/11\), about 9%.</p>'''+lab('affinity',
 '<label>Free ligand concentration (nM) <input type="range" name="concentration" min="0" max="30" step="0.5" value="1"/></label>',
 'Binding curves for ligands with dissociation constants of 1 and 10 nanomolar',
 '<path d="M42 20V135H338" fill="none" stroke="#789386"/><text x="5" y="18">Bound fraction</text><text x="17" y="34">1</text><text x="17" y="139">0</text><text x="122" y="158">Free ligand (nM)</text>'+plot([(42+9.7*x,135-110*x/(1+x)) for x in [i/10 for i in range(301)]])+plot([(42+9.7*x,135-110*x/(10+x)) for x in [i/10 for i in range(301)]],'#7760ab')+'<text x="224" y="45" fill="#256b59">A: Kd = 1</text><text x="224" y="65" fill="#7760ab">B: Kd = 10</text>',
 'Green is A; purple is B. Assumptions: equilibrium, one independent site, and free rather than total ligand concentration.',
 'At 1 nM free ligand: A occupies 50.0%; B occupies 9.1%.')+r'''
 <p>Increasing concentration increases occupancy even when affinity is unchanged. At 10 nM, B reaches 50%; that does not make B a tighter binder than A measured at 1 nM. <strong>Compare at equal free concentrations or compare their dissociation constants.</strong></p>
 <p>The lecture also expresses affinity as a bound-versus-unbound free-energy difference under a stated concentration convention. Both descriptions concern equilibrium preference, not the appearance of one pose or the length of one binding event.</p>''',
 '11–13',['14','19'],['dissociation constant','occupancy','equilibrium','concentration'],['l12-q01'])

q(12,3,'Same affinity, different residence times',
 r'''<p>Compared with ligand A, ligand B binds ten times more slowly and unbinds ten times more slowly. Can B have the same equilibrium affinity as A? Would the two ligands necessarily behave identically immediately after you add or remove ligand?</p>''',
 r'''<p><strong>Affinity</strong> describes the equilibrium balance between bound and unbound molecules. <strong>Kinetics</strong> describes how quickly molecules move between those states. A ligand can exchange rapidly or slowly while maintaining the same equilibrium balance.</p>
 <p>For simple one-step binding, \(k_{\mathrm{on}}\) is the association rate constant and \(k_{\mathrm{off}}\) is the dissociation rate constant. At a fixed free concentration \([L]\), the binding rate per unbound target is \(k_{\mathrm{on}}[L]\); the unbinding rate per bound target is \(k_{\mathrm{off}}\). Their ratio determines</p><div class="math">\[K_D=\frac{k_{\mathrm{off}}}{k_{\mathrm{on}}}.\]</div>
 <p>Dividing both rate constants by ten leaves \(K_D\) unchanged. It slows exchange without changing equilibrium occupancy at the same ligand concentration.</p>'''+lab('rates',
 '<label>Multiply both rate constants by <input type="range" name="factor" min="1" max="10" step="1" value="1"/></label>',
 'Changing both rate constants equally changes residence time but preserves affinity',
 '<text x="15" y="25">Rate scale: ×1</text><text x="15" y="59">Kd remains 1 nM</text><text x="15" y="95">Mean residence: 10 s</text><rect x="15" y="116" width="300" height="18" fill="#35775b"/><text x="15" y="157">Bar: mean residence time</text>',
 'Toy one-step system: baseline k_on = 0.1 nM⁻¹ s⁻¹ and k_off = 0.1 s⁻¹. Both change together.',
 'Rate multiplier 1: Kd = 1 nM; mean bound time = 10 s.')+r'''
 <p>In this simple model, the mean time before a bound ligand leaves is \(1/k_{\mathrm{off}}\). Lowering the off-rate tenfold therefore lengthens the mean residence tenfold. Lowering the on-rate also means slower arrival at an initially empty target.</p>
 <p>After adding ligand, the slower system takes longer to approach equilibrium. After removing free ligand, it can remain occupied longer. Thus a long observed binding event tells you something about dissociation kinetics but does not, by itself, determine affinity: association matters too.</p>''',
 '13',['14'],['affinity versus kinetics','on-rate','off-rate','residence time'],['l12-q02'])

q(12,4,'One binding event is not an equilibrium sample',
 r'''<p>In a 100 ns molecular dynamics trajectory, a ligand binds after 20 ns and remains bound. A colleague estimates an 80% equilibrium occupancy. Why is that inference unreliable, even if the trajectory contains millions of recorded frames?</p>''',
 r'''<p>In principle, a sufficiently long equilibrium trajectory can estimate occupancy by the fraction of time spent bound. The requirement is that it samples the relevant bound and unbound behavior repeatedly and representatively, at a known concentration.</p>
 <p>The observed 80% is a correct description of this particular finite trajectory: 80 of its 100 ns are bound. It is not automatically an accurate estimate of the equilibrium fraction. There has been one binding event and no unbinding event, so the duration of a typical complete bound episode has not even been observed.</p>'''+lab('sampling',
 '<label>Stop observing at (ns) <input type="range" name="duration" min="25" max="200" step="5" value="100"/></label>',
 'A trajectory binds once at 20 nanoseconds and remains bound until recording stops',
 '<path d="M65 25V130H338" fill="none" stroke="#789386"/><text x="7" y="46">Bound</text><text x="3" y="114">Free</text><path d="M65 109H92V40H200" fill="none" stroke="#35775b" stroke-width="4"/><path d="M200 27V132" stroke="#ac7942" stroke-dasharray="4 3"/><text x="117" y="158">Elapsed time (ns)</text>',
 'The same single-event record is viewed through different observation windows; no additional unbinding information appears.',
 'At 100 ns, observed bound fraction = 80%. Equilibrium occupancy is still undetermined.')+r'''
 <p>Extending the same event to 200 ns would raise the observed fraction to 90%, without showing that the true affinity changed. Starting the trajectory already bound could make the fraction 100%. The result is dominated by the starting state and observation window.</p>
 <p>Closely spaced frames are also strongly correlated: many successive frames belong to the same binding episode. Recording more frames does not substitute for observing additional independent exchanges.</p>
 <p>Many binding and unbinding cycles, along with checks that the estimate stabilizes, would make a direct occupancy estimate more credible. In practice dissociation is often far too slow for routine MD, and force-field errors remain even with excellent sampling. Docking trades that expensive direct sampling for a much faster, approximate score.</p>''',
 '15–21',['14','19'],['equilibrium sampling','correlation','finite trajectories','MD limits'],['l12-q02','l12-q03'])

q(12,5,'More contacts can still mean weaker binding',
 r'''<p>Ligand A makes stronger contacts with the protein than ligand B, yet experiments find that B binds more tightly. Give a physical explanation involving the unbound state, and explain why comparing only protein–ligand interaction energies misses it.</p>''',
 r'''<p>Binding affinity depends on a <strong>free-energy difference between states</strong>. The bound state includes many arrangements of the complex and its surroundings; the unbound state includes the separated molecules and surrounding solvent. Comparing just one pair of contacting surfaces omits part of that comparison.</p>
 <p>Before binding, the ligand and pocket interact with water. Forming a protein–ligand hydrogen bond may require breaking favorable ligand–water and protein–water interactions. A strong new contact can therefore compensate for an existing interaction rather than produce a large net gain.</p>'''+table(['Toy contribution','Ligand A','Ligand B'],[
 ['New contacts','−8','−5'],['Solvent reorganization','+6','+2'],['Loss of conformational freedom','+4','+1'],['Net free-energy change','+2','−2']],
 'Illustrative contributions in one consistent energy unit; lower total favors binding more.')+r'''
 <p>Binding can also restrict motion. A flexible free ligand may explore many conformations but fit the pocket in only a few. Losing this <strong>conformational entropy</strong> can oppose binding. Protein and solvent motions also contribute; not every contribution is unfavorable.</p>
 <p>In the table, A has the stronger new contacts, but its larger solvent and conformational costs outweigh them. B has the more favorable total. The numerical decomposition is a teaching example, not a universal formula for separating real experimental free energies into independent pieces.</p>
 <p>This explains why a docking score aims to approximate <strong>binding free energy</strong>, often through fitted contact and penalty terms. A molecular mechanics potential energy for one precise atomic arrangement has a different role: it supports forces and dynamics. Neither a large attractive force nor a low interaction energy alone specifies the equilibrium affinity.</p>''',
 '12–13,17–24',['14'],['binding free energy','solvation','conformational entropy','potential versus free energy'],['l12-q01','l12-q04'])

q(12,6,'When more pose search cannot fix the answer',
 r'''<p>A docking program generates a pose close to the experimental structure, but ranks it third because two incorrect poses score better. Would searching for more poses necessarily fix the prediction? Identify the separate responsibilities of search and scoring.</p>''',
 r'''<p>Docking combines a <strong>search method</strong>, which proposes candidate binding poses, with a <strong>scoring function</strong>, which ranks those poses and approximately estimates binding affinity. A failure can occur in either component.</p>
 <p>If the search never generates a realistic pose, even an excellent scorer cannot select it. But in this example the realistic pose is already present. The problem is that the scoring function prefers the wrong alternatives.</p>'''+table(['Pose found','Geometric error','Docking score'],[
 ['A','Large','−9'],['B','Large','−8'],['C','Small','−7']],
 'Toy result: the score favors A, although C best matches the experimental pose.')+r'''
 <p>Under the usual energy-like convention, lower scores are considered better. The program therefore reports A. Expanding the search might find another good pose, but it might also find more incorrect poses that exploit weaknesses in the approximate score. Perfectly minimizing an imperfect score does not guarantee a correct physical prediction.</p>
 <p>Diagnose the failure by examining both <strong>coverage</strong> and <strong>ranking</strong>: was a near-native pose generated, and if so where was it ranked? This suggests different remedies. A sampling failure motivates better search or additional conformations. A ranking failure motivates improving or changing the scoring model, for example by treating important solvent or flexibility effects better.</p>
 <p>This distinction also matters when interpreting a good-looking benchmark. Measuring only the best pose that was ever generated tests something different from measuring the top-ranked pose actually delivered to the user. For an untested molecule, the experimental pose is unavailable, so the workflow must cope with uncertainty in both stages.</p>''',
 '18–21,26,32',['14','15'],['search versus scoring','pose ranking','optimization error','model error'],['l12-q01','l12-q05'])

q(12,7,'Rotating the whole ligand does not change its shape',
 r'''<p>A docking search tries many ligand positions and orientations but keeps all internal bond rotations fixed. Why can it still miss the binding pose? Would allowing ligand flexibility solve every failure caused by treating the protein as rigid?</p>''',
 r'''<p>A binding <strong>pose</strong> includes three kinds of choices. Translation changes where the ligand sits. Rotation changes which way the entire ligand points. Internal conformation changes the ligand's shape, often by changing torsional angles around rotatable bonds.</p>
 <p>Translation and rotation preserve the distances between all ligand atoms. They therefore cannot bend an extended ligand into a curved shape needed to fit a pocket. Internal rotations introduce additional possibilities that must be searched.</p>'''+lab('pose',
 '<label>Whole-ligand rotation <input type="range" name="rotation" min="-90" max="90" step="5" value="0"/></label><label>Internal torsion <input type="range" name="bend" min="0" max="180" step="5" value="45"/></label>',
 'A four-point ligand rotates around its central bond with fixed bond lengths and angles',
 '<rect x="12" y="10" width="336" height="140" rx="8" fill="#edf2f4" stroke="#b6c8d0"/><path d="M142 114L167 90L193 90L226 102" stroke="#35775b" stroke-width="5" fill="none"/><path d="M167 90L193 90" stroke="#527fa4" stroke-width="6"/><circle cx="142" cy="114" r="8" fill="#35775b"/><circle cx="167" cy="90" r="8" fill="#35775b"/><circle cx="193" cy="90" r="8" fill="#35775b"/><circle cx="226" cy="102" r="8" fill="#a27b34"/><text x="180" y="171" text-anchor="middle">Blue bond: internal rotation axis</text>',
 'Projected 3D four-atom schematic. Torsion rotates the terminal group around the central bond; bond lengths and bond angles stay fixed.',
 'End-to-end distance changes with torsion, but not with whole-ligand rotation. Depth is projected onto this 2D screen.')+r'''
 <p>The combinations grow quickly: every internal choice can be combined with many positions and orientations. Docking uses efficient heuristics, such as a hierarchy of coarse tests followed by detailed evaluation, or Monte Carlo proposals, to avoid exhaustively testing every combination.</p>
 <p>Protein flexibility is a separate issue. A ligand may require a pocket side chain to move or a larger protein rearrangement. Making only the ligand flexible still searches against the same fixed pocket; it cannot represent those target changes.</p>
 <p>Consequently, a failure to fit the chosen protein structure does not prove that the ligand never binds. It may indicate a poor ligand search, an inappropriate target conformation, or genuinely unfavorable binding. The assumptions behind the search determine which of these explanations it can distinguish.</p>''',
 '7,21,26',['14'],['pose degrees of freedom','torsions','rigid receptor','search space'],['l12-q06'])

q(12,8,'Why a docking score is not a force field',
 r'''<p>One program uses a detailed potential-energy function for an explicit protein–water system. Another scores a ligand pose using hydrogen-bond geometry, hydrophobic contacts and fitted penalties. Why is the second program useful for docking, and why should you not interpret its score as an exact physical energy?</p>''',
 r'''<p>A molecular mechanics <strong>force field</strong> assigns potential energy to a precise arrangement of atoms. Its spatial derivatives provide the forces used to propagate a molecular dynamics trajectory. Explicit water molecules are part of that arrangement when the simulation includes solvent.</p>
 <p>A docking <strong>scoring function</strong> instead evaluates a proposed binding pose quickly, aiming to approximate binding free energy. It often rewards chemically sensible contacts and adds empirical penalties, with parameters fitted using known structures and measured affinities.</p>'''+table(['Feature','Why geometry matters'],[
 ['Hydrogen bond','Both separation and direction affect favorability'],['Hydrophobic contact','Close packing can replace exposure to water'],['Steric clash','Overlapping atoms are strongly unfavorable'],['Flexibility penalty','Binding can restrict accessible conformations']],
 'These are explanatory examples, not a complete commercial scoring formula.')+r'''
 <p>Hydrogen bonding is not just a count of nearby polar atoms: unfavorable angles can make a proposed contact less useful. Hydrophobic rewards likewise approximate effects involving the surrounding water rather than a new fundamental bond type.</p>
 <p>The score compresses many effects of solvent and molecular flexibility into a cheap approximation. That speed makes pose search and screening large compound libraries practical. A detailed force field alone would not solve the affinity problem, because one would still need sufficient sampling of the relevant states.</p>
 <p>The trade-off is limited accuracy. A score can be useful for prioritization without accurately predicting a measured \(K_D\), where \(K_D\) is the dissociation constant. Its numerical value depends on the scoring convention and calibration. Read lower-is-better rankings within that model, but do not assume that one score unit is an exact, transferable free-energy difference.</p>''',
 '18–21,24',['14','19'],['empirical scoring','hydrogen bond geometry','hydrophobic effects','force fields versus affinity scores'],['l12-q05','l12-q06'])

q(12,9,'A useful screen can miss many real binders',
 r'''<p>A virtual screen ranks a million compounds, but you can test only 100. It misses many genuine binders, yet 15 of its selected compounds bind experimentally. Why can this still be a successful screen, and what must happen after the computational ranking?</p>''',
 r'''<p><strong>Virtual screening</strong> uses computation to choose promising compounds from a large digital library. Docking predicts poses and approximate affinity scores, then the best candidates are bought or synthesized and tested experimentally.</p>
 <p>The practical objective is often to find useful starting binders with a limited experimental budget. It is not necessarily to identify every binder in the library or estimate every affinity precisely. Missing some true binders can be acceptable if the selected set contains enough genuine hits.</p>'''+figure('Virtual screening reduces a large digital library to a small experimentally tested set',
 '<path d="M20 30H340L280 82H80Z" fill="#e2eaf1"/><text x="180" y="54" text-anchor="middle">1,000,000 digital compounds</text><path d="M80 91H280L245 128H115Z" fill="#dfecdf"/><text x="180" y="114" text-anchor="middle">100 experiments</text><text x="180" y="158" text-anchor="middle">15 measured binders</text>',
 'Illustrative numbers. The value comes from concentrating experimental effort on a useful subset.',175)+r'''
 <p>To judge whether 15 hits is good, compare it with the hit rate expected from the same number of randomly chosen compounds under the same assay. If random selection rarely finds a binder, 15 of 100 represents strong <strong>enrichment</strong>. The number of missed binders alone does not capture that benefit.</p>
 <p>False positives still consume money and assay capacity, so diversity and practical availability matter alongside score. Testing several chemically different promising candidates can be more informative than testing many nearly identical compounds that share the same scoring error.</p>
 <p>The ranking produces hypotheses. Experiments establish whether selected molecules bind and can support further optimization using related compounds. Even a confirmed binder is not automatically an effective drug: the lecture's docking task is binding, while broader drug development must also address the desired biological effect and other properties.</p>''',
 '8,29–32',['14','15','19'],['virtual screening','enrichment','false positives','experimental validation'],['l12-q06','l12-q08'])

# Lecture 13 — X-ray crystallography ----------------------------------------
q(13,1,'Why rotating a crystal adds information',
 r'''<p>A crystal contains many copies of the same protein, yet one diffraction image is not enough to determine its three-dimensional structure. Why are the copies arranged in a lattice, and why collect images with the crystal at different orientations?</p>''',
 r'''<p>A <strong>crystal</strong> contains molecules packed in a repeating three-dimensional arrangement called a lattice. X-rays scatter from the molecules' electrons. Waves scattered from different locations can reinforce each other or cancel, producing the bright spots of a <strong>diffraction pattern</strong>.</p>
 <p>The repeating arrangement makes contributions from many copies reinforce at particular directions. The pattern is not a photograph showing one dot for each atom. Spot positions and intensities encode spatial patterns in the crystal's electron density.</p>'''+figure('A molecular lattice produces diffraction spots viewed at several orientations',
 ''.join(f'<path d="M{x} {y}l14 -7l13 13l-14 8Z" fill="#80ad96" stroke="#35775b"/>' for x in [20,63,106] for y in [35,74,113])+'<path d="M155 76H197" stroke="#697c91" stroke-width="3"/><rect x="210" y="17" width="130" height="122" fill="#e9edf4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#526b9a"/>' for x,y,r in [(228,34,3),(269,35,5),(316,39,2),(230,73,4),(274,79,7),(316,78,3),(229,120,2),(273,118,4),(316,121,5)])+'<text x="17" y="161">Repeated molecules</text><text x="211" y="161">Measured spots</text>',
 'Schematic: the detector samples part of a three-dimensional diffraction pattern.',175)+r'''
 <p>The full diffraction information is three-dimensional, while a detector image records only a portion of it. Rotating the crystal changes which parts are measured. Combining these measurements provides the information needed for a three-dimensional reconstruction.</p>
 <p>Identical copies improve signal and create the regular scattering pattern; they do not supply all measurement directions in a single detector image. Repeating an image at the same orientation can improve precision, but it does not replace missing orientation coverage.</p>
 <p>Crystallization is also a practical limitation: many proteins or complexes are difficult to arrange into a well-ordered crystal. The resulting structure reflects the molecule in its crystal environment and generally represents an averaged, static structural description rather than a movie of its natural motion.</p>''',
 '5–11,15–17',['15','17'],['crystal lattice','interference','diffraction','orientation coverage'])

q(13,2,'A missing water molecule may still be there',
 r'''<p>A crystal structure contains only a few modeled water molecules, although the crystal grew in water. Does that mean the rest of the crystal is dry? Explain what electron density measures and why some atoms are much harder to locate than others.</p>''',
 r'''<p><strong>Electron density</strong> describes how much electron probability is concentrated around each point in space. X-rays scatter from electrons, so diffraction measurements inform an electron-density map. An atomic model is then built and refined to explain that map.</p>
 <p>A well-localized atom contributes a concentrated feature that is easier to distinguish. If an atom occupies many positions across copies of the molecule or during measurement, its contribution is spread out. The average density may be too weak or diffuse to assign a unique position reliably.</p>'''+figure('Localized and mobile atoms yield concentrated and spread density',
 '<path d="M28 130H337" stroke="#81988d"/>'+plot([(30+130*i/100,130-90*math.exp(-((i/100-.5)/.12)**2)) for i in range(101)])+plot([(190+130*i/100,130-30*math.exp(-((i/100-.5)/.36)**2)) for i in range(101)],'#7760ab')+'<text x="25" y="24">Localized atom</text><text x="202" y="24">Mobile atom</text><text x="105" y="157">Position in space</text>',
 'Schematic profiles with similar total signal: motion distributes density across positions.',170)+r'''
 <p>Protein crystals contain substantial solvent between molecular copies. Some waters remain in relatively consistent locations and can be modeled; many others are mobile and do not produce individually interpretable features. An absent water coordinate therefore does not demonstrate the absence of water.</p>
 <p>Hydrogen atoms are also difficult to locate by ordinary X-ray crystallography because they contribute only one electron and thus scatter weakly compared with heavier atoms. They are often added computationally using known chemistry rather than directly assigned from a clear experimental peak.</p>
 <p>The same reasoning explains why a flexible protein region can be missing from an atomic model even when the sequence contains it. Distinguish <strong>the molecules physically present</strong>, <strong>the averaged density supported by measurements</strong>, and <strong>the atoms confidently modeled</strong>. These are related descriptions with different information limits.</p>''',
 '11–13,29',['15','17'],['electron density','structural averaging','mobile solvent','missing atoms'],['l13-q01'])

q(13,3,'A brighter spot is not a denser atom',
 r'''<p>One diffraction spot has four times the intensity of another. Does it represent an atom with four times as many electrons? What does a spot actually tell you about the Fourier representation of the electron density?</p>''',
 r'''<p>A <strong>Fourier representation</strong> expresses a spatial pattern as a sum of sinusoidal components. Each component has a spatial frequency, a magnitude that sets its strength, and a phase that determines its shift. In three dimensions, these patterns vary across three-dimensional space.</p>
 <p>A diffraction spot corresponds to one such spatial-frequency component of the crystal's electron density, rather than to one atom. The measured brightness is related to that component's strength.</p><div class="math">\[I(\mathbf{h})\propto |F(\mathbf{h})|^2.\]</div>
 <p>Here \(\mathbf{h}\) identifies a three-dimensional spatial frequency, \(F(\mathbf{h})\) is the corresponding Fourier coefficient, and \(I(\mathbf{h})\) is measured intensity. Vertical bars give the coefficient's magnitude. After accounting for the measurement scale, intensity is proportional to <strong>squared magnitude</strong>.</p>'''+table(['Intensity','Relative magnitude','Phase measured?'],[
 ['1','1','No'],['4','2','No'],['9','3','No']],
 'One common proportionality scale is assumed for this illustrative comparison.')+r'''
 <p>Four times the intensity therefore means twice the magnitude, not four times the number of electrons at an atom. The underlying sinusoid extends across the density rather than identifying a particular atomic site.</p>
 <p>This relationship is computationally useful. Given a proposed electron density, an FFT can calculate its Fourier coefficients efficiently and predict the associated intensities for comparison with the experiment. However, the observed intensities do not provide the phases. That missing information prevents simply taking an inverse Fourier transform of the measured brightness values to recover a unique structure.</p>''',
 '18,21',['17','19'],['Fourier coefficients','intensity versus amplitude','phase information','FFT'],['l13-q02'])

_phase_body = '<path d="M32 20V135H338" fill="none" stroke="#789386"/><text x="7" y="17">Density</text><text x="109" y="158">Position along one axis</text>'+plot([(35+300*i/120,135-32*(2+math.cos(2*math.pi*i/120)+.5*math.cos(4*math.pi*i/120))) for i in range(121)])
q(13,4,'The missing phases change the map',
 r'''<p>Two candidate electron-density maps predict identical diffraction intensities but place their strongest density in different arrangements. How is that possible? Why would knowing the Fourier magnitudes alone not let you choose between them?</p>''',
 r'''<p>Each Fourier component has both a <strong>magnitude</strong> and a <strong>phase</strong>. Magnitude sets the height of its sinusoidal contribution; phase shifts where its peaks and troughs occur. Adding components with different relative phases can produce different density patterns even when their magnitudes stay fixed.</p>
 <p>Diffraction intensities reveal squared magnitudes but lose phase information. Changing a coefficient's phase leaves its magnitude, and therefore its intensity, unchanged. This is the <strong>phase problem</strong>: multiple candidate densities can agree with the measured intensities.</p>'''+lab('phase',
 '<label>Phase of the second sinusoid <input type="range" name="phase" min="0" max="360" step="15" value="0"/></label>',
 'Changing relative Fourier phase changes density while leaving component magnitudes fixed',
 _phase_body,
 'Toy nonnegative density: a constant plus two waves. The second wave shifts; neither wave changes amplitude.',
 'Phase = 0°. Both Fourier magnitudes, and their measured intensities, remain fixed.')+r'''
 <p>In the illustration, one wave stays fixed while the other shifts. Their peaks reinforce in different places as the phase changes. This is a change in relative arrangement, not just changing the brightness of an entire image.</p>
 <p>Knowing all magnitudes <em>and phases</em> would allow an inverse Fourier transform to reconstruct the density. More accurate measurements of the same intensities can reduce measurement noise, but cannot directly replace phases that were not recorded.</p>
 <p>Crystallography becomes possible because the density is not arbitrary. It must describe plausible molecules with known composition, reasonable bonds and nonnegative electron density. An initial structural model supplies approximate phases; refinement then seeks a physically plausible structure that also fits the observed intensities. Those extra constraints are essential to interpreting the data.</p>''',
 '18,21–24',['17'],['phase problem','nonuniqueness','physical constraints'],['l13-q03'])

q(13,5,'Why an imperfect predicted structure can help',
 r'''<p>An AlphaFold model is not accurate enough to replace an experiment. Why can it still be useful for solving a crystal structure, and why must the model's placement in the crystal also be searched?</p>''',
 r'''<p>Solving a crystal structure requires an initial estimate of the missing Fourier phases. A roughly correct molecular structure can provide that estimate even when its atomic coordinates are not yet accurate enough to be the final answer.</p>
 <p>In <strong>molecular replacement</strong>, begin with a computational model, such as a prediction or a model of a related protein. Search for positions and orientations of the molecule within the crystal that make its predicted diffraction pattern agree with the measurements.</p>'''+figure('A related molecular shape is positioned then refined against diffraction measurements',
 '<rect x="13" y="20" width="146" height="116" fill="#eef1f7" stroke="#a4b1c8"/><path d="M41 94Q47 37 85 51Q116 43 128 95Q93 73 70 111Z" fill="#a8c4b1"/><text x="26" y="157">Initial model</text><path d="M169 79H195" stroke="#708b7c" stroke-width="3"/><rect x="207" y="20" width="140" height="116" fill="#eef1f7" stroke="#a4b1c8"/><path d="M232 91Q237 42 275 54Q301 38 319 91Q290 80 257 113Z" fill="none" stroke="#35775b" stroke-width="4"/><text x="213" y="157">Refined model</text>',
 'The initial shape guides phasing; experimental agreement and chemistry guide refinement.',172)+r'''
 <p>The same molecule in a different position or orientation produces different phase relationships within the repeating crystal. Knowing its internal shape alone therefore does not specify the crystal's full predicted density or diffraction pattern.</p>
 <p>Once a reasonable placement and approximate model are available, calculate phases and use them with the data to guide improvement. Refinement adjusts the structure to improve experimental agreement while respecting molecular geometry. A useful starting model need only be close enough to support that search.</p>
 <p>This is a combination of prediction and measurement: prediction supplies prior structural information; the diffraction data constrain what is actually compatible with the experiment. The initial model can also introduce bias if the evidence is weak, so a good-looking starting prediction should not be accepted unchanged merely because it was used to obtain phases. Independent validation remains important.</p>''',
 '23–26',['17','19'],['molecular replacement','initial phasing','placement','model bias'],['l13-q04'])

q(13,6,'A perfect fit with impossible bonds',
 r'''<p>Refinement lowers the disagreement with diffraction data by moving two covalently bonded atoms far apart. Why is that not a better structure? Explain why refinement combines agreement with measurements and a term favoring plausible molecular geometry.</p>''',
 r'''<p>Measurements contain noise and do not independently determine every atom position. A model can exploit that freedom to match the measured intensities while creating a chemically impossible molecule. Better numerical agreement with the data alone is therefore not sufficient.</p>
 <p>Refinement uses two kinds of information: the experimental observations and prior knowledge about molecular structure. A schematic objective is</p><div class="math">\[J=D+\lambda E_{\mathrm{geometry}}.\]</div>
 <p>Here \(D\) measures disagreement between observed and model-predicted diffraction data. \(E_{\mathrm{geometry}}\) penalizes unfavorable molecular geometry, using a force field or related restraints. The weight \(\lambda\) balances the terms and accounts for their scales. The search seeks a low combined objective \(J\).</p>'''+table(['Model','Data agreement','Geometry'],[
 ['A','Excellent','Stretched bonds and clashes'],['B','Good','Reasonable bonds and packing'],['C','Poor','Reasonable bonds and packing']],
 'Both experimental fit and molecular plausibility matter.')+r'''
 <p>The bond term makes pulling bonded atoms far apart costly. Other terms discourage overlaps and unreasonable angles. These constraints keep the search among plausible structures while the measured diffraction data distinguish among them.</p>
 <p>Too little restraint can fit noise with unrealistic geometry. Too much restraint can prevent the model from adapting to genuine structural features supported by the experiment. The task is to balance the evidence, not to make either term vanish independently.</p>
 <p>In the example, B is the sensible candidate to investigate further, although actual selection requires the weighted objective and validation. A plausible molecule that poorly fits the data is also inadequate. This combination of physical constraints and measurements is why computational refinement can improve on either raw data fitting or a force-field calculation alone.</p>''',
 '22,25–26',['17','19'],['refinement','physical restraints','objective weighting','data versus model'],['l13-q05'])

q(13,7,'Why the withheld reflections matter',
 r'''<p>After more refinement, agreement with the diffraction measurements used for fitting improves, but agreement with a reserved set becomes worse. What does that suggest? Why should the reserved measurements stay out of the optimization?</p>''',
 r'''<p><strong>Overfitting</strong> occurs when a model starts reproducing noise specific to the measurements used for fitting instead of improving its description of the underlying structure. Additional adjustable coordinates can lower the fitting error even when the structure becomes less accurate.</p>
 <p>A common safeguard reserves a small subset of diffraction observations, often called reflections, before refinement. The model is optimized against the remaining observations. Its predictions for the reserved subset are then evaluated independently.</p>'''+lab('validation',
 '<label>Refinement stage <input type="range" name="stage" min="0" max="20" step="1" value="5"/></label>',
 'Fitting error keeps decreasing while held-out error eventually rises',
 '<path d="M40 20V135H338" fill="none" stroke="#789386"/><text x="7" y="17">Error</text><text x="131" y="158">Refinement stage</text>'+plot([(42+14.5*t,135-250*(.35/(1+.13*t)+.06)) for t in range(21)])+plot([(42+14.5*t,135-250*(.4-.025*t+.001*t*t)) for t in range(21)],'#b37a35')+'<text x="213" y="34" fill="#256b59">Fitted data</text><text x="213" y="54" fill="#b37a35">Held-out data</text>',
 'Illustrative error curves, not measurements from a crystal structure.',
 'At stage 5, both errors have improved. Later stages start fitting noise.')+r'''
 <p>The crystallographic metric <strong>\(R_{\mathrm{free}}\)</strong> measures disagreement on the withheld data; the corresponding fitting-data error is often called \(R_{\mathrm{work}}\). A worsening withheld error alongside improving fitting error is a warning that further optimization is not generalizing to observations it did not use.</p>
 <p>If the reserved measurements are included in the objective, they stop providing that independent check. Repeatedly adjusting the method specifically to optimize the same reserved set can also weaken its role as a validation set.</p>
 <p>This check complements reasonable bond geometry: a model can obey chemistry yet still overfit noisy experimental details. Conversely, one number alone does not prove a model correct. Interpret withheld agreement alongside the electron-density evidence, molecular geometry and the quality of the measurements.</p>''',
 '25–26',['17','19'],['overfitting','held-out validation','Rfree','Rwork'],['l13-q06'])

# Lecture 14 — Cryo-EM, including the transcript-only continuation ------------
q(14,1,'Choosing a method for a large complex',
 r'''<p>A large, asymmetric protein complex is difficult to crystallize, but a much smaller protein forms good crystals. Why might cryo-EM be the better choice for the complex, while crystallography remains attractive for the small protein?</p>''',
 r'''<p>In <strong>single-particle cryo-electron microscopy</strong>, many copies of a molecule or molecular complex are frozen in a thin layer of ice. Each copy is imaged with transmitted electrons. The copies lie in different orientations, so their two-dimensional images provide different views for computational reconstruction. Software selects individual particle images from the larger micrographs, a step called <strong>particle picking</strong>, while rejecting contaminants.</p>
 <p>This avoids having to form an ordered crystal. That is particularly valuable for large complexes, which can be difficult to crystallize. Individual particle images also avoid averaging all copies together in a crystal lattice before analysis.</p>'''+table(['Experimental challenge','Crystallography','Single-particle cryo-EM'],[
 ['Ordered crystal needed?','Yes','No'],['Main recorded data','Diffraction intensities','Particle projections'],['Small featureless particle','May crystallize well','View direction hard to infer']],
 'The choice depends on the specimen and data quality, not just its molecular size.')+r'''
 <p>Cryo-EM introduces a different difficulty: each particle's orientation is unknown. A large, asymmetric complex often has recognizable features that distinguish its projections. A small protein can look like a similar blurry shape from many directions, making orientation estimation and reconstruction harder.</p>
 <p>The ice is produced by <strong>vitrification</strong>: cooling so rapidly that water forms a glass-like, noncrystalline solid. This immobilizes the particles and avoids the ordered ice crystals that would interfere with imaging. The frozen particles are then compatible with the microscope's vacuum conditions, although electron exposure still limits usable signal.</p>
 <p>Thus the complex benefits both from avoiding crystallization and from more distinguishable views. A small protein that crystallizes readily may yield excellent crystallographic data. These are practical tendencies rather than a strict size cutoff or a claim that one method always has better resolution.</p>''',
 '6,9,11–15,24–27',['17'],['cryo-EM versus crystallography','vitrification','particle size','unknown orientations'],['l13-q01'])

q(14,2,'A projection adds depth instead of selecting a slice',
 r'''<p>Two dense features sit at different depths but directly behind each other along the electron beam. In a cryo-EM image they appear as one stronger feature. Why? What could changing the viewing direction reveal that this image cannot?</p>''',
 r'''<p>A cryo-EM particle image is approximately a <strong>projection</strong> of the particle's three-dimensional scattering density. Each detector pixel receives a contribution from positions along the beam through the sample. In the lecture's simple picture, those density values are summed.</p>
 <p>A projection is therefore different from a thin <strong>slice</strong>, which selects values at one depth. It also differs from an opaque surface photograph: internal material contributes to the projected image.</p>'''+lab('projection',
 '<label>Viewing angle <input type="range" name="angle" min="0" max="180" step="5" value="0"/></label>',
 'Changing viewing direction separates or overlaps projected dense features',
 '<rect x="12" y="20" width="145" height="125" fill="#eef3ef"/><circle cx="72" cy="47" r="11" fill="#35775b"/><circle cx="72" cy="116" r="11" fill="#35775b"/><circle cx="125" cy="81" r="9" fill="#7760ab"/><path d="M200 135H345" stroke="#81988d"/><path d="M204 134Q226 134 231 75Q236 134 270 134Q286 92 299 134H341" fill="none" stroke="#35775b" stroke-width="3"/><text x="23" y="165">Particle cross-section</text><text x="213" y="165">1D projection</text>',
 'A two-dimensional example: spots are projected onto a line. Real cryo-EM projects a three-dimensional particle onto an image.',
 'At 0°, the two green features overlap along the beam and add to one peak.',185)+r'''
 <p>If two features lie on the same beam line, their contributions add at the same detector location. This single view cannot tell whether the signal came from one dense feature or two features at different depths. From another direction, the features may fall at separate detector locations and become distinguishable.</p>
 <p>That is why multiple viewing directions supply complementary information. The computational task combines the line sums to infer a density consistent with all of them. A single projection generally does not uniquely determine the three-dimensional arrangement.</p>
 <p>In single-particle work, these complementary images usually come from different copies of the particle, not repeated rotation of one copy. Reconstruction therefore also assumes the images represent the same structure, or correctly separates different structures before combining them.</p>''',
 '11–14',['17','18'],['projection versus slice','line sums','depth ambiguity','viewing direction'],['l14-q01'])

q(14,3,'Why image correction must treat noise carefully',
 r'''<p>A raw cryo-EM movie has drifting particles, a slowly varying background and blurred fine detail. Why should its frames be aligned before averaging, and why is dividing by the optical transfer function unreliable where that function is near zero?</p>''',
 r'''<p>Different image problems require different corrections. <strong>Motion correction</strong> aligns the movie frames before averaging them. Otherwise the same feature falls at different pixel positions in different frames, and averaging spreads it out. Alignment allows repeated signal to reinforce while independent noise is reduced. Likewise, <strong>class averaging</strong> combines aligned particle images with similar views; mixing different views would blur structural features.</p>
 <p>A slowly varying background is predominantly low spatial frequency. A suitable high-pass filter suppresses that broad variation so particle features are easier to distinguish. It does not repair every imaging defect.</p>
 <p>Optical blurring can be modeled as convolution. In Fourier space, this becomes multiplication by the <strong>contrast transfer function</strong>, or CTF:</p><div class="math">\[Y(f)=H(f)X(f)+N(f).\]</div>
 <p>At frequency \(f\), \(X\) is the ideal image component, \(H\) is the CTF, \(Y\) is the measured component and \(N\) is noise. Dividing by \(H\) gives \(X+N/H\), so weakly transmitted frequencies amplify noise strongly.</p>'''+lab('ctf',
 '<label>Transfer at one frequency H <input type="range" name="transfer" min="0.05" max="1" step="0.05" value="0.5"/></label>',
 'Dividing by a small transfer value amplifies noise',
 '<text x="16" y="27">True component: 1.00</text><text x="16" y="64">Measurement: 0.50 + 0.02 noise</text><rect x="16" y="87" width="250" height="22" fill="#35775b"/><rect x="266" y="87" width="10" height="22" fill="#b6812c"/><text x="16" y="141">After division: 1.04</text>',
 'Toy single-frequency example: true signal = 1 and additive measurement noise = 0.02. A real CTF varies with frequency and can change sign.',
 'At H = 0.50, corrected noise is 0.04; the estimated component is 1.04.',160)+r'''
 <p>At an exact zero, that measurement contains no signal from the corresponding component to recover by division. Practical correction therefore accounts for noise and missing information, using appropriate estimation rather than unlimited inversion. CTF correction improves interpretation of recorded information; it cannot manufacture reliable detail absent from the data.</p>''',
 '17,21–23',['17'],['motion correction','background filtering','CTF','noise amplification'],['l14-q02'])


def reconstruction_body(n=8):
    """Small exact projection/backprojection demo for two Gaussian densities.

    Ramp filtering uses the discrete Ram-Lak kernel. Each panel is normalized
    for display; intensity comparisons between panels are not quantitative.
    """
    size=29; bins=65; lo=-1.6; step=3.2/(bins-1)
    spots=[(-.36,-.25,.18,1.0),(.34,.32,.27,.85)]
    sinograms=[]; filtered=[]
    for a in range(n):
        theta=math.pi*a/n; c=math.cos(theta); s=math.sin(theta)
        line=[]
        for k in range(bins):
            v=lo+step*k
            line.append(sum(amp*sig*math.sqrt(2*math.pi)*math.exp(-.5*((v-x*c-y*s)/sig)**2) for x,y,sig,amp in spots))
        sinograms.append(line)
        filtered.append([sum(value*(.25 if k==j else -1/(math.pi**2*(k-j)**2) if (k-j)%2 else 0) for j,value in enumerate(line)) for k in range(bins)])
    true=[]; plain=[]; corrected=[]
    for j in range(size):
        for i in range(size):
            x=-1+2*i/(size-1); y=-1+2*j/(size-1)
            true.append(sum(amp*math.exp(-.5*((x-cx)**2+(y-cy)**2)/sig**2) for cx,cy,sig,amp in spots))
            v1=0;v2=0
            for a in range(n):
                theta=math.pi*a/n; u=(x*math.cos(theta)+y*math.sin(theta)-lo)/step;k=int(u);f=u-k
                if 0<=k<bins-1:
                    v1+=(1-f)*sinograms[a][k]+f*sinograms[a][k+1]
                    v2+=(1-f)*filtered[a][k]+f*filtered[a][k+1]
            plain.append(v1/n);corrected.append(v2/n)
    pieces=[]
    for z,(name,data) in enumerate(zip(['True','Plain','Filtered'],[true,plain,corrected])):
        peak=max(data);paths=['']*16
        for k,v in enumerate(data):
            shade=max(0,min(15,round(v/peak*15)));x=8+z*119+(k%size)*3.65;y=38+(k//size)*3.65
            paths[shade]+=f'M{x:.1f},{y:.1f}h3.8v3.8h-3.8Z'
        pieces.append(f'<text x="{60+119*z}" y="24" text-anchor="middle">{name}</text>')
        for shade,path in enumerate(paths):
            c=round(246-190*shade/15);pieces.append(f'<path d="{path}" fill="rgb({round(c*.83)},{c},{round(c*.91)})"/>')
    pieces.append(f'<text x="180" y="169" text-anchor="middle">{n} evenly spaced viewing angles</text>')
    return ''.join(pieces)


q(14,4,'Why plain backprojection stays blurry',
 r'''<p>You know the viewing directions of many particle projections. Adding each projection back along its beam directions gives a recognizable but blurry reconstruction. Why does adding more angles not completely remove that blur, and what does filtered backprojection change?</p>''',
 r'''<p><strong>Backprojection</strong> reverses the geometry of projection without knowing each depth contribution. Start with an empty density grid. For each pixel in a projection, add its measured value along the corresponding line through the grid. Repeat for many viewing directions.</p>
 <p>Where many projected features agree, their contributions reinforce, gradually revealing the original shape. With only a few angles, the reconstructed image also contains strong streaks along the backprojected directions.</p>'''+lab('backprojection',
 '<label>Number of known viewing angles <select name="views"><option>2</option><option selected>8</option><option>32</option></select></label>',
 'True density compared with plain and filtered backprojection from known angles',
 reconstruction_body(8),
 'Two-dimensional numerical example using exact projections. Panels are independently scaled for display; filtering can amplify noise in real data.',
 'At 8 angles, plain backprojection spreads signal; ramp-filtered projections give sharper boundaries.',185)+r'''
 <p>Even with many evenly spaced angles and ideal data, plain backprojection spreads each contribution along an entire line. Its limiting result remains a predictably blurred version of the true density. Better angular coverage reduces streak artifacts but does not remove this intrinsic blur.</p>
 <p><strong>Filtered backprojection</strong> first applies an appropriate high-pass filter to each projection, then backprojects. This corrects the imbalance that otherwise overemphasizes broad, low-frequency features. With sufficient known views and suitable ideal data, the reconstruction can closely recover the original density.</p>
 <p>The demonstration uses one-dimensional projections of a two-dimensional object to make the operation visible. Cryo-EM needs the corresponding reconstruction of a three-dimensional density from two-dimensional projections. The important extra obstacle is that the viewing directions are usually unknown, so this reconstruction step must be combined with orientation estimation.</p>''',
 'Transcript only',['18','19'],['backprojection','filtered backprojection','known angles','tomographic blur'],['l14-q02'])

q(14,5,'Estimating unknown viewing directions',
 r'''<p>You have thousands of particle images but do not know their viewing directions. You also have a rough three-dimensional density model. How can the model and images improve one another? Why is assigning uniformly random directions to the images insufficient?</p>''',
 r'''<p>A three-dimensional model predicts what its projection should look like from any chosen direction. This lets you compare an observed image with candidate projections and estimate the direction that best explains it, allowing for in-plane rotation and image translation as needed.</p>
 <p>Once approximate viewing directions are assigned, reconstruct an improved density from the observed projections. Then use that improved density to estimate directions again. Repeating these steps couples <strong>orientation estimation</strong> and <strong>density refinement</strong>.</p>'''+figure('Iterative projection matching and density reconstruction',
 '<rect x="20" y="15" width="320" height="35" rx="8" fill="#e3ece5"/><text x="180" y="38" text-anchor="middle">Current 3D density model</text><path d="M180 54V65" stroke="#6e8a7a" stroke-width="2"/><rect x="20" y="70" width="320" height="35" rx="8" fill="#e2e8f3"/><text x="180" y="93" text-anchor="middle">Compare predicted and observed views</text><path d="M180 109V120" stroke="#6e8a7a" stroke-width="2"/><rect x="20" y="125" width="320" height="35" rx="8" fill="#e3ece5"/><text x="180" y="148" text-anchor="middle">Reconstruct using estimated directions</text>',
 'Repeat: the newly reconstructed map becomes the current model for another round.',175)+r'''
 <p>Knowing that particles are broadly distributed across orientations does not tell you <em>which image belongs to which direction</em>. Random assignments generally put incompatible features in the same spatial locations and blur or distort the reconstruction. Preferred orientations can also make the real distribution uneven.</p>
 <p>Noise makes assignments uncertain. A weak, blurry image may fit several directions nearly equally well, so careful statistical methods avoid treating every uncertain match as established fact. The rough initial model must also contain enough useful structure to guide the process.</p>
 <p>Improving agreement during iteration is encouraging but does not guarantee correctness. The procedure can reinforce mistakes in its starting model or fit noise. Initialization, suitable physical or statistical assumptions, and independent validation are therefore part of the reconstruction problem, not optional cosmetic checks after it.</p>''',
 'Transcript only',['18','19'],['projection matching','unknown angles','iterative refinement','orientation uncertainty'],['l14-q04'])

q(14,6,'Starting without a known structure',
 r'''<p>Projection matching needs an approximate three-dimensional model, but you are studying a complex with no known structure. Does that make cryo-EM reconstruction impossible? Describe how a direct computational initialization differs from refining a good initial model.</p>''',
 r'''<p>There are two distinct stages: obtaining a useful <strong>initial density</strong> and refining it into a more accurate map. When a related structure or a prediction exists, it can supply the starting density. That is helpful, but it is not the only route.</p>
 <p>The lecture describes a direct computational approach that starts from a rough, nonsymmetric, random three-dimensional density. It repeatedly selects a small random subset of particle images and adjusts the density to make those observations more probable, considering the possible unknown viewing directions.</p>'''+figure('Random image batches guide a coarse initial density toward the measured data',
 '<path d="M23 95Q25 21 66 40Q100 14 128 65Q143 132 94 124Q48 145 23 95" fill="#bccbbf"/><text x="17" y="158">Rough starting map</text><path d="M145 76H190" stroke="#6d897c" stroke-width="3"/><rect x="210" y="28" width="38" height="38" fill="#dce4ed"/><rect x="255" y="28" width="38" height="38" fill="#dce4ed"/><rect x="210" y="75" width="38" height="38" fill="#dce4ed"/><rect x="255" y="75" width="38" height="38" fill="#dce4ed"/><text x="255" y="136" text-anchor="middle">Small image</text><text x="255" y="157" text-anchor="middle">batches</text>',
 'The arrows represent model adjustment from data, not physical molecular motion.',175)+r'''
 <p>Using small random batches makes this <strong>stochastic gradient descent</strong>: each batch gives an approximate direction for changing the model, and repeated batches gradually incorporate information from the entire data set. The goal is a reasonable coarse model, rather than a reliable high-resolution atomic structure immediately.</p>
 <p>A perfectly symmetric starting sphere would initially make many directions indistinguishable. A nonsymmetric starting shape provides a way to begin distinguishing them; its arbitrary details should be replaced by structure supported by the measurements.</p>
 <p>After initialization, projection matching and reconstruction can refine the map further. The problem remains difficult because both density and orientations are unknown, and the observations are noisy. Multiple useful views, appropriate statistical assumptions and validation are still required. Starting without a known molecular structure is possible; starting without informative experimental data is not.</p>''',
 'Transcript only',['18'],['ab initio density initialization','stochastic gradient descent','unknown structure','likelihood'],['l14-q05'])

q(14,7,'Can two maps agree because they share noise?',
 r'''<p>A researcher refines a cryo-EM map using all particle images, then uses that detailed map to produce two apparently agreeing reconstructions. Why is that weaker evidence than independently refining two halves of the data? What does Fourier shell correlation assess?</p>''',
 r'''<p>A reconstruction can fit noise as if it were molecular detail. Independent data provide a way to ask whether a feature is reproducible. The standard idea is to split particle images into two groups and reconstruct <strong>half-maps</strong> separately, keeping their high-resolution noise independent.</p>
 <p>True structural features should be supported by both halves. Random noise specific to one half should not reproduce in the other. If both maps inherit the same detailed noise from a model refined on all images, they can agree for the wrong reason.</p>'''+figure('Independent half maps agree on broad signal but differ in fine noise',
 '<path d="M20 121H338" stroke="#8a9b91"/>'+plot([(22+i*3.1,118-65*math.exp(-((i-48)/20)**2)-8*math.sin(i*1.6)) for i in range(101)],'#35775b')+plot([(22+i*3.1,118-65*math.exp(-((i-48)/20)**2)-8*math.sin(i*1.19+.7)) for i in range(101)],'#7760ab')+'<text x="17" y="23">Shared broad feature</text><text x="17" y="159">Independent small fluctuations</text>',
 'Illustration of the principle: reproducible signal and nonreproducible noise.',175)+r'''
 <p><strong>Fourier shell correlation</strong>, or FSC, compares the half-maps' Fourier coefficients within ranges of spatial frequency. Each frequency range forms a shell in three-dimensional Fourier space. Low frequencies describe broad shape; high frequencies describe finer detail.</p>
 <p>Strong agreement at a frequency supports reproducibility of detail at that scale. As frequency increases, agreement eventually deteriorates because noise dominates. That behavior is used to assess the resolution supported by the data, rather than simply trusting the voxel size or sharp appearance of a rendered map.</p>
 <p>Statistical constraints, such as a reasonable smoothness assumption, help prevent overfitting during reconstruction. Half-map comparison checks its consequences independently. A higher-resolution camera alone cannot guarantee a sharper valid reconstruction: particle variation, sample quality, orientation coverage and signal-to-noise also limit what can be recovered.</p>''',
 'Transcript only',['18'],['half-map validation','Fourier shell correlation','overfitting','resolution'],['l14-q05','l14-q06'])

q(14,8,'Different views or different conformations?',
 r'''<p>Some images of a protein complex look open and others look closed. Could this be explained only by different viewing angles? What happens if genuinely different conformations are forced into one reconstruction, and what information would separate reconstructions provide?</p>''',
 r'''<p>A change in the image can arise from changing the <strong>viewing direction</strong> of an unchanged structure or from changing the structure itself. These are different unknowns. One projection usually cannot determine which explanation is correct by itself.</p>
 <p>During rapid freezing, different copies can be trapped in different conformations. For example, a mobile domain might occupy open and closed positions. Treating every particle as an identical rigid object then violates the reconstruction model's assumption.</p>'''+figure('Combining open and closed particles blurs a moving domain',
 '<text x="15" y="24">Open</text><text x="134" y="24">Closed</text><text x="244" y="24">Mixed</text>'+''.join(f'<circle cx="{x}" cy="103" r="24" fill="#7da28d"/>' for x in [51,170,289])+ '<path d="M51 88L84 45" stroke="#35775b" stroke-width="12"/><circle cx="84" cy="45" r="15" fill="#b68e4a"/><path d="M170 88L178 62" stroke="#35775b" stroke-width="12"/><circle cx="178" cy="62" r="15" fill="#b68e4a"/><path d="M289 88L322 45M289 88L297 62" stroke="#35775b" stroke-width="12" opacity=".4"/><circle cx="322" cy="45" r="15" fill="#b68e4a" opacity=".4"/><circle cx="297" cy="62" r="15" fill="#b68e4a" opacity=".4"/><text x="12" y="159">One map blends the two domain positions.</text>',
 'Schematic conformational variation after alignment of the stable part.',175)+r'''
 <p>A single reconstructed average can smear the mobile region or suggest an intermediate shape that no individual particle adopts. More images do not remove this mismatch if the analysis continues forcing different conformations into one map.</p>
 <p>One approach classifies particles into several structural groups and reconstructs a density for each, while also estimating their orientations. Each group still needs enough informative views. The goal is to distinguish consistent internal shape differences from the image differences caused by ordinary rotation.</p>
 <p>Separate maps can reveal conformations that would be obscured in one average. They are snapshots of a population, however, not a time-ordered movie. Seeing an open and a closed state does not establish how quickly the complex moves between them or the precise transition pathway. Those are different questions from identifying the available structures.</p>''',
 'Transcript only',['18'],['conformational heterogeneity','3D classification','orientation versus conformation','snapshot versus dynamics'],['l14-q05','l14-q07'])

q(14,9,'A density map is not yet an atomic structure',
 r'''<p>A cryo-EM reconstruction clearly shows several helices but not every side chain. Why is an additional model-building step needed? Explain how fitting a predicted protein structure to the map can help, and why a good fit must also preserve plausible molecular geometry.</p>''',
 r'''<p>A <strong>density map</strong> assigns a value to locations in space. It shows where the particle's scattering material is concentrated. An <strong>atomic model</strong> identifies individual atoms, their coordinates, which residues they belong to and how those residues connect.</p>
 <p>The map does not automatically say which helix corresponds to which sequence region, or which side chain occupies a feature. At limited resolution, multiple atomic arrangements may explain similar density. Building a model therefore requires chemical knowledge and often sequence or structural information.</p>'''+figure('A backbone model is fitted within a density envelope',
 '<path d="M22 96Q43 8 99 40Q149 119 196 60Q262 -2 340 78L328 115Q259 48 211 110Q153 163 89 83Q55 48 40 122Z" fill="#dcebdc" stroke="#91b296"/><path d="M32 109Q56 30 92 61Q151 143 204 84Q267 28 333 97" fill="none" stroke="#6b64aa" stroke-width="4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#6b64aa"/>' for x,y in [(33,104),(58,63),(92,62),(123,96),(161,111),(203,84),(243,59),(284,63),(330,95)])+'<text x="13" y="167">Map envelope + backbone model</text>',
 'The map constrains the fit; chain connectivity and molecular geometry constrain the model.',185)+r'''
 <p><strong>Molecular dynamics flexible fitting</strong> starts with a reasonable molecular model and adds a term that rewards agreement with the cryo-EM density to a molecular mechanics energy function. The added force encourages atoms to move into the measured density, while the ordinary force field discourages unreasonable bonds and clashes.</p>
 <p>This is a data-guided fitting procedure, not an ordinary simulation predicting unforced biological motion. It can be particularly useful when an approximate structure is known but the experimental map does not resolve every atomic detail.</p>
 <p>Regardless of how the initial model is built, final <strong>real-space refinement</strong> balances agreement with the density map and plausible molecular geometry. Here the comparison is directly in spatial density, whereas crystallographic refinement typically compares predicted and measured diffraction information. A neat atomic drawing should be interpreted at the level of detail actually supported by the map.</p>''',
 '17; transcript continuation',['18'],['density versus atomic model','flexible fitting','real-space refinement','model uncertainty'],['l14-q07','l13-q06'])

q(14,10,'Identifying an unknown protein inside a complex',
 r'''<p>You reconstruct a native complex but do not know one protein's sequence. How could a method such as ModelAngelo use the density to help identify it? Why is searching an organism's possible protein sequences more informative than assigning each residue independently?</p>''',
 r'''<p>Cryo-EM can reconstruct a density map without first knowing every molecular identity in the sample. <strong>Model building</strong> must then explain both where residues are and which residues they are. At typical resolution, local density often supports several possible amino acid identities rather than one certain answer.</p>
 <p>The lecture's <strong>ModelAngelo</strong> example begins by predicting approximate residue positions from the map. Further learned processing refines their positions and orientations and estimates probabilities for amino acid identities from the surrounding density and molecular context.</p>'''+table(['Evidence','What it contributes'],[
 ['Local density shape','Possible residue positions and identities'],['Neighboring residues','Plausible chain geometry and connectivity'],['Candidate sequences','Compatible ordered identities along a chain']],
 'Combining weak local clues across a chain can make the assignment much stronger.')+r'''
 <p>If a sequence is known, sequence information can help those predictions and the final chain assignment. If it is unknown, the method first obtains identity clues without supplying that sequence, then searches plausible protein sequences from the organism's <strong>proteome</strong>: the set of proteins it can encode.</p>
 <p>A candidate sequence that matches many consecutive uncertain residue assignments is stronger evidence than choosing the locally most likely amino acid at each position. The sequence constrains their order and combination, turning several individually ambiguous observations into a more coherent identification.</p>
 <p>Automation does not eliminate the map's information limits. Poor resolution may leave identities uncertain, and template-based alternatives can bias a fitted structure toward their starting prediction. Final model refinement and inspection must still check density agreement, chemistry and unsupported detail. Identifying a plausible protein and determining every atomic coordinate precisely are distinct achievements.</p>''',
 'Transcript only',['18'],['ModelAngelo','protein identification','residue probabilities','sequence assignment'],['l14-q09','l10-q08'])
