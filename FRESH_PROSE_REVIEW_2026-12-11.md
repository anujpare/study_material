# Complete explanatory rewrite after the rejected publication

## What this record covers

The learner rejected the writing published at `f429b2f0b414b687a184c6d8a3b1217d7d108bce`. Its probability introduction named randomized algorithms, distributions, uniform choices, independence, views and joint distributions in succession, without a concrete argument connecting them. Similar paragraph structures occurred throughout the five courses. Earlier structural and browser checks did not establish that the prose was teachable.

This revision replaces the explanatory bodies of all **200 cards**, with **40 cards in each course**. The assigned source mathematics, corrected assumptions, existing routes, card IDs, legacy bookmark aliases, typography and interactions remain the inventory. All MPC worked checks were also rewritten. A comparison with the rejected publication confirms that every card body changed and every current card ID was retained. This comparison checks replacement coverage, not writing quality.

The complete typed lecture sources, applicable homework solutions and actual endterm questions were reread before drafting. The old prose was not the new writing template. Draft opening passages were reviewed before the remaining sections were written. Each completed course then received an author reading and an independent consecutive reading. After phone-layout revisions, affected contexts were read again.

## How the teaching sequences changed

### Secure MPC

The opening begins with a calculation that three people want to perform without exposing their inputs. A concrete message for a private bit then establishes what a randomized operation does. Disclosing the random selection exposes the bit even though either message alone has the same probabilities for both inputs. Only after that deduction does the chapter introduce the complete view and joint distribution. The simulation definition answers the question raised by this example. Independence is introduced where random share generation actually requires it.

The arithmetic sequence develops the distinction between local addition, public scaling and multiplication of two hidden values. The local-gate experiment now belongs with the missing cross terms, rather than appearing inside the public-constant explanation. The prepared product, its algebra, the transmitted differences, their conditional whole-list distribution and the simulator form one argument. Final zero-sharing is explicitly a teaching addition and its simulator randomness is specified.

Threshold sharing begins with the recovery problem created by an unavailable holder. Interpolation constructs the desired polynomial before the matrix notation describes the same problem. The signature section introduces authorization and verification before using them to motivate group operations. Unused pairing terminology remains in source records rather than interrupting the argument.

The independent reading found and repaired fixed-input versus posterior probability wording, the changed meaning of component indices, an undefined complexity hypothesis in a check, the missing explicit simulator choices, an unannounced constant-coefficient renaming, unspecified point indices, the group-operation prerequisites, and ambiguous references to the public versus secret signing key.

### Differential Privacy

One university survey connects exact disclosure, randomized outputs, events, the universal comparison, sensitivity, noise and accuracy. Rounding a saved answer motivates post-processing; a follow-up question motivates conditional composition. The histogram then supplies a concrete reason to compare whole vectors and to distinguish fixed questions from questions chosen after observing noise. Randomized response follows from a change in whom the student trusts.

The final reading restored the coordinate meaning of a vector average, the bound on its norm, and an omitted positive-factor division in the sample-size calculation. It also clarified the meanings of high and low, position-by-position exclusive-or, impossible earlier answers, and the transition from observed report averages to their expected values.

### Approximate DP

The survey's rare-output problem motivates the additive allowance. Event aggregation and a direct-disclosure mechanism prevent treating that allowance as an automatic probability of a protected or unprotected execution. Privacy loss then arises from comparing evidence at one answer. A supplied tail criterion is proved sufficient by splitting an event, and a binary counterexample explains why it is not necessary.

The Gaussian sequence develops vector length, the density, scaling, the log-ratio and its positive mean before calibration and accuracy. Later sections follow three concrete tasks: selecting a popular course, publishing only sufficiently supported categories, and choosing a stable learned rule from independent blocks. Both normalization factors and the error caused by suppressing a real count remain visible.

