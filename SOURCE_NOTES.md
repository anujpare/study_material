# PETS source notes and corrections

Chapter 3 is based on **lecture9-10-11-12_snarks.pdf** (12 pages). Its exercises and the standalone HW3 deck use **hw3_sol.pdf**, Exercise Sheet 3 version 1.1 (5 pages). Document instructions such as “write at most one sentence” describe the assignment's submission format; they do not override the requested step-by-step teaching format.

The site numbers its chapters 1: Commitment, 2: Zero Knowledge, 3: SNARKs, 4: PIR. Existing Commitment and Zero Knowledge URLs and lesson IDs remain valid. The labels do not renumber the original course lectures.

## Coverage and placement

The new chapter contains 36 teaching cards and all 12 HW3 subquestions: 48 cards total. HW3 contains the same 12 questions and solutions, ordered by assignment number. Both views are generated from one exercise source. `scripts/snarks-audit.json` maps every chapter card to source pages and prerequisite IDs.

| Lecture pages | Chapter material |
| --- | --- |
| 1 | Succinctness, input-reading cost, SNARG versus SNARK |
| 2–3 | PCP/IOP interfaces, commitments, PCP argument and communication |
| 4 | Polynomial encoding and the Fibonacci example |
| 5 | Root bound, random equality testing, Schwartz–Zippel |
| 6 | Vanishing polynomials, quotient tests, seven-query recurrence check |
| 7–8 | Polynomial commitments, compilation, arithmetic circuit relations |
| 9 | Execution trace, interpolation domain and four obligations |
| 10 | Public inputs, gate selectors and efficient vanishing evaluation |
| 11–12 | Wire consistency, setup/preprocessing and the construction's scope |

| HW3 | Placed after |
| --- | --- |
| 1(a) | Soundness and knowledge error are distinguished |
| 1(b) | Plain, CRS and random-oracle models are introduced |
| 2(a), 2(b), 1(d) | Schnorr, Fiat–Shamir and privacy strengths |
| 2(d) | Transferable proofs versus simulated recordings |
| 2(c), 3(a) | Counting possible challenges and attempts |
| 3(b) | Parallel repetition and special soundness |
| 4(a) | PCP authentication, logical checks and communication count |
| 4(b) | Deriving PCP randomness with Fiat–Shamir |
| 1(c) | Finite-field arithmetic and the proof of the root bound |

Linear-query IOPs on lecture page 3 are also introduced in the two-routes card: a weighted inner product connects vector queries to polynomial evaluation from coefficients. The route diagram then follows bit-query PCPs and polynomial-evaluation IOPs as the two constructions developed in detail.

## Mathematical and model clarifications

1. **Fibonacci indexing (lecture pp. 4, 6).** The printed value 354224848179261915075 is F₁₀₀ for F₀ = 0, F₁ = 1. Starting 1,1 instead gives 573147844013817084101 at index 100. The deck consistently uses 0,1. Field identities do not establish unrestricted integer claims; the worked recurrence uses a prime greater than its largest value.
2. **Root bound (lecture p. 5; HW3 1(c)).** The relevant theorem is the degree bound on roots of a nonzero polynomial over a field. It is not the usual fundamental theorem of algebra. Z₆ is not a field; 2X² + 4X has roots 0,1,3,4 there.
3. **Plain versus standard model (HW3 1(b)).** No random oracle does not imply no setup. Plain-model NIZKs for all NP languages would imply NP ⊆ BPP under the usual efficient-simulation guarantees. CRS-based NIZKs in the standard model are possible under suitable assumptions. The assignment's “likely false” answer uses the plain-model interpretation.
4. **Schnorr guessing (HW3 2(c)).** The Q/q explanation is for the stated strategy with u,z fixed before a fresh challenge query and h ≠ 1. Count a final unqueried candidate as an additional test if allowed. This informal argument is not a full extraction theorem against arbitrary provers.
5. **Small challenges (HW3 3(a)).** Error 1/2 is interpreted as attainable cheating success, as in the supplied solution. An upper bound alone would not establish an attack.
6. **Parallel soundness (HW3 3(b)).** Do not justify malicious-prover soundness by saying honest copies use independent randomness. For fixed first messages on a false statement, special soundness permits at most one accepting challenge per binary coordinate; count accepting vectors. Independent honest simulations establish HVZK separately.
7. **PCP verification (HW3 4(a)).** The supplied solution omits the PCP local predicate from its final verification step. Checking Merkle openings alone accepts arbitrary honestly committed strings. The deck explicitly requires both authenticated bits and accepted PCP predicates. Add the computational binding failure term to the soundness error.
8. **Communication versus time (HW3 4).** The supplied PCP theorem gives an efficient verifier and constant query count. The O(λ² log n) communication calculation does not alone prove the lecture's stronger input-linear-plus-polylogarithmic verification time.
9. **Roots of unity and degree (lecture p. 9).** Require a primitive root of order N, not merely ωᴺ = 1. N distinct slots determine a unique interpolant of degree less than N. N denotes domain size, separately from later degree bounds on constraint products.
10. **Circuit example (lecture pp. 8–9).** The three-gate example outputs 56, whereas normalized circuit satisfaction is C(x,w) = 0. The deck labels it a computation fragment with public target 56 and explains the final subtraction needed to normalize the relation.
11. **All wire aliases (lecture pp. 9–11).** The private-input slot and its gate occurrence also require a copy constraint. The displayed permutation includes every trace position, with the final-output position fixed.
12. **Fast evaluation (lecture pp. 6, 10–11).** ZΩ = Xᴺ − 1 applies to the full domain of N roots. Arbitrary input/gate subsets require their own formulas or authenticated preprocessing. Precomputing coefficients alone does not make evaluating a large polynomial sublinear.
13. **Compiler scope (lecture pp. 7–11).** Evaluation binding alone is not a full bounded-degree oracle-emulation theorem. The selected PCS and compiler must justify degree-consistent evaluations. Three messages alone do not establish Sigma properties. The notes outline, rather than derive, the full PLONK permutation protocol, zero-knowledge blinding and knowledge extraction; the deck states this scope explicitly.

