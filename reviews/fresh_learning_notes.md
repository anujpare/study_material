# Private Learning: complete prose rewrite and first-reader review

## Scope and source reading

I rewrote the explanatory bodies of all 40 cards in `scripts/private_learning.py` from a blank draft, preserving their IDs, source formulas and assumptions, seven formal source items, and five interactive experiments. The previous mathematics and source-correction records were used as an inventory; the previous explanations were not a prose template. Control labels and formula outputs remain where they identify the same mathematical operation.

I independently reread all eight PDF pages of lectures 29–30 through the supplied extraction, together with the exact approximate-DP definition, Gaussian calibration and basic/advanced composition statements from lectures 26–28. I also read the first four pages of the official CS229 linear-regression notes as an exposition reference. The mathematical content remains the PETS material, with the already recorded corrections.

The first two new opening cards were sent to the parent for style calibration before the rest of the rewrite. The parent approved the continuing prediction example and requested removal of the unrelated classification-loss aside. That aside is absent from the new risk card.

## What the continuous reading changed

The chapter begins with a school choosing a constant score prediction for observations `(0,0,1)`. It first needs a way to compare compromises, then needs to average that loss for future students, then needs a sample substitute because the population probabilities are unknown. This makes loss, expectation, empirical risk and ERM successive parts of one decision instead of a list of definitions.

The same prediction exposes why an exact fitted value can disclose a record. Its regularized mean gives a calculable output sensitivity. The derivative is then derived from changing that prediction, so gradient updates have a purpose before their notation appears. Clipping responds to the exact obstruction in the privacy comparison: smooth behavior when a parameter changes does not bound the effect of replacing a record. The later privacy proof follows that bounded contribution through noise, a common earlier history, post-processing, batch sampling, composition and amplification.

The sampling proof is presented as one argument spanning four cards. It first defines the two groups of runs and their event probabilities, then obtains the included-to-included inequality, obtains the included-to-excluded inequality with a uniformity count, and combines them algebraically. The extra labels and source references do not substitute for any of these steps.

## Paragraph-level review, in reading order

