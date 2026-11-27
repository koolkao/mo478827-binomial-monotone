# gemini (234 s)

### Scope and what I cannot certify

Because this review is purely by inspection (no tools or commands run), I **cannot certify**:
- that `MO478827.lean` and `Check.lean` compile from scratch on Lean v4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, that `BUILD-LOG.txt` was generated from the exact attached versions of those files, or that `#print axioms` outputs `[propext, Classical.choice, Quot.sound]`;
- that the files compile on the Left to Solve CI pin (Lean v4.33.1 / Mathlib `0df444a`)—`README.md` and `REVIEW-RESPONSES.md` appropriately make no claim about v4.33.1;
- the contents of files referenced by the package but not attached here: `lean-toolchain`, `lake-manifest.json`, `LICENSE`, `code/run_all.sh`, `code/verify.py`, `code/lemmaC.py` (and any random-run output), and `reviews/*`;
- the exact text/numbering of `arXiv:2107.08423` v4 (Definition 2, eq. (3.2), Fact 1 on p. 14, Appendix A.9) or the MPRA papers.

---

### Summary by review area

1. **Statement faithfulness:** **Pass** (with one documentation mismatch in `NOTE.md`, Finding 1).
   - `Check.lean` (`binPMF`, `f`) writes out the independent binomial sum from scratch: `x` has parameter `1 - p`, `y` has parameter `p`, the inequality is strict (`(1 + g) * x + l * y > k`), `k - x` and `k - y` never underflow on `range (k + 1)`, and Lean's `0 ^ 0 = 1` gives the exact point masses at `p = 0` and `p = 1` (confirmed by `binPMF_isPMF`).
   - `f_eq_fk` is a genuine, non-circular bridge from `Check.lean`'s `f` to `MO478827.fk` (only rewriting `1 - (1 - p) = p`).
   - `theorem1` and `answer` faithfully capture Theorem 1 (`k ≥ 1`, `0 < g < 1`, `0 < l`, `2 * l ≤ 1 + g`) and the MO question (`0 < g < 1`, `0 < l < 1`, `g ≥ l`) with `StrictAntiOn (f k g l) (Set.Icc 0 1)`. The hypothesis `k ≥ 1` is mathematically necessary (for `k = 0`, `f_0 ≡ 0`).
   - `prob`, `prob_of_indep`, `prob_eq_f`, `theorem1_measure`, and `answer_measure` faithfully express the measure-theoretic statement: `binomial k (σ p)` gives `Bin(k, 1 - p)` in the first coordinate (`X`), `binomial k p` gives `Bin(k, p)` in the second (`Y`), `IndepFun X Y P` forces the joint law to equal the product measure, `[IsProbabilityMeasure P]` rules out `Measure.real` junk values (`⊤ ↦ 0`), and `StrictAnti (prob k g l)` on `unitInterval` matches strict decrease on `[0, 1]`. Moreover, the fact that `prob_eq_f` proves `prob k g l p = f k g l p` confirms that Mathlib's `ProbabilityTheory.binomial k p` has the right parameter convention (`k` trials, success probability `p`).
   - `prop2_half`, `prop2_three_quarters`, `prop2_values`, `prop2_not_antitone`, and `fact1_fails` faithfully state Proposition 2 and the failure of even weak monotonicity (`AntitoneOn`, hence also `StrictAntiOn`) over `k ≥ 1, g, l ∈ (0, 1)`. (I also checked the closed-form derivation in `NOTE.md` §6 and the exact integer derivative formula in `code/prop2.py` by hand; both are exact.)
