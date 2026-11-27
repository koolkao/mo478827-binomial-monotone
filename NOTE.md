# A weighted two-binomial tail that decreases in p (MathOverflow 478827)

Ming-Chih Kao (Stanford University), 27 November 2026. Written by Claude Code agents (Anthropic) directed by the
author, who reviewed it and is responsible for it. Credits are in Section 9.

## The question

MathOverflow 478827, "Probability of sum of i.i.d. random variables being positive", asked by EGT
(https://mathoverflow.net/users/151054/egt) on 14 September 2024 (https://mathoverflow.net/questions/478827;
CC BY-SA 4.0). The question, quoted from the post:

> Let g, l ∈ (0,1), g ≥ l, and p ∈ [0,1]. Let X(k,1−p) be a random variable with binomial distribution with
> parameters k and 1−p. Let Y(k,p) be a random variable with binomial distribution with parameters k and p. It is
> given that X(k,1−p) and Y(k,p) are independent. Consider the function given by
> f_k(p) = P((1+g)X(k,1−p) + lY(k,p) > k).
> Can we say that the function f_k(p) is strictly decreasing in p? Even if we can show this for g = l that would be
> great.

The post goes on to compute f_k'(p) and reduce the question to a comparison of two probabilities (the reduction is
our eq. (1) below). State of the thread when last checked (27 November 2026, 22:49 UTC, from the page itself): one
answer (posted 13 October 2024, edited 20 October 2024, score 1, not accepted), which argues by a coupling with
uniform variables; and two comments by the asker: one under the answer (15 October 2024) giving a function for
which the same argument would prove a false monotonicity, and one under the question (6 January 2026) saying that
the answer is incorrect because the claimed stochastic order is wrong. There is no other answer.

## Main results

Throughout, k ≥ 1, X ~ Bin(k, 1−p) and Y ~ Bin(k, p) are independent, and f_k(p) = P((1+g)X + lY > k).

**Theorem 1.** If 0 < g < 1 and 0 < l ≤ (1+g)/2, then f_k is strictly decreasing on [0,1].

