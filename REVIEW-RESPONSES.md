# Reviews and responses (27 November 2026)

## Brainstorm and earlier reviews (of the mathematics and of the Lean statement)

These documents saw earlier drafts, so their line numbers and file names (`proof.md`, `Verify478827.lean`,
`All.lean`, `num/…`, `brain/…`) refer to those drafts. `proof.md` became `NOTE.md`, `All.lean` became
`MO478827.lean`, and `Verify478827.lean` was replaced by `Check.lean`.

- `reviews/brainstorm-fable-sketch.md`: the brainstorm answer by Fable that proposed the polynomial P(α) and the
  AM–GM domination (NOTE.md §§2–4 and Case 1 of §5 follow it). It gave a complete argument for the subcase g + l ≥ 1 (under 2l ≤ 1+g); Lemma C (Case 2)
  and the rest of the general case were worked out afterwards.
- `reviews/math-fable-referee.md`: Fable, referee report on the proof. Verdict CORRECT, with 9 minor or cosmetic
  items. Items 1–8 were fixed in the draft. Item 9 (drop internal file references and give reproducible
  statements) is done in NOTE.md, which refers only to `code/` and to the Lean files.
- `reviews/lean-faithfulness-fable.md`: Fable, faithfulness of the original Lean restatement. Verdict FAITHFUL
  (k ≥ 1 is needed: f_0 ≡ 0). Its minor point 1 (bridge to Mathlib's probability objects) is now done:
  `Check.lean` proves that the explicit sum equals the probability computed from Mathlib's
  `ProbabilityTheory.binomial` and the product measure, and equals P((1+g)X + lY > k) for any independent random
  variables with these laws (`prob_eq_f`, `prob_of_indep`). Its point 2 (the restatement reused the theorem's
  function body) is addressed by the new `Check.lean`, whose definitions are written from scratch and connected to
  the proof by the theorem `f_eq_fk`. Its point 4 (axioms) is answered by `BUILD-LOG.txt`.
- `reviews/math-astra-6.2.md`, `reviews/math-gemini-4-neon.md`: Astra 6.2 and Gemini 4 Neon, separate reviews of
  the proof and of the first Lean restatement. Both found Theorem 1 and Proposition 2 CORRECT. Responses:

| # | Finding (who) | Response |
|---|---|---|
| 1 | FIXABLE GAP: the second `example` of `Verify478827.lean` states Theorem 1 for the opaque `MO478827.fk`, so the general form was not checked against an explicit definition (Astra, Gemini) | **Fixed.** `Check.lean` defines `binPMF` and `f` from scratch, proves `f_eq_fk : f k g l = MO478827.fk k g l`, and states Theorem 1 (`theorem1`) and the question (`answer`) for `f`. It also states both for Mathlib's binomial distribution (`theorem1_measure`, `answer_measure`). |
| 2 | Proposition 2 is not stated in Lean (Gemini) | **Done.** `prop2_half`, `prop2_three_quarters`, `prop2_values`, `prop2_not_antitone` and `fact1_fails` in `Check.lean`. The grid sign of f_10' stays in Python (`code/prop2.py`, Astra's integer check). |
| 3 | Proposition 2's proof is only deferred to a script (Gemini) | **Fixed.** NOTE.md §6 gives the derivation (column tops, the closed form for f_10 from Gemini's review, the values). |
| 4 | "f'_10(p) > 0 for p = 0.52, …, 0.78" is ambiguous between grid points and the interval (Gemini) | **Fixed.** NOTE.md says "at p = a/100 … exactly for a = 52, …, 78 among a = 1, …, 99". |
| 5 | §6 omits that g > 0 is needed for f(0) = 1 (Gemini) | **Fixed** (NOTE.md §1 and §7, "Where the hypotheses enter"). |
| 6 | Make the summation ranges in the derivative explicit (Gemini) | **Fixed** (NOTE.md §2). |
| 7 | (d2) can avoid the numerical roots with M = ⌊X + 1/2⌋ (Astra) | **Added** as a remark after Lemma C, credited to the review; the Lean proof keeps the original route. |
| 8 | Compilation and axioms on the Left to Solve CI pin (Lean v4.33.1) are unverified (Astra, Gemini) | This package is pinned to Lean v4.36.0 / Mathlib fc4f59e577, where it builds from scratch with standard axioms (`BUILD-LOG.txt`). We make no claim about other versions. |

