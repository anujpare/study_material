# Anonymization: fresh rewrite and continuous-reading review

## Work completed

All 40 teaching bodies were written again from blank after rereading the complete 12-page anonymization lecture and HW7 Q1–Q3. Mathematical formulas, assumptions, the 40 existing IDs, four mapped formal statements, and interaction hooks were retained. No previous explanatory body was used as the new draft. The source-page introduction was also rewritten.

The `original-linear-program` card now immediately follows `all-candidates-at-once`. This makes the cost of binary search motivate fractional feasible guesses, before the homework introduces least squares. The generated `requires` chain follows the new order. Navigation headings, section labels, and source references were shortened to leave space for the actual explanation. Typography and shared reader code were not changed.

The first two drafted cards were sent to root for prose calibration before implementation. Root approved the direction and requested an explicit candidate-list qualification in the hash example; that qualification is present.

## Findings from the generated-deck reread

The complete rendered prose was extracted with mathematical labels intact and read in course order. This found issues that the structural and browser checks could not find:

- The count example initially said that “everyone else” was unaffected, which could inadvertently include Alice. It now says exactly six patients other than Alice have the diagnosis.
- The attribute-disclosure example initially moved Alice from the group in its forties to the other pair without explicitly changing the hypothetical. “Suppose instead” now establishes the second case.
- The profile control referred to a “prefix” without needing that term. It now says that positions are exposed from left to right.
- The sampling calculation needed the reason the conditional fractions multiply. The text now says that each agreement retains a fraction of the sequences still possible.
- `normalized`, `binary vectors`, and the interaction's `transcript` are introduced where used. The witness controls now say “Extra ones” and “Missing ones” instead of introducing additional labels for the two error directions.
- The random-query product bound now explicitly concerns independent **count differences** and their necessary compatibility intervals. This avoids suggesting that actual noisy replies need independent errors.
- Matrix multiplication now follows the contribution of an input through an intermediate coordinate before writing the general coefficient sum.
- The binomial point-mass bound refers to the probability of a particular **sum value**, and explicitly states that its input bits are independent and equally likely zero or one.
- Padding now explains the bound on the next power of two using the preceding power.
- “Converse” was removed from the large-noise example, because an unexplained logical term added nothing to the inference.

These are teaching corrections, not deductions from a passing test.

## Paragraph-level review in reading order