In particular the answer to the question is **yes**, for every positive integer k: if 0 < l ≤ g < 1 then
2l ≤ 2g < 1+g. (If zero trials were allowed, f_0 ≡ 0; the question's own derivative computation uses k ≥ 1.)

**Proposition 2 (the hypothesis cannot simply be dropped).** For k = 10, g = 1/7, l = 99/100 (so g, l ∈ (0,1) but
2l > 1+g),

  f_10(1/2) = 617125/1048576 = 0.588536… < f_10(3/4) = 659148839341/1099511627776 = 0.599492….

So f_10 is not even weakly decreasing for these parameters.

| Result | Status |
|---|---|
| Theorem 1, for every k ≥ 1, 0 < g < 1, 0 < l ≤ (1+g)/2 | **Lean-checked** (`MO478827Check.theorem1`, `theorem1_measure`) |
| The question as asked (g, l ∈ (0,1), g ≥ l) | **Lean-checked** (`MO478827Check.answer`, `answer_measure`) |
| Proposition 2: the two exact values, f_10(1/2) < f_10(3/4), f_10 not antitone | **Lean-checked** (`prop2_half`, `prop2_three_quarters`, `prop2_values`, `prop2_not_antitone`, `fact1_fails`) |
| Proposition 2: f_10'(a/100) > 0 for a = 52, …, 78 | exact integer arithmetic (`code/prop2.py`), not in Lean |
| Checks in Section 7 | exact rational arithmetic (`verify.py`: identity (1)/(3), staircase and allotment facts) or floating point (AM–GM margins, Lemma C sums, `scan.py`); not part of the proof |

Section 8 describes the Lean statements.

## 1. Reformulation

Put W := k − X ~ Bin(k, p). Then (1+g)X + lY > k ⟺ Z(Y, W) > 0 with

  Z(y, w) := gk + ly − (1+g)w,

and Y, W are i.i.d. Bin(k, p). Let R := {(y, w) ∈ {0..k}² : Z(y, w) > 0}, so f(p) = Σ_{(y,w)∈R} b_k(y) b_k(w),
where b_m(j) = C(m, j) p^j q^{m−j}, q = 1 − p, and b_m(j) = 0 for j ∉ [0, m]. Write n = k − 1.

The hypotheses give l < 1, since 2l ≤ 1+g < 2.

The case k = 1 is immediate: Z(y, 0) = g + ly > 0 and Z(y, 1) = ly − 1 < 0, so f_1(p) = q. Assume k ≥ 2.

**Column tops.** For y ∈ {0..k} let u(y) := max{w ∈ ℤ : Z(y, w) > 0}; equivalently
u(y) = ⌈(gk + ly)/(1+g)⌉ − 1, which is the asker's m̄(y). Since Z(y, 0) = gk + ly > 0 (this uses g > 0) and
Z(y, k) = ly − k ≤ (l − 1)k < 0, we have 0 ≤ u(y) ≤ n, and (y, w) ∈ R ⟺ w ≤ u(y). As Z(y+1, w) = Z(y, w) + l with
0 < l < 1+g, u is nondecreasing with u(y+1) − u(y) ∈ {0, 1}. Call c ∈ {0..n} a **step** if u(c+1) = u(c) + 1, and
put w_c := u(c) + 1. Then (c, w_c) ∉ R and (c+1, w_c) ∈ R. Because Z(y+2, w) = Z(y, w) + 2l ≤ Z(y, w) + (1+g), we
get u(y+2) ≤ u(y) + 1, so **no two consecutive integers are steps** (also when 2l = 1+g, since membership in R
is strict). Also 1 ≤ w_c ≤ n: w_c ≥ 1 is clear, and w_c = u(c+1) ≤ n.

The two facts used below (t := c+1, v := k − w_c, w := w_c):
- (F1) (c, w) ∉ R: (1+g)w ≥ gk + lc.
- (F2) (t, w) ∈ R: (1+g)w < gk + lt, i.e. (1+g)v > k − lt.

## 2. The derivative

Use d/dp b_k(j) = k(b_n(j−1) − b_n(j)) for 0 ≤ j ≤ k (with b_n(−1) = b_n(k) = 0), and sum by parts in y for fixed
w and in w for fixed y, with y', w' running over {0..n}; no boundary terms remain. This gives

  f'(p)/k = Σ_w b_k(w) Σ_{y'} b_n(y') [1_R(y'+1, w) − 1_R(y', w)] + Σ_y b_k(y) Σ_{w'} b_n(w') [1_R(y, w'+1) − 1_R(y, w')].

R is increasing in y and decreasing in w. So the first bracket is the indicator that y' is a step and w = w_{y'},
and the second is −1 exactly when w' = u(y) (which lies in {0..n}). Hence

  −f'(p)/k = D(p) := Σ_{y=0}^{k} b_k(y) b_n(u(y)) − Σ_{steps c} b_n(c) b_k(w_c).        (1)

This is the asker's own reduction in the question, written in these variables.

## 3. A polynomial in α = p/q

For 0 < p < 1 put α := p/q. Since b_n(j) = (k − j) b_k(j)/(kq), we get D(p) = (q^{2k−1}/k) · P(α), where

  P(α) = Σ_{y=0}^{k} (k − u(y)) C(k, y) C(k, u(y)) α^{y+u(y)} − Σ_{steps c} (k − c) C(k, c) C(k, w_c) α^{c+w_c}.

The positive monomial of column y has degree y + u(y). These degrees increase by 1 from one column to the next,
except that they jump by 2 across each step c (from d := c + u(c) to d + 2). The negative monomial of step c sits
in the skipped degree d + 1 = c + w_c. So P is a sum of nonnegative monomials and isolated negative ones.

It suffices to show P(α) ≥ 0 for all α > 0. Then f' ≤ 0 on (0, 1). Since f is a polynomial with f(0) = 1
(Z(0, 0) = gk > 0) and f(1) = 0 (Z(k, k) = (l − 1)k < 0), it is not constant, so it cannot be constant on any
interval, and f is strictly decreasing on [0, 1].

## 4. Runs, allotments and the AM–GM criterion

