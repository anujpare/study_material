# Fresh DP / Approximate-DP teaching rewrite

## Why a complete rewrite is necessary

The failed prose treated naming prerequisite terms as teaching them. Paragraphs could often be moved without changing the argument because they stated definitions independently of a problem. The governing rules (S3, E1, E2) already prohibit this; this is failed enforcement, not missing permission to add a connector sentence. Every learner-facing body is being replaced as a whole. Formulas, source assumptions, tested lab hooks, and bookmarks are the preserved inventory.

## Primary reading completed

Read the full 11-page lectures 23–25 and 10-page lectures 26–28; HW7 Q1(c), Q4(a–d); all HW8 Q1–Q4; and actual endterm Q1, Q2. Read AGENTS.md, TEACHING_GUIDE.md, relevant SOURCE_NOTES.md, and all 80 existing cards. Existing corrections were checked against these source passages rather than inferred from the previous author prose.

## Pure-DP narrative plan

1. Cards 1–7: Why can a useful university medical survey expose Mira, and what comparison would limit the evidence its publication adds? Follow the same count from exact subtraction to a randomized high/low answer, the event definition, uncertainty about other students, impossible events, and the precise limits of the promise. Event sums and density areas arise because the proof needs to cover all observations.
2. Cards 8–13: What can the analyst do with the result, and what changes when the university answers again? Rounding motivates post-processing. A follow-up survey question motivates conditional composition. Shared random values explain its premise. Encryption supplies a contrasting mathematical guarantee. Replacing several students connects group privacy to the unavoidable accuracy limit.
3. Cards 14–21: How much noise should the university add? The count and fraction reveal the one-record scale. Category counts introduce vectors. Homework examples distinguish neighboring change from total range. The Laplace curve is introduced to make a bounded change of center produce a bounded density ratio. The scalar proof extends explicitly to the entire vector.
4. Cards 22–27: How should a real computation be assembled? Fixed blocks distinguish one person's participation from repeated access. A nonnegative count motivates safe clipping. Error probabilities quantify usefulness; many questions need a common confidence statement. Private clustering applies the same count/sum/conditioned-history reasoning.
5. Cards 28–31: Can one category histogram answer many questions? Establish the estimator, its fixed-query mean, its noise sum, and its simultaneous error. Choosing categories after observing the noise explains exactly why post-processing privacy survives but unbiasedness does not.
6. Cards 32–39: What if students cannot trust the university with their original reports? Randomized response protects before collection. Its privacy ratio, correction of the average, concentration, and sample count form one calculation. Homework's constant-error subset and expected recovery explain the reconstruction boundary.
7. Card 40: What would an attack result tell us about the guarantee? Translate its positive/false-positive rates into an event inequality and a necessary lower bound.

## Approximate-DP narrative plan

1. Cards 1–5: The survey now needs many statistics. Why can a very rare output destroy pure privacy, and what precisely does allowing a small additive excess buy? Event aggregation and the random-record mechanism prevent the reader from mistaking a small per-event parameter for automatic practical protection. The additive-only lower bound motivates retaining both parameters.
2. Cards 6–9: How can we prove the new guarantee without checking every set individually? Compare evidence at one answer, explain density and logarithm at that use, draw the privacy loss, and partition a requested event into bounded-ratio and exceptional portions. A numerical counterexample fixes the logical status of the sufficient test.
3. Cards 10–20: Can many answer coordinates share less noise? Their neighboring-change vector motivates Euclidean length. Gaussian density, scaling, and sums are introduced only to derive the likelihood ratio and its distribution. Keep the positive mean, derive a conservative calibration, distinguish it from the supplied sharper theorem, and calculate simultaneous answer accuracy.
4. Cards 21–26: What happens when later survey questions depend on earlier answers? Start with reuse, then a second data access. Conditional probabilities explain the transcript calculation. Basic and advanced composition are stated with their full premises; the numerical comparison keeps both privacy parameters.
5. Cards 27–32: What if the university wants the name of a popular course rather than all scores? Approval votes motivate a score for a fixed candidate. Positive weights become probabilities by normalization; both changing factors explain the privacy proof. A poor candidate's weight relative to a best candidate proves the utility bound. Continuous candidates retain the fixed public measuring rule.
6. Cards 33–37: Can the university avoid publishing a huge list of empty categories? A sparse histogram creates a new privacy issue precisely when a category appears. Thresholding handles the singleton, ordinary Laplace privacy handles positive counts, and the accuracy proof must include suppression. The bound depends on occupied bins rather than the whole domain.
7. Cards 38–40: Can this private vote count choose a stable learned rule? Fixed training blocks turn rules into histogram labels. One changed input changes one label for privacy; independent population samples create a voting gap for accuracy. The final calculation distinguishes original records from histogram labels and proves that noise preserves the gap.

