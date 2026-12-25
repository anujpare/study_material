# Digital Signatures · Reading order and card review

Baseline [ba2b0c0](https://github.com/anujpare/study_material/commit/ba2b0c0edc14e837385f313697d50b05ba1b792a). Numbers below refer to the full lecture, including in oral practice. The review covers the prompt, choices, wrong-answer feedback, hint, solution and any diagram or experiment together.

## Checks before editing

1. Can a beginner interpret the words and symbols using the card and the preceding sequence?
2. Does the answer resolve each question, including any question inside the explanation?
3. Is every important inference supported by a reason, example or clearly identified theorem?
4. Which step does the learner practise here that the preceding cards did not already teach?
5. Do the question, feedback, diagram, experiment and lecture use the same assumptions and notation?
6. Do prompts, text weight, equations and controls stay consistent before and after a tap?

## Findings by card

The groups below identify where an edit is needed and what nearby material it depends on. A range includes related steps that should be read together.

### Lecture 1 · 34 cards

| Cards | Finding and revision |
|---|---|
| 1–3 | Card 1 ends by asking what Alice signed. Answer that on 1. Reserve the exact bitstring definition for 2, put the comparison up front and introduce encryption before relying on it on 3. |
| 4–5 | The certificate explanation needs a starting point for trust. Use 5 to apply that trust to a signed but faulty update, without repeating the filename example. |
| 6–9 | Connect the length of the input on 6 to the running time on 8. Separate legal messages from verification results on 7. The oral prompt on 9 implies that verification has another algorithm after it. |
| 10–12 | Show what the two ones in the correctness equation mean. Replace “computationally infeasible” with what the attacker can do and how often. The no-message rule limits signed examples, while the target rule comes later. |
| 13–17 | Explain that a security property names what the scheme resists. Contrast who picks the target with when requests are made. Card 16 repeats both definitions and its table makes a preplanned strategy look like an early submission. Card 17 needs the two independent checks. |
| 18–20 | State what the two verification checks omit. Connect the request list to the set of distinct messages on 19. Avoid an absolute guarantee on 20. |
| 21–25 | Distinguish an observed frequency, a probability at fixed settings and an eventual bound. On 22 a false comparison looks like an asserted formula. On 23–24 distinguish negligible success from zero. |
| 26–28 | Give the non-adaptive comparison a timeline. Label the table by who chooses the message. Card 28 repeats 14 without asking the learner to use its probability argument. |
| 29–31 | State the direction of the proof once. Explain why the two games have matching inputs before comparing the chances of winning. |
| 32–34 | Separate the unlimited-time argument from the positive chance of guessing. Make the final oral answer address both changes to the definition. |

### Lecture 2 · 38 cards

| Cards | Finding and revision |
|---|---|
| 1–3 | Card 1 repeats Lecture 1 and leaves the input-size question open. Establish the size mismatch there, distinguish the two signing inputs on 2 and explain what can still go wrong on 3. The diagram needs to agree with the transmission described. |
| 4–7 | Distinguish acceptance, existence of a collision and difficulty of finding one. Explain the random choice of a public function before stating the experiment. |
| 8–10 | Card 8 repeats the inverse-square test. Apply it to a claimed collision bound. On 9 explain independence in the paired experiment. Keep 10 as the full algorithm check. |
| 11–16 | Avoid redefining the entire game. Carry the example with digests 01 and 11 into the two proof cases. Identify who has which secret key, explain the sum of probabilities and state both assumptions. |
| 17–20 | Card 17 ends with an unanswered timing question. Distinguish the one-use limit, timing, complete game and private choice of the hash function across these four cards. |
| 21–25 | Identify the check before discussing inversion. Connect “any preimage” to the biased output example and clarify why a stored answer works differently in the two games. |
| 26–27 | Explain why a yes answer can be checked efficiently, how that differs from finding an answer and what the conditional statement proves. The word “certificate” has a different meaning here from Lecture 1. |
| 28–32 | Keep the row and column convention stable. The original bold math in the public table did not visibly select the cell. Give the general algorithm card a size and correctness calculation. |
| 33–38 | Connect a changed position to the unused public entry, explain why the hidden column is still equally likely after a forgery, and show why the two probabilities multiply. |

### Lecture 3 · 40 cards

| Cards | Finding and revision |
|---|---|
| 1–3 | Card 1 repeats definitions and “this holds” lacks a clear referent. Compare the two messages directly. Apply request timing on 2 and quantify the Lamport cost on 3. |
| 4–8 | A list of group properties on 4 needs a worked connection to the cycle. Distinguish the two moduli before division. On 7–8 separate the exponent question from the probability assumption and avoid another generic quiz on negligible functions. |
| 9–13 | Explain why the signing rule needs a nonzero secret. The hint on 11 asks for a step the question already gives. Make the two arithmetic checks on 12 and the cancellation on 13 explicit. |
| 14–19 | Use the roles from Lecture 2 instead of repeating definitions. On 16 explain what is being chosen in the table. On 17–19 distinguish correctness under reuse from the one-use security claim and account for the zero-exponent case. |
| 20–25 | Clarify what is unknown in RSA. Show why the totient counts 40 values, why the inverse uses 40, and why powers use 55. Explain the change of exponent distribution. |
| 26–30 | State the unit restriction before any division and distinguish it from the PDF convention. On 27 justify the numerical root. Use 28 for the public check and 30 for the general reason. Keep the totient symbol consistent. |
| 31–34 | Separate choosing a matching target from showing it has the right probabilities. Distinguish an ordinary signed difference from division modulo the public modulus. |
| 35–38 | Explain the role of the integer identity, the meaning of negative exponents and the separate assumption about non-units. Make the weighted-average argument concrete. |
| 39–40 | Distinguish evidence about a signature from evidence about a secret. Use the final comparison to identify what the two proof arguments share. |

## Presentation findings

- Long scenarios were rendered as one bold heading, for example 1.2, 2.27 and 3.33. Separate the setup from the actual task. Reserve bold in the teaching prose for a newly defined term.
- The oral answer control changed shape when opened. Hints inherited an unrelated answer style. Experiment instructions were entirely bold. Give the three formats a common layout.
- At a width of 375 pixels, answer marks changed button heights on 1.4, 1.28, 2.5, 2.6, 2.13, 2.17, 2.28, 3.1, 3.8 and 3.26. Keep the mark inside the existing letter area. Check all choices after shuffling.
- Preserve the three card formats, order, titles, progress keys, links, diagram controls and PDF references. Test layout separately from the editorial review.