**Runs.** The columns with u(y) = w' are the integers in the half-open interval
(((1+g)w' − gk)/l, ((1+g)(w'+1) − gk)/l], of length (1+g)/l ≥ 2. A half-open interval of length h contains at least
⌊h⌋ integers, so each *full* row has at least ρ := ⌊(1+g)/l⌋ ≥ 2 columns. For a step c (row w := w_c), its *left
run* is the set of columns y ≤ c with u(y) = w − 1, i.e. y = c_prev + 1, …, c (c_prev the previous step, or
y = 0, …, c if there is none). Its *right run* is y = c + 1, …, c_next (or c + 1, …, k if there is no next step),
where u(y) = w. A run between two steps is a full row. For the left run, u(c_prev) = w − 2 and u(c+1) = w, so every
integer of the interval of row w − 1 lies in {c_prev + 1, …, c} ⊂ [0, k], and no truncation by 0 or k occurs. So it
has ≥ ρ ≥ 2 columns.

**Allotment.** Each run between consecutive steps c < c' (columns c+1..c') is split: the first ⌈len/2⌉ columns go
to c, the last ⌊len/2⌋ to c'. A run with a step on only one side goes entirely to that step. So step c owns
- on the left, columns c, c−1, …, c−n_L+1, with n_L = ⌊(c − c_prev)/2⌋ (or n_L = c + 1 if c is the first step);
- on the right, columns c+1, …, c+n_R, with n_R = ⌈(c_next − c)/2⌉ (or n_R = k − c if c is the last step);

and different steps own disjoint sets of positive monomials. Let m := min(n_L, n_R) ≥ 1.

**AM–GM.** For i = 1..m, the owned left monomial of column c−i+1 (row w−1) has degree d+1−i and coefficient
R_{−i} = (k−w+1) C(k, c−i+1) C(k, w−1). The owned right monomial of column c+i (row w) has degree d+1+i and
coefficient R_{+i} = (k−w) C(k, c+i) C(k, w). By AM–GM, R_{−i}α^{d+1−i} + R_{+i}α^{d+1+i} ≥ 2√(R_{−i}R_{+i}) α^{d+1}.
With L := (k−c) C(k, c) C(k, w) (the coefficient of the negative monomial), a direct computation gives

  R_{−i} R_{+i} / L² = A · P_i,  A := w(k−w) / ((c+1)(k−c)),
  P_i := Π_{j=1}^{i−1} (c+1−j)(k−c−j) / ((c+1+j)(k−c+j))   (P_1 = 1).

Hence the negative monomial of step c is dominated by monomials it owns as soon as

  2 √A · Σ_{i=1}^{m} √P_i ≥ 1.                                                    (2)

If (2) holds for every step, then P(α) is at least the sum of the unused nonnegative monomials, so P(α) ≥ 0, and
Theorem 1 follows.

## 5. Proof of (2)

Fix a step c, w = w_c, t = c + 1, v = k − w, and put N1 := c + 1, N2 := k − c (both ≥ 1). The cases 2w ≥ c + 1 and
2w ≤ c cover all steps.

**Case 1: 2w ≥ t.** Use only i = 1: (2) reads 4w(k − w) ≥ t(k − t + 1). By (F2), v > (k − lt)/(1+g) ≥ (k − t)/2;
the last inequality is (1 − g)k + (1 + g − 2l)t ≥ 0, which uses g < 1 and 2l ≤ 1+g. As v is an integer,
2v ≥ k − t + 1. Hence 4wv = (2w)(2v) ≥ t(k − t + 1).

**Case 2: 2w ≤ c.** Let s := ⌊c/w⌋ ≥ 2. By (F1), lc ≤ (1+g)w − gk ≤ (1+g)w, so c/w ≤ (1+g)/l and s ≤ ρ.
Therefore a run between two steps has ≥ s columns, and

  m ≥ m0 := min(⌊s/2⌋, N1, N2)  (≥ 1, since s ≥ 2):

a shared left run gives n_L ≥ ⌊ρ/2⌋ ≥ ⌊s/2⌋ and an unshared one gives n_L = N1; similarly n_R ≥ ⌈ρ/2⌉ or
n_R = N2. Since P_i ≥ 0 for i ≤ m (all factors have j ≤ m − 1 < min(N1, N2)), it suffices to prove (2) with m
replaced by m0, and likewise any M ≤ m0 may be used below. This is a statement about integers only:

**Lemma C.** Let k ≥ 2, 0 ≤ c ≤ k − 1 and w ≥ 1 be integers with 2w ≤ c. Put s := ⌊c/w⌋ (≥ 2), N1 := c + 1,
N2 := k − c, A := w(k − w)/(N1 N2), P_i := Π_{j=1}^{i−1} (N1 − j)(N2 − j)/((N1 + j)(N2 + j)) and
m0 := min(⌊s/2⌋, N1, N2) (≥ 1). Then 2√A Σ_{i=1}^{m0} √P_i ≥ 1.

