# Study material

[Open all study decks](https://anujpare.github.io/study_material/).

## Digital Signatures

[Choose a lecture](https://anujpare.github.io/study_material/digital-signatures/) or start with [Alice’s first signed update](https://anujpare.github.io/study_material/digital-signatures/lecture-1/#q1). The 13 decks contain 506 original practice cards, 43 diagrams you can step through and 34 interactive examples. Each lecture starts with the ideas needed for its first question. Worked answers introduce the notation and give the reason for each step.

| Lecture | Learn and check | Multiple choice | Spoken recall |
| --- | ---: | ---: | ---: |
| [1 · Signature security](https://anujpare.github.io/study_material/digital-signatures/lecture-1/) | 16 | 5 | 13 |
| [2 · Hashing and Lamport](https://anujpare.github.io/study_material/digital-signatures/lecture-2/) | 14 | 8 | 16 |
| [3 · DLog and RSA one-time signatures](https://anujpare.github.io/study_material/digital-signatures/lecture-3/) | 13 | 12 | 15 |
| [4 · From one signature to many](https://anujpare.github.io/study_material/digital-signatures/lecture-4/) | 12 | 12 | 13 |
| [5 · RSA and full-domain hashing](https://anujpare.github.io/study_material/digital-signatures/lecture-5/) | 13 | 9 | 15 |
| [6 · RSA-PSS and GHR](https://anujpare.github.io/study_material/digital-signatures/lecture-6/) | 14 | 10 | 16 |
| [7 · Chameleon hashes and signatures](https://anujpare.github.io/study_material/digital-signatures/lecture-7/) | 14 | 10 | 16 |
| [8 · Strong unforgeability](https://anujpare.github.io/study_material/digital-signatures/lecture-8/) | 13 | 15 | 12 |
| [9 · Pairings and BLS](https://anujpare.github.io/study_material/digital-signatures/lecture-9/) | 14 | 10 | 16 |
| [10 · Schnorr and Fiat–Shamir](https://anujpare.github.io/study_material/digital-signatures/lecture-10/) | 15 | 10 | 15 |
| [11 · The Fiat–Shamir proof and ECDSA](https://anujpare.github.io/study_material/digital-signatures/lecture-11/) | 16 | 11 | 13 |
| [12 · Lattice signatures and short vectors](https://anujpare.github.io/study_material/digital-signatures/lecture-12/) | 14 | 14 | 12 |
| [13 · Multi-signatures and threshold signatures](https://anujpare.github.io/study_material/digital-signatures/lecture-13/) | 14 | 10 | 16 |

Choose an option to see the reasoning. A wrong answer puts the card in review. Revealing the answer on a new question does too. On selected spoken questions, **Hint** gives you a starting point and leaves your score alone. Mark spoken answers yourself with **Got it** or **Review again**. In the bottom menu, choose **Oral practice** to run through the spoken questions alone. Review lists are fixed for the current pass so the slider stays put. Each browser stores its own progress. On the protocol diagrams, **Hide labels** lets you predict the next exchange before tapping the arrow.

The authoring modules in `scripts/signatures/` use the shared compact reader and the existing MathJax renderer. Build the pages with `npm ci` and `npm run build:signatures`. Run `npm run test:signatures` after installing Playwright Chromium, or set `CHROMIUM_PATH` to an available Chromium executable. Tests start their own local server. The published pages include the static equations and diagram defaults, with expandable answers even when JavaScript is unavailable.

## CS279 · Computational Biology

[Open the CS279 exam deck](https://anujpare.github.io/study_material/cs279/): **107 application questions across 12 examinable lecture topics**, ordered L2–L10 and L12–L14. Each question starts with its answer concealed. Expanded answers introduce the lecture concepts, explain the reasoning, and use original diagrams and interactive experiments. The question style follows the supplied 2026 practice exam. Introduction, project topics, assignment-only content, and explicitly optional material are excluded.

The reader scrolls as a normal page with **no fixed top header**. A 52-pixel bottom navigation strip (plus the device safe area) holds the menu, previous/next buttons, slider, position, and small current title. The menu jumps to lectures or questions and offers a route through questions marked to revisit. Self-assessment progress stays in this browser. The existing PETS readers have independent layouts and retain their current interfaces.

Authoring sources: `scripts/cs279_molecular.py`, `scripts/cs279_imaging.py`, and `scripts/cs279_experimental.py`. `scripts/build-cs279.py` builds the reader and its [course/source map](https://anujpare.github.io/study_material/cs279/sources.html). MathJax renders at build time with self-contained glyphs; text, formulas, and static diagrams remain available without JavaScript. No source lecture PDFs or transcripts are republished.

```sh
npm ci
npm run build:cs279
npx playwright install chromium
python3 -m http.server 8765 --directory docs
# In another terminal:
npm run test:cs279
```

The CS279 checks cover source allocation, all questions and expanded answers, notation rendering, live controls, the fixed navigation, lecture jumps, history, local progress, no-JavaScript reading, and 320/375-pixel mobile and desktop layouts. They use Chromium emulation, not a physical iPhone or Safari.

## PETS

Connected explanations, worked exercises and visual experiments for undergraduates learning privacy-enhancing technologies.

## Open the website

- [All PETS decks](https://anujpare.github.io/study_material/)
- [Chapter 1 — Commitment](https://anujpare.github.io/study_material/commitment/)
- [Chapter 2 — Zero Knowledge](https://anujpare.github.io/study_material/zero-knowledge/)
- [Zero Knowledge · Interactive Learning Lab](https://anujpare.github.io/study_material/zk-workbench/) — pedagogical lessons, message-flow diagrams and worked exercises
- [SNARGs → PLONK · rigorous learning lab](https://anujpare.github.io/study_material/snarg-workbench/) — 36 connected lessons, all HW3 and relevant HW1/HW2, interactive proofs and PLONK trace
- [Chapter 3 — SNARKs](https://anujpare.github.io/study_material/snarks/)
- [Chapter 4 — PIR and midterm review](https://anujpare.github.io/study_material/pir/)
- [Secure MPC](https://anujpare.github.io/study_material/mpc-workbench/) — 40 connected cards, from joint-view privacy to threshold signatures
- [Data Anonymization](https://anujpare.github.io/study_material/data-anonymization/) — 40 connected cards, linking attacks, aggregate constraints and reconstruction proofs
- [Differential Privacy](https://anujpare.github.io/study_material/differential-privacy/) — 40 connected cards, with explicit event, inference and mechanism proofs
- [Approximate DP](https://anujpare.github.io/study_material/approximate-dp/) — 40 connected cards, Gaussian and selection proofs, stable histograms and private learning
- [Private Learning](https://anujpare.github.io/study_material/private-learning/) — 40 connected cards, from loss and gradients to clipping, DP-SGD and privacy accounting
- [HW6 — secure MPC exercises](https://anujpare.github.io/study_material/hw6/) — all 16 assigned subquestions in assignment order
- [HW1 — exercises and solutions](https://anujpare.github.io/study_material/hw1/)
- [HW2 — exercises and solutions](https://anujpare.github.io/study_material/hw2/)
- [HW3 — exercises and solutions](https://anujpare.github.io/study_material/hw3/)
- [HW4 — exercises and solutions](https://anujpare.github.io/study_material/hw4/)

Links show the version deployed from `main`; additions on a pull request become live after merge and the GitHub Pages deployment.

Start at the beginning of a chapter. The three-line popup switches decks and offers visual shortcuts. The slider follows the learning order; existing card bookmarks lead to the corresponding retained lesson.

| Deck | Cards | Practice |
| --- | ---: | --- |
| Commitment | 58 | Integrated chapter practice and HW1 |
| Zero Knowledge | 46 | Integrated chapter practice and HW2 |
| SNARKs | 48 | 36 teaching cards and all 12 HW3 subquestions |
| PIR | 44 | 27 teaching cards, all 15 HW4 questions and 2 HW3 review questions |
| Secure MPC | 40 | Joint-view and simulation arguments, Beaver multiplication, Shamir sharing and HW6 connections |
| Data Anonymization | 40 | Linking attacks, all four formal lecture boxes, bounded-noise reconstruction and HW7 connections |
| Differential Privacy | 40 | All 11 boxed source items, quantitative inference, mechanisms and exam applications |
| Approximate DP | 40 | All 13 boxed source items, privacy-loss derivations and endterm Q1(c), Q2(b,d) |
| Private Learning | 40 | Four learning definitions, both lecture algorithms, sampling amplification and worked noisy updates |
| HW1 | 15 | All exercises, with preparation explained in their worked solutions |
| HW2 | 13 | All exercises, with preparation explained in their worked solutions |
| HW3 | 12 | All 12 subquestions, with self-contained worked solutions |
| HW4 | 15 | All 15 subquestions, with self-contained worked solutions |

Chapter 3 introduces notation and algebra where needed: Fiat–Shamir and challenge counting, PCPs and authenticated queries, finite fields, interpolation, quotient tests, polynomial commitments, and the PLONK circuit outline. Its homework appears immediately after the relevant preparation. HW3 uses the same exercise source in assignment order and links back to that preparation.

Chapter 4 first develops PIR through private selectors, secret sharing, matrix queries, homomorphic encryption, recursion and FHE. A clearly signposted midterm review then builds the polynomial algebra needed by the rest of HW4. HW3 questions 1(a) and 1(c) are reused with their original labels. HW4 follows assignment order and shares its worked solutions with Chapter 4.

The learning path assumes ordinary undergraduate maths. Course-specific concepts—PPT, the security parameter, indistinguishability, prime-order groups, simulation and extraction—receive precise definitions and connected explanations. The eight original chapter/homework decks contain 251 cards, down from 352 after removing elementary primers and merging repeated explanations. Old card bookmarks resolve to the corresponding retained lesson.

## Learn visually

- Follow the distinguishing game, commitment exchange, PRF oracle queries and security reductions in Chapter 1. Explore their probability bounds with numerical experiments.
- Inspect graph challenges, simulator retries and real versus simulated Schnorr transcripts in Chapter 2 and HW2.
- In Chapter 3, change the field to inspect roots, reconstruct an interpolating polynomial, test candidate roots of unity, and trace copies of a circuit wire.
- Change a circuit trace to isolate an incorrect public input, gate operation, wire copy or output. Switch a gate selector and inspect the equation's residual.
- In Chapter 4, inspect each server’s query distribution, reconstruct a matrix column, compare upload/download costs, and follow encrypted records through recursive selection.
- In HW4, inspect coefficient shifts, product-polynomial diagonals, encoded setup powers, Boolean equality gates and the noise at each FHE stage.
- In HW3, check Schnorr responses and count challenge vectors. Solutions start closed so you can attempt the question first.

Written explanations are always visible. Protocol diagrams identify both participants, their starting knowledge, each transmitted value and local checks; optional controls highlight steps while keeping the whole conversation visible. Homework diagrams and experiments sit inside the initially closed solutions. Static diagrams and pre-rendered mathematical notation remain available without JavaScript. Interactive controls enhance those examples. The interface uses only the standard text size and a box/diagram size exactly 2 pt smaller.

## Teaching and source review

[TEACHING_GUIDE.md](TEACHING_GUIDE.md) is the editable authoring framework. Its five categories cover prerequisites, explanatory coherence, visual representations, practice with feedback, and review. It records learner preferences, research references and a process for incorporating future corrections.

[SOURCE_NOTES.md](SOURCE_NOTES.md) records syllabus coverage and corrections to the supplied lecture/homework. [TEACHING_REVIEW.md](TEACHING_REVIEW.md) records the current review scope and the reason for the rebuild. In particular, it explains the Fibonacci indexing correction, the missing PCP predicate check, and the distinction between plain-model and CRS-based NIZKs.

[FINAL_COURSES_REVIEW.md](FINAL_COURSES_REVIEW.md) records the continuous reading, mathematical corrections, source limits and rendered checks for Data Anonymization and Private Learning.

## Maintain and build

- `scripts/pir_content.py` supplies Chapter 4; `scripts/hw4_content.py` supplies shared HW4 questions and solutions.
- `scripts/snarks_content.py` supplies Chapter 3; `scripts/hw3_content.py` supplies the shared HW3 questions and solutions.
- `scripts/undergraduate_content.py` supplies the Chapter 1/2 explanations, sequence and bookmark redirects; `scripts/beginner_solutions.py` supplies their worked solutions.
- `scripts/later_teaching.py` applies the undergraduate teaching pass to Chapters 3/4.
- `scripts/teaching_visuals.py` and `scripts/homework_visuals.py` define static protocol diagrams; `docs/teaching.js` adds step highlighting.
- The original chapter HTML remains the source for existing lessons. Generated homework preserves its source-card links.
- `scripts/deck_catalog.py` defines public names and menu links.
- `docs/compact-reader.css` and `docs/compact-reader.js` provide the latest CS279 navigation standard for future teaching decks: full-page scrolling, no fixed header and the 52px compact bottom bar. Existing readers retain their URLs and independent layouts.
- `docs/learning.js`, `docs/homework.js`, `docs/concepts.js`, `docs/snarks.js` and `docs/pir.js` implement the interactive examples.
- `docs/typography.css` defines the two text sizes.
- `scripts/beginner-audit.json`, `scripts/snarks-audit.json` and `scripts/pir-audit.json` record coverage and prerequisite order; `scripts/teaching-audit.json` records the review disposition of every current card.

```sh
npm ci
npm run build
```

The build regenerates homework, prerequisite ordering, navigation and new-deck math. MathJax is a pinned **build-time** dependency; the static site has no runtime CDN or math-rendering dependency. Do not edit generated HW3/HW4 HTML directly.

## Verify locally

```sh
npx playwright install chromium
python3 -m http.server 8765 --directory docs
# In another terminal:
npm run test:content
npm run test:browser
```

Set `CHROMIUM_PATH` to an installed Chromium executable or `PETS_TEST_URL` to another local server. Checks cover all eight decks, stable links, sliders and history, popup menus, no-JavaScript navigation, expanded math, two text sizes, mobile layouts and numerical behavior of the visualizations. Browser automation uses Chromium; physical Safari/iOS device testing is not included.

## Compact MPC and private data analysis courses

All five courses use normal page scrolling, no top header and the shared compact bottom bar. Each has **40 cards**, with **three phone viewport heights per expanded card**. The first card introduces mathematical objects with their meaning. Later cards state the question being resolved, show the consequential calculation or probability argument, and explain what that result establishes. Only optional practice answers may start closed.

The revision replaces the teaching sequence, rather than adding explanatory footnotes to the old sequence. For example, the DP course calculates how an uncertain count changes the odds about one participant. MPC considers the observer's whole joint view, and gives a constructive simulation argument for an explicitly described protocol. Approximate DP distinguishes the formal event inequality, a sufficient privacy-loss tail condition, the exact supplied Gaussian calibration theorem, and the conservative calibration derived in the deck.

| Course | Authoring module | Build | Check |
| --- | --- | --- | --- |
| Secure MPC | `scripts/mpc_rewrite.py` | `python3 scripts/build-mpc.py` | `npm run test:mpc` |
| Data Anonymization | `scripts/anonymization.py` | `npm run build:anonymization` | `npm run test:anonymization` |
| Differential Privacy | `scripts/dp_rewrite.py` | `npm run build:dp` | `npm run test:dp` |
| Approximate DP | `scripts/approx_dp_rewrite.py` | `npm run build:approx-dp` | `npm run test:approx-dp` |
| Private Learning | `scripts/private_learning.py` | `npm run build:private-learning` | `npm run test:private-learning` |

`npm run build:teaching` builds all five and the separate HW6 practice reader. `scripts/course_build.py` configures the shared `scripts/compact_deck.py` builder. Each module records source citations, prerequisite order, formal-statement coverage, any old bookmark aliases and a concrete claim-to-justification review. The published `sources.html` pages explain source corrections and omissions. This structural record supports editorial review; it cannot establish that the prose teaches successfully.

`docs/compact-reader.css`, `docs/compact-reader.js` and `docs/teaching-decks.css` implement the common reader. Each course has independent lab assets: `rewrite-labs.css` and `rewrite-labs.js` for MPC, DP and Approximate DP, and `labs.css` and `labs.js` for Data Anonymization and Private Learning. MathJax compiles all notation during the build, including inline prose and visual labels; the published site has no runtime math dependency. Without JavaScript, the complete sequence, formulas and static visual defaults remain readable.

Approximate DP has one canonical route at `/approximate-dp/`. Old `/approximate-dp-math/` links redirect there while preserving the hash, and old card IDs from both courses remain tested aliases. MPC and pure-DP bookmarks are also preserved. The compatibility commands `build:approx-dp-math` and `test:approx-dp-math` now address the canonical course.

### Scope and source distinctions

MPC follows all eleven pages of the typed lectures 17–19 and the relevant HW6 solutions. The new reader treats additive sharing, arithmetic circuits, Beaver multiplication, malicious deviations, authenticated shares, Shamir sharing and threshold BLS. Square and general-polynomial preprocessing, Vandermonde interpolation and interpolation at arbitrary target points are included. The complete HW6 assignment remains at `/hw6/`, with all sixteen original identifiers and worked solutions generated by `scripts/build-hw6.py` from the legacy exercise modules. Its existing arithmetic and reader assets remain available. No MPC question is attributed to the supplied DP endterm.

Pure DP follows lectures 23–25 and maps all eleven boxed items. Prior handwritten-note review informed the earlier version; this rewrite freshly checks the attached typed notes, homework and endterm; the actual HS2025 endterm and HW7–HW8 guide applications. Approximate DP follows lectures 26–28 and maps all thirteen boxed items, with Gaussian privacy loss, stable histograms and stable learning connected to the supplied endterm. Later DP-SGD and full advanced-composition proofs remain outside these courses. Source PDFs are not republished.

Data Anonymization follows lectures 20–22, with the corresponding parts of transcripts 14–16 and HW7. It distinguishes identifying a released row from inferring its sensitive attributes, explains why overlapping aggregate answers constrain private records, and develops the all-subsets reconstruction proof. It also teaches matrix multiplication, orthogonality, SVD, pseudoinverse least squares and the complete homework error bound. Its additional structured-matrix reconstruction example is labelled as a teaching construction; source issues in the lecture's random-query sketch and HW7's normalization are recorded explicitly.

Private Learning follows all eight pages of lectures 29–30. It develops a constant-predictor example to explain risk, optimization, derivatives and output/objective perturbation before moving to vector gradients and DP-SGD. Per-example clipping, replacement sensitivity, Gaussian standard deviation, conditional composition, hidden sampling, and the scope of pretraining are explicit. The supplied endterm has no direct DP-SGD question; its super-stable-learning application is already developed in Approximate DP. Membership Inference Attacks is excluded at the user's request, not on the basis of an independently verified exam exemption.

### Verification

```sh
npm ci
npm run build:teaching
npx playwright install chromium
npm run test:teaching
```

The browser checks start a local server automatically unless `PETS_TEST_URL` is set. Set `CHROMIUM_PATH` to an installed Chromium executable when needed. Install both Noto Sans and DejaVu Sans for the additional font checks; CI installs them explicitly.

The shared test measures every card with optional answers closed and open at **320×568, 320×650, 375×650, 375×812 and 1280×900**, plus both font families at 320×568. It checks full page height including bottom clearance, both teaching sizes, formula geometry, navigation, old bookmarks, exact numerical control cases and static reading. Screenshots and the measurement report are retained by the `PETS teaching courses` workflow. These are Chromium viewport checks, not physical Safari/iPhone tests, and are separate from mathematical and editorial review.

The complete 11 December first-reading audit and verification record is in [REWRITE_AUDIT_2026-12-11.md](REWRITE_AUDIT_2026-12-11.md). It supersedes the earlier compact-course editorial review.