## Earlier-deck second pass

The earlier pass below retained 189 original card records. It has now been superseded by the undergraduate rebuild described in TEACHING_REVIEW.md: repeated cards and elementary primers are removed, with old IDs retained as bookmark aliases. These previous mathematical corrections remain in force:

- Replace envelope, puzzle and city/road framing in prerequisite material with commitments, encryption randomness, proposed keys and graph structure.
- Make the ciphertext-versus-plaintext distinction with two randomized encryptions of the same message in the HW1 solution.
- Prevent “inverse polynomial” from accidentally triggering a modular-inverse glossary before modular arithmetic has been taught.
- Remove first-use glossary entries where the card's main explanation already supplies the full definition, rather than saying it twice.
- Make the simulator/hidden-bit practice question hold the public statement fixed with two valid witnesses and a balanced chosen bit. Its 1/2 baseline otherwise need not follow merely from simulation.
- Explain parallel HVZK using exact distributions only for perfect HVZK; computational HVZK uses a sequence of indistinguishable replacements.
- Remove overlapping parallel-simulation explanations and explain sequential soundness through conditional bounds.
- Distinguish plain-model limitations from CRS-based standard-model NIZKs before Chapter 3 uses that distinction.

The executable audit verifies stable links, prerequisite order and source coverage. Browser checks verify navigation, displayed math, interactions and the two font sizes. These checks complement mathematical review; they cannot prove that an explanation is sufficient for every learner.

## Chapter 4: PIR and the HW4 midterm bridge

Sources are **lecture13-14_pir.pdf** (8 pages, lecture header FS2026) and **hw4_sol.pdf** (5 pages, Exercise Sheet 4 version 1, header FS2025). The differing course-year headers are retained as source facts; they are not used to infer an exam syllabus beyond the supplied material.

Chapter 4 contains **27 teaching cards and 17 assigned subquestions**: all 15 HW4 questions, plus HW3 1(a) and 1(c). The first part develops PIR; the second is explicitly labelled as a midterm bridge back to polynomial proofs and commitments, since ten HW4 questions concern those earlier topics. HW4 is a separate 15-card deck in assignment order. Both decks use the same HW4 source, and the two HW3 reviews reuse the existing canonical question and solution. `scripts/pir-audit.json` records card order, prerequisites and source pages.

| Source | Teaching path and exercise placement |
| --- | --- |
| PIR pp. 1–3 | Goal, indexed retrieval, correctness/privacy distinction, cost model |
| PIR pp. 3–5 | Private selectors, secret shares, flat and matrix protocols, correctness, privacy, communication balance → HW4 1(c) |
| PIR pp. 5–6 | Randomized encryption, LHE operations, encrypted matrix selector → HW4 1(b) |
| PIR pp. 6–7 | Recursive selection, ciphertext encodings, expansion, limits of direct two-server reuse |
| HW4 pp. 4–5 | Binary addresses and Boolean gates → 4(a); FHE lookup → 4(b); gate noise and powers → 4(c) |
| PIR pp. 7–8 | Server work, batching, offline/online preprocessing and scope of cited results |
| HW3 1(c); HW4 pp. 1–3 | Field/root-bound review → HW3 1(c); coefficient shifts → HW4 2(a); coefficient split → 2(b); product coefficient → 2(c) |
| HW3 1(a); HW4 p. 1 | Proof guarantees and oracle models → HW3 1(a), HW4 1(a); succinct verifier cost → HW4 1(d) |
| HW4 pp. 3–4 | Groups and encoded setup powers → 3(a–b); quotient/remainder → 3(c); product-check interface → 3(d–e) |

### Clarifications needed for a sound beginner derivation

