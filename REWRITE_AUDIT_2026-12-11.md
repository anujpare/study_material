# First-reading rewrite audit — 11 December 2026

> **Historical review, superseded for prose.** The learner rejected the writing published at `f429b2f0b414b687a184c6d8a3b1217d7d108bce`, despite the mechanical checks recorded here. The subsequent complete explanatory rewrite and independent reading are documented in `FRESH_PROSE_REVIEW_2026-12-11.md`. The source corrections below remain relevant; earlier statements about teaching quality are not evidence that the rejected prose met the learner's needs.

## Scope and process

The requested five compact PETS decks were audited in their previous 30-card versions before rewriting. Their 150 original cards became 200 cards: 40 per course, the user’s absolute maximum. The reader’s established font sizes and three-phone-viewport limit remain. The original source PDFs are not republished.

Every old card ID is retained in the new sequence. The prior route aliases and separate HW6 assignment reader remain supported. All 44 formal source items are mapped: MPC 9, Differential Privacy 11, Approximate DP 13, Data Anonymization 4, Private Learning 7. A formal item may be a definition, algorithm, objective equation, promise or theorem; this is not a claim of 44 theorems.

The following baseline audits record the problems found **before** the rewrite. They include incorrect claims, omitted source material, unexplained prerequisites and transitions that compressed several steps into one. “Required” and “planned” in these audit sections describe the rewrite tasks that followed. The later section **Contextual review before publication** records the additional full-sequence revision requested after the initial 40-card rewrite. Its final verification supersedes the earlier measurements below.

## What the rewrite changes

- **Secure MPC:** Explicit random draws and distributions; prime modular arithmetic and inverses; complete additive-view and online-message reasoning; output resharing; malicious guarantees and MAC assumptions; restored square/polynomial preprocessing, Vandermonde interpolation and threshold group calculations. Forty optional checks retain visible core explanations separately.
- **Differential Privacy:** Probability and observer knowledge; events and logarithms; full quantified definition; conditional composition; sensitivity and attainable bounds; exact endterm scenarios; the missing HW7/HW8 applications; fixed versus adaptively chosen histogram accuracy.
- **Approximate DP:** Probability versus density; a precise ordered privacy-loss variable; sufficient versus necessary tail criteria; Gaussian mean/variance and full positive loss mean; conditional histories; finite and continuous selection; exact original homework disclosure mechanism and accuracy lower bound; complete stable-histogram and learner calculations.
- **Data Anonymization:** Auxiliary-information assumptions; conditional sampling without replacement; logarithmic thresholds; little-o and simultaneous reconstruction; matrix products and orthogonality before SVD; a full pseudoinverse least-squares/error argument; explicit normalization correction and the separate efficient Hadamard construction.
- **Private Learning:** A calculable predictor from risk through optimization; derivatives and gradients; convexity and projection; per-example clipping and a counterexample to clipping only the average; fixed-history privacy; uniform batches and sampling amplification; independent variance and joint-density/log-ratio calculations.

All five sequences were read as connected explanations. The authoring modules include per-card claim/justification records. These records and automated checks support review; neither establishes that every learner will understand every sentence without a follow-up question. Supplied mathematical theorems are identified with assumptions before use. Their general proofs are not represented as having been derived from toy examples.

## Baseline audits

## MPC phase-one source and teaching audit

Baseline: `958eec28ee3e0f37782cfec657584c1975fffdd4`; audited 11 December 2026. No course files changed in this phase.

Read: `AGENTS.md`, the complete `TEACHING_GUIDE.md`, MPC entries in `SOURCE_NOTES.md`, all 30 current cards in `scripts/mpc_rewrite.py`, all 11 pages of `lecture17-18-19_mpc.pdf` through its extracted text, and all 6 pages / 16 subquestions of `hw6_sol.pdf`. The extraction was sufficient for the formulas used in this audit; inspect original pages when implementing any ambiguous notation.

### Judgment and failure mechanism

The chapter contains correct and useful worked algebra, but fails the promised first-reading prerequisite boundary. Probability distribution, conditioning, inverse, circuit wire, cyclic group, generator and several security terms are used before they are adequately taught. The exact complained-of word **coins** remains in the visible simulation definition, with no definition anywhere in the course. There are two source occurrences, one visible and one in the reasoning audit.

This is mainly **existing guidance ignored / insufficiently enforced**, under S1–S4, E1–E2, E8 and Q4. A source coverage list and an algebraically sound proof do not establish that the learner can read that proof without an earlier course. Rewriting must start from a dependency chain and a concrete computation, not synonyms substituted into existing paragraphs.

### Coverage and mathematical findings

1. **HW6 Q3(b,c) are absent from this chapter.** Their old bookmarks currently lead to generic cost / Beaver identity cards that do not solve the square optimization or polynomial preprocessing exercise. The separate HW6 reader preserves them, but the chapter needs their explanation explicitly. The source notes' discussion of square/polynomial qualifications must not be mistaken for visible teaching.
2. The lecture's interpolation result is correctly proved by Lagrange interpolation, but its **Vandermonde matrix representation and determinant criterion are omitted**. Restore the representation with a small matrix and explain what the entries and matrix multiplication mean; state the determinant identity as the supplied algebraic result, just as the lecture does. Do not pretend to derive an unexplained general determinant formula.
3. HW6 conceptual questions Q1(a–c) need their actual question/solution connections restored. In particular P=NP is not explained; Q1(b)'s intended meaning is reliable identification of the other input, not merely guessing that it equals one's own. A constant-output function supplies the distinguishing counterexample.
4. Preserve source corrections: additive privacy concerns the whole tuple, not merely its sum; Shamir degree is **at most**, and positions 1,...,n require p>n; same input/output constraints matter in simulation; finite-field division uses multiplicative inverses.
5. Preserve protocol scope: the dealer is isolated from online messages; triples and their sharings are independent and fresh; online privacy assumes correct preprocessing, private authenticated delivery, and consistent broadcast. Homomorphic encryption alone does not establish a complete secure setup protocol.
6. Preserve the explicitly labelled **independent zero-sharing output refresh**. This is a teaching addition to the lecture, used to make the final-view simulator exact for every proper coalition. Split the argument so it is actually understandable.
7. Preserve malicious-security qualifications: MAC check components need not individually be zero; a zero sum alone is not a proof without the tag distribution and message schedule. A blind fixed correction succeeds with probability 1/p, so acceptance does not logically prove key knowledge. Commitment hiding/binding does not automatically imply a fully independent/nonmalleable fair channel. Explain what the homework assumes and what the generic construction establishes.
8. Restore the general malicious-MPC scope from lecture pp. 8–9: privacy/correctness/input independence versus fairness and abort; the lecture's honest-majority condition is a general MPC guarantee, not a claim that every possible individual function has the same impossibility boundary.
9. BLS algebra is correct, but define group/order/generator and the DDH-relation test before using them. Group exponents live modulo the group order; avoid a concrete example that silently equates this modulus to an unrelated modulus used to represent group elements.
10. Keep the final threshold-signature security qualification: Shamir privacy of scalar shares alone does not prove security of the public encoded values or full threshold unforgeability.

### Current 30-card issue inventory