| Card | How its paragraphs develop the question |
| --- | --- |
| `released-answer` | Establishes the hospital's disclosure decision and the curator/analyst roles. The published count and outside knowledge then determine Alice by subtraction. The actual minimum-salary homework applies the same limitation to an expressly requested output. |
| `pseudonyms-and-linking` | A replacement label leaves a concrete question about the remaining attributes. Alice's known age and postcode supply the unique match. The final paragraph gives a distinct, fully specified label-guessing route: a hash, a candidate list containing the original, and a unique match within that list. |
| `k-anonymity` | The preceding unique match motivates repeated quasi-identifier patterns. The formal row-count condition is followed by the same four ages under exact values, ranges, and suppression. The interpretation retains minimum-group and unequal-identity-probability qualifications. |
| `attribute-disclosure` | Starts with the existing cancer pair, so the learner can infer the diagnosis without naming a row. A clearly changed hypothetical introduces a heterogeneous pair, where independently established information removes one option. The vaccination limitation explains why the exclusion needs evidence. |
| `release-intersection` | Both tables constrain one unchanged fact. Sets are introduced only to record those options; their intersection is then calculated. The last paragraph states exactly which presence, matching, and unchanged-diagnosis assumptions make that operation valid. |
| `algorithm-aware-release` | The algorithm's smallest-interval promise is introduced before the deduction. Moving either endpoint inward explains why each endpoint must be an actual age. The two-person condition identifies both ages, while the fixed-decade comparison limits the inference to the stated algorithm. |
| `partial-profiles` | Known transactions motivate row comparison. Vector, position, and coordinate notation describe that concrete comparison. The interaction reveals why another observed entry can remove a candidate, before the text changes explicitly from left-to-right observations to randomly chosen distinct positions. |
| `sampling-without-replacement` | The first and second observations establish ordinary and conditional agreement probabilities. Keeping a fraction of the remaining possible sequences explains their multiplication. The exact product/set-count ratio, impossible case, algebraic upper bound, homework substitution, and numerical example remain visible. |
| `linking-probability` | The actual target is a similar row, so the proof concentrates on eliminating far rows. The union bound handles every competing row. Logarithms are introduced to solve the resulting inequality, including the negative-denominator reversal. Any surviving match then achieves the required approximate result. |
| `sparse-profile-linking` | Explains why approximate recovery can still return a different row. The sparse-database condition rules out close alternatives for most uniformly selected targets. Combining this failure with sampling failure yields the exact-recovery guarantee without independence. |
| `aggregate-constraints` | The move away from released rows motivates group statistics. Mean and median are translated into equations before solving for the oldest age. The control demonstrates the remaining degree of freedom, and the final paragraph counts the 31 possible integer triples instead of implying unique recovery. |
| `differencing` | Overlapping groups motivate bit notation and the indexed sum. Separating one patient's contribution explains cancellation. Both errors are retained when the answers become noisy, creating the need for the next explicit error model. |
| `query-model` | Begins with the source's public-record/private-bit model. A predicate selects contributions to the source query before vector shorthand is introduced. Normalization is explained in the same example, and unrestricted subset access is stated as an interface assumption. |
| `bounded-error` | Introduces the reply and signed error through the curator's perturbation. The two singleton reply intervals turn the error promise into an explicit distinguishability calculation. The final paragraph retains arbitrary dependence and the conversion to count units. |
| `blatant-nonprivacy` | The reconstruction task motivates binary vectors and Hamming distance. The formal definition is followed by the mistake-fraction limit and contrasting examples. The success-probability limit and every-database requirement are explained separately. |
| `all-subset-attack` | Every subset becomes a collection of consistency tests. The theorem supplies the target guarantee, and feasibility describes the actual search. The true database proves existence; the two mistake directions motivate the proof on the next card. |
| `four-en-proof` | A shared reply first produces the two-error distance bound. Source sets `S0` and `S1` then isolate extra and missing ones. Adding these disjoint counts proves the bound, and the final paragraph explains why the attacker need not know the proof's separating sets. |
| `reconstruction-budget` | The two error directions produce the maximum subset discrepancy. The midpoint establishes sufficiency of sharing replies, complementing the preceding necessity proof. The interaction and fixed-percentage example then interpret exactly what the bound permits. |
| `linear-query-theorem` | Exponential query growth motivates the second theorem. The error-rate condition is translated into a product tending to zero. The final paragraph distinguishes a small query count from the still-expensive binary search, without listing unfamiliar future algorithms. |
| `random-query-counting` | Testing a fixed wrong guess motivates independent random inclusion. Matching positions vanish from the difference. Complementing each negative contribution produces a shifted sum of independent bits, whose binomial probabilities are obtained by counting patterns. |
| `random-query-separation` | The question is whether the count difference falls in the compatibility interval. The supplied binomial maximum-mass tool states its inputs and bound. A fixed shift preserves probabilities, and counting interval integers yields the one-query bound before motivating simultaneous rejection. |
| `all-candidates-at-once` | A shrinking tolerated fraction is chosen and its algebraic convenience explained. Independent **differences** give the repeated-query bound. The union over all binary candidates and the eventual exponential bound establish both vanishing failures and vanishing mistake fraction. |
| `original-linear-program` | Binary-search cost motivates real-valued guesses. The same consistency promise becomes two linear inequalities. The original paper's guarantee for fractional feasible solutions is explicitly supplied rather than claimed from the binary proof, and its query count is retained. The final paragraph motivates least squares as the next method. |
| `linear-system` | Queries motivate a coefficient table, with explicit record/query indices and normalization. One row calculation explains matrix–vector multiplication before the vector equation. Squared mismatch motivates Euclidean length and the least-squares objective. |
| `multiply-matrices` | A coordinate's contribution through an intermediate step derives the product rule. Transposition is motivated by comparing columns and checked numerically. Identity and inverse explain what it means to undo a computation. |
| `orthogonal-transformations` | Error tracking motivates length-preserving changes. Perpendicular unit rows/columns give the identity relations. Expanding each square into all pairs and eliminating cross terms proves length preservation. |
| `singular-values` | The need to track inversion's effect motivates the supplied SVD theorem. Every factor's dimensions and role are explained in operation order. A numerical scaling example precedes the full-column-rank assumption and the positive minimum scale. |
| `pseudoinverse-least-squares` | Reciprocal scales motivate the pseudoinverse. Factor cancellation proves the left inverse. Changing residual coordinates splits the objective into adjustable squares and a fixed remainder; setting each adjustable square to zero proves least-squares optimality. |
| `general-reconstruction-error` | Substituting noisy replies separates truth from transformed error. Tracking that error through the three SVD factors produces the squared sum. The two inequality operations and square root prove the general bound, then bounded reply coordinates supply the final expression. |
| `normalization-correction` | The preceding error formula motivates checking which matrix its singular values describe. The homework premise remains conditional. Dividing the matrix by the database size changes its scales, and the worked substitution plus counterexample exposes the missing normalization. |
| `orthogonal-signs` | The need for calculable scales motivates the added Hadamard construction. Repeated copying and sign reversal produce the matrix. The row–column rule proves the block relation, then induction and symmetry give both row and column products. Query legality is the next obstacle. |
| `legal-subset-queries` | The forbidden negative coefficients motivate doubling a positive-subset sum and subtracting the total. Both coefficients are checked. The same operation is then applied to errors, deriving `3E` and explicitly retaining dependence from the reused total. |
| `invert-the-answers` | The known column products motivate the exact inverse factor. Substitution recovers truth plus a specific error vector. This is then interpreted as a direct computation whose operation count is polynomial, with rounding still deferred. |
| `reconstruction-error` | The known error vector is expanded into coordinate pairs. Row orthogonality eliminates cross terms. Bounding the remaining squares yields the deterministic error guarantee, without relying on stochastic cancellation. |
| `round-to-bits` | The original bit-valued goal motivates thresholding, including a tie convention. Both error directions require at least half a unit of coordinate error. Their squared contributions bound the number of wrong bits, and substitution of the rate condition yields the required vanishing fraction. |
| `padding-general-sizes` | Missing power-of-two sizes motivate known-zero padding. The preceding power proves the fewer-than-double size bound. The original query denominator is retained; the inverse factor and squared-error calculation establish the same guarantee for the real coordinates. |
| `reconstruction-experiment` | A fixed four-bit database is carried through legal subsets, original replies, chosen errors, signed conversion, and the first estimate. The control calculates the remaining estimates and compares the actual length with the proved bound, without pretending to estimate random success rates. |
| `reconstruction-in-practice` | Aircloak explains how the actual interface supplies useful approximate random-subset constraints. Census connects overlapping published statistics to the earlier age example. Baseline guessing and named-person linkage then delimit what successful reconstruction means. |
| `large-noise-counterexample` | The reconstruction results motivate asking whether large errors suffice for privacy. Explicit count units and both possible noise values produce disjoint reply sets. The decoder recovers every bit, and the DP transition answers the actual table-versus-algorithm homework distinction. |
| `individual-privacy` | Disclosure of the first person's bit motivates checking the weakness of the near-total definition. Two identical-release databases force a common guess distribution. The combined-error lower bound makes sufficiently accurate guess sets disjoint, preventing the required every-database success probability while one person remains fully exposed. |