2. **Soundness hygiene:** **Pass.** No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `partial`, `opaque`, `implemented_by`, `extern`, or `csimp` appear in either Lean file. The single `set_option maxHeartbeats 1000000 in` (`MO478827.lean:141`) is scoped to `lemmaC` and benign. All hypotheses in exported theorems are consistent and non-vacuous. Definitions live in `MO478827` / `MO478827Check` with no harmful shadowing of Mathlib symbols used in theorem statements. `open Classical` in `MO478827.lean:778` is scoped to Part 4's namespace block, and `Decidable` subsingleton elimination ensures the `if` conditions in `fk` and `f` are independent of decidability instances.
3. **Paper vs. Lean labelling:** **Mostly clean**, with minor imprecisions in `NOTE.md` (Findings 1, 4, 6). `CITATION.cff` and `.zenodo.json` are accurate.
4. **Literature, novelty wording, and credits:** **Strong and well-hedged**, with one verification issue on the MO thread comment date (Finding 2) and minor nits (Findings 7, 8). The treatment of Arigapudi–Heller–Schreiber (`arXiv:2107.08423` v4) and the unread GEB 2025 article is factual, courteous, and avoids overclaiming about other results in their paper. Novelty is appropriately hedged ("new as far as we have searched" plus explicit search limits). Credits and AI disclosure are thorough.
5. **README / metadata vs. code:** **Mostly aligned**, with small discrepancies to clean up before tagging (Findings 1, 3, 4, 5, 6, 9).

---

### Numbered findings

1. **[SHOULD FIX] `NOTE.md` attributes Proposition 2's exact values to `prop2_values` and omits `prop2_half` / `prop2_three_quarters`** (`NOTE.md:40`, `NOTE.md:213`; cf. `Check.lean:83-92`, `README.md:62-63`).
   `MO478827Check.prop2_values` states only the inequality `f 10 (1/7) (99/100) (1/2) < f 10 (1/7) (99/100) (3/4)`. The two exact rational values are proved in `prop2_half` and `prop2_three_quarters`. `README.md:62-63` states this accurately, whereas `NOTE.md` lists only ``(`prop2_values`, `prop2_not_antitone`, `fact1_fails`)`` for "the two exact values and `f_10(1/2) < f_10(3/4)`" in both the Main results table and Section 8. Add `prop2_half` and `prop2_three_quarters` in both places in `NOTE.md`.

2. **[SHOULD FIX] MO thread comment date/order in `NOTE.md` is not supported by the attached `MO478827-question.txt`** (`NOTE.md:16-20` vs. `MO478827-question.txt:1-3, 55-58`).
   `NOTE.md:19` states: *"two comments by the asker, the later one (6 January 2026) saying that the answer is incorrect because the claimed stochastic order is wrong."* In `MO478827-question.txt`, `2026-01-06` is recorded only as the question's `last edited` date; neither comment carries a timestamp or indicates whether it was posted on the question or on the answer; and *"The answer given is incorrect..."* appears **first**, ahead of *"I am a bit unsure..."*. Verify against the live MO thread whether the comment itself is dated 6 January 2026 (or whether that is only the question's edit date, and which post each comment sits on), and align `NOTE.md:19` (and any archived snapshot) with the verified facts.

3. **[SHOULD FIX] `README.md` promises pre-publication reviews in `reviews/` and `REVIEW-RESPONSES.md` that are not yet recorded in `REVIEW-RESPONSES.md`** (`README.md:83, 90`; `REVIEW-RESPONSES.md:1-44`).
   `README.md:90` states that *"Independent automated reviews checked ... the package before publication (Astra 6.2 and Gemini 4 Neon, separately)"* and §5 says `REVIEW-RESPONSES.md` and `reviews/` contain the pre-publication referee reviews and responses. Before publishing, commit the pre-publication review reports under `reviews/` and add a pre-publication section to `REVIEW-RESPONSES.md` (expected at this stage, but must be completed prior to release).

4. **[SHOULD FIX] `NOTE.md` §7 description of `scan.py` does not note that mode B omits `k = 1`** (`NOTE.md:195-198` vs. `code-scan_B.out:1-9`).
   `NOTE.md:195` says `scan.py` runs for `k ∈ {1, 2, 3, 5, 10, 20, 50, 100, 200, 400}` and then reports *"For 2l > 1+g, f_k' > 0 somewhere for 3 to 45 of the 1000 instances for each k ≥ 10, and for none at k ≤ 5."* However, `code-scan_B.out` runs only for `k ∈ {2, 3, 5, 10, 20, 50, 100, 200, 400}` (skipping `k = 1`, where `f_1(p) = 1 - p` trivially has `f_1' ≡ -1`). Clarify that mode B starts at `k = 2` (and `k = 1` is trivial).

