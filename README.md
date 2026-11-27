# P((1+g)X + lY > k) is strictly decreasing in p when 2l ≤ 1+g, but not for all g, l ∈ (0,1) (Lean-checked): an answer to MathOverflow 478827

## 1. The question and the result

MathOverflow [478827](https://mathoverflow.net/questions/478827) (EGT, 14 September 2024; one answer, which the
asker says is incorrect, when last checked on 27 November 2026) asks the following. Let g, l ∈ (0,1) with g ≥ l,
p ∈ [0,1], and let X ~ Bin(k, 1−p) and Y ~ Bin(k, p) be independent. Is

    f_k(p) = P((1+g)X + lY > k)

strictly decreasing in p?

**Answer: yes, for every positive integer k** (**Theorem 1, Lean-checked**; for k = 0, f_0 ≡ 0). For every k ≥ 1, f_k is strictly decreasing on [0,1] whenever
0 < g < 1 and 0 < l ≤ (1+g)/2. This covers the question's range 0 < l ≤ g < 1.

**The extra hypothesis cannot simply be dropped** (**Proposition 2, Lean-checked**). For k = 10, g = 1/7 and
l = 99/100 (so g, l ∈ (0,1) but 2l > 1+g), f_10(1/2) = 617125/2^20 ≈ 0.5885 < f_10(3/4) = 659148839341/4^20 ≈ 0.5995.

**Why.** Write W = k − X, so Y and W are i.i.d. Bin(k, p) and the event is gk + lY − (1+g)W > 0. The asker's own
derivative formula writes −f_k'(p)/k as a sum over a staircase region. After the substitution α = p/(1−p) it is a
positive multiple of a polynomial P(α). Its negative monomials are isolated, one for each step of the staircase.
When 2l ≤ 1+g, no two steps are adjacent. Each negative monomial is then dominated, by AM–GM, by positive monomials
of neighbouring columns that no other step uses. One case reduces to an inequality about integers only
(Lemma C). The full proof is in [`NOTE.md`](NOTE.md).

**Context.** f_k is the payoff-sampling dynamic of the hawk–dove game studied by Arigapudi, Heller and Schreiber
(arXiv:2107.08423, eq. (3.2)). Their Fact 1 states strict decrease for all g, l ∈ (0,1), as immediate from basic properties of binomial
random variables.
Proposition 2 lies in that range, so Fact 1 does not hold as stated in the arXiv version. Theorem 1 proves it
whenever 2l ≤ 1+g (for every sample-size distribution on the positive integers), which includes their
standard games g = l. We have not read the 2025 journal version
(Games Econ. Behav., doi:10.1016/j.geb.2025.03.003), which may differ. NOTE.md §9 gives the details.

## 2. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.36.0) and Mathlib (commit
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) are pinned by `lean-toolchain`, `lakefile.toml` and
`lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds MO478827.lean and Check.lean
```

The build prints `#print axioms` for every main theorem. Each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of both files. Neither
file contains `sorry`, `admit`, `axiom` or `native_decide`. `MO478827.lean` raises the heartbeat limit for one
lemma (`set_option maxHeartbeats 1000000 in`, before `lemmaC`); this only gives the elaborator more time. The build
also prints linter and deprecation warnings for `MO478827.lean`; none of them is an error.

Numerics (optional; Python 3 with numpy, scipy and mpmath): `cd code && sh run_all.sh` reproduces every
`code/*.out` file in about 15 seconds (fixed seeds). NOTE.md §7 describes them.

## 3. The Lean statements

- **`MO478827.lean`** (1258 lines) contains the proof. Its main theorem is stated for the explicit double sum
  ```lean
  def fk (k : ℕ) (g l : ℝ) (p : ℝ) : ℝ :=
    ∑ x ∈ range (k + 1), ∑ y ∈ range (k + 1),
      if (k : ℝ) < (1 + g) * x + l * y then
        ((k.choose x : ℝ) * (1 - p) ^ x * p ^ (k - x)) * ((k.choose y : ℝ) * p ^ y * (1 - p) ^ (k - y))
      else 0

  theorem fk_strictAnti (k : ℕ) (hk : 1 ≤ k) (g l : ℝ) (hg0 : 0 < g) (hg1 : g < 1) (hl0 : 0 < l)
      (hl2 : 2 * l ≤ 1 + g) : StrictAntiOn (fk k g l) (Set.Icc 0 1)
  ```