## Pre-publication review of this package

Two separate referee reviews were run on the draft package: Astra 6.2 and Gemini 4 Neon. Neither saw the other's
review.
- **What they received.** The MathOverflow thread text (question, the one answer and the two comments, from the page
  on 27 November 2026), README.md, NOTE.md, MO478827.lean, Check.lean, lakefile.toml, BUILD-LOG.txt, CITATION.cff,
  .zenodo.json, REVIEW-RESPONSES.md (the part above), and `code/prop2.py`, `code/scan.py` with the outputs of
  `prop2`, `scan`, `verify` and the full `lemmaC` run.
- **What they were asked to check.** Statement faithfulness (Lean vs the MO text, including the measure form and
  `prob_of_indep`); soundness hygiene; the labelling of each claim as Lean-checked, exact computation or floating
  point; the literature, novelty wording and credits (in particular the Arigapudi–Heller–Schreiber Fact 1
  paragraph and the unread journal version); README and metadata claims against the code.
- **Where the raw reviews are.** `reviews/prepub-astra-6.2.md` and `reviews/prepub-gemini-4-neon.md`.

**Verdicts on the draft.** Both returned PUBLISH AFTER FIXES, with no blocker. Both found `answer`, `theorem1`,
`answer_measure`, `theorem1_measure` and the Proposition 2 declarations faithful, `f_eq_fk` a genuine
(non-circular) bridge, the measure statements correct (direction of σ p = 1 − p, `HasLaw`, `IndepFun`, no junk
value from `Measure.real`), and no soundness problem. Gemini found the literature paragraph factual, courteous and
not overclaiming; Astra found the arXiv-only wording appropriately limited. Neither reviewer could run Lean or read
the cited paper. We rebuilt from scratch after the fixes (`BUILD-LOG.txt`); the cited passages of arXiv:2107.08423v4
(Definition 2, eq. (3.2), Fact 1 on p. 14, Appendix A.9) were re-read by us in the PDF before release.