5. **[NIT] `#print axioms` in `Check.lean` does not individually list `MO478827.lemmaC`, `prop2_half`, or `prop2_three_quarters`** (`Check.lean:166-178` vs. `README.md:34`).
   All three are transitively checked via `MO478827.fk_strictAnti` and `MO478827Check.prop2_values`, so there is no soundness gap, but adding `#print axioms` for them would make *"every main theorem"* in `README.md:34` literally exhaustive.

6. **[NIT] Minor precision issues in `NOTE.md` §7 and Main results table for the Python scripts** (`NOTE.md:42, 187-198`; `code-lemmaC_full.out:2`; `code-scan.py:11`).
   - `code-lemmaC_full.out:2` reports `worst true sum (k<=200) 1.0050633235094988`, whereas `NOTE.md:192-194` implies the minimum `1.005` was evaluated over all `k ≤ 400` and the random `k ≤ 10^8` run; clarify `(k ≤ 200)`.
   - The Main results table (`NOTE.md:42`) labels all of Section 7 as *"floating point"*, though `verify.py` uses exact rational arithmetic for the derivative identity and combinatorial checks (only the AM–GM margin is floating point) and `README.md:40` lists `mpmath` as a dependency.
   - In `code-scan.py:11`, `ps` has 201 entries because `0.1` and `0.9` are duplicated at the joins of `logspace` and `linspace` (199 distinct grid points).

7. **[NIT] Mixture corollary in `NOTE.md` §9 should qualify `θ` against `k = 0`** (`NOTE.md:229`).
   *"Since a mixture of strictly decreasing functions is strictly decreasing, Theorem 1 gives Fact 1 for every θ in that range."* Since Theorem 1 requires `k ≥ 1` (`f_0 ≡ 0`), adding *"for every sample-size distribution θ on k ≥ 1"* (or noting `θ` is supported on positive integers in Definition 2) avoids a pedantic edge case.

8. **[NIT] Credit consistency for `code/prop2.py`'s integer derivative check** (`REVIEW-RESPONSES.md:35` vs. `NOTE.md:174, 255`).
   `REVIEW-RESPONSES.md` row 2 refers to the grid sign computation as *"Astra's integer check"*, whereas `NOTE.md` §6 and §9 credit Astra 6.2 only for the shorter `(d2)` variant. If the integer scaling came from Astra's review, mention it alongside `(d2)` in `NOTE.md` §9.

9. **[NIT] `BUILD-LOG.txt` wrapper line and `MO478827.lean` stylistic polish** (`BUILD-LOG.txt:2, 23`; `MO478827.lean:15, 411, 582, 774, 1206`).
   - `BUILD-LOG.txt:2` says *"Unedited lake output"*, while line 23 (`gate: load=42 waited=736s freeGB=18 at 2026-11-27T23:13:23Z`) comes from a local build-gating wrapper. Either note the wrapper line or strip it / re-run `lake` directly.
   - `MO478827.lean` opens `noncomputable section` five times without matching `end`s (harmless) and emits 47 deprecation/linter warnings on v4.36.0 (`push_neg`, `if_pos`/`if_neg`, etc.). These are transparently disclosed in `README.md` and `BUILD-LOG.txt`, so cleaning them is optional.

---

### Overall verdict

**PUBLISH AFTER FIXES**

There are no blockers: the Lean statements (both explicit and measure-theoretic) are faithful to MathOverflow 478827, Theorem 1, and Proposition 2; the bridge lemmas are non-circular; soundness hygiene is clean; and the literature discussion, novelty hedging, and AI disclosure are careful and honest. Resolving the four small `SHOULD FIX` documentation/packaging items above (Findings 1–4) will make the package ready for GitHub and Zenodo.