1. **Malicious servers versus correctness.** Non-collusion protects query privacy in the displayed two-server protocol; it does not stop a malicious server from returning a wrong answer. Correctness uses honest answering. Ordinary PIR also does not guarantee database privacy from the client, anonymity, or concealment of timing.
2. **Reconstruction keeps client state.** The matrix client retains its row index; the encrypted client retains its secret key. The terse algorithm signatures should not imply that this information is unnecessary.
3. **Dimensions and cost units.** For an R×C matrix, two-server communication is exactly 2C+2R bits for the basic scheme. Nonsquare databases can be padded. Single-server communication counts ciphertexts first, then multiplies by their lengths; O(λ√n) uses the lecture's ciphertext-size simplification. Setup/evaluation material must be accounted for separately when reused.
4. **Homomorphism is a decryption relation.** The lecture's Enc(m₁)+Enc(m₂)=Enc(m₁+m₂) shorthand does not promise byte-for-byte equality to a fresh randomized encryption. Distinguish encrypted addition, multiplication by a known scalar, and multiplication of hidden plaintexts.
5. **Recursive PIR.** Intermediate ciphertext encodings become plaintext data for the outer selection, possibly in suitable blocks. This does not grant LHE arbitrary multiplication of hidden plaintexts. Counting O(n^(1/3)) objects alone omits their lengths; the cited polylogarithmic construction needs a suitable low-expansion scheme and recursive encoding. The expansion chart is an illustrative size model, not an implementation benchmark.
6. **Two-server recursion.** The naive recursion loses the replicated-database precondition because the intermediate answers are different shares. This is not a general impossibility result for all recursive or more efficient multi-server PIR.
7. **Online-work intuition.** The raw-database scan argument does not rule out preprocessing models. Batching and preprocessing results cited in the notes are separate constructions with their own assumptions; they are not performance guarantees for the simple examples on these cards.
8. **HW4 1(d).** P = NP supplies a polynomial-time decider and hence an empty proof, but does not by itself supply the lecture's nearly linear-plus-polylogarithmic verification bound. The supplied solution's “unlikely” is not an unconditional impossibility theorem. The deck states the intended negative inference and distinguishes a definition requiring only short communication.
9. **HW4 2(a–c).** Fix polynomials before the relevant random challenge, and enforce all degree bounds. At coefficient endpoints, an empty side is the zero polynomial. In 2(c), use z consistently for the claimed inner product; the sheet switches to “a” once. The 4d/|F| union bound is conservative, and probabilities are capped at 1.
10. **HW4 3(b).** For d≥1, an unbounded attacker can recover α and produce f′=f+t(X−α). For d=0, constants have an injective encoding. Computational binding needs the appropriate PCS hardness assumptions: the existence of collisions, unknown α, or a bare assertion of small collision-finding probability is not a security proof. No hiding claim is implied.
11. **HW4 3(d).** The stated VerifProd interface restricts exponents to nonzero field values, but legitimate openings can have zero exponents. Handle identity-element cases before calling the nonzero interface. The setup α precedes the adversary's choices and is exposed through encoded powers; a fresh-challenge root-bound proof cannot simply be applied to it. Negligible evaluation-binding error needs the intended PCS theorem and assumptions.
12. **HW4 3(e).** c/g^y′ is a group element g^x, not the exponent x. Apply the assumed exponent-division algorithm to that element without taking a discrete logarithm. Division requires z≠α. A forged group element need not represent a genuine quotient polynomial to satisfy the verifier under this extra capability.
13. **HW4 4(a–b).** Use m for the equality-string length and n for database size. Encode record i by i−1 in ℓ=ceil(log₂ n) bits, avoiding the off-by-one problem when n is a power of two. The secret-key construction supplies encrypted constants; compactness and correct evaluation for the circuit are required. One response ciphertext does not mean one server operation.
14. **HW4 4(c).** The exact stated-circuit noise is 2n·8^ceil(log₂ n); it is 2n⁴ when n is a power of two. The result uses the full equality circuit with encrypted constants and the sheet's stipulated gate rules. Other optimizations or schemes need a separate calculation; no decryption threshold is specified.

## Undergraduate rebuild: formal coverage and source limits

The current pass replaces automatic elementary primers and first-use glossary injection with deliberate explanations. Chapter 1 retains the formal definitions of NP, PPT, negligible functions, computational/statistical indistinguishability, hiding, binding, discrete-logarithm hardness, PRF security, DDH and position binding. Chapter 2 retains completeness/soundness, BPP/IP/PSPACE, the simulator quantifier order, proof-versus-argument distinctions, knowledge error, Sigma properties and the plain/CRS/random-oracle distinctions. Repeated accounts of these concepts are merged; no assigned homework question is removed.

Chapter 3 now displays the lecture’s short-proof and fast-verifier requirements, the PCP quantifiers and the full PCS correctness/evaluation-binding games. It separates formal polynomials from evaluation functions over a finite field. Chapter 4 states privacy by comparing server views and incorporates the one-hot/inner-product setup into secret sharing instead of teaching bits or vectors on a separate card.

The source PDFs available for this pass are lectures 9–12, lectures 13–14, HW3 and HW4. Chapter 1/2 and HW1/2 were reviewed against the repository’s existing lecture/exercise transcription; their original PDFs were not available in the workspace. Retention of those transcribed definitions is checked, but this is not a claim of a fresh page-by-page comparison against unavailable PDFs.

The definition of computational indistinguishability uses the absolute difference of output-1 probabilities. In a balanced hidden-world guessing experiment, success above 1/2 is half that gap; the text states the convention explicitly. In the random-oracle hiding proof, each candidate-message experiment is compared with an independent commitment experiment, and a triangle inequality permits the factor of two. The collision calculation includes unqueried final opening inputs. Pedersen’s reduction handles the identity DLP challenge directly before using a nonidentity h as a generator.

## Secure MPC learning lab: lectures 17–19 and HW6