*Proof.* Put H := 1/N1 + 1/N2 ≤ 2 and X := √(2/H) ≥ 1.

(a) A ≥ w/N1 ≥ 1/(s+1). First, k − w ≥ k − c = N2 since w ≤ c. Second, c < (s+1)w gives N1 ≤ (s+1)w.

(b) A ≥ wH/2. Since w ≤ c/2, k − w ≥ N2 + (N1 − 1)/2, so A ≥ w[1/N1 + 1/(2N2) − 1/(2N1N2)] ≥ w(1/(2N1) + 1/(2N2)).

(c) For every integer 1 ≤ M ≤ min(N1, N2): Σ_{i=1}^{M} √P_i ≥ M − H(M³ − M)/6.
Indeed √((N − j)/(N + j)) ≥ (N − j)/N for 0 ≤ j ≤ N, so
√P_i ≥ Π_{j<i} (1 − j/N1)(1 − j/N2) ≥ 1 − Σ_{j<i} j·H = 1 − H i(i−1)/2 (Weierstrass' product inequality; all
factors lie in [0, 1] because j ≤ M − 1 < min(N1, N2)). Sum over i.

(d1) If ⌊s/2⌋ ≤ ⌊X⌋, take M := ⌊s/2⌋ (≥ 1).
M ≤ m0: M ≤ s/2 < N1. If M ≥ 2 then M ≤ X < √(2N2) (as H > 1/N2), and √(2N2) ≤ N2 for N2 ≥ 2, while N2 = 1 forces
X < √2, ⌊X⌋ = 1 and M = 1.
If M = 1 (s ∈ {2, 3}): the left side of (2) is ≥ 2√A ≥ 2/√(s+1) ≥ 1 by (a).
If M ≥ 2: HM² ≤ HX² = 2, so by (c) Σ√P_i ≥ M − M·HM²/6 ≥ 2M/3, and by (a) the left side of (2) is
≥ (4/3)⌊s/2⌋/√(s+1). This equals 8/(3√5) ≈ 1.19 for s = 4 and 8/(3√6) ≈ 1.09 for s = 5, and it is
≥ (2/3)(s − 1)/√(s+1) ≥ (2/3)·5/√7 ≈ 1.26 for s ≥ 6 (the bound increases with s).

(d2) If ⌊s/2⌋ ≥ ⌊X⌋ + 1: let θ1 ≈ 0.55787 < 1 < θ2 ≈ 1.38437 be the roots of ψ(θ) := 2θ − (2/3)θ³ = 1 in
(0, √3); ψ ≥ 1 on [θ1, θ2]. Take M := ⌊X⌋ if ⌊X⌋/X ≥ θ1, else M := ⌊X⌋ + 1. In the second case X − 1 < ⌊X⌋ < θ1X
and ⌊X⌋ ≥ 1 give 1/θ1 < X < 1/(1 − θ1), i.e. X ∈ (1.792, 2.262). Here ⌊X⌋ = 2 is impossible (2/X > 0.884), so
⌊X⌋ = 1, X ∈ (1.792, 2) and θ := M/X = 2/X ∈ (1, 2θ1) ⊂ (1, 1.116). In both cases θ := M/X ∈ [θ1, θ2].
M ≤ m0: M ≤ ⌊s/2⌋ < N1. Also M ≤ X + 1 < √(2N2) + 1 ≤ N2 if N2 ≥ 4; N2 = 3 gives X < √6, ⌊X⌋ ≤ 2, M ≤ 3; N2 = 2
gives X < 2, M ≤ 2; N2 = 1 gives X < √2 < 1/θ1, hence M = ⌊X⌋ = 1.
By (b) and w ≥ 1, √A ≥ √(H/2) = 1/X. By (c) with H = 2/X², Σ√P_i ≥ M − (M³ − M)/(3X²) > 0 (positive because
θ ≤ θ2 < √3). Multiplying these two lower bounds, which are both nonnegative,
2√A Σ√P_i ≥ (2/X)(M − (M³ − M)/(3X²)) = ψ(θ) + (2/3)θ/X² ≥ ψ(θ) ≥ 1. ∎

