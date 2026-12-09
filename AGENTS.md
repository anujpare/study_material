# Working on PETS

Before changing teaching content, read [TEACHING_GUIDE.md](TEACHING_GUIDE.md) and the relevant entries in [SOURCE_NOTES.md](SOURCE_NOTES.md). The guide records the learner's preferences and the framework for sequencing, explanations, visuals and feedback. Current user instructions take precedence.

- Edit the authoring sources described in README, then run the relevant build command; do not maintain separate copies of HW3/HW4 solutions in generated HTML. Differential Privacy uses `scripts/dp_content.py` and `npm run build:dp`.
- Preserve existing deck URLs and layouts. When removing or merging cards, retain old IDs as tested bookmark aliases. Keep PETS branding on PETS decks and use only the two shared teaching typography sizes.
- For future teaching decks, use the latest CS279 reader contract through `docs/compact-reader.css` and `docs/compact-reader.js`: normal page scrolling, no fixed top header, and a 52px bottom bar plus device safe area containing the left menu, previous/next controls, slider, position and tiny title. Do not retrofit older readers without an explicit request.
- Check prerequisites and mathematical reasoning before layout. Use `npm run test:content` and the relevant browser checks; report their actual scope.
- When feedback identifies a teaching failure, use the guide's Q4 process to decide whether guidance was missing, ignored or too weak. Fix the material and update the guide when needed.

- Use the undergraduate prerequisite boundary in S1. For every formal definition, check E8; for every message exchange, check V8. Review the full prose, not just the coverage checklist.
- Enforce the DP-specific budget and phone checks in the guide: at most 30 cards, each at most three phone viewports including expanded optional checks. Run `npm run test:dp`; never meet the limit by shrinking teaching text or hiding required reasoning.