The revised chapter uses all 11 pages of **lecture17-18-19_mpc.pdf** (FS2026) and the 6-page **hw6_sol.pdf** (FS2025, version 1). The previous build recorded a review of a 17-page handwritten supplement; that file was not available for fresh inspection during this rewrite, so the new source map does not claim a new review. The 8 supplied pages of the **HS2025 Endterm (Solution)** concern differential privacy, not MPC. No MPC exercise is attributed to that exam.

The 40-card source map, prerequisite order and citations are generated from `scripts/mpc_rewrite.py` into `docs/mpc-workbench/source-map.json`. The source page maps the eight boxed lecture items and the HW6 BLS definition. All 16 HW6 subquestions remain in the separate assignment reader. Old lesson and homework bookmarks from the former 48-card route resolve to related explanations in the new course.

The teaching proves additive privacy by counting full coalition views, then treats the messages opened during Beaver evaluation. The full constructive simulation uses an explicit proof-friendly addition to the lecture: add an independent sharing of zero before opening the final output. This preserves the answer and makes the honest final broadcasts uniform subject to their sum, allowing the simulator to generate them from the supplied result. The source page identifies this extra release step. The dealer is isolated from online openings; public corrections are added once; ideal preprocessing is distinguished from its cryptographic implementation. Communication counts distinguish field elements, broadcasts, point-to-point delivery and rounds.

HW6 requires several qualifications. Commit/open does not by itself establish a non-malleable independent-input channel or prevent abort. MAC check shares individually need not be zero; their sum is checked, with correctly randomized authenticated shares and fixed-before-reveal scheduling. A blind nonzero-offset forgery can succeed with probability 1/p, so successful acceptance does not logically imply key knowledge. Product-tag algebra is not a complete malicious-MPC proof. Square preprocessing halves opening payload without necessarily halving rounds. Polynomial preprocessing handles the public constant and degree-zero cases.

Shamir sharing at positions 1,...,n needs p>n, and polynomial degree bounds are “at most.” The privacy proof counts the full coalition view, not merely failure to reconstruct. Ordinary Shamir shares are not authenticated. Published key/signature encodings require cryptographic assumptions beyond scalar-share privacy. The symbolic order-17 group experiments explicitly use nonidentity bases when they claim distinct encoded values or a rejected signature share. The source modules retain the full set of clarifications beside their corresponding teaching records.

## Differential Privacy: lectures 23–25

The 40-card deck freshly checks the **11-page typed lecture23-24-25_dp.pdf** as its primary syllabus. The earlier version recorded review of a 4-page Carol handwritten supplement and an 18-page live-lecture supplement; those files were not present for fresh inspection in this rewrite. Exam applications come from the actual **HS2025 Endterm (Solution)**, especially Q1 and Q2(a,c), with relevant HW7–HW8 solutions. No separate practice exam is assumed. The site publishes original teaching and diagrams, not copies of these source PDFs.

Coverage is **pure DP only**. Approximate DP, advanced composition, DP-SGD and later membership-inference material belong to separate lecture blocks. All **11 boxed items** are mapped to cards: five definitions, four numbered theorems, the informal privacy promise and the Laplace tail statement. The canonical mapping and correction records live in `scripts/dp_rewrite.py`; the build writes `docs/differential-privacy/source-map.json` and `sources.html`. Named concentration results are stated with their hypotheses before application; the deck does not pretend to derive an unexplained probability bound.

### Corrections and assumptions retained in the teaching