| Card ID | Dependency and paragraph connection checked |
| --- | --- |
| `learn-a-rule-from-records` | The school’s prediction task introduces an input and observed score. The constant rule turns training into a concrete compromise between errors. Only then does the parameter-list notation describe how a richer model extends that same choice. |
| `measure-loss-in-the-population` | Squared loss evaluates the compromise. The unknown next student motivates a probability-weighted average. The two-label calculation supplies the meaning of expectation before the general population-risk formula is read. |
| `fit-the-observed-sample` | Unknown population probabilities motivate substituting observed losses. The sum and sample notation are explained through the three labels. Minimization is introduced as the next operation to perform on that average. |
| `solve-the-small-erm-problem` | Centering errors on the sample mean produces an expansion whose cross term cancels. The remaining nonnegative square identifies the optimum, followed by its actual loss on the running sample. |
| `check-generalization-separately` | The population optimum explicitly reuses the mean-minimization argument with equal weights, yielding `(0+1)/2`. Evaluating the sample choice on that population motivates the gap and the two curves. Test data have a stated role after the distinction is visible. |
| `regularize-without-assuming-uniqueness` | Regularization is a chosen preference for parameter values, not an asserted cure for this example. The completed square derives its optimizer. The text explicitly says that shrinkage toward zero moves this example away from population optimum `1/2`. Convexity is distinguished from the stronger coefficient argument for uniqueness. |
| `randomized-training-probabilities` | Replacing one score changes the exact mean. An interval event distinguishes the same two datasets. Randomization is introduced as a response to this disclosure, and its probability is distinguished from drawing new training samples. |
| `state-the-private-training-target` | The existing neighboring example motivates the universal event inequality. The multiplier, additive allowance and reverse comparison are explained before applying the definition to that example. |
| `understand-gaussian-noise` | A randomized fitted score motivates a centered Gaussian. Its mean/variance explain the scale parameter. Interval area gives the density’s meaning, and the final question is how much scale this fit requires. |
| `calibrate-output-perturbation` | The difference of neighboring fitted means cancels unchanged labels. The bounded label range yields exact sensitivity, which is substituted into the explicitly supplied Gaussian theorem. |
| `derive-a-derivative-from-a-change` | Larger models motivate incremental improvement. Changing the same squared loss by `h`, expanding, subtracting and dividing derives the rate. Averaging the individual rates returns the previously found sample mean as a zero-rate point. |
| `choose-a-descent-step` | The rate selects a direction. The exact next-error calculation determines which finite step sizes help. The control demonstrates the consequence of that derived condition. |
| `read-a-vector-gradient` | A predictor using study time motivates more than one parameter. Partial derivatives are rates with the others held fixed. The local linear approximation explains the negative-gradient direction, and the Euclidean norm is named as vector length before subsequent use. |
| `perturb-the-objective-in-a-checkable-toy` | Derivatives now permit a second noise-placement calculation. The original source coefficient `b` enters the objective directly. Solving the derivative equation and Gaussian scaling prove only this quadratic’s equivalence to calibrated output noise. |
| `project-onto-allowed-parameters` | An out-of-range proposed prediction motivates nearest-point projection. The vector minimization uses already introduced distance and argmin. Closed/convex/nonempty conditions are defined and explicitly supplied as sufficient assumptions omitted from the source algorithm. |
| `project-a-noisy-gradient-step` | The complete raw-gradient Algorithm 1 puts the preceding update and projection together. Its initializer and fresh noise are specified. The identity matrix is described as a numeric grid; calibration remains contingent on a valid raw-gradient sensitivity bound. |
| `bound-record-influence-not-just-curvature` | The parameter comparison is calculated for the same squared loss, then contrasted with changing a record. A nonconvex quadratic with a smoothly changing derivative prevents conflating convexity and smoothness. Enforced contribution bounds follow from the actual obstacle. |
| `clip-each-gradient-before-averaging` | The maximum selects the denominator, and both clipping cases are explained. The vector pair shows how individual length control changes the aggregate direction. |
| `prove-the-clipped-mean-sensitivity` | The group of `m` records is explicitly named a batch at its first use. Equal parameters make unchanged gradients cancel. The triangle inequality and two bounds `C` derive `2C/m`. |
| `do-not-clip-only-the-average` | A changed raw contribution of `±mC` defeats the tempting alternate order. Applying individual clipping to the same construction explains why division by the batch size is restored. |
| `calibrate-noise-on-the-average` | The proved vector sensitivity is substituted into Gaussian calibration. Sum-noise and mean-noise conventions are related by an explicit multiplication/division, including standard deviation, variance and the multiplier definition. |
| `condition-on-the-training-history` | The apparent loss of common parameters motivates fixing the earlier results. The example now includes the projection from Algorithm 1. Adaptive composition is explained as allowing dependence on earlier outputs; it does not assume actual neighboring runs share a history. |
| `preserve-privacy-through-an-update` | A model event is converted into the exact set of directions mapped into it. Applying the same event inequality proves post-processing, including public projection, and explains why another raw-data access is outside this argument. |
| `choose-a-uniform-minibatch` | Full-data cost motivates random batches. The six-subset example establishes equal set probabilities and the inclusion rate. Within-batch nonreplacement is distinguished from reuse at later steps. |
| `estimate-a-gradient-with-a-random-batch` | Indicators rewrite the selected sum. Their expectation and the explained distributive property of expectation derive the full-average target. Independence of the indicators is not assumed, and the target remains the clipped average. |
| `put-the-dpsgd-steps-together` | Algorithm 2 assembles the operations already explained. It preserves the original source’s lack of projection, maps local notation to the source, and distinguishes internal records/indices from the released model. |
| `work-through-one-noisy-update` | The same score data are taken through derivatives, individual clipping, averaging, noise and the final arithmetic update. The selected noise value is clearly an inspected realization rather than a privacy test. |
| `compose-the-conditional-releases` | Repeated access motivates a sequence guarantee. Fixing indices and averaging establishes a conservative random-step bound. The supplied composition theorem and post-processing connect it to the final model. |
| `retain-both-advanced-composition-terms` | The additional allowance and both terms are retained. The common-history premise is identified, and the comparison with basic composition uses a common total allowance. |
| `separate-included-and-excluded-batches` | Hidden sampling motivates grouping runs by inclusion. Each conditional event probability is defined in that group before the two total-probability mixtures are written. |
| `pair-uniform-batches-for-amplification` | Pairing identical unchanged records proves the first inequality. The exact lemma is stated as the result the remaining argument will establish, with sampling, adjacency and parameter conditions. |
| `connect-included-and-excluded-batches` | A removal/insertion pairing motivates its uniformity obligation. Both the six-choice example and the equal `n-m` preimage count prove that obligation before applying batch privacy. |
| `derive-the-amplified-event-bound` | The two cases choose the correct smaller probability. Replacing it by the mixture and canceling the excluded term yields the DP multiplier and allowance. The reverse order and full-batch endpoint are covered. |
| `calculate-an-amplified-training-budget` | The numbers pass in order through noise calibration, amplification and composition. The controls explicitly keep batch privacy fixed, so changed batch sizes also change the final allowance. |
| `understand-variance-and-independence` | Prediction accuracy returns the reader to the same fair score population. Variance is defined for a named random number; two explicit centered labels motivate the product expectation whose cancellation will be needed next. |
| `separate-sampling-error-from-privacy-noise` | Expanding the centered mean and applying the preceding cancellation derives `1/(4n)`. An independent Gaussian cross term gives additive variance. The sample-size comparison is confined to this bounded-mean example. |
| `add-logarithmic-privacy-losses` | Comparing sequence densities motivates conditional density as the pair density divided by the first. Same-observation/history comparison and positivity make the factorization valid. The logarithm product identity then explains additive privacy losses under adaptation. |
| `understand-what-an-accountant-certifies` | Evaluating the loss function on a draw from `D` makes the random variable explicit. The exponential-moment tail inequality is derived from the event’s minimum contribution to the expectation. Full composition/conversion methods are identified as outside the derivation, and approximate DP is not equated with the simple tail event. |
| `state-what-pretraining-is-protected` | Pretraining and fine-tuning are introduced as stages of the same school’s model. Independence of the initializer is tied back to the proof. A gradient that equals minus the label demonstrates why aggregate central privacy does not protect individual messages. |
| `connect-the-proof-to-implementation` | The proved operation order explains extra per-example work and naive storage. Clipping changes the fitting/noise tradeoff. Private tuning and stopping are classified through the same post-processing/data-access distinction already proved. |