- **`Check.lean`** restates the question from the MathOverflow text and does not reuse the definitions of
  `MO478827.lean`:
  - `binPMF k q j = C(k,j) q^j (1−q)^(k−j)` and
    `f k g l p = Σ_{x,y ≤ k} [(1+g)x + ly > k] · binPMF k (1−p) x · binPMF k p y`, written from scratch.
    `binPMF_isPMF` shows that `binPMF k q` is a probability mass function for 0 ≤ q ≤ 1. `f_eq_fk` proves
    `f = MO478827.fk`.
  - `theorem1`: Theorem 1 for `f`. `answer`: the question exactly as asked (0 < g < 1, 0 < l < 1, g ≥ l), with
    conclusion `StrictAntiOn (f k g l) (Set.Icc 0 1)`.
  - `prop2_values`: `f 10 (1/7) (99/100) (1/2) < f 10 (1/7) (99/100) (3/4)`, with the exact values in
    `prop2_half` and `prop2_three_quarters`. `prop2_not_antitone`: f_10 is not even `AntitoneOn [0,1]` for these
    parameters. `fact1_fails`: monotonicity does not hold for all k ≥ 1 and all g, l ∈ (0,1).
  - `prob k g l p`: the same probability computed with Mathlib's binomial distribution. It is the measure of the
    event {(x, y) : (1+g)x + ly > k} under `(binomial k (σ p)).prod (binomial k p)`, for `p` in Mathlib's unit
    interval (`σ p = 1 − p`). `prob_of_indep`: for any independent random variables X ~ Bin(k, 1−p) and
    Y ~ Bin(k, p) on any probability space, `P((1+g)X + lY > k) = prob k g l p`. `prob_eq_f`:
    `prob k g l p = f k g l p`. `theorem1_measure` and `answer_measure`: `StrictAnti (prob k g l)`.

**Not formalized:** the sign of f_10' on the grid a/100 in Proposition 2 (exact integer arithmetic in
`code/prop2.py`) and the numerical scans.

## 4. What is standard and what is new

- **Credited.** The question and the derivative reduction (eq. (1) of NOTE.md) are the asker's. The function and
  the general claim (Fact 1) are from S. Arigapudi, Y. Heller and A. Schreiber, *Sampling dynamics and stable
  mixing in hawk–dove games*, [arXiv:2107.08423](https://arxiv.org/abs/2107.08423). The proof route of NOTE.md
  §§2–4 and Case 1 of §5 follows a brainstorm sketch by Fable, an Anthropic model (`reviews/brainstorm-fable-sketch.md`).
- **New, as far as we have searched:** Theorem 1 (the first proof of this monotonicity that we found), the extension from l ≤ g
  to 2l ≤ 1+g, Lemma C, Proposition 2 (the counterexample to the unrestricted statement) and the Lean proofs.
- **What the search did not cover.** We read only the arXiv version (v4) of the Arigapudi–Heller–Schreiber paper,
  and the earlier MPRA versions by text search. We did not read the journal article (Arigapudi and Heller, Games
  Econ. Behav. 151 (2025) 148–161, [doi:10.1016/j.geb.2025.03.003](https://doi.org/10.1016/j.geb.2025.03.003)),
  which may restate, restrict or prove Fact 1 differently, or a 2026 SSRN working paper by the same authors.
  NOTE.md §9 lists the search and its limits.

## 5. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics, the Lean summary, the numerics, the literature and the credits |
| `MO478827.lean` | the Lean proof |
| `Check.lean` | the restatement from the MathOverflow text (explicit and measure-theoretic), Proposition 2, and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | the numerical cross-checks (`run_all.sh` and its outputs; not needed for the proof) |
| `REVIEW-RESPONSES.md`, `reviews/` | the brainstorm sketch, the referee reviews (of the mathematics, of the Lean statements, and of this package before publication) and our responses |

## 6. Authorship, AI disclosure, license

- Ming-Chih Kao (Stanford University, GitHub @koolkao).
- The proofs, the Lean code and this text were written by Claude Code agents (Anthropic) directed by the owner.
  Fable (Anthropic) contributed the proof sketch credited above.
- Independent automated reviews checked the mathematics (Fable, Astra 6.2, Gemini 4 Neon), the Lean statement
  (Fable) and the package before publication (Astra 6.2 and Gemini 4 Neon, separately).
- The owner reviewed the work and is responsible for it.
- Code and text: Apache License 2.0 (`LICENSE`). The question quoted in `NOTE.md` and in the header of
  `Check.lean` is by EGT on MathOverflow, licensed CC BY-SA 4.0.
