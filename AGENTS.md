# Working on PETS

Before changing teaching content, read [TEACHING_GUIDE.md](TEACHING_GUIDE.md) and the relevant entries in [SOURCE_NOTES.md](SOURCE_NOTES.md). The guide records the learner's preferences and the framework for sequencing, explanations, visuals and feedback. Current user instructions take precedence.

- Edit the authoring sources described in README, then run the relevant build command; do not maintain separate copies of HW3/HW4 solutions in generated HTML. The revised MPC, DP and approximate-DP courses use `scripts/mpc_rewrite.py`, `scripts/dp_rewrite.py` and `scripts/approx_dp_rewrite.py`, built by `npm run build:teaching`.
- Preserve existing deck URLs and layouts. When removing or merging cards, retain old IDs as tested bookmark aliases. Keep PETS branding on PETS decks and use only the two shared teaching typography sizes.
- For future teaching decks, use the latest CS279 reader contract through `docs/compact-reader.css` and `docs/compact-reader.js`: normal page scrolling, no fixed top header, and a 52px bottom bar plus device safe area containing the left menu, previous/next controls, slider, position and tiny title. Do not retrofit older readers without an explicit request.
- Check prerequisites and mathematical reasoning before layout. Use `npm run test:content` and the relevant browser checks; report their actual scope.
- When feedback identifies a teaching failure, use the guide's Q4 process to decide whether guidance was missing, ignored or too weak. Fix the material and update the guide when needed.

- Use the undergraduate prerequisite boundary in S1. For every formal definition, check E8; for every message exchange, check V8. Review the full prose, not just the coverage checklist.
- Enforce this budget for all three revised courses: at most 30 cards each, each card at most three phone viewports including expanded optional checks. Run `npm run test:teaching`; never meet the limit by shrinking teaching text or hiding required reasoning.

## Non-negotiable prose and mathematics standard

The user explicitly requested a complete rewrite and common layout for all three courses. Approximate DP now has one canonical route at `/approximate-dp/`; `/approximate-dp-math/` redirects there and preserves old hash bookmarks. The separate `/hw6/` assignment reader retains its existing questions and legacy assets. Apply S3/S4/E2 to introduce mathematics with its setup from the first card and render mathematical objects consistently throughout prose, figures and controls.

Write grammatical, connected textbook paragraphs, with a specific question motivating every formal definition and derivation. Introduce mathematical notation from the beginning and render mathematical variables consistently in LaTeX, including inline prose and visual labels. Use transitions to explain why an equation is introduced and what its result means. Never replace a complete explanation with keywords, pseudo-code phrasing, or unexplained leaps. The 30-card / three-screen limit constrains scope, not grammar. Read Stanford CS229 linear regression notes (https://cs229.stanford.edu/notes_archive/cs229-notes-all/cs229-notes1.pdf, pp. 1–4) as a model for exposition; mathematical content must follow PETS sources.

For each retained consequential claim, record its particular justification in the content module's `REASONING_AUDIT`. A second reading must verify that the justification is actually present in the visible prose and uses only introduced ideas. A claim–reason list, formal coverage, and a passing browser test do not substitute for reading the entire chapter in sequence. Do not repair a failure by adding another paraphrase of the conclusion.