| # / existing ID | Teaching issue and required correction |
| --- | --- |
| 1 `mpc-goal` | Good running function and exact-sum leakage. Define circuit, gate and wire in ordinary language at first use; distinguish private input from publicly known function. |
| 2 `mpc-models` | Coalition/semi-honest/malicious distinctions are useful. Define the set and cardinality notation; move efficient/polynomial/security-size discussion to a taught prerequisite. |
| 3 `simulation-definition` | Blocking: unexplained “coins”, probability distributions, distinguishing test, statistical/computational/negligible. Introduce random choices and distributions first, then explain each input to Sim and both sides of the comparison. |
| 4 `simulation-test` | Strong joint-view counterexample. Modular arithmetic and distribution language need prior preparation; explicitly connect identical simulator inputs to the impossibility of identifying the true case. Integrate intended HW6 Q1(b). |
| 5 `additive-sharing` | Definition and reconstruction are sound. Separate modular inverse prerequisite; define uniform independent sampling and summation limits; expand the cancellation rather than only asserting it. |
| 6 `additive-privacy` | Correct full-tuple counting. Explain number of free choices, favorable/total counting rule, the proposed observation, and why equal probabilities for every secret imply no new evidence. Add a concrete two-observed/one-missing count. |
| 7 `input-sharing` | Owner/holder indices are explained well. Tie all three owners to the running circuit, with one full numerical input share table; explain honest versus corrupted owner's available information in complete sentences. |
| 8 `local-addition` | Good distributivity proof. Explain invariant and deterministic function without relying on those labels; show why local calculations cannot create a new observation. Restore the secure exact-sum application HW6 Q1(a.ii). |
| 9 `public-constants` | Correct distinction between scaling every share and adding once. Maintain the example and explicitly connect public knowledge to local computability. |
| 10 `multiplication-obstacle` | Good cross-term expansion and control. Preserve this teaching; define who lacks which cross-term input instead of jumping from inequality to a generic impossibility assertion. |
| 11 `beaver-triple` | Setup introduces masks, preprocessing and dealer simultaneously, then immediately proves conditional distributions. Teach roles and the random generation process first; move the joint-distribution reasoning to its own later step. |
| 12 `beaver-identity` | Good expansion. Explain why public differences are useful before writing the identity; identify all locally available terms and why the public correction is counted once. |
| 13 `beaver-protocol` | Good explicit message diagram and arithmetic. Ensure all shares in the running example have defined owners; retain default lab values. Teach ordinary squaring as HW6 Q3(a) here. |
| 14 `mask-privacy` | Correct argument compressed beyond prerequisite boundary: conditioning, vector tuple probabilities, correlated states. First teach a single masked-value probability with fixed observer knowledge, then extend to complete message vectors. |
| 15 `online-simulator` | Correct overall strategy plus zero-sharing refresh, but too many probabilistic transitions in one card. Split gate-by-gate simulation and the final-output opening; explain why the simulator is given y and cannot choose a different total. |
| 16 `mask-reuse` | Strong subtraction attack. Explain fresh/independent via two separate draws, and the difference between one opening and its joint distribution with another. |
| 17 `offline-and-cost` | Joint-key/homomorphic/decryption-to-shares are mostly unexplained labels. Briefly explain what those operations accomplish, then compute broadcasts, deliveries and rounds with a numerical example. Add separate square and polynomial preprocessing lessons. |
| 18 `malicious-guarantees` | Correct arbitrary-output/fixed-offset/fairness attacks. Distinguish attacker choice before/after other messages, show actual target sum, retain lecture general scope and homework's no-abort assumption. |
| 19 `commitments-channel` | Good scope caution. Define opening randomness, commitment verification and Push/Pull meaning; show why fixed-message timing blocks rushing but not a deliberately wrong share. |
| 20 `authenticated-shares` | Tag relation and linearity correct. Explain key/tag/value roles and distinguish shared scalar totals from holder components. Identify protected multiplication as an assumed component, not a malicious-security conclusion. |
| 21 `mac-security` | Two difficult proofs compressed together. Separate valid-check distribution from forgery; define the proposed zero-sum vector and unique compatible tag. Show why inverse of nonzero offset creates exactly one successful key guess. |
| 22 `threshold-definition` | Sound definition. Explain the indexed subset and distribution equality in words, and why fewer than t−1 shares inherit privacy. Keep reconstruction and privacy separate. |
| 23 `shamir-generation` | Explain polynomial coefficient and degree through the linear example, and what interpolation asks us to recover. Preserve distinct nonzero positions, p>n, and the degree-at-most nuance. |
| 24 `interpolation-lemma` | General basis argument is correct but needs a two-point worked instance before product notation; explain roots and factor theorem at uniqueness step. Restore HW6 Q1(c), and the lecture's Vandermonde viewpoint on a separate card. |
| 25 `shamir-reconstruction` | Useful worked reconstruction, but weights 2 and −1 are stated without substitution. Calculate them from the formula, including modular inverses where appropriate. |
| 26 `shamir-privacy` | Correct coefficient-list count. Explicitly connect fixed secret plus t−1 observations to t distinct interpolation points, count the random choices and compare the probabilities for two candidate secrets. |
| 27 `exponent-interpolation` | Blocking cluster: cyclic group/order/generator. Add group prerequisite with a small valid example; retain and explain exponent rules and group representation versus scalar secret. Teach arbitrary target point for HW6 Q4(b), not only zero. |
| 28 `bls-interface` | Explain a signature's verification goal and the hash-to-group/checker interfaces before algorithms. Keep all three exact algorithms, correctness and the distinction from unforgeability. Do not need to teach pairing internals. |
| 29 `threshold-signatures` | Algebra correct. Give all four HW6 algorithms (KeyGen, Sign, Combine, Verify) with outputs and index choices, rather than expecting ordinary BLS verification to be inferred. |
| 30 `checking-signature-shares` | Correct caution about scalar privacy versus public view. Show precisely how the partial verification call is ordinary BLS verification under that signer's key; separate rejection from available threshold and inherited security assumptions. |

### Proposed coherent 40-card sequence

Existing IDs survive. New cards are necessary prerequisites, split proofs, or restored source material. Existing labs retain their hooks and static defaults. Core proofs stay visible; practice questions and model answers can be optional, with their expanded height still within three phone viewports.

| # | ID | Teaching job / source connection |
| --- | --- | --- |
| 1 | `mpc-goal` | Function, named parties, circuit operations and allowed output inference. |
| 2 | `mpc-models` | Coalition sets, semi-honest versus malicious behavior, channels. |
| 3 | `random-choices` (new) | Randomized execution, uniform choices, independence, distribution of records. |
| 4 | `simulation-definition` | Exact simulator inputs and real/ideal comparison, explained in plain language. |
| 5 | `security-notions` (new) | Efficient computation, security parameter, perfect/statistical/computational comparison. |
| 6 | `simulation-test` | Same permitted information but different leaked facts; HW6 Q1(b). Use ordinary integer choices here so modular arithmetic need not be assumed yet. |
| 7 | `field-arithmetic` (new) | Modulo-prime addition, subtraction and inverses, with concrete division. |
| 8 | `additive-sharing` | Random construction and reconstruction. |
| 9 | `additive-privacy` | Full coalition counting, including HW6 Q1(a.i). |
| 10 | `input-sharing` | Three owners distribute separate input sharings; source figure's role labels. |
| 11 | `local-addition` | Addition proof, circuit invariant and HW6 Q1(a.ii). |
| 12 | `public-constants` | Public multiplication and one-copy addition. |
| 13 | `multiplication-obstacle` | Why local products miss terms; retained experiment. |
| 14 | `beaver-triple` | Dealer and random preprocessing setup, one-time masks. |
| 15 | `beaver-identity` | Product expansion and available operations. |
| 16 | `beaver-protocol` | Full messages and worked execution; ordinary square HW6 Q3(a). |
| 17 | `masked-value-privacy` (new) | Conditional probability as fixing known information; one-to-one masked-value count. |
| 18 | `mask-privacy` | Honest mask-vector distribution after observed shares; complete gate view. |
| 19 | `online-simulator` | Input and gate stages, with correlations preserved. |
| 20 | `output-refresh` (new) | Labelled zero-sharing addition, final opening and full output-conditioned simulation. |
| 21 | `mask-reuse` | Two uses reveal a difference; independent fresh triples. |
| 22 | `offline-and-cost` | Encrypted setup outline and exact message/round accounting. |
| 23 | `beaver-square` (new) | HW6 Q3(b): one opened difference, derivation and half opening payload. |
| 24 | `polynomial-preprocessing` (new) | HW6 Q3(c): preprocessed powers, binomial coefficients, one opening, constant case. |
| 25 | `malicious-guarantees` | HW6 Q2(a,c), output attacks, properties and fairness scope. |
| 26 | `commitments-channel` | HW6 Q2(b), Push/Pull implementation and limitations. |
| 27 | `authenticated-shares` | HW6 Q2(d), tag addition and multiplication. |
| 28 | `mac-security` | HW6 Q2(e), valid check and whole-vector key privacy. |
| 29 | `mac-forgery` (new) | Fixed-before-reveal correction and exact 1/p blind-guess bound. |
| 30 | `threshold-definition` | Full threshold algorithms and correctness/privacy quantifiers. |
| 31 | `shamir-generation` | Polynomial coefficients and indexed shares, worked linear case. |
| 32 | `interpolation-lemma` | Lagrange construction and uniqueness; HW6 Q4(a), Q1(c). |
| 33 | `vandermonde-system` (new) | Lecture matrix formulation and determinant criterion with explained notation. |
| 34 | `shamir-reconstruction` | Derive public weights and recover the secret. |
| 35 | `shamir-privacy` | Count equally likely coefficient lists for each observed tuple. |
| 36 | `group-operations` (new) | Cyclic group/order/generator, exponent arithmetic and hard recovery. |
| 37 | `exponent-interpolation` | HW6 Q4(b), arbitrary target point from encoded values. |
| 38 | `bls-interface` | Exact BLS definition, relation checker and correctness. |
| 39 | `threshold-signatures` | HW6 Q4(c), four algorithms and combination derivation. |
| 40 | `checking-signature-shares` | HW6 Q4(d), invalid-share rejection and security/availability scope. |

### Implementation cautions for phase two

