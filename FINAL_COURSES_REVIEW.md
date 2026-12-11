> Historical review of the 30-card version. Superseded by [REWRITE_AUDIT_2026-12-11.md](REWRITE_AUDIT_2026-12-11.md).

# Data Anonymization and Private Learning — review record

Reviewed 10 December 2026. Each course has 30 cards and uses the existing compact reader. This record distinguishes source coverage, mathematical review, editorial reading and rendered checks.

## What was read

Both complete chapters were read in their learning order, first by the author, then by a separate reviewer and the integrating editor. The reading checked whether each consequential inference appears in the visible explanation, whether its premises have already been introduced, and whether the transition gives a reason for the next calculation. Modified passages were read again after the phone-layout pass. The per-card `REASONING_AUDIT` records support this work; their presence alone is not evidence that the explanation succeeds.

The source inventory covers the 12-page anonymization lecture, the 8-page private-learning lecture, relevant HW7 questions, transcripts 14–16 for anonymization, the approximate-DP mechanism/composition statements, and the actual supplied endterm. Original DN03, CMS11 and the fixed-size subsampling theorem were checked where the lecture's compressed presentation needed qualification. Details and exact scope are in [SOURCE_NOTES.md](SOURCE_NOTES.md) and each course's source page.

## Consequential corrections made during review

| Area | Explanation retained in the final teaching |
| --- | --- |
| Linking a person to a row | Presence and auxiliary-attribute assumptions precede the inference. Group size is distinguished from posterior probability and attribute uncertainty. |
| Profile matching | Successive conditional match probabilities are multiplied before applying the union bound. Distinct-position sampling is distinguished from the finite prefix demonstration. |
| Reconstruction | Both databases' error allowances give \(2E\); separating the two directions of mistakes gives \(4En\). The random-query argument covers all binary candidates at once. |
| Efficient reconstruction | Legal subset queries implement signed rows; the shared total introduces a \(3E\) bound. Inversion, padding and threshold rounding retain every scale factor. |
| Private optimization | A single squared-loss example supplies the fitted mean, derivative and calibrated output/objective perturbations. Convexity, smoothness and record influence are not conflated. |
| Repeated private updates | The same initializer and previous private transcript fix the current parameter before unchanged-record gradients cancel. Individual clipping gives \(2C/m\). |
| Sampling amplification | Included and excluded batches are coupled explicitly. The two event inequalities imply the exact logarithmic amplification formula, with hidden indices and matching adjacency. |
| Utility and implementation | Sampling error differs from privacy noise. Pretraining has a stated protected-data scope, and early stopping stays within an accounted maximum. |

Independent calculations reproduced the risk and gradient examples, the \(1.002114\) advanced privacy budget, the \(0.211952\) mean-noise standard deviation, and the four-query reconstruction values. The controls are deterministic evaluations of their displayed mathematics, not empirical privacy proofs.

## Scope that the review does not overstate

The anonymization map contains all four formal lecture boxes. The private-learning map contains four central learning definitions, two numbered algorithms and the subsampling lemma. The general HW7 pseudoinverse/SVD derivation is not fully taught by the explicitly labelled Hadamard special case. Named Gaussian, composition and binomial probability tools are stated and applied with their assumptions; a toy example is not presented as their general proof.

The provided endterm has no direct DP-SGD or amplification exercise. Its stable-learner problem is already developed in Approximate DP. Membership Inference Attacks is outside the requested deliverable; this is not a verified exam exclusion.

## Rendered and numerical checks

The complete repository build and `npm run test:content` passed. The two course browser checks each measured 360 card states across 320×568, 320×650, 375×650, 375×812 and 1280×900 viewports, including expanded optional answers. The smallest viewport was also measured with Noto Sans and DejaVu Sans. An additional 21 anonymization and 26 private-learning control states were checked with the wider phone font.

| Course | Largest page at 320×568 | Largest page at 375×650 | Required maximum |
| --- | ---: | ---: | --- |
| Data Anonymization | 1676 px · 2.951 screens | 1440 px · 2.215 screens | 3 screens |
| Private Learning | 1701 px · 2.995 screens | 1505 px · 2.315 screens | 3 screens |

These are full page heights, including navigation clearance. No teaching text was reduced to meet the limit. The checks found no horizontal page overflow, clipped display formula, stretched mathematical glyphs or browser runtime error. They also exercised slider navigation, sections, keyboard focus, browser history, reload progress and the complete no-JavaScript reading path.

The ten controls were checked against independent formula evaluations, including the reconstructed bits, the rounding tie, the overshooting gradient step, the clipped-vector endpoints, and the complete advanced privacy budget. Static readouts match their live defaults. The risk plot's legend, mathematical labels and curve colors were checked after fixing an overly broad CSS selector. Intermediate training values retain enough decimals to display the actual calculation.

Rendered screenshots were inspected for the table examples, the reconstruction experiment, the risk plot, clipping geometry and the densest phone cards. These are Chromium viewport and font checks, not tests on a physical iPhone or Safari. The automated checks establish the measured behavior; the separate continuous reading addresses mathematical and explanatory coherence.

The first hosted run assigned one job an Ubuntu 26.04 image, where Playwright's system-package installation failed before any course test ran. The course workflow now pins Ubuntu 24.04 so its browser dependencies do not change with the rolling runner label.