- **Adjacency and personal inference.** The course replaces one row, so count-histogram sensitivity is 2. DP limits that record's influence on released evidence; the source's informal claim that it prevents all personal inference is too strong. Population correlations and prior knowledge can still support inference.
- **Uncertainty about other rows.** The revised Mira example specifies all possible count/bit cases and their joint probabilities before conditioning on an observed total. The result is a computed posterior, not an unexplained assertion that uncertainty permits inference. Prior uncertainty over datasets is explicitly separated from the probability over mechanism randomness for each fixed dataset in the DP definition.
- **Post-processing and composition.** Retain the missing factor \(e^\varepsilon\) in the typed post-processing proof's final equality. Adaptive composition needs a DP guarantee for each fixed earlier transcript; marginal guarantees with arbitrary shared randomness do not suffice.
- **Probability rates.** The typed \(2/\sqrt n\) failure probability decreases polynomially, not exponentially. The handwritten \(1/n\) probability is not negligible in the cryptographic sense.
- **Randomized response.** Its concentration bound holds for every fixed database and does not require the typed notes' all-zero worst-case assumption.
- **Laplace variance.** The variance is \(2b^2\); a handwritten substitution drops the factor 2.
- **Histogram reuse.** Unbiasedness and fixed-query accuracy assume the selected subsets are fixed independently of the realized noise. Post-processing privacy also holds when later queries are chosen adaptively. Standard deviation alone is not a high-probability bound.
- **Uniform Laplace-sum concentration.** The extra probability tool is Lemma 3 of Chaudhuri and Vinterbo (2013), [*A Stability-based Validation Procedure for Differentially Private Machine Learning*](https://proceedings.neurips.cc/paper_files/paper/2013/file/e6d8545daa42d5ced125a4bf747b3688-Paper.pdf), PDF p. 16. For \(m\ge2\) independent \(U_i\sim\operatorname{Lap}(0,1)\), it gives the upper-tail bound \(4e^{-s/\sqrt m}\). Scaling \(Z_i=bU_i\) and adding the symmetric lower-tail bound gives \(\Pr[|\sum_i Z_i|\ge t]\le8e^{-t/(b\sqrt m)}\). The one-term case uses the ordinary Laplace tail, and an empty sum has zero error. This explicit uniform bound supports endterm Q2(c.3–4) without relying on an unspecified threshold-dependent constant.
- **Interactive evidence.** The six experiments calculate exact quantities for their illustrated mechanisms. These calculations are not empirical proofs of DP; the guarantee must cover every neighboring input pair and output event.

## Approximate DP: lectures 26–28

The 40-card `/approximate-dp/` deck consolidates both previous routes and uses the **10-page typed lecture26-27-28_approx-dp.pdf**, supported by transcripts **18.txt** and **19.txt** through the Gaussian discussion. No separate approximate-DP handwritten supplement was available. HW8 Q2(a–b) supplies the original half-release random-record mechanism and the additive-privacy accuracy lower bound. The actual **HS2025 Endterm (Solution)** supplies Q1(c), Q2(b) and Q2(d): Gaussian privacy loss, StableHistogram and private super-stable learning. Q2(c.2) is referenced only to distinguish the unthresholded histogram's unbiasedness.

All **13 boxed items** are mapped: seven definitions, five numbered theorems and the Gaussian tail bound. The route covers approximate DP and basic composition, privacy loss, Euclidean sensitivity, Gaussian calibration and accuracy, advanced composition, and exponential selection with privacy and utility. The exponential mechanism's guarantee is pure DP despite its placement in this lecture block. Detailed lower-bound arguments, private multiplicative weights, full advanced-composition proofs and later DP-SGD are outside this compact route. The site publishes original teaching and six labs, without source PDFs.

`scripts/approx_dp_rewrite.py` is canonical. Its coverage and `SOURCE_ISSUES` records generate `docs/approximate-dp/source-map.json` and `sources.html`. The former math route redirects with preserved bookmark aliases. The principal corrections are:

- **Events and privacy loss.** The p. 1 impossible-output example excludes \(D'\), correcting the reversed source sentence. Approximate DP compares event probabilities. The lecture's indexed privacy-loss function is introduced before the fixed-pair abbreviation \(\ell(y)\) and random evaluation \(L=\ell(Y)\). The tail criterion is sufficient, not equivalent to the definition; \(\delta\) does not label individual runs as failures. Continuous outputs require densities.
- **Gaussian calibration.** Retain the nonzero privacy-loss mean and the classic theorem's range \(0<\varepsilon\le1\), \(0<\delta<1\). The source's informal calculation does not prove its exact \(1.25\) constant. Normalized-query sensitivities are upper bounds, and Gaussian standard deviation has a square-root logarithmic dependence on \(1/\delta\), unlike variance.
- **Composition and selection.** Use the source's per-release \(\varepsilon,\delta\); retain the advanced-composition denominator \(e^{\varepsilon}+1\) and the conditions needed for square-root scaling. The exponential mechanism uses a fixed output space and base measure, a finite positive normalizer, and the factor \(2\Delta\) omitted in one source sentence. Its accuracy failure probability is called \(\beta\), explicitly mapped to the source utility theorem's \(\delta\) and distinguished from approximate privacy's additive allowance.
- **Stable histograms.** The exact singleton-survival probability is \(\delta/4\), within the solution's looser \(\delta/2\) bound. Correct the mixed noise/threshold units using \(e^{-r/b}\). Thresholding generally introduces bias; Q2(c.2)'s unbiasedness result concerns a different, unthresholded mechanism.
- **Stable learning.** Use a fixed partition and retain the source's \(n=tm\) original records, distinguishing them from the \(t\) hypothesis labels. Apply the histogram theorem at input size \(t\). Bound all competing labels collectively, and retain the actual privacy-parameter dependence when choosing enough blocks to preserve the winning gap.

## Data Anonymization: lectures 20–22

The 40-card `/data-anonymization/` chapter uses all **12 pages of lecture20-21-22_anon.pdf**, together with **HW7 Q1–Q3** and the relevant portions of transcripts **14.txt, 15.txt and 16.txt**. Transcript 14 begins with MPC before moving to anonymization; transcript 16 moves from reconstruction to randomized response. These transcripts establish live emphasis. No separate handwritten anonymization supplement was available for fresh review.

All four formal lecture boxes are mapped: **Definition 1, \(k\)-anonymity; Definition 2, blatant non-privacy; Theorem 1, all-subsets reconstruction; and Theorem 2, the linear-query reconstruction threshold.** The source module is `scripts/anonymization.py`. Its card citations, prerequisite order and formal coverage generate `docs/data-anonymization/source-map.json` and `sources.html`.

The chapter follows the released information through linking, attribute disclosure, overlapping aggregate constraints and noisy reconstruction. Its finite examples specify the observer's knowledge before drawing an inference. The reconstruction proofs retain the normalization by the original dataset size throughout.

### Mathematical corrections and proof scope

- **Identification requires a valid match.** A unique row match identifies the target only under the stated presence and attribute assumptions. \(k\)-anonymity counts rows matching all specified quasi-identifiers; it gives neither equal posterior weights nor an unconditional \(1/k\) identity probability. The homogeneity, background-knowledge and composition examples exhibit their actual deductions.
- **Algorithm-dependent leakage is explicit.** The downcoding example states that the released interval is the smallest interval containing two original ages. That choice reveals its endpoints. This inference is not asserted for an algorithm that releases a fixed, coarser range.
- **Distinct-coordinate sampling.** In HW7 Q2(a), if two profiles agree on \(a\) of \(m\) coordinates, observing \(k\) distinct uniformly sampled coordinates gives collision probability \(\binom ak/\binom mk\). The power \((a/m)^k\) is an upper bound here, rather than an equality. Each successive matching draw cannot increase the matching fraction. For disagreement fraction \(\alpha\), substitute \(a/m=1-\alpha\). The sample threshold retains the reversed inequality after division by a negative logarithm and the requirement that a feasible integer \(k\le m\) exists. The sample-count symbol now agrees with the homework, with its distinct local role explained.
- **Approximate and exact matching are separate questions.** Q2(b) requires a sufficiently similar row; the proof excludes all far surviving candidates and permits any remaining match. Q2(c) adds the sparse-database condition and uniform target selection. The resulting exact-recovery success bound \(1-\alpha-\beta\) uses the union bound, without assuming independent failures.
- **Homework output and inference claims.** HW7 Q1(b) asks whether secure computation can hide the identity explicitly requested by the minimum-salary task. Diagnosis-count subtraction is a separate teaching example. The first-bit disclosure counterexample belongs to Q1(d). Its two-database argument uses a combined mistake count of at least \(n-1\); mistakes at the shared first position can make it larger.
- **Query units and arbitrary error.** A subset answer is its count divided by \(n\), not by the selected group's size. The promise is an absolute error at most \(E\). Errors need not be independent, centered or random. Two databases consistent with the same replies have answer differences at most \(2E\); selecting upward and downward mistakes separately proves the \(4En\) bound.
- **Numerical and asymptotic statements differ.** At \(E=1/401\), the theorem permits at most \(4/401\) wrong bits as a fraction of the database. It guarantees at least \(397/401\), approximately \(99.0025\%\), correct. A constant fraction does not by itself satisfy the \(o(n)\)-mistake definition.
- **Random queries require a simultaneous argument.** A shifted binomial sum describes a fixed candidate's answer difference. The named binomial maximum-mass bound controls the small tolerance interval. Independence across queries and a union bound over all binary candidates then establish that no far candidate survives. A standard deviation calculation alone would not justify that conclusion. The finite binary search can take exponential time.
- **Original query count.** [Dinur and Nissim (2003), Theorem 3](https://systems.cs.columbia.edu/private-systems-class/papers/DinurNissim2003Revealing.pdf), PDF p. 4, uses \(n(\log n)^2\) random queries and a fractional linear program followed by rounding. The lecture's exact-\(n\) statement and brief LP sketch must not be conflated with that efficient proof. A union bound over binary candidates is not a proof over all fractional feasible points.
- **A fully derived efficient example.** The Hadamard construction is an original teaching addition. Its orthogonality, implementation with legal zero-or-one queries, inversion, error propagation and rounding are derived on the cards. Reusing the total converts signed-query errors to at most \(3E\). For power-of-two sizes it uses \(n\) queries; padding uses fewer than \(2n\), with normalization still by the original \(n\). The resulting bound is \(36n^2E^2\) wrong bits, which is \(o(n)\) when \(E=o(1/\sqrt n)\).
- **HW7 normalization issue.** Q3(a) defines each row of \(\mathbf A\) using the predicate's values divided by \(n\). Calling the raw selection matrix \(\mathbf B\) in our explanatory notation gives \(\mathbf A=\mathbf B/n\), so the smallest singular value scales by \(1/n\) too. The Q3(d) solution does not retain this factor and cannot establish its written conclusion by that calculation. Its random-matrix premise also requires more qualification than the solution supplies. The rewrite teaches matrix multiplication, transposition, identity matrices, Euclidean length and orthogonality before the supplied SVD theorem. It explicitly drops the earlier coordinate constraint when introducing unconstrained least squares, derives the pseudoinverse estimator, proves optimality by minimizing the transformed squared residual, and proves the full Q3(b,c) error bound. It then identifies why Q3(d)'s normalization cannot be dropped and supplies the fully derived Hadamard construction.
- **Rounding and negative examples.** Each wrong thresholded bit contributes at least \(1/4\) to the squared reconstruction error, including the specified tie rule. The large-noise example explicitly switches to unnormalized singleton counts before listing its disjoint output supports. Revealing only one bit shows that avoiding near-total reconstruction does not imply protection of every person.

The five interactive examples vary released age precision, observed profile positions, aggregate-compatible ages, candidate disagreements and query-error patterns. The profile control uses a chosen prefix, not random coordinates. The disagreement control tests the existence of a common bounded-error transcript, not compatibility with every transcript. The reconstruction control performs the displayed deterministic arithmetic; it does not estimate an attack success probability from random trials.

## Private Learning: lectures 29–30

The 40-card `/private-learning/` chapter uses all **8 pages of lecture29-30_dpsgd.pdf**, with the Gaussian and adaptive-composition statements from **lecture26-27-28_approx-dp.pdf**. The supplied transcripts 12–19 do not reach private learning, so no fresh live-lecture emphasis is attributed to them for this chapter.

Seven formal learning items are mapped: population risk, empirical risk, ERM and generalization gap; **Algorithm 1, private projected gradient descent**; **Algorithm 2, DP-SGD**; and **Lemma 1, amplification by subsampling**. This is four central objective equations, two algorithms and one boxed lemma, not seven boxed theorems. The canonical module is `scripts/private_learning.py`; generated coverage lives in `docs/private-learning/source-map.json` and `sources.html`.

A constant-prediction squared-loss example supplies the running calculations. Its sample is \((0,0,1)\); the explicitly separate toy population has equal probabilities of labels zero and one. The chapter derives the sample optimum before introducing derivatives, then connects individual gradients, clipping, sensitivity, noise and conditional composition. Gaussian and composition theorems are stated with their conditions and applied; the chapter does not claim to rederive their complete general proofs.

### Mathematical corrections and mechanism assumptions

- **Learning definitions remain distinct.** Population risk averages over fresh examples, while empirical risk averages the observed sample. ERM minimizes the latter. The toy generalization gap is computed from both quantities. Convexity alone does not ensure uniqueness: the positive squared-distance coefficient proves uniqueness for the chosen quadratic, while a constant convex function is a counterexample to the broader assertion.
- **Output and objective perturbation need calibration.** The regularized toy minimizer has replacement sensitivity \(1/[n(1+\lambda)]\) for labels in \([0,1]\). The objective-perturbation example solves the perturbed quadratic exactly and calibrates its coefficient by equivalence to Gaussian output noise. [CMS11](https://jmlr.org/papers/volume12/chaudhuri11a/chaudhuri11a.pdf), Eq. 4 and Algorithm 2, uses radial exponential noise and further conditions; its theorem does not validate arbitrary Gaussian linear perturbations of arbitrary objectives.
- **Initialization has a defined law.** The algorithm uses a fixed or data-independent initializer. There is no uniform probability distribution over all of an unbounded Euclidean parameter space. A random initializer can be included in the common history of the neighboring-data comparison.
- **Projection needs stated assumptions.** The source writes projection onto a parameter set without specifying the geometry that makes the nearest point unique. The teaching sequence explicitly supplies a nonempty closed convex set as a sufficient condition; it does not attribute that missing assumption to the printed algorithm.
- **Smoothness is not record sensitivity.** A derivative can vary smoothly with parameters and still be unbounded across records. The cards demonstrate this distinction using squared loss, then bound each example's gradient directly.
- **Individual clipping precedes averaging.** At a common fixed parameter, all unchanged contributions cancel. The triangle inequality gives replacement sensitivity \(2C/m\) for an average of \(m\) clipped gradients. Clipping only the final average can instead allow a change of \(2C\); the counterexample is calculated.
- **Noise units are explicit.** The Gaussian standard deviation \(\sigma\) belongs to each coordinate of the average. Equivalent Gaussian noise on the sum has standard deviation \(m\sigma\). A sum-noise multiplier, variance and learning-rate-scaled parameter noise are different quantities.
- **Adaptive parameters do not invalidate the proof.** Fix the same earlier sequence of private outputs, together with the initializer. This determines one current parameter in both neighboring worlds, permitting cancellation of unchanged-record gradients. The update and public projection are functions of that history and the private direction. Composition handles successive data accesses; post-processing handles the released final model.
- **Sampling and adjacency match.** [Balle, Barthe and Gaboardi (2018), Theorem 9](https://proceedings.neurips.cc/paper_files/paper/2018/file/3b5020bb891119b9f5130f1fea9bd773-Paper.pdf), PDF p. 8, supports uniform fixed-size sampling without replacement under substitution adjacency. The exact amplification is \(\varepsilon_s=\ln(1+\rho(e^{\varepsilon_b}-1))\), \(\delta_s=\rho\delta_b\), where \(\rho=m/n\). The cards derive the event inequality by coupling included and excluded batches, then bounding the mixture. Sample identities remain internal. Fresh batches, Poisson sampling and shuffled epochs are not interchangeable accounting assumptions.
- **Keep the full composition theorem.** Advanced composition retains the positive accumulation term and the extra additive allowance. Its final allowance is \(T\delta_s+\delta_a\). The budget control holds the base batch privacy parameters fixed; varying batch size changes both the calibrated noise and the total privacy parameters.
- **Utility claims retain their assumptions.** The fair bounded-mean example has sampling variance \(1/(4n)\); its fixed-budget Gaussian output noise has variance proportional to \(1/n^2\). This proves an asymptotic comparison for the specified example, not that every learning problem receives privacy without an accuracy cost. The source's excess-risk shorthand omits sample-size and loss/domain conditions and is not promoted to a universal neural-network theorem.
- **The guarantee has a specified data scope.** Public pretraining can initialize private fine-tuning when it is independent of the protected records. It does not retrospectively privatize nonprivate pretraining. Raw-data-based tuning, validation and stopping decisions need their own accounting argument. Per-example gradient computation explains the naive \(md\)-number storage cost without asserting that every implementation must materialize it.

The five experiments compute exact toy risk, gradient-descent updates, clipping geometry, a noisy DP-SGD step and a calibrated training budget. A slider-selected noise realization is not a sampled privacy proof. Advanced accounting methods named in the lecture are outside the chapter's derivations; no unsupported numeric bound is attributed to them.

### Assessment provenance and requested scope

The supplied **HS2025 Endterm (Solution)** has no direct ERM, clipping, DP-SGD or subsampling question. Its Q2(d) concerns the super-stable private learner already explained in the Approximate DP deck. This describes the supplied paper and does not predict the coming exam. No separate unseen practice exam is assumed. The user requested no Membership Inference Attacks deck; that scope choice is not evidence that the topic is excluded from an exam.


## 11 December 2026: complete first-reading rewrite

All five compact courses have 40 slides. The old 150 cards were audited before the 200-card rewrite; every original card ID survives. The extra slides restore the MPC preprocessing and general anonymization linear-algebra material, add probability and calculus prerequisites where needed, and separate proof steps formerly compressed together. The detailed findings are in `REWRITE_AUDIT_2026-12-11.md`.

Fresh primary-source review used the attached typed lectures 17–30, HW6–HW8 solutions and the actual HS2025 endterm. Existing transcript-derived source notes were retained as provenance; this is not a claim that unavailable handwritten files were reread.

Additional corrections include HW8 Q1(iii)’s missing factor one half, the disjoint-block condition behind Q1(v), HW7 Q4(c)’s sharp worst-case diameter rather than an equality for every rule, HW8 Q4(c)’s privacy parameter for vector sums, and the general SVD normalization problem. Approximate DP now uses HW8’s exact half-release mechanism and teaches Q2(b)’s accuracy obstruction. Its lecture comparison rates and matching lower-bound statements are explicitly supplied context with omitted parameter regimes, rather than universal guarantees for every finite domain.

Private Learning preserves the original raw-gradient Algorithm 1 and distinguishes its needed sensitivity assumption from the clipped variant. It teaches convex sets, projection, derivatives, vector gradients and conditional histories before using them, then derives the independent sampling/noise variance comparison for utility.


### Final contextual revision before publication

A further sequential reading of all 200 cards applied the user's request to revise entire explanations when a sentence exposed a missing connection. Each course was compared with its original typed source, relevant exercises and existing derivations. The detailed findings and final rendered verification appear in the final section of `REWRITE_AUDIT_2026-12-11.md`.

The revision restores the lecture's Beaver, authentication, Shamir and interpolation symbols; randomized response's reporting-bias parameter and reported bits; the indexed privacy-loss function and Gaussian noise coordinates; and the histogram and stable-learner notation. Where a local notation change prevents ambiguity, the original is explicitly mapped to it. The private-learning objective uses the source's random linear coefficient directly. Numerical examples, formulas and visible interactive labels were revised with the surrounding explanation.

The anonymization sequence now separately proves HW7 Q2(b)'s approximate matching result and Q2(c)'s exact recovery under sparse-profile assumptions. It also corrects the actual minimum-salary task in Q1(b), the first-bit example's Q1(d) attribution, and the lower bound on combined mistakes in that example. These are source-content corrections, not only changes in wording.

## Digital Signatures · lectures 1–5

All questions, diagrams and worked teaching examples are newly written for the reader. Each answer gives PDF page numbers for the lecture slides, counting overlays. The reports from FS25 and FS26 guide the question style, in particular asking for definitions before constructions, checking the order of information, drawing labelled arrows, and justifying probabilities. They are recollections and contain occasional slips. The reader uses the lecture definitions and keeps reports and teaching PDFs out of the repository.

- **Lecture 1** uses lecture_01.pdf, pp. 12–86, and the first exercise sheet. The software update examples connect authenticity and integrity to key trust, the three algorithms, the two axes of unforgeability, the games and the impossibility of perfect public signatures. The trigger example bounds the risk of a hit additively, without assuming that conditioning on a miss leaves the original success probability unchanged.
- **Lecture 2** uses lecture_02.pdf, pp. 3–108, and the paired-hash exercise. We distinguish choosing a hash from showing it to the attacker in the non-adaptive proof. In the Lamport proof a fresh message can change several bits, so guessing a changed position succeeds with probability at least one divided by message length, conditional on a win.
- **Lecture 3** uses lecture_03.pdf, pp. 2–65, and Weeks 3–4, exercise 4. The RSA one-time construction on PDF p. 46 writes all remainders for the base and public target. Later division requires units. The cards explicitly sample units, address the other challenge values separately, and distinguish the ability to sign from knowledge of the RSA secret exponent. Tiny groups and RSA keys illustrate correctness only.
- **Lecture 4** uses lecture_04.pdf, pp. 2–85, the handwritten notes and Weeks 3–4, especially exercise 6. The triple follows the slide order of one-time signature, certificate and one-time public key. The proof accounts for unused certified positions when a forger stops early. The last cards identify where the existence theorem goes beyond the illustrated trees.
- **Lecture 5** uses lecture_05.pdf, pp. 16–115, and the padding question from Weeks 5–6. The proof orders the hash before signing for each message individually. Signatures and hashes may otherwise interleave. Full-domain hashing uses all remainders in this lecture. The tighter proof distinguishes invertible multipliers from exceptional values. The lecture's work estimates are conditional cost comparisons.

Ordinary cards follow lecture order. The alternative oral and review routes assume familiarity with those earlier explanations. Rebuild from the authoring modules after changes. Each step-through diagram preserves the full sequence in the static page and each experiment includes a worked default.