- The plan has 40 cards exactly, so share crowded examples within their existing argument before adding any card. Do not reduce type size or hide required explanations.
- Original `simulation-test` uses modulo 17; proposed earlier position requires an equally clear finite ordinary-integer example, or move `field-arithmetic` before that card. A finite uniform shifted message is not uniform on the same support for all u over integers; **do not transplant the existing uniform-marginal proof out of a field without changing the construction**. The clean implementation choice is to put `field-arithmetic` before `simulation-test` while retaining their IDs.
- Original lab defaults in F17 are correct. Field/domain teaching must precede every retained lab.
- Restore old aliases `hw6-3b` and `hw6-3c` to their actual new lessons; `vandermonde` should target the restored matrix lesson. Keep every observed old ID valid.
- At most 40 cards and three phone heights supersede stale 30-card text; parent will update shared metadata/tests/guides.
- Review all visible text in order after the rewrite, and separately verify each algorithm/proof against these sources. The reasoning-audit dictionary must accurately name visible inferential steps rather than claims about what the author intended.

## Differential Privacy — phase-one audit

Audited current authoring source `scripts/dp_rewrite.py` (30 cards) at `958eec28ee3e0f37782cfec657584c1975fffdd4`. Read all cards in sequence, AGENTS.md, the complete TEACHING_GUIDE.md, relevant SOURCE_NOTES.md, all 11 pages of lectures 23–25, HW7, HW8, and the supplied 2025 endterm. Read the primary Chaudhuri–Vinterbo paper's Lemma 3 on PDF page 16 to verify the retained Laplace-sum theorem. No course edits have been made during this phase.

Current user instructions permit at most 40 cards and override older 30-card rules. The three-phone-screen bound and existing text sizes remain. The guide says to explain unfamiliar mathematics where needed, not insert repeated elementary fraction/bit/exponential primers. The rewrite must preserve all existing content, formal boxes, exercises, lab hooks and old bookmark IDs.

### Overall findings

The chapter has many mathematically sound qualifications but does not yet teach them to a first-time reader. The learner-facing prose contains ten unexplained uses of `coins`; the authoring module contains fourteen total. It introduces vector norms before a concrete vector, names XOR without its rule, invokes conditional output laws without interpreting the full chain-rule calculation, and often gives a correct algebraic claim without a numerical example that makes its objects identifiable. Roughly 4,300 visible words cover 30 dense conceptual cards; the remedy is a new continuous narrative with local prerequisites and explicit inference steps, not word replacements or removing notation.

All 11 formal source items are represented. Important lecture connections are missing or implicit: DP is a property of the release algorithm, not a single observed result; the central curator sees raw records; the lecture's randomized-response parameter gamma maps to the deck's q by q=1/2+gamma; high probability can be made precise by setting beta=1/n; and the participant requirement follows by solving the error inequality for n.

The current homework coverage is narrow: HW7 Q4(a,b) sensitivity only, excluding range diameters and Q4(c,d); HW8 Q3 supplies only its setup, not the questions/solutions; HW8 Q1 and Q4 applications are mostly absent. These can be integrated in the ten additional cards and local examples described below, staying at 40. HW8 Q2 belongs to Approximate DP.

### Per-card issue inventory

| Existing card | Issues and rewrite requirements |
| --- | --- |
| 1 `survey-and-disclosure` | Explain curator/analyst roles, who sees raw data, n/i/sum notation locally. Retain the exact 4+B subtraction and two distinct goals of accuracy and privacy. |
| 2 `neighbors-and-events` | Define mechanism as randomized algorithm; remove both unexplained uses of coins. Explain repeated runs on the same fixed database, the meaning of output distribution and the event notation. Keep all four events and lab; distinguish illustrative pair from universal proof. |
| 3 `the-universal-bound` | Read every quantified object in plain language. Define epsilon as permitted multiplication factor through e^epsilon; locally relate ln and exponentiation. Explain reverse inequality by swapping neighbors. Include stronger-to-weaker epsilon implication (HW8 Q1iv). |
| 4 `uncertain-other-records` | Keep explicit prior/table and conditional calculation. Define independent choices before multiplying probabilities; read the conditioning bar as 'among the cases where'. Explain why these probabilities concern uncertain data while DP holds data fixed. |
| 5 `determinism-and-support` | Define deterministic before proof and derive the 1-versus-0 event. Retain constant mechanism/endterm Q1a and path through row replacements. The claimed Q1b example is not the actual exam question: restore smoking/lifespan/insurance and move population-inference discussion to a separate card. |
| 6 `from-points-to-events` | Define discrete outputs as a list of possible answers, sum over an event with a small example. For continuous outputs, introduce density as probability per unit width/area and integral as accumulated area. Avoid suggesting exact-output probability equals density. |
| 7 `postprocessing-proof` | Give a concrete transformation/event before defining its preimage T. Explain random values R and fixing R=r rather than coins. The weighted average must allow integration for continuous R, or clearly state a discrete seed case. Retain independent randomness and no rereading D. Integrate HW8 Q1iii's counterexample with the correct factor1/2. |
| 8 `composition-proof` | Define transcript as sequence of released answers and history as earlier answers. Interpret the chain rule, display the two factor bounds before multiplying, and explain exponent addition. Keep per-history privacy premise and treatment of impossible prefixes. |
| 9 `why-conditional-guarantees-matter` | Define random bit R, masking purpose, XOR rule and whole-table probabilities. Replace title's unexplained 'marginals' with outputs viewed separately. Explain why knowing first output changes what second release reveals. Retain duplicate-saved-release example. |
| 10 `group-privacy-proof` | Retain complete chain substitution; use a concrete two-row path then general r. Explain difference from repeated releases. Keep zero-DP consequence. |
| 11 `privacy-and-accuracy-cannot-be-arbitrary` | Explain one event chosen to be success under first dataset and failure under second. Keep logarithm operation and necessary/sufficient distinction. Identify as teaching argument, not unnamed homework. |
| 12 `sensitivity-as-a-worst-case-change` | Begin with scalar count/fraction sensitivity and explicit changed summand. Move formal vector definition after concrete list-of-counts setup. Explain maximum/supremum briefly, not as unexplained terminology. Preserve upper bound and attaining example. |
| 13 `query-and-domain-both-matter` | Explain vector as list of numbers and componentwise sum before l1 mean. Expand triangle inequality through absolute-coordinate bound. Preserve median witness; add actual HW7Q4(a,b) range diameters, distinguishing all dataset pairs from neighboring pairs. |
| 14 `histogram-change` | Introduce histogram/vector/norm through actual counts before formal definition. Preserve both affected bins, absolute rather than signed change, maximum versus one pair, and normalized histogram. Keep lab and formal l1 sensitivity mapping here if moved. |
| 15 `laplace-distribution` | Define Z as sampled noise, z as an inspected possible value, center/scale and density. Explain mean/variance as supplied properties, with probability-weighted meaning. Do not present symmetry alone as a full moment proof. Keep lab. |
| 16 `laplace-mechanism` | Give the exact computational steps in prose alongside formula: compute true answer, draw independent centered noises, add and release. Explain shifting the density. Retain common public scale and zero-sensitivity case. |
| 17 `scalar-laplace-proof` | Explicitly write two shifted densities and cancel normalizer before exponent difference. Explain triangle inequality as distance cannot exceed two-step distance, with exact algebra. Keep bound for every output/pair and integration to events. |
| 18 `vector-laplace-proof` | Define product notation through two-coordinate example, independent joint density and per-coordinate cancellation. Explain why total change, not separately full epsilon each coordinate, is charged. |
| 19 `clipping-is-not-positive-noise` | Restore exact endterm Q1d question before worked argument. Retain positive-versus-zero event and proof of safe clipping. Add brief HW8Q1vi finite uniform-noise support counterexample. |
| 20 `laplace-accuracy` | Define tail as probability noise magnitude exceeds threshold; beta controls accuracy failure, epsilon privacy. Show logarithmic rearrangement, practical substitution, and beta=1/n connection to high probability. Keep lab. |
| 21 `many-queries-one-budget` | Define predicate with actual survey property. Carry vector sensitivity through noise calibration. Explain union bound through 'at least one failure' and why independence unnecessary. Preserve sequential adaptive alternative with conditional guarantees. |
| 22 `saved-histogram-answers` | Use actual endterm histogram setup and define subset/hat/tilde notation. Explain expectation of a sum and unbiased means correct on average across random runs, not every run. Keep fixed predicate assumption and saved-histogram reuse. |
| 23 `sums-of-laplace-noise` | Retain verified uniform supplied probability theorem and all assumptions. Explain why averaging can cancel noise; why mean zero alone is insufficient. Work scale normalization, both tails and beta substitution explicitly. Handle zero/one selected bins. |
| 24 `many-histogram-queries` | Explain d bins, k fixed predicates and common radius. Compare exact radii before asymptotics. Define little-o as ratio tending to zero. Split adaptive-selection bias counterexample into its own card so the source of bias is visible. |
| 25 `local-randomized-response` | Establish who sees raw bit and who sees randomized report; define independent random choices. Link q to lecture gamma. Keep endpoints and lab, introducing conditional bar before readout. |
| 26 `randomized-response-privacy` | Show product of independent report probabilities then unchanged-factor cancellation. Explain no factor n because one replaced row changes one factor. Keep exact epsilon and attained maximum. |
| 27 `debias-randomized-response` | Define expectation with 0 times one probability +1 times the other, show both input cases, average with linearity, then subtract and divide. Interpret systematic bias and unbiasedness. Explain no information/division by0 endpoint. |
| 28 `randomized-response-accuracy` | State Hoeffding as supplied tool with conditions, define 'concentration'. Show centered error identity and each rearrangement to radius. Every fixed dataset works; omit unjustified all-zero worst-case assertion. |
| 29 `compare-equal-privacy` | Keep matched epsilon/beta and numerical example. Explain central/local trust difference and uncertainty in individual mechanisms versus universal optimality. Add separate sample-size derivation rather than overloading this card. |
| 30 `what-an-attack-ratio-proves` | Restore exact endterm Q1e setup while stating required neighboring experiment. Define attack, true positive/false positive as two event probabilities. Retain necessary lower bound and finite-frequency qualification; use random choices language. |