So (2) holds for every step, P ≥ 0, and Theorem 1 is proved. ∎

*Remark (a shorter (d2), from the Astra 6.2 review).* In (d2) one can take M := ⌊X + 1/2⌋ instead. Then
2/3 ≤ M/X ≤ 4/3 (use M = 1 for X < 3/2 and |M − X| ≤ 1/2 above), and ψ(2/3) = 92/81, ψ(4/3) = 88/81 are both
> 1. This avoids the numerical roots θ1, θ2. The Lean proof uses the version above.

## 6. Proposition 2

Take k = 10, g = 1/7, l = 99/100. Then Z(y, w) > 0 ⟺ 800w < 1000 + 693y, and the column tops are

  u(0..10) = (1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 9).

Compared with the event {W ≤ Y}, the region R gains (y, w) = (0, 1) and (1, 2) and loses (10, 10). Since W and Y
are i.i.d., P(W ≤ Y) = (1 + Σ_j b_10(j)²)/2, so

  f_10(p) = (1 + Σ_{j=0}^{10} b_10(j)²)/2 + b_10(0) b_10(1) + b_10(1) b_10(2) − b_10(10)².

At p = 1/2, Σ_j C(10, j)² = C(20, 10) = 184756, which gives f_10(1/2) = 617125/2^20. At p = 3/4 the same formula
gives 659148839341/4^20. (This derivation is from the Gemini 4 Neon review; the values are also computed by
brute force in Lean and in `code/prop2.py`.) Moreover 100^21 p(1−p) f_10'(p) at p = a/100 is an integer, and it is
positive exactly for a = 52, …, 78 among a = 1, …, 99 (`code/prop2.py`).

The example is not isolated: random scans find increasing stretches of f_k for many (k, g, l) with 2l > 1+g
(Section 7). We do not claim that 2l ≤ 1+g is necessary.

## 7. Remarks and numerics

- **Where the hypotheses enter.** g > 0 gives Z(0, 0) > 0, hence f(0) = 1 (for g = 0, f_k(0) = 0). 2l ≤ 1+g gives
  "no consecutive steps", so each step has private neighbours on both sides, and is used in Case 1. g < 1 is used
  in Case 1. l < 1 (a consequence) gives u ≤ n and w_c ≤ n. The question's hypothesis l ≤ g is stronger than
  needed; Proposition 2 shows that some condition beyond g, l ∈ (0,1) is needed.
- **Why simple coupling fails.** Raising p moves mass from the heavy-weight coordinates to the light-weight ones,
  so the law of lY − (1+g)W is not stochastically monotone in p. (At p = 0 it is 0 surely; for 0 < p < 1 it is
  positive with positive probability, e.g. on {Y = k, W = 0}; so it is not stochastically decreasing.) This is the
  gap the asker pointed out in the existing answer. Proposition 2 shows that no argument that ignores the size of l can work.
- **Numerics** (`code/`, reproduced by `code/run_all.sh`; none of it is used by the proof):
  - `prop2.py`: Proposition 2 in exact rational arithmetic, including the same values from the form
    P((1+g)X' < gk + lY), X', Y i.i.d. Bin(k, p) (Section 9), and the exact sign of f_10' on the grid a/100.
  - `verify.py`: for 3000 random rational (k, g, l) with 2l ≤ 1+g (k ≤ 150), checks in exact arithmetic the
    identity −f'(p)/k = (q^{2k−1}/k) P(α) at a random rational p (every fifth instance with k ≤ 25), the
    staircase facts of Section 1,
    the allotment of Section 4, and m ≥ m0 in Case 2. The smallest per-step AM–GM sum (floating point) is 1.27.
  - `lemmaC.py` (floating point): Lemma C's case analysis (the bounds (a), (b), the choice of M and the
    analytic lower bound) for all (k, c, w) with k ≤ 400, and for 3000 random (k, c, w) with k up to 10^8. The true
    sum 2√A Σ_{i ≤ m0} √P_i is also computed: its minimum is 1.005 over all cases with k ≤ 200, and 1.03 over the
    random cases where it is computed (m0 ≤ 20000).
  - `scan.py` (floating point): D(p) from (1) on a grid of 201 entries of p (199 distinct values in (0, 1):
    20 log-spaced values near each end and 161 equally spaced in [0.1, 0.9]), for 1000 random real (g, l) per k.
    Grid points where the positive sum D⁺ of (1) underflows (< 10^−250) are skipped, and an instance counts as
    increasing if D/D⁺ < −10^−9 at some grid point. Mode A (2l ≤ 1+g), k ∈ {1, 2, 3, 5, 10, 20, 50, 100, 200,
    400}: no instance is increasing, and the smallest D/D⁺ is 0.337. Mode B (2l > 1+g), k ∈ {2, 3, 5, 10, 20, 50,
    100, 200, 400} (k = 1 is trivial, f_1 = 1 − p): 0 increasing instances for k = 2, 3, 5, and 45, 29, 19, 6, 3, 3
    of 1000 for k = 10, 20, 50, 100, 200, 400.