## Mathematical scope retained

- Four formal source statements remain mapped, with the source assumptions and asymptotic conditions.
- HW7 Q1(a–d), Q2(a–c), and Q3(a–d) are represented. Q2(b) gives approximate recovery; only Q2(c) uses sparsity to conclude exact identity.
- Distinct-coordinate sampling retains the exact finite probability and its power upper bound.
- The source predicate query precedes the vector shorthand; the denominator is always the original private population size.
- The all-subsets proof uses both `S0` and `S1` and counts both sides of reply error.
- The `n`-random-query argument is a simultaneous binary-candidate existence proof. It is not claimed to prove the original paper's fractional LP guarantee.
- Original Dinur–Nissim Theorem 3 uses `n(log n)^2` random queries. That separate theorem is supplied, not reconstructed from a binary union bound.
- The binomial maximum-mass bound and SVD existence theorem are supplied tools. Their assumptions and applications are taught; their complete general proofs are not claimed.
- The general full-column-rank least-squares minimization and error bound are derived, rather than replaced by the Hadamard special case.
- HW7 Q3(d)'s normalization omission is retained as a correction. Its square-random-matrix premise remains conditional.
- The explicit Hadamard attack retains legal zero–one queries, shared-total error `3E`, the squared-error rounding argument, and general-size padding with the original denominator.
- The first-bit counterexample's combined error is **at least** `n−1`, not necessarily equal to it.