| # | Finding (who) | Response |
|---|---|---|
| 1 | State the k = 0 exception next to "as asked": the question does not say k ≥ 1, and f_0 ≡ 0 (Astra 1) | **Fixed.** README §1 and NOTE.md (after Theorem 1) say "yes, for every positive integer k; for k = 0, f_0 ≡ 0". The Lean statements keep `1 ≤ k`. |
| 2 | NOTE.md attributes the exact values to `prop2_values`; name `prop2_half`, `prop2_three_quarters`; say that the Proposition 2 declarations use `f` and the measure form follows from `prob_eq_f`; the witness has l > g, so it does not touch the MO answer and does not show necessity (Astra 4, Gemini 1) | **Fixed** in the NOTE.md table and §8. NOTE.md §6 already says that we do not claim necessity of 2l ≤ 1+g, and README §1 says the witness has 2l > 1+g. |
| 3 | The thread description: the attached text dated only the question edit (6 January 2026), not the comments, and listed the comments in page order (Astra 9, Gemini 2) | **Checked on the page and fixed.** The page gives the comment times: the comment under the answer (the h(p) example) is from 15 October 2024, 03:26 UTC; the comment under the question ("The answer given is incorrect …") is from 6 January 2026, 05:36 UTC; both are by the asker. NOTE.md now says which post each comment is on, with its date. |
| 4 | Report the scans as run: mode B starts at k = 2; list the counts 45, 29, 19, 6, 3, 3; the grid has 201 entries (199 distinct values); state the underflow skip and the −10⁻⁹ threshold; mode A minimum 0.337 (Astra 6, Gemini 4, 6) | **Fixed** in NOTE.md §7. |
| 5 | Labels: the table calls all of §7 floating point although `verify.py` is exact; the Lemma C minimum 1.005 is for k ≤ 200 only (Astra 7, Gemini 6) | **Fixed.** The table distinguishes the exact checks (`verify.py`, `prop2.py`) from the floating-point ones; §7 says the 1.005 minimum is over k ≤ 200 and gives the random-case minimum (1.03) separately. |
| 6 | Not all files were attached (`verify.py`, `lemmaC.py`, `run_all.sh`, the random Lemma C output), so the sampling rules, the 10⁸ claim and the timing could not be checked (Astra 7, Gemini scope) | All are in `code/`. `run_all.sh` regenerated every `.out` file in this release in about 15 s. `lemmaC.py rand` draws k from {10³, 10⁴, 10⁵, 10⁶, 10⁸} and uniform up to 10⁷ (`lemmaC_rand.out`). |
| 7 | "Gives Fact 1 for every θ": the mixture argument gives monotonicity and the endpoint values; the polynomial claim needs finite support; θ must live on positive integers; call f_k the fixed-sample-size response probability (Astra 8, Gemini 7) | **Fixed** in NOTE.md §9 and README §1 (for θ on the positive integers; polynomial when θ has finite support; f_k is the response probability of a k-agent). |
| 8 | Credit the sketch's scope precisely: "the subcase g + l ≥ 1 (under 2l ≤ 1+g)" (Astra 9) | **Fixed** (above). The sketch's own statement is "a complete proof when g + l ≥ 1 (and 2l ≤ 1+g)". |
| 9 | Credit Astra for the integer form of the grid sign check (Gemini 8) | **Fixed** in NOTE.md §9. |
| 10 | REVIEW-RESPONSES.md lacked the pre-publication section, although README describes it (Astra 10, Gemini 3) | **Done** (this section and `reviews/prepub-*.md`). |
| 11 | Drop "for any g, l" from "the first proof we found" (Astra 10) | **Fixed** in README §4. |
| 12 | If the full thread snapshot ships, extend the CC BY-SA notice to the reproduced answer and comments (Astra 10) | Not applicable: the package quotes only the question; the answer and comments are described, not reproduced. |
| 13 | NOTE.md §7: give a direct witness that lY − (1+g)W is not stochastically decreasing (Astra 11) | **Added:** at p = 0 it is 0 surely, while for 0 < p < 1 it is positive with positive probability (e.g. Y = k, W = 0). |
| 14 | NOTE.md §8: the Lean proof works with the Bernstein polynomial `F` and pairs masses via `ratio_identity`, `row_dom`, not with P(α) (Astra 11) | **Fixed** in NOTE.md §8. |
| 15 | `Check.lean` does not print axioms for `lemmaC`, `prop2_half`, `prop2_three_quarters` (Gemini 5) | **Done.** All three are now printed; each reports the standard axioms (`BUILD-LOG.txt`). |
| 16 | BUILD-LOG.txt summary counts 9 `if_neg` warnings while the full output seems to show 7 (Astra 5) | **Checked; the count is right.** The full output has 9 such warnings: line 898 (three, columns 10, 21, 32), 916, 919 (two), 1160 and 1239 (two). |
| 17 | BUILD-LOG.txt calls the output unedited but contains a line from our local compile gate (Gemini 9) | **Fixed.** The gate line is now shown separately in the header, and the lake output follows unedited. |
| 18 | `#print axioms` does not enforce an allowlist; no build evidence for Lean v4.33.1 (Astra 5, Gemini scope) | Agreed. The log shows the reported axiom sets, which we checked line by line. The package claims only Lean v4.36.0 / Mathlib fc4f59e577. |
| 19 | Five `noncomputable section`s without `end`, and 47 linter/deprecation warnings in `MO478827.lean` (Gemini 9) | Left as is (harmless, disclosed in README §2 and BUILD-LOG.txt); the reviewed proof file is unchanged apart from section comments. |