## Verification plan

Read each section consecutively after rewriting. Check all source assumptions and exact homework questions. Build only the two owned routes, run their content checks, and run their full browser checks with /tmp/chromium. Rendering tests verify mathematical rendering, controls, bookmarks, and the three-phone-height constraint; they do not prove that the explanations teach successfully.

## Completed reader reviews

All 80 explanatory card bodies were written afresh as complete passages. The final authored modules contain those passages directly; the preserved parts are correct formulas and source assumptions, source mappings, identifiers and aliases, lab hooks, and existing typography. Source intros and explanatory lab captions were also rewritten where present.

The author read each course in order after the rewrite, checking whether an operation has a reason to appear, whether its symbols have been introduced, and whether the next paragraph follows from the present one. This added the coordinate-by-coordinate interpretation of a vector mean, the actual triangle-inequality bound for its norm, a definition of clusters at their first use, the missing positive division in the randomized-response sample calculation, and the explicit deviation substituted into the homework concentration bound.

The parent then independently read all 40 DP cards and all 40 Approximate-DP cards in sequence. That review found the survey narrative and mathematical progression coherent, and requested the following final contextual corrections, now implemented:

- DP composition describes impossible earlier answers and their zero probability contribution, without introducing “prefix” terminology.
- DP randomized-response correction now moves directly from the observed report average to the expectation of one report; it no longer repeats the motivation for correcting the average.
- Approximate DP makes the privacy-loss numerical example explicitly binary and refers to the probabilities of answer zero, avoiding the ambiguous phrase “zero probabilities.”
- Approximate-DP transcript factorization assumes positive probability or density under both neighbors before taking ratios and logarithms.
- The advanced-composition opening describes addition of the per-release parameters; it no longer treats approximate epsilon as a pointwise upper bound on every privacy loss. Losses are not assumed independent or mean zero.
- Adaptive composition refers to earlier answers; the rate comparison is explicitly restricted to the small-epsilon regime used by the Gaussian theorem.

The independent review found no further necessary changes in the final selection, sparse-histogram, and stable-learning sections. In particular, it checked the finite/continuous candidate distinction, both changing normalization factors, new and disappearing bins, the error from suppressed counts, and the substitution of the number of blocks into the histogram bound.

## Final verification

The final canonical build and content checks passed for both courses: 40 cards each, 11 pure-DP and 13 approximate-DP mapped source statements, all 28 and 59 existing bookmark aliases respectively, ordered prerequisites, and local mathematical assets. Separate final browser invocations both exited successfully against the final generated files, with `CHROMIUM_PATH=/tmp/chromium`. Each exercised 480 reading states and 23 lab states across the configured phone widths and font families, including expanded answers and endpoint control states.

| Final measurement | Differential Privacy | Approximate DP |
| --- | ---: | ---: |
| Cards | 40 | 40 |
| Reading states checked | 480 | 480 |
| Lab states checked | 23 | 23 |
| Tallest reading state at 320 × 568 | 1703 px | 1697 px |
| Tallest lab state at 320 × 568 | 1701 px | 1698 px |
| Height violations | 0 | 0 |
| Formula overflows | 0 | 0 |
| Math scaling errors | 0 | 0 |
| Page-width overflows | 0 | 0 |
| Console/runtime errors | 0 | 0 |
| Lab layout failures | 0 | 0 |

The height limit at that viewport is 1704 px including the reserved bottom clearance. The final pass retained all explanatory steps; it removed duplicated adaptive-composition framing, joined the reconstruction interpretation into one connected paragraph, and shortened the privacy-loss lab's repeated probability caption. Font sizes, shared CSS, layout rules, tests, and source mappings were not changed.

Commands run on the final content:

```sh
python3 scripts/course_build.py dp approx
python3 tests/teaching_courses_content.py dp approx
CHROMIUM_PATH=/tmp/chromium node tests/teaching_courses_browser.cjs dp
CHROMIUM_PATH=/tmp/chromium node tests/teaching_courses_browser.cjs approx
```

Reports are `/tmp/pets-teaching-courses/differential-privacy/layout-report.json` and `/tmp/pets-teaching-courses/approximate-dp/layout-report.json`. These measurements establish rendering and interaction behavior in the tested configurations. The source checks and continuous reader reviews establish the narrower editorial conclusion that the identified gaps and misleading transitions were addressed; they do not justify a promise that every future reader will never need another explanation. Publication remains the parent's responsibility. No commit or publication was performed by this agent.