### Proposed 40-card continuous sequence

Existing IDs survive; new cards receive new IDs. Historical aliases remain valid. Full claims/reasoning metadata is rewritten with the prose.

1. Survey/curator setup and exact-count disclosure (`survey-and-disclosure`).
2. Neighboring datasets, random output distributions and events (`neighbors-and-events`).
3. Full DP definition and privacy multiplier (`the-universal-bound`).
4. Observer uncertainty and conditional inference (`uncertain-other-records`).
5. Deterministic mechanisms, constant exception, impossible events (`determinism-and-support`; endterm Q1a).
6. **New:** DP is a property of the algorithm; population information still permits inference (HW7Q1c, exact endterm Q1b).
7. Proving all-event privacy from masses/densities (`from-points-to-events`).
8. Post-processing, deterministic and randomized; rereading data is different (`postprocessing-proof`; HW8Q1iii).
9. Conditional chain rule and adaptive composition (`composition-proof`).
10. Shared random masking, XOR and the combined observation (`why-conditional-guarantees-matter`).
11. **New:** Random-pad encryption versus fixed-key cryptographic encryption (HW8Q1i,ii), explaining what encryption/decryption mean in these questions.
12. **New:** Disjoint input blocks cost the maximum block privacy parameter, not their sum (HW8Q1v).
13. Group privacy by one-row substitutions (`group-privacy-proof`).
14. Necessary epsilon for uniform accuracy (`privacy-and-accuracy-cannot-be-arbitrary`).
15. Count/fraction sensitivity (`sensitivity-as-a-worst-case-change`).
16. Histograms introduce vectors, l1 norm and full sensitivity definition (`histogram-change`; endterm Q2a).
17. Bounded vector means and medians; sensitivity versus range diameter (`query-and-domain-both-matter`; HW7Q4a,b).
18. **New:** Distance to a changed decision and shortest-path counterexample (HW7Q4c,d).
19. Laplace density, center, scale and mean/variance (`laplace-distribution`).
20. Calibrated independent noise and actual release (`laplace-mechanism`).
21. Scalar privacy proof through shifted densities (`scalar-laplace-proof`).
22. Vector privacy proof through product and summed changes (`vector-laplace-proof`).
23. Positive-noise failure, safe clipping and finite-support failure (`clipping-is-not-positive-noise`; endterm Q1d, HW8Q1vi).
24. Tail probability and accuracy (`laplace-accuracy`).
25. Multiple queries, sensitivity and simultaneous accuracy (`many-queries-one-budget`).
26. **New:** Private clustering: individual count budgets versus histogram sensitivity (HW8Q4a,b).
27. **New:** Private clustering: vector sums, centers and repeated private iterations (HW8Q4c,d).
28. Saved histogram estimates and unbiasedness (`saved-histogram-answers`; endterm Q2c.1–2).
29. Sum-noise bound with explicit supplied probability theorem (`sums-of-laplace-noise`; endterm Q2c.3).
30. Simultaneous fixed histogram queries and comparison (`many-histogram-queries`; endterm Q2c.4–5).
31. **New:** Why choosing bins after inspecting noise changes accuracy, while privacy remains.
32. Local randomized response and q=1/2+gamma (`local-randomized-response`).
33. Exact privacy of the complete report sequence (`randomized-response-privacy`).
34. Expected report and debiasing (`debias-randomized-response`).
35. Hoeffding and high-probability accuracy (`randomized-response-accuracy`).
36. Compare central/local guarantees at matched parameters (`compare-equal-privacy`).
37. **New:** Solve for participants n; connect alpha, beta, gamma and epsilon to lecture scaling.
38. **New:** Randomized reports do not answer every subset accurately (HW8Q3a).
39. **New:** Expected 3/4 recovery and why this does not establish blatant nonprivacy (HW8Q3b,c; coordinate with Anonymization).
40. Exact attack-ratio inference (`what-an-attack-ratio-proves`; endterm Q1e).

### Source corrections and qualifications to retain/add

- The actual endterm Q1b concerns smoking, lifespan and insurance. A graduation/calculus counterexample must not be identified as the original question.
- HW8Q1iii: for A(D)=0, the proposed denoised output is the true mean divided by2, not the mean. It remains deterministic/nonconstant and fails pure DP.
- HW8Q1v: the unchanged block factor cancels because adjacency affects at most one fixed block. Independence by itself does not prevent summed privacy costs.
- HW7Q4a: norm triangle inequality supplies the upper bound; l1 norms are not generally linearly additive.
- HW7Q4c: range diameter is at most n−1 for a nonconstant decision rule; the Zurich example attains this as a worst-case rule. It is not necessarily exactly n−1 for every fixed rule. Sensitivity is at most1 (and the n=1 degenerate domain can give0).
- HW8Q4c uses epsilon2 for vector sums; the displayed epsilon1 in its solution is a typo. In the iterative mechanism, assignments are fixed functions of each record after conditioning on previous private centers, with fixed tie-breaking. Use deterministic handling of zero/noisy denominators before division; this is post-processing of released sums/counts.
- HW8Q3 error must be interpreted with the absolute-value convention in the original PDF; choosing zero-valued records yields a negative signed difference but positive magnitude. Check original rendering if the extracted text drops bars. The reconstruction conclusion must not infer non-blatant privacy from a loose 4n upper bound alone; use the randomized-response per-bit uncertainty/DP guarantee, or explicitly state only that the theorem gives no contradiction.
- Lecture's 2/sqrt(n) failure rate is polynomial, not exponential; the all-zero RR 'worst-case' premise is unnecessary. The rewrite uses Hoeffding for independent bounded reports on every fixed database.
- Laplace-sum theorem has been verified from the primary paper, PDF page16: for m>=2 independent standard Laplace variables, upper tail <=4 exp(-s/sqrt(m)). Scaling and symmetry give the retained two-sided bound8 exp(-t/(b sqrt(m))). The proof is a supplied tool, not a toy numerical demonstration.
- Formal continuous DP requires event probabilities; the density argument is a sufficient proof method, with almost-everywhere qualifications if stating an equivalence. Do not reintroduce the lecture's overbroad literal pointwise equivalence.
- Prior claims about additional handwritten source PDFs are historical; those supplements are not in the currently supplied sources and have not been reread for this audit.

### Review gates for the rewrite

Read each complete card in sequence using only introduced ideas. For every variable, identify value versus random variable, input versus output, data versus random choices, and fixed versus varying quantities. Give the actual question before its worked solution. Keep consequential reasoning visible. Do not use proof-jargon labels as explanations. Inspect the 40-card result on small phones without decreasing typography; a passing content/browser test alone is not a teaching assessment.

## Approximate DP: source and prerequisite audit, 11 December 2026

Read all 30 existing cards, the ten-page lecture, the relevant HW8 and endterm applications, and the previous source-correction record. The defects are predominantly missing prerequisite explanations, compressed transitions and omitted syllabus context. Existing correct proofs must survive the rewrite.