Independent review repaired the binary example's ambiguous “zero probabilities,” specified positive probabilities under both neighbors before logarithmic transcript factorization, and removed a false implication that approximate epsilon is a pointwise maximum privacy loss. The rate table's parameter regime and the distinction between a supplied exact theorem and the proved conservative calibration remain explicit.

### Data Anonymization

The hospital's disclosure decision leads to matching rows, repeated identifying patterns, attribute disclosure and combinations of releases. Aggregate answers become equations before the reader is asked to reconstruct records. Random-subset separation leads to simultaneous rejection of incorrect candidates. Its computational limitation motivates the original linear program, which now precedes the least-squares alternative.

Matrix multiplication, transposition and length preservation are explained before SVD. The pseudoinverse is used to minimize an explicitly unconstrained squared residual. The general error bound is derived separately from the added Hadamard construction, whose signed queries are converted into legal subset queries before inversion and rounding.

The readings corrected an ambiguous count premise, an unannounced change of hypothetical, premature vocabulary, a missing explanation of conditional probability multiplication, the distinction between independent query differences and potentially dependent reply errors, and reuse of a binary query matrix as an unexplained nonbinary example. They also made the removal of the earlier coordinate constraint explicit before unconstrained least squares. Source records now describe the actual predicate-over-database-size normalization instead of attributing our raw-matrix notation to the homework.

### Private Learning

A school choosing a constant score prediction supplies the running problem. Loss compares candidate predictions; future students motivate population risk; unknown population probabilities motivate the empirical average. The fitted mean then supplies a calculable privacy example. Derivatives arise from changing that same prediction, and clipping responds to the exact failure of a raw-gradient sensitivity bound.

Noise calibration, common-history comparison, post-processing, batch sampling, composition and amplification form a continuous privacy argument. The four-card amplification proof obtains both necessary comparisons before combining them. Sampling variation and privacy noise are separated by an explicit variance calculation. The accounting section derives the exponential-moment tail implication while identifying the further conversion results it does not prove.

The independent reading corrected an unsupported implication that regularization improves the running example; the chapter now shows that this shrinkage worsens its population fit. It explicitly reuses the mean-minimization proof for the population optimum and includes projection in the history equation corresponding to Algorithm 1. Norm, batch, adaptive choice, identity matrix, centered deviations and fresh independent noise are introduced where used.

## Final verification and its limits

The completed revision passes `npm run test:content` and `CHROMIUM_PATH=/tmp/chromium npm run test:teaching`. The latter runs every compact course independently, along with the content and MPC arithmetic gates. Across the five courses, the browser checks cover **2,400 reading states and 110 interaction layouts** in Chromium 158.0.8127.0. All measured height, equation-width, page-width, font-scale, interaction and runtime-error checks pass.

| Course | Cards | Mapped source items | Reading states | Interaction layouts |
| --- | ---: | ---: | ---: | ---: |
| Secure MPC | 40 | 9 | 480 | 17 |
| Differential Privacy | 40 | 11 | 480 | 23 |
| Approximate DP | 40 | 13 | 480 | 23 |
| Data Anonymization | 40 | 4 | 480 | 21 |
| Private Learning | 40 | 7 | 480 | 26 |

The rendering checks include the established 320×568, 320×650, 375×650, 375×812 and desktop configurations, plus the narrow-screen Noto Sans and DejaVu Sans cases. Optional answers are expanded for measurement. The three-phone-height limit and original teaching font sizes remain enforced; required reasoning is visible rather than hidden to fit the limit.

These are separate kinds of evidence. Source comparison supports coverage and fidelity. Consecutive readings support the editorial judgment and record specific corrections. Browser tests establish the tested rendering and behavior. None establishes that every learner will understand every passage without a question, and the browser tests do not represent a physical Safari/iOS session.

Detailed author and independent-reading records are retained in `reviews/fresh_dp_notes.md`, `reviews/fresh_anon_notes.md`, and `reviews/fresh_learning_notes.md`. The earlier audit remains as a historical source-correction record, with its rejected prose status marked explicitly.