## Repairs found by actual consecutive reading

The generated deck was extracted with its rendered math labels and read in order, not merely checked through a source map. That reading caught and repaired the following:

- The word “norm” appeared after an earlier length formula without being named there; it is now introduced with that formula.
- “Batch” appeared in a calibration subscript before the group was named; the `m`-record average now introduces the word.
- “Adaptive” needed a local explanation that later steps may depend on earlier outputs.
- The identity matrix needed to be described as a grid of numbers, and independent noise across updates needed to remain explicit.
- General variance introduced `X` without naming it as a random number; it now does so and explicitly constructs the centered label deviations.
- A shuffled pass was an unexplained implementation term; it is now described as reordering the dataset once and dividing it into disjoint batches.
- The parent’s independent full reading found three additional contextual gaps: the population optimum needed to reuse the preceding proof, regularization should not imply improved accuracy in this example, and the fixed-history example needed Algorithm 1’s projection. All three are repaired.

I found no remaining prerequisite or inferential gap that requires a new card. Supplied Gaussian calibration, nearest-point existence/uniqueness, and advanced composition remain explicitly supplied mathematical results rather than falsely claimed derivations. The more advanced accounting conversion is outside the chapter’s derivations. These scope statements are part of the mathematical review, not a claim that every learner’s comprehension has been tested.

## Independent Anonymization review

I also read all 40 newly written Anonymization cards, without editing that module. I sent the author and parent two necessary context repairs: explicitly drop the LP box constraint when switching to unconstrained least squares, and stop using the binary selection matrix `B` as an unannounced general matrix containing `2`. The author accepted both and also separated the matrix summation index from the inner dimension. I suggested saying an inverse exists only when the operation is reversible. The sampling, all-candidate rejection, SVD, signed-query conversion, dependent-error, rounding, padding and randomized-attacker proofs had connected arguments on this reading.

## Final verification

The final source was rebuilt after all prose and context repairs, including the fresh-independent-noise statement in Algorithm 1.

- `python3 scripts/course_build.py learn` passed: 40 cards, 9 sections, 317 rendered MathJax expressions and all 7 mapped formal source items.
- `python3 tests/teaching_courses_content.py learn` passed: source statements, ordered prerequisites, all original IDs, local math/assets and generated-source consistency.
- `CHROMIUM_PATH=/tmp/chromium node tests/teaching_courses_browser.cjs learn` passed on Chromium 158.0.8127.0. The final run checked 480 reading states and 26 laboratory layouts across the established phone/desktop dimensions and native, Noto Sans and DejaVu Sans font cases. It found zero height, math-width, page-width, lab-layout or browser errors.
- The largest tested 320×568 page was 1,694 pixels (the advanced-composition card), below the 1,704-pixel three-screen cap. The body and box sizes remain 19.6533px and 16.9867px.

The final report is `/tmp/pets-teaching-courses/private-learning/layout-report.json`; the captured command output is `/tmp/fresh-learning-browser-final-verified.log`. These are rendering/behavior checks, not a comprehension experiment. The separate continuous prose review is recorded above. No shared CSS, font settings, framework, tests or other course source was edited by this agent.