## Verification

The final content and browser results are appended below after the final rendering run. Browser checks establish the tested rendering, navigation, equations, and interactions; they do not prove that every student will understand the chapter without questions.


### Independent first-reader review

The independent reviewer read all forty cards in order, including the later Hadamard, rounding, padding, and randomized-attacker arguments. Two substantive context repairs followed that reading. The move from the fractional linear program to least squares now explicitly releases the earlier interval restriction: the least-squares estimate may have arbitrary real coordinates, and rounding later returns bits. The generic matrix example now uses a separate matrix \(\mathbf M\), leaving \(\mathbf B\) for the binary query selections; its summation index is distinct from the inner dimension. The inverse explanation also says “when it exists.” The reviewer found no further necessary coherence repair in the remaining sequence.

The source record now states HW7 Q3(a)'s actual normalized predicate rows. Naming the raw binary selections \(\mathbf B\) is our explanatory shorthand, which gives \(\mathbf A=\mathbf B/n\); the homework does not introduce that raw-matrix symbol itself. The conditional singular-value premise and the missing normalization in Q3(d) remain explicit.

### Final verification results

- `python3 scripts/course_build.py anon` completed: 40 cards in 7 sections, 360 rendered MathJax expressions, and 4 mapped source statements.
- `python3 tests/teaching_courses_content.py anon` passed: all 40 cards, the 4 source statements, ordered prerequisites, and local mathematics/assets were present.
- `git diff --check -- scripts/anonymization.py docs/data-anonymization` passed.
- `CHROMIUM_PATH=/tmp/chromium node tests/teaching_courses_browser.cjs anon` completed the final browser run. Its report covers 480 reading states and 21 interactive layouts. The maximum complete page height is 1694 px at a 320×568 viewport, or 2.982 viewport heights, including the page clearance used by the test. The maximum card body height is 1578 px.
- The final report has zero tall cards, formula overflows, mathematics scale errors, page overflows, JavaScript errors, or interactive layout failures. It includes the expanded answer states and the alternate Noto Sans and DejaVu Sans font runs.
- I visually inspected the final narrow DejaVu Sans screenshot of `all-subset-attack` and the interactive `reconstruction-experiment` screenshot. Both retain readable full sentences, displayed equations, and the intended source/control structure. Their results are consistent with the measured layout checks.

The final report is `/tmp/pets-teaching-courses/data-anonymization/layout-report.json`; the browser log is `/tmp/anon-browser-check.log`. No typography or shared framework changes were used to obtain this result. The preserved supplied theorem boundaries above are the remaining intentional limits of the derivations, rather than unannounced proof steps.

### Cross-deck review delivered to the owner

I independently read all forty newly rewritten MPC cards, their practice explanations, and their interaction helpers without editing that deck. I reported first-reader gaps concerning fixed-input probabilities, owner/holder indices, the public-constant versus hidden-input interaction, simulator sampling, polynomial indices and coefficients, and the order of the group/signature prerequisites. After the owner implemented the contextual repairs, I reread those repaired passages in sequence and found no further necessary change. This prose review is separate from the owner's reported browser pass.