## 8. Lean formalization

Lean 4 / Mathlib (Lean v4.36.0, Mathlib commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842). No `sorry`; every main
theorem depends only on the axioms propext, Classical.choice and Quot.sound (`BUILD-LOG.txt`).

- `MO478827.lean` (1258 lines) is the proof. It follows Sections 1–5 with two presentational differences. It works
  with the polynomial f in p written in the Bernstein basis (`MO478827.F`), and pairs binomial masses directly
  (`ratio_identity`, `row_dom`) instead of defining P(α). And every step uses the window min(⌊ρ/2⌋, c+1, k−c) on
  each side. Steps are ρ-separated, so these windows are disjoint, and they still
  contain m0. Strictness is proved as in Section 3: f' ≤ 0 on (0, 1) gives an antitone function, and equality
  f(a) = f(b) for a < b would make the polynomial constant on [a, b], hence constant, contradicting f(0) = 1,
  f(1) = 0. Lemma C is `MO478827.lemmaC`; Theorem 1 is `MO478827.fk_strictAnti` for the explicit double sum
  `MO478827.fk`.
- `Check.lean` restates everything from the question text without the vocabulary of the proof:
  - `binPMF k q j = C(k,j) q^j (1−q)^(k−j)` and `f k g l p = Σ_{x,y ≤ k} [(1+g)x + ly > k] binPMF k (1−p) x ·
    binPMF k p y`, written from scratch. `binPMF_isPMF`: binPMF k q is a probability mass function on {0..k}
    for 0 ≤ q ≤ 1. `f_eq_fk` proves f = `MO478827.fk`.
  - `theorem1` (Theorem 1) and `answer` (the question as asked, with the hypotheses g, l ∈ (0,1), g ≥ l) state
    `StrictAntiOn (f k g l) (Set.Icc 0 1)`.
  - `prop2_half`, `prop2_three_quarters`, `prop2_values`, `prop2_not_antitone` and `fact1_fails` state
    Proposition 2 for `f` (the measure form follows at once from `prob_eq_f`): the two exact values, their order, the
    failure of `AntitoneOn` for (k, g, l) = (10, 1/7, 99/100), and hence that monotonicity does not hold for all
    k ≥ 1 and g, l ∈ (0,1). The values are computed by `norm_num` from the 121-term sums.
  - `prob k g l p` is the same probability from Mathlib's binomial distribution: the measure of the event
    {(x, y) : (1+g)x + ly > k} under the product of `ProbabilityTheory.binomial k (σ p)` and
    `ProbabilityTheory.binomial k p`, for p in Mathlib's unit interval (σ p = 1 − p). `prob_of_indep`: for any
    independent random variables X ~ Bin(k, 1−p), Y ~ Bin(k, p) on any probability space,
    P((1+g)X + lY > k) = prob k g l p. `prob_eq_f`: prob k g l p = f k g l p. `theorem1_measure` and
    `answer_measure` state `StrictAnti (prob k g l)`.
- Not formalized: the derivative sign of Proposition 2 on the grid, and the numerics of Section 7.

## 9. Literature, novelty and credits