| Existing card | Finding and revision requirement |
|---|---|
| 1 | Pure DP and the exponential multiplier are assumed. Introduce fixed data, random output, events and the multiplicative comparison before relaxing it. Explain all quantifiers and measurable events in the relevant finite/continuous setting. |
| 2 | Define singleton as a one-answer event; show why one allowance covers a whole set. Keep exact interactive example. |
| 3 | Define uniform sampling, justify the shared-index comparison, and explain little-o using an explicit example. |
| 4 | Explain probability distributions, densities, exponential/logarithm notation and the difference between a fixed output and a sampled output before privacy loss. |
| 5 | Split the event-decomposition proof from the sufficient-versus-necessary counterexample. Explain intersections, addition over disjoint parts and the limitation of the failure-probability interpretation. |
| 6 | Introduce a vector as a list and a coordinate as one entry. Retain the actual Euclidean sensitivity definition. |
| 7 | Define expectation, variance and standard deviation operationally. Explain the density's constants and why a point has zero continuous probability. |
| 8 | Preserve exact Gaussian calibration, parameter range, zero sensitivity and distinction between theorem and derived conservative scale. |
| 9 | Explain changing the origin with a concrete pair of means, retain all squared-term expansion, and explain why a far-tail event disproves pure DP. |
| 10 | Split scalar distribution and vector extension. Teach mean/variance under scaling and independence before using Gaussian closure. |
| 11 | Explain a tail event, complement and why an event contained inside another has smaller probability. |
| 12 | Retain mean term, show each numerical inequality and acknowledge conservative constant. |
| 13 | Explicitly teach the union bound and log steps; separate confidence from privacy. |
| 14 | Restore the general relation between the two norms and the lecture's comparison context; do not make a universal Gaussian superiority claim. |
| 15 | Separate post-processing, conditioning and composition. Define history and explain fixed random choices. |
| 16 | Explain conditional probability from a finite example before the product rule and log-of-product identity. |
| 17 | Keep the exact two-term theorem and total delta. Give the roles and assumptions of both terms. |
| 18 | Show numerical substitutions and teach the condition under which square-root scaling is justified. |
| 19 | Explain output names, the public candidate set and score sensitivity, distinguishing one score from the whole vector. |
| 20 | Explain weights and division by their sum with the existing numeric example. |
| 21 | Keep both ratio factors; show numerator and denominator bounds separately and why bounds can be summed. |
| 22 | Explain maximum, cardinality and random shortfall locally; retain complete bad-score proof. |
| 23 | Preserve factor two, inequality reversal and accuracy parameter. |
| 24 | Explain histogram, sparse output, bins and the Laplace noise used by the exam application. |
| 25 | Explain absolute-value distance inequality; preserve pairwise privacy argument. |
| 26 | Explain zero-versus-singleton comparison, exact delta/4 and the two changed bins. |
| 27 | Explain retained and deleted cases before the algebra; keep exact controls. |
| 28 | Keep union bound and all conditions that yield the exam's constant seven. |
| 29 | Explain learner, prediction rule, independent samples and fixed blocks before privacy transfer. |
| 30 | Split expectation/concentration from winning-gap reasoning; introduce indicator variables and use the exact Hoeffding statement. |

Missing context to restore: continuous exponential mechanism in learner-facing teaching; the two norm inequalities; qualified asymptotic composition; original HW8 half-probability disclosure versus the adapted example; query-accuracy comparison and the stated scope of private multiplicative weights. Exact advanced-composition and Gaussian calibration proofs are supplied course theorems; elementary arguments must not be sold as their full proofs.

Planned sequence: 40 cards. Foundations (8), vector sensitivity and Gaussian analysis (11), post-processing/composition (7), exponential selection (6), histogram/stable-learning exam applications (8). Existing card IDs remain or become aliases; all 13 boxed items and six controls remain.

## Data Anonymization: source and prerequisite audit, 11 December 2026

Read all 30 cards, all twelve lecture pages and HW7 Q1-Q3; visually checked the lecture theorem and HW7 SVD normalization. The old course has useful attacks and a correct special reconstruction construction, but does not teach the general homework matrix method it references. The rewrite must restore that method without repeating the homework's normalization mistake.

| Existing card | Finding and revision requirement |
|---|---|
| 1 | Explain curator/analyst and summation; retain output-leakage deduction and connect HW7 salary example. |
| 2 | Explain pseudonym/hash and distinguish reversing a small identifier domain from matching retained attributes; retain the lecture's real examples with qualified source attribution. |
| 3 | State all quasi-identifier choices and why the minimum group size determines k; preserve exact interactive table. |
| 4 | Keep both attribute attacks and correct the lecture's vaccination implication. |
| 5 | Teach set intersection and assumptions before the composition deduction. |
| 6 | Explain interval endpoints and the specific release algorithm; do not imply every anonymizer leaks endpoints. |
| 7 | Define profile vector/coordinate; distinguish fixed-prefix interaction from random distinct-position sampling. |
| 8 | Too dense: separate conditional multiplication for distinct draws, union bound, and logarithmic sample threshold. Explain ln as inverse exponent and the negative-divisor reversal. |
| 9 | Explain sparse as a property of the fraction of target rows with close alternatives; show why either of two events is necessary for error. |
| 10 | Preserve mean/median calculation and actual count of feasible ordered triples; restore practical-reconstruction context without claiming complete reconstruction from this single example. |
| 11 | Explain set difference in the formula and why the common rows cancel. |
| 12 | Teach vector/dot product, predicate and normalized denominator with a numerical query. |
| 13 | Show interval separation algebra; distinguish arbitrary bounded errors from random noise. |
| 14 | Teach little-o with finite numerical examples and the two separate limits (fraction of errors; failure probability). |
| 15 | Keep all-subsets theorem, existential feasible candidate and computational cost. |
| 16 | Explain triangle inequality from the shared reply; explicitly construct separate upward/downward query sets. |
| 17 | Keep exact experiment but reduce repeated theorem exposition. |
| 18 | State exact lecture theorem and distinguish query count from computational time; original DN efficient proof differs. |
| 19 | Explain shifted sum, counting binomial outcomes and supplied maximum-point-probability bound. Split to avoid several new probability ideas at once. |
| 20 | Explain the vanishing threshold and simultaneous union bound; never extend binary-candidate proof to all real-valued candidates silently. |
| 21 | Matrix notation and least squares need a concrete row calculation. Restore the general HW7 pseudoinverse/SVD method. |
| 22 | Introduce orthogonal rows/columns through actual dot products before the recursive sign matrix. |
| 23 | Explain legal zero/one queries and signed conversion; preserve shared-error dependence and factor three. |
| 24 | Explain transpose, identity, matrix products and the cancellation step; supplement with general pseudoinverse. |
| 25 | Show the expanded double sum or concrete cancellation, not only 'cross terms disappear'; preserve normalization. |
| 26 | Explain nearest-bit rounding and tie, then derive error-count inequality. |
| 27 | Explain padding zeros and n/N correction; retain fewer-than-2n query count. |
| 28 | Keep existing deterministic experiment and explicitly derive one output coordinate. |
| 29 | Keep large-noise counterexample and explicit count-unit switch. |
| 30 | Keep two indistinguishable databases argument and separate individual privacy from near-total reconstruction. |

Additional required teaching: matrix multiplication/transpose/identity; Euclidean length; orthogonal transformations; singular values as directional scale factors; SVD and reciprocal nonzero scales; why the pseudoinverse yields least squares; full-column-rank assumption; error norm bound and normalization in HW7 Q3(d). Mark the invalid inference in the official solution, retain the sound general bound, and give the explicit corrected construction already available in the course.

Planned sequence: at most 40 cards. Linking (11), aggregate/query model and reconstruction criteria (7), all-subsets and random-query proofs (7), general least-squares/SVD and constructive example (13), limits of noise/privacy (2). All 30 old card IDs remain or become aliases. Four formal lecture statements and five interactive controls remain. Integrate lecture practice examples and original homework labels without relabelling new examples as assigned questions.

## Private Learning: source and prerequisite audit

Audit baseline: `958eec28ee3e0f37782cfec657584c1975fffdd4`, `scripts/private_learning.py`.
Read all 30 cards, all of AGENTS.md and TEACHING_GUIDE.md, relevant SOURCE_NOTES.md entries, all eight pages of lecture29–30, and the approximate-DP definitions and Gaussian/composition material. This is a content audit; layout/rendering remains a separate later check. No course file changed during this phase.

### Diagnosis and constraints

The chapter has a useful constant-prediction example and mostly correct mathematics. The problem is insufficient teaching around several consequential steps. Existing S1/S2/S4/E1/E2/E8 instructions already cover this failure: guidance was ignored or weakly enforced, not absent. Completing a coverage map and reading text for correctness did not establish a first-time learner's ability to reconstruct the argument.

The current user instruction supersedes the older exact-30/maximum-30 rule: at most 40 cards. Retain the three-phone-viewport limit, existing text sizes, all 30 original IDs, seven formal source items and five lab interfaces. Preserve necessary proofs and limitations. Use mathematical notation consistently, explain notation at first use, and never use the unexplained term “coins”. Its only current occurrence here is in REASONING_AUDIT rather than visible teaching.

