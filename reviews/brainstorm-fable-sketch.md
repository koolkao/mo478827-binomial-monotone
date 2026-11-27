**Short version:** I have a complete proof when g + l ≥ 1 (and 2l ≤ 1+g), plus a p-free reformulation that I believe finishes the rest with a longer-range version of the same argument. Nothing below was machine-checked (no tools, as asked); I only hand-verified the identity on k=2, g=l=½.

## 1. Reformulation: a polynomial with isolated negative coefficients

Let u(y) = max{w : gk + ly − (1+g)w > 0} for y = 0..k (top of column y in the region R = {Z>0}). Then 0 ≤ u(y) ≤ k−1, u is nondecreasing with increments in {0,1}, and because 2l ≤ 1+g there are no two consecutive increments. Call c ∈ [0,k−1] a *step* if u(c+1) = u(c)+1, and write w_c = u(c)+1.

Russo applied separately to the Y-bits and W-bits gives −f′/k = P(W-bit pivotal) − P(Y-bit pivotal). Given Y=y there is exactly one pivotal w, namely u(y); given W=w the pivotal y exists only at steps. So, with b_m = Bin(m,p) pmf and n = k−1:

D = Σ_{y=0}^{k} b_k(y) b_n(u(y)) − Σ_{steps c} b_k(w_c) b_n(c).

Using b_n(j) = (k−j) b_k(j)/(kq) and α = p/q, this is D = (q^{2k−1}/k)·P(α), where

**P(α) = Σ_{y=0}^{k} (k−u(y)) C(k,y) C(k,u(y)) α^{y+u(y)} − Σ_{steps c} (k−c) C(k,c) C(k,w_c) α^{c+w_c}.**

(Check: k=2, g=l=½ gives P = 2 + 4α − 4α² + 2α³, matching f = q² + 2p³q.)

The structure is:
- The positive monomials sit at degrees y+u(y), which skip exactly one degree at each step.
- The negative monomial of step c sits in that skipped degree d+1, where d = c+u(c).
- Its neighbours at degrees d and d+2 are the points (c, w_c−1) and (c+1, w_c).
- Since no two steps are consecutive, each step owns both neighbours exclusively.

The claim is now: P(α) > 0 for all α > 0, with p eliminated.

## 2. Single-neighbour lemma (AM-GM)

For a step c, let L be its negative coefficient and R⁻, R⁺ the two neighbouring positive coefficients. Then R⁻α^d + R⁺α^{d+2} ≥ Lα^{d+1} for all α if and only if L² ≤ 4R⁻R⁺. Computing the binomial ratios, with t = c+1, w = w_c, v = k−w:

**L² ≤ 4R⁻R⁺ ⇔ 4·w·(k−w) ≥ t·(k−t+1).**

Two facts hold at every step:
- **(F1)** (c,w) ∉ R, so (1+g)w ≥ gk + l(t−1).
- **(F2)** (t,w) ∈ R, so (1+g)v > k − lt.

## 3. Theorem A (complete): the claim holds if 2l ≤ 1+g and g+l ≥ 1

- **2v ≥ k−t+1 always.** By F2, v > (k−lt)/(1+g) ≥ (k−t)/2, because (1−g)k + (1+g−2l)t ≥ 0. Since v is an integer, 2v ≥ k−t+1.
- **2w ≥ t when g+l ≥ 1.** For t=1 this is w ≥ 1. For t ≥ 2, F1 and k ≥ t give (1+g)w ≥ gt + l(t−1), and 2gt + 2l(t−1) ≥ (1+g)t ⇔ (g+2l−1)t ≥ 2l, which holds since g+2l−1 ≥ l.
- **Conclusion.** 4wv ≥ t(k−t+1) at every step, so every negative monomial is dominated by its two private neighbours.
- **Strictness.** If c=0 is a step, then 2w ≥ 2 > t = 1 gives strict domination there; otherwise the y=0 term is unused. So P > 0. (k=1 is trivial: f = q.)

This covers a large part of the parameter space, including the hard-looking corner g, l near 1. It only uses 2l ≤ 1+g, consistent with your counterexample, which has 2l > 1+g.

## 4. Where the single-neighbour criterion fails, and the trivial p-ranges

- **Failure region.** From F1 and F2, the criterion holds whenever 4(gk + l(t−1))(k−lt) ≥ (1+g)² t(k−t+1). In the bulk (t ≈ k/2, large k) it fails only for small g: about g < 7−4√3 ≈ 0.072 as l→0, and about g < 0.045 when l = g. In that regime w/k is tiny and the binomial log-concavity in w beats the factor 4.
- **Compensation.** Small g forces small l, so runs are long: each level has at least ⌊(1+g)/l⌋ ≥ 13 positive monomials between consecutive negatives.
- **Trivial ranges.** From your form of D, a step is negative only if w < kp (for p ≤ ½) or w > kp (for p ≥ ½). Since gk/(1+g) ≤ w < (g+l)k/(1+g), D > 0 trivially for p ≤ g/(1+g) and for p ≥ max(½, (g+l)/(1+g)). In particular, if g+2l ≤ 1 the whole half p ≥ ½ is free.

## 5. Strategy for the remaining case (g+l < 1): multi-neighbour AM-GM

Give each step the nearest m = ⌊run length/2⌋ monomials on each side; these are still disjoint between steps. A sufficient p-free condition is

Σ_{i=1}^{m} 2√(R_{d+1−i}·R_{d+1+i}) ≥ L, i.e. 2√(AB)·Σ_{i=1}^{m} Π_{j<i} √(ρ_jσ_j) ≥ 1,

with A = w/(k−c), B = (k−w)/(c+1), ρ_jσ_j = (c−j+1)(k−c−j) / ((k−c+j)(c+1+j)).

Why I believe it works (heuristic, two regimes):
- **Far from the edges** (c, k−c ≫ 1/l²): the products are about 1, and the sum is about 2m√(AB) ≈ (1/l)·√((gk+lc)(k−lc)/((k−c)(c+1))) ≥ 1/√l. The margin grows as l → 0.
- **Near the edges:** the products decay like exp(−i²(1/c + 1/(k−c))), so the effective m is about √(c(k−c)/k). The sum is then about 2√(w(k−w)/k) ≥ 2√((k−1)/k) ≥ 1, using only 1 ≤ w ≤ k−1.

The work left is making the floors and the crossover rigorous. A fallback I worked through is p-dependent charging:
- Steps left of the mode of b(c) charge right; steps right of the mode charge the whole run to their left.
- This has clear slack: the needed bound reduces to (q−p)(p−l) ≤ (1−l)(1+p)q.
- It needs a fiddly patch at the one run straddling the mode, so I prefer the p-free route.

## 6. Checks to run first

1. For all steps, compute the minimum of 4w(k−w) / (t(k−t+1)). This confirms Theorem A and maps the exact failure set (prediction: only small g, mid-range c).
2. On the failure set, compute the minimum of the multi-neighbour sum in §5 with m = ⌊run/2⌋. If it is ≥ 1 everywhere, the proof is reduced to an inequality about a Beatty staircase with no p in it.
3. If (2) has small-k exceptions, P(α) is an explicit polynomial, so those can be certified by Sturm sequences.

## 7. Other ideas you listed

- **Coupling, hypergeometric conditioning:** dead for the reason you found; the per-pair law has equal mass pq at both extremes.
- **Induction on k:** the staircase u changes globally with k; I see no handle.
- **Total positivity / variation diminishing:** P has many sign changes, so Descartes-type bounds give nothing. The useful structure is local (isolated negatives, 4R⁻R⁺ ≥ L²), which is what §2–5 exploit.