**Where the function comes from.** f_k is the payoff-sampling ("best experienced payoff") dynamic of the
generalized hawk–dove game in S. Arigapudi, Y. Heller and A. Schreiber, *Sampling dynamics and stable mixing in
hawk–dove games*, arXiv:2107.08423 (v4, 16 June 2022). There (Definition 2) an environment has g, l ∈ (0, 1) and a
sample-size distribution θ. Their eq. (3.2) for θ ≡ k is w(p) = Pr((1+g)X(k, p) < gk + lY(k, p)) with X, Y i.i.d.
Bin(k, p); with X = W this is exactly f_k (`code/prop2.py` checks the two forms agree at the two points of
Proposition 2). Their Fact 1 (p. 14 of v4) states, for both the action-sampling and the payoff-sampling dynamics,
that w_θ is a strictly decreasing polynomial with w_θ(0) = 1 and w_θ(1) = 0, and introduces it as immediate from
the basic properties of binomial random variables; no further proof is given. Their Appendix A.9 reports a computer
check (k < 20) that w_k is decreasing in a special case with small l and g close to 1, which Theorem 1 covers.

**How our results relate to it.** Proposition 2 (θ ≡ 10, g = 1/7, l = 99/100) lies in their parameter range and
shows that Fact 1, as stated in the arXiv version, does not hold for the payoff-sampling dynamic for all
g, l ∈ (0, 1). Theorem 1 proves it whenever 2l ≤ 1+g; this includes their standard hawk–dove games g = l and every
l ≤ g. Here f_k is the response probability of a k-agent (θ ≡ k). Since a mixture of strictly decreasing
functions is strictly decreasing, Theorem 1 gives the monotonicity and the endpoint values of Fact 1 for every
sample-size distribution θ on the positive integers when 2l ≤ 1+g (and w_θ is a polynomial when θ has finite
support). The action-sampling case of Fact 1 (a single binomial tail) is not affected. We do not know whether
the published uses of Fact 1 need parameters outside 2l ≤ 1+g, and we make no claim about the paper's results.

**What we did not read.** We checked only the arXiv version (v4) and, by text search, the earlier MPRA versions
(MPRA 108819, 111771, 111978; the February 2022 versions state the same Fact 1 with "decreasing"). We did **not**
read the journal article S. Arigapudi and Y. Heller, *Stable mixing in hawk–dove games under best experienced
payoff dynamics*, Games Econ. Behav. 151 (2025) 148–161, doi:10.1016/j.geb.2025.03.003 (our download attempts hit a
bot check). The journal version may restate, restrict or prove Fact 1 differently. We also did not read
S. Arigapudi and Y. Heller, *Miscoordination under sample-based learning* (SSRN 6384720, 2026).

**Novelty.** As far as we have searched, Theorem 1 is the first proof of monotonicity for this weighted
two-binomial tail, and Proposition 2 is the first counterexample to the general statement. The search covered:
the papers above and other papers by the same authors (arXiv:2005.05779, arXiv:2305.10301, arXiv:2507.22211);
the titles of 14 works citing them (OpenAlex); classical results on binomial and Poisson-binomial tails
(Hoeffding 1956, Gleser 1975, Boland–Proschan 1983; checked by title and Crossref metadata only, not in full
text), which as far as we can tell concern unweighted sums of independent Bernoulli variables; stochastic ordering
of classical discrete distributions (Klenke–Mattner 2010), which needs every coordinate to move in the same
direction; and arXiv, Zenodo, GitHub and ProofAtlas searches for the question and its keywords (27 November 2026). A result in the unread journal version or in the
evolutionary-game-theory literature we did not reach could precede ours.

**Credits.**
- The question and the derivative reduction (eq. (1)): EGT, MathOverflow 478827.
- The function and the general claim: Arigapudi, Heller and Schreiber, arXiv:2107.08423, eq. (3.2) and Fact 1.
- The proof route of Sections 2–4 and Case 1 of Section 5 (the polynomial P(α), its isolated negative monomials,
  and domination by AM–GM against neighbouring columns) follows a sketch by Fable (Anthropic model), obtained in a
  brainstorm (`reviews/brainstorm-fable-sketch.md`). Lemma C (Case 2), the bookkeeping of the allotments, the
  extension from l ≤ g to 2l ≤ 1+g, Proposition 2 and the Lean formalization are ours.
- The shorter variant of (d2) in Section 5 and the integer form of the sign check of f_10' (`code/prop2.py`) are
  from the Astra 6.2 review; the closed form for f_10 in Section 6 is from the Gemini 4 Neon review.
- Referee reviews (Fable, Astra 6.2, Gemini 4 Neon) are in `reviews/`, with responses in `REVIEW-RESPONSES.md`.