### Per-card inventory

| Existing card and ID | Findings and rewrite action |
| --- | --- |
| 1. The goal is a useful rule for new examples — `learn-a-rule-from-records` | Vector and scalar distinctions are useful. Define record index, sample size, features/input, prediction and label before compact dataset notation. Explain regression as prediction of a number. Introduce the fixed example as one intentionally simple model, not an unexplained toy substitution. |
| 2. A loss measures one prediction; risk averages over new examples — `measure-loss-in-the-population` | Expectation receives a useful explanation, but “population distribution” and the sampling symbol appear first without a reading. Introduce distribution as the probabilities of possible examples; distinguish fixed theta from the fresh random example; calculate weighted losses before or alongside the general definition. |
| 3. Empirical risk replaces unknown population probabilities with data — `fit-the-observed-sample` | Correct equations and argmin interpretation. Explain independence by what one sampled record tells us about another, explain the summation's range, and distinguish an objective's numerical minimum from the parameter attaining it. Preserve all formal boxes. |
| 4. The best constant prediction is the sample mean — `solve-the-small-erm-problem` | The expansion only displays a rewrite of the square and then names unseen cross terms. Show the actual three-term square expansion before summing and cancellation. Retain the exact general derivation and the sample calculation. |
| 5. Compare training and population loss — `check-generalization-separately` | Correct gap and a good lab, but population optimum 1/2 is asserted in prose without its local reason. Use the already-proved weighted-mean argument explicitly. Explain a test set as previously unused examples, and that this numerical gap is not a generalization theorem. |
| 6. A regularizer changes the optimization objective — `regularize-without-assuming-uniqueness` | Completing the square and introducing K and K-prime is compressed; motivation for penalizing model size is thin. Derive the new quadratic coefficient and shifted mean, define lambda's role, and keep the correction that convexity alone does not ensure uniqueness. Define convexity concretely, avoid introducing curvature as another unexplained term. |
| 7. Protect the published model — `state-the-private-training-target` | Full DP expression appears but epsilon/delta roles and exponential multiplier are barely interpreted; “measurable event” is unexplained. Add a preceding probability/event card. Read the inequality in words, keep all quantifiers and show the one-record disclosure event explicitly. Replace hidden audit “coins” as well. |
| 8. A sensitivity calculation turns output noise into a guarantee — `calibrate-output-perturbation` | The sensitivity proof is sound. Gaussian notation is introduced with only center/scale labels, and the connection between the theorem's vector/scalar inputs and this model is thin. Add a Gaussian-noise prerequisite card, then retain the exact sensitivity and calibrated release with theorem conditions. |
| 9. The derivative measures how the loss responds to a small move — `derive-a-derivative-from-a-change` | Good first-principles calculus start. Show how expanding the changed square yields the displayed difference; explain the fixed y and nonzero h before division. Preserve the limit reasoning and averaging rule. |
| 10. Subtracting the gradient can improve the fit; the step size matters — `choose-a-descent-step` | Sound exact contraction calculation. Reconnect g to the loss slope and show the subtraction/substitution producing the new error. Lab must retain the overshoot interpretation and exact loss values. |
| 11. A gradient collects one local rate for each parameter — `read-a-vector-gradient` | Good partial-derivative definition, but first-order change and vector scaling deserve an explicit two-coordinate reading. Define the norm through distance/Pythagoras and expand the negative sum of squares. Explain differentiation of a finite average as applying the same sum rule to each coordinate. |
| 12. Perturb a quadratic objective — `perturb-the-objective-in-a-checkable-toy` | Scalar proof is sound; source uses b-transpose-theta generally. Explain that general expression as a sum of coefficient times parameter, then specialize. Show the zero-derivative equation and why positive square coefficient makes it a minimum. Retain exact equivalence to calibrated output noise and scope correction for CMS11. |
| 13. Project a noisy gradient step — `project-a-noisy-gradient-step` | Introduces closed convex set and identity covariance without adequate first-use teaching. Split projection into its own prior card: nearest allowed vector, interval example, convex set versus convex function, closed means boundary included. In algorithm card define every new vector and T/eta/sigma; explain identity matrix entries and what the independent noise statement means. Algorithm remains a recipe whose privacy requires the later sensitivity proof. |
| 14. Smoothness does not bound record influence — `bound-record-influence-not-just-curvature` | Correct correction of the source's smoothness claim. Explain both comparisons explicitly: move parameter with record fixed versus replace record with parameter fixed. Define smoothness through bounded gradient change, and avoid treating all nonconvex models as nonsmooth. |
| 15. Clipping bounds each example's contribution — `clip-each-gradient-before-averaging` | Correct two-case formula and meaningful lab. Show why multiplying every coordinate by a common positive number scales the norm by that number. Explain max notation and how altered coordinate ratios change the average direction. |
| 16. Only one bounded summand changes at a fixed parameter — `prove-the-clipped-mean-sensitivity` | Correct proof, but triangle inequality is named rather than explained geometrically/algebraically. Show unchanged-term cancellation first. Move clipping-after-averaging counterexample to a separate new card so both arguments fit without compression. |
| 17. Specify whether the noise scale belongs to the sum or the mean — `calibrate-noise-on-the-average` | Correct calibration and sum/mean distinction; introduces noise multiplier late in a packed card. Retain all units, explicitly apply Gaussian theorem to a vector with Euclidean sensitivity, and show scaling of both standard deviation and variance. |
| 18. Fix the history before comparing gradients — `condition-on-the-training-history` | Crucial correct argument is too compressed for first-time conditioning. Explain history as the previously produced noisy values; conditioning as analyzing a specified common earlier output sequence; it is a proof comparison, not a claim that two actual runs share values. Separate post-processing inverse-event argument into a new card. |
| 19. A uniform minibatch estimates the full average — `estimate-a-gradient-with-a-random-batch` | Correct indicator/linearity calculation assumes understanding of uniform subsets and expected indicators. Add a preceding batch-selection card with a small count. Here explicitly express sampled sum with zero/one indicators, calculate their expected values and distribute a weighted average over a sum. |
| 20. DP-SGD clips, averages, adds noise, then updates — `put-the-dpsgd-steps-together` | Complete correct algorithm. Rewrite as connected full mechanism after all component explanations. State fresh batches may reuse a record at later steps, noise and sampling are independent, and only the final parameters are released. |
| 21. Calculate one noisy update — `work-through-one-noisy-update` | Sound worked step and lab. Define the difference between selecting a possible noise value for inspection and actually sampling the specified noise distribution. Retain step-by-step arithmetic and explain each operation's purpose. |
| 22. Compose the training steps — `compose-the-conditional-releases` | Averaging per-index-set event inequalities is asserted in a sentence. State the supplied adaptive-composition theorem with its fixed-history premise; show why a fixed sampled set gives equal or neighboring batches and averaging preserves inequality. Explain why analyzing the entire internal sequence suffices for final-model release. |
| 23. Use both terms of advanced composition — `retain-both-advanced-composition-terms` | Exact supplied theorem is correct. Explain the additional allowance and logarithm, identify parameters substituted, and show which terms grow with sqrt(T) and T. Keep theorem proof clearly outside the supplied lecture rather than suggesting derivation. |
| 24. Uniform sampling connects the included and excluded cases — `pair-uniform-batches-for-amplification` | Densest prerequisite failure: conditional branch probabilities, uniform subset coupling and counting all arrive together. Spread across three cards: branch probabilities and total probability, matching included old/new batches, matching included/excluded batches. Include a small n=4,m=2 pairing before the symmetry count. Retain exact lemma assumptions and hidden indices. |
| 25. Derive the amplified event bound — `derive-the-amplified-event-bound` | Correct but packed min/mixture argument. Introduce the minimum explicitly as the smaller of two numbers; derive both cases. Carry one event through P,Q; explain why weighted average exceeds its smaller input, then rearrange and invert exp with ln. Retain reverse neighbor direction and m=n boundary. |
| 26. Calculate the training budget — `calculate-an-amplified-training-budget` | Correct exact defaults. Preserve complete epsilon/delta bookkeeping, current controls, and note changing m changes both noise and total delta. Make the sequence calibration → sampling → composition explicit rather than asking reader to recall three disconnected formula locations. |
| 27. Separate sampling error from privacy noise — `separate-sampling-error-from-privacy-noise` | Independence/cross-term cancellation is a significant unexplained probability step. Add variance prerequisite with centered variable and two independent centered deviations. Then show sample-mean expansion, diagonal/cross terms, and independent noise variance addition; distinguish standard deviation from variance and qualify the asymptotic comparison. |
| 28. An accountant matches a mechanism to a privacy bound — `understand-what-an-accountant-certifies` | Joint/conditional densities and logarithm product rule are compressed into one sentence. Add a card deriving a two-step joint likelihood from conditional probabilities, defining continuous density and then the log-ratio sum. Retain accountant's role, full assumption checklist in prose, and define the named moment/Rényi methods qualitatively without inventing their absent theorem. |
| 29. Public pretraining changes the starting point — `state-what-pretraining-is-protected` | Good privacy-scope distinction and concrete raw-gradient leak. Explain pretraining/fine-tuning as two training stages before using the terms. Reconnect independent initialization to the previous common-history argument. |
| 30. Implement the mechanism the proof analyzes — `connect-the-proof-to-implementation` | Correct overhead and private-tuning scope. Define overhead and one aggregate versus individual contributions. Preserve the m-times-d calculation, clipping/noise tradeoff, fixed maximum steps, early stopping from private outputs and need to account for additional raw-data inspection. |

### Proposed 40-card sequence

All 30 old IDs survive. Ten new cards provide the missing prerequisites and space for the actual arguments; no theorem or required formula is removed to meet the cap.

1. Learning goal, model, records and the constant predictor (old 1).
2. Loss, distribution, expectation and population risk (old 2).
3. Empirical risk and ERM (old 3).
4. Derive the best constant prediction (old 4).
5. Generalization gap and risk lab (old 5).
6. Regularization and the meaning/limits of convexity (old 6).
7. NEW: fixed dataset, randomized training, output events and their probabilities.
8. State and interpret model-level approximate DP (old 7).
9. NEW: Gaussian random noise, sampling notation, center, variance and scale.
10. Output sensitivity and calibrated output perturbation (old 8).
11. Derive the loss derivative from a small change (old 9).
12. Gradient-descent direction and step-size lab (old 10).
13. Vector gradients and their length (old 11).
14. Objective perturbation, general linear term and exact scalar example (old 12).
15. NEW: parameter constraints and nearest-point projection.
16. Complete projected-gradient procedure (old 13).
17. Parameter smoothness versus changing a private record (old 14).
18. Individual gradient clipping and geometric lab (old 15).
19. Prove clipped-mean sensitivity with triangle inequality (old 16).
20. NEW: why clipping the average fails to give 2C/m sensitivity.
21. Calibrate gradient noise, sum/mean units and multiplier (old 17).
22. Fix the same earlier outputs before comparison (old 18).
23. NEW: why updating and projecting a private direction preserves privacy.
24. NEW: choose a uniform minibatch; within-batch versus across-step reuse.
25. Derive expected minibatch average with indicators (old 19).
26. Complete DP-SGD algorithm (old 20).
27. Calculate one noisy update with lab (old 21).
28. Compose fixed-history guarantees (old 22).
29. Apply the full advanced-composition theorem (old 23).
30. NEW: included/excluded events and their probability mixture.
31. Pair included batches before/after replacement (old 24, exact lemma retained appropriately across proof).
32. NEW: pair included and excluded batches and derive the two-case bound.
33. Derive exact amplified epsilon/delta (old 25).
34. Calculate complete training privacy budget with lab (old 26).
35. NEW: variance and why independent centered cross terms vanish.
36. Compare sample-mean error with calibrated privacy noise (old 27).
37. NEW: likelihood ratios of a two-step output sequence and log addition.
38. What a privacy accountant certifies; scope of advanced named methods (old 28).
39. Public pretraining, fine-tuning and central privacy (old 29).
40. Implementation costs, clipping choices and additional private accesses (old 30).

### Correctness/source commitments for rewrite

- Keep one-record replacement adjacency, fixed size m, uniform without replacement within a batch, fresh sampling across steps and hidden sample indices. Do not silently substitute Poisson sampling or shuffled epochs.
- Preserve the explicit 2C/m clipped-average proof and the distinction between parameter change and record change.
- Preserve all seven formal learning boxes and five lab hooks. No new required official exercises exist in this chapter; do not relabel original teaching calculations as homework.
- Gaussian and adaptive-composition results are supplied theorems with their exact assumptions; explain their application, not an invented complete proof.
- Preserve source corrections: convexity does not imply a unique optimum; nonconvexity does not imply nonsmoothness; initialization must have a well-defined data-independent law; generic Gaussian objective perturbation does not follow from CMS11; source utility shorthand lacks necessary conditions.
- Explain realistic model leakage briefly when motivating private training, without expanding into the excluded Membership Inference Attacks deck. The source's dated benchmark numbers and unqualified utility asymptotics remain excluded/qualified rather than presented as current guarantees.
- Retain exact advanced-composition positive term and additional delta allowance. Do not assert the lecture's rough moment-accounting scaling as a theorem without the missing parameter convention.
- The old review's lack of learner-facing “coins” in Private Learning does not imply the deck is fully accessible: conditional probabilities, density factorization, variance, convex sets and symbol readings remain concrete gaps.

## Independent second readings

Each course received a second sequential reading in addition to its author’s source audit. Concrete findings were corrected in the visible sequence:

- MPC now defines polynomial, coefficient and degree before polynomial preprocessing. Its online simulator and refreshed-output argument were checked against the stated preprocessing and coalition assumptions.
- Differential Privacy’s second reader checked every current formula and homework application. The resulting edits explain graph terminology and the triangle-inequality bound on a vector mean before using them.
- Approximate DP’s second reader checked all 40 cards against the lecture, homework and endterm. The rewrite includes the lecture’s comparison rates and the stable-learner block scaling; Gaussian parameters are introduced before the density, and the impossible-output interpretation is qualified for discrete outputs.
- Data Anonymization’s second reader checked the general SVD argument as well as both reconstruction approaches. Premature statistical terminology was replaced by its direct meaning, an unnecessary variance/standard-deviation comparison was removed, and the early linear-program label was deferred until the method is taught.
- Private Learning’s second reader checked all 40 cards, including the fixed-history proof, uniform-batch pairing, amplification algebra and variance expansion. Early expectation wording now explicitly distinguishes a discrete weighted sum, and the first reference to best-fitting parameters avoids unexplained optimization terminology.

These readings found and repaired specific gaps; they are not a guarantee that every reader will have no questions.

## Verification of the initial 40-card rewrite

The final complete build and checks passed on 11 December 2026:

- `npm run build:teaching` regenerated all five courses and the separate HW6 reader successfully.
- `npm run test:content` passed across the repository, including the five rewritten courses and the unchanged earlier PETS/CS279 readers.
- `CHROMIUM_PATH=/tmp/chromium npm run test:teaching` exited successfully after the structural checks, MPC numerical checks and all five browser suites.
- A direct comparison with baseline `958eec28ee3e0f37782cfec657584c1975fffdd4` confirmed that all 150 previous card bodies were rewritten, all 150 identifiers survive, and each course adds exactly ten cards.
- `git diff --check` passed. The shared reader CSS and established text sizes were not changed.

| Course | Slides | Measured reading states | Measured interactive layouts | Maximum page height at 320×568 | Maximum screen heights |
| --- | ---: | ---: | ---: | ---: | ---: |
| Secure MPC | 40 | 480 | 17 | 1702 px | 2.996 |
| Differential Privacy | 40 | 480 | 23 | 1701 px | 2.995 |
| Approximate DP | 40 | 480 | 23 | 1684 px | 2.965 |
| Data Anonymization | 40 | 480 | 21 | 1701 px | 2.995 |
| Private Learning | 40 | 480 | 26 | 1697 px | 2.988 |

All 2,400 measured reading states and 110 interactive layouts passed. Every course had zero over-height cards, overflowing formulas, horizontal page overflows, mathematics-scale failures, interactive-layout failures and JavaScript errors. The maxima include expanded optional answers and bottom-navigation clearance; the three-screen limit at the smallest viewport is 1704 px.

The tests used Chromium 158.0.8127.0 at 320×568, 320×650, 375×650, 375×812 and 1280×900, plus explicit Noto Sans and DejaVu Sans checks at 320×568. Both ordinary text (19.6533 px) and source-box text (16.9867 px) retained their established sizes. These are browser viewport tests, not physical Safari/iPhone tests.

The tests also checked navigation, historical bookmarks and route redirects, static reading without JavaScript, and exact numerical examples. MPC arithmetic checks exhaustively covered field-17 Beaver/square/polynomial/MAC calculations and Shamir triples/candidate secrets. Representative dense phone screenshots were inspected separately from automated geometry measurements.

Publication uses the existing five routes and the updated homepage. The checked-in HTML is generated from the reviewed content modules; source PDFs are not published. The deployment and live-page verification are reported with the release, separately from these local check results.

## Contextual review before publication

The complete 200-card rewrite was recovered at commit `ba86fefca341216ccb152c7044459fdcd0dae20f`; no source recovery or reattachment was needed. The user requested another contextual teaching review and explicitly authorized publication once that review was fulfilled. This pass reread the entire sequence of every course against the relevant typed lecture, homework and endterm sources. The opening chapters of the official Stanford [CS229 notes 1](https://cs229.stanford.edu/notes_archive/cs229-notes-all/cs229-notes1.pdf) and [notes 2](https://cs229.stanford.edu/notes_archive/cs229-notes-all/cs229-notes2.pdf) served as an exposition reference: introduce a concrete problem, define its objects, work through the mathematical step and explain its consequence. Their wording was not copied.

This review found further issues despite the earlier review. The changes address complete explanations, examples, notation and dependent conclusions, rather than only substituting words in isolated sentences.

### Secure MPC

- Rebuilt the progression from local multiplication's missing cross-products to preprocessing, masks, the Beaver identity and the complete protocol. The whole sequence and its visible controls now use the lecture's \(x,y,\delta,\varepsilon\).
- Reworked random execution, independence, conditioning, mask privacy and simulation together. The counting argument considers full component lists, including observed product shares; it does not infer joint privacy from separately uniform messages. The test/acceptance interpretation and an inverse-square counterexample clarify negligible error.
- Authentication uses HW6's key \(a\), tags \(t,u\) and check components \(z_i\), with the changed role of the key letter explained. The copying-commitment example explains why hiding and binding alone do not ensure independently chosen messages.
- Restored \(f(X)\), \(a_j\), \(\lambda_i(X)\), HW6's encoded base \(h\) and polynomial \(\omega\), and signer count \(N\). Interpolation is motivated by the required values of the basis polynomials, with existence and uniqueness arguments; the matrix formulation begins with two explicit equations. The exponent example only identifies \(\omega(0)\) with the secret after specifying that \(\omega\) is the corresponding Shamir polynomial.
- All 16 HW6 subquestions were checked against their actual statements. The distinctions concerning preprocessing, the added zero-sharing refresh, malicious-security assumptions and threshold-signature proof scope remain explicit.

### Differential Privacy

- Rewrote the full randomized-response sequence with the source's truthful probability \(1/2+\gamma\) and report \(y_i\). The explanation derives the probability of reporting one, the bias correction, the estimator, its accuracy and the complete conversion between \(\gamma\) and \(\varepsilon\). Visible controls use the same notation; the existing internal slider parameter still represents truthful probability.
- Clarified the trusted-curator model and the conditional-probability chain rule before adaptive composition. The proof uses the same given history while allowing actual executions to have different histories.
- Corrected the meaning of clustering sets: they contain indices, and records are selected using those indices. Data-independent initialization is explicit in the iterative privacy argument. The uniform-noise counterexample calculates the distinguishing event's positive probability.

### Approximate DP

- Connected the lecture's indexed privacy-loss function to the fixed-pair abbreviation \(\ell(y)\), then to the random value \(L=\ell(Y)\). The event proof, counterexample, Gaussian derivation and vector calculation use this distinction consistently.
- The common-randomness proof explains that each analytical run still has the prescribed mechanism distribution; it does not require actual executions to share randomness. The binary-mean lower bound now defines the mean and explains telescoping of intermediate event probabilities.
- Expanded the norm proof by counting how often each square appears. The independent-noise argument explains why a cross term averages to zero by fixing one draw, averaging over the other, then averaging again. The Gaussian shape remains a supplied fact separate from the variance calculation.
- Restored the Gaussian noise coordinates \(Y_j\), source per-release composition parameters \(\varepsilon,\delta\), \(\mathrm{OPT}(D)\), histogram estimates \(\widetilde c_j\), and original stable-learner sample size \(n=tm\). The histogram theorem is explicitly applied with input size \(t\). The accuracy symbol \(\beta\) is explicitly mapped to the lecture's utility-only \(\delta\).
- Removed the misleading suggestion that approximate DP universally bounds the probability of loss above \(\varepsilon\) by \(\delta\). Explained proportional weights, probability normalization and the direction of numerator/denominator bounds in the selection proof. All assumptions, the positive Gaussian-loss mean and the stable-learner feasibility conditions remain.

### Data Anonymization

- Corrected the actual scope of HW7 Q1(b): secure computation cannot hide the minimum-salary identity when that identity is expressly the requested answer. Diagnosis-count subtraction is identified as a separate example.
- Rebuilt the entire partial-profile sequence around the actual homework. Q2(a) samples \(k\) distinct positions and derives the probability bound, including its \(\alpha\) form. Q2(b) requires a sufficiently similar row and permits any surviving match; it does not require all rows to be separated. Q2(c) adds the sparse-database condition and obtains exact recovery. Natural logarithms and the inequality reversal are explained locally.
- Introduced the original predicate query \(f_\phi(D)\) before the vector shorthand. The guessed vector \(\widetilde{\boldsymbol s}\) and mistake sets \(S_0,S_1\) now follow the lecture throughout the all-subsets and random-query arguments.
- Corrected the row-versus-column explanation of orthogonal products. The least-squares derivation explicitly explains why every transformed coordinate may be chosen and mapped back to an original vector.
- An independent second reader checked all 40 cards and the full reconstruction chain against the lecture, HW7 and original Dinur–Nissim Theorem 3. That read caught another homework attribution: first-bit disclosure belongs to Q1(d). It also corrected the two-database proof: its error counts sum to **at least** \(n-1\), because a wrong guess at the shared first position adds two further mistakes. These fixes are present in the course.

### Private Learning

- Clarified the transition from the toy population's specified probabilities to unknown real population risk and the empirical estimate. Regularization is motivated before its penalty formula, and the derivative keeps the full loss arguments.
- Rewrote objective perturbation with the lecture coefficient \(b\) itself, instead of an unexplained \(B/n\) reparameterization. The optimizer, coefficient variance and resulting output-noise calibration are derived together. The general CMS11 theorem is not claimed to justify arbitrary Gaussian perturbations.
- The nonempty, closed, convex projection assumptions are supplied as a sufficient condition for a unique nearest point; they are not falsely attributed to the typed algorithm.
- Reworked clipping, the concrete direction change and the common-history argument together. Explicit bridges explain the clipped-gradient superscript, step-indexed batch and per-batch privacy parameters. The density factorization and privacy-loss composition retain conditional histories and do not equate approximate privacy with a universal loss-tail bound.
- A separate reader re-derived objective perturbation, clipped-mean sensitivity, included/excluded batch pairings, the two-case amplification inequality and conditional density factorization. The source-specific corrections were checked against the primary CMS11 and Balle–Barthe–Gaboardi papers. No further blocking mathematical defect was found.

### Review limits

The courses contain connected teaching explanations, source checks and complete worked arguments within their stated scope. Supplied theorems are identified rather than presented as proven from a toy example. A mathematical and editorial review cannot establish that every learner will understand every sentence without asking a question. Automated rendering checks likewise establish behavior only for the tested configurations.


### Final verification after the contextual revision

The complete authoring build and repository content checks passed. After correcting the final composition example's measured height, `CHROMIUM_PATH=/tmp/chromium npm run test:teaching` exited successfully for the complete current set, including all five browser suites and the retained MPC/HW6 arithmetic checks. No course edits followed that successful run.

| Course | Slides | Reading states | Interactive layouts | Maximum page at 320×568 | Screen heights |
| --- | ---: | ---: | ---: | ---: | ---: |
| Secure MPC | 40 | 480 | 17 | 1703 px | 2.998 |
| Differential Privacy | 40 | 480 | 23 | 1701 px | 2.995 |
| Approximate DP | 40 | 480 | 23 | 1698 px | 2.989 |
| Data Anonymization | 40 | 480 | 21 | 1701 px | 2.995 |
| Private Learning | 40 | 480 | 26 | 1703 px | 2.998 |

All 2,400 reading states and 110 interactive layouts passed with zero over-height pages, overflowing formulas, horizontal overflows, math-scaling failures, browser errors or interactive-layout failures. These measurements include expanded optional answers and bottom-bar clearance. The three-screen limit at 320×568 is 1704 px. Ordinary and source-box text remain 19.6533 px and 16.9867 px respectively; shared typography and reader assets are unchanged from the published baseline.

The tested Chromium version is 158.0.8127.0. Viewports were 320×568, 320×650, 375×650, 375×812 and 1280×900, with additional Noto Sans and DejaVu Sans runs at 320×568. Navigation, retained bookmarks, redirects, no-JavaScript reading and numerical interactions passed. Representative narrow-screen pages and the revised controls were also visually inspected.

A fresh comparison with published baseline `958eec28ee3e0f37782cfec657584c1975fffdd4` confirmed all 150 original card identifiers survive, all 150 original card bodies differ from that baseline, and each deck contains exactly 40 cards. All 44 formal source items remain mapped. `git diff --check` passes. The release contains the generated teaching pages, their authoring sources and review documentation; none of the supplied lecture or solution PDFs is added to the published repository.
