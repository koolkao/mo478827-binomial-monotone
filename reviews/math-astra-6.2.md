# astra (170 s)

**Theorem 1 is CORRECT, and Proposition 2 is CORRECT.** The allotments are disjoint, including at the first and last steps. Equality \(Z(y,w)=0\) is handled on the correct side throughout. The one **FIXABLE GAP** is in the *independent Lean restatement* of the stronger theorem. The original MO question is written out literally, while the stronger example refers to an imported function whose definition is absent from the supplied text.

### Theorem 1

| Part | Verdict | Referee check |
|---|---|---|
| Reformulation and column tops, `proof.md:19–35` | **CORRECT** | Reflecting \(X\) gives \(W=k-X\sim\mathrm{Bin}(k,p)\), still independent of \(Y\). Substitution gives exactly \(Z=gk+ly-(1+g)w\). In particular, \(u(y)=\lceil(gk+ly)/(1+g)\rceil-1\). This formula works even when the quotient is integral. Since \(Z(y,0)>0>Z(y,k)\), every top is in \(0,\ldots,k-1\). For \(k=1\), the event is exactly \(W=0\). |
| Steps and ties, `proof.md:28–35` | **CORRECT** | The ceiling argument increases by \(l/(1+g)\) per column and by at most one over two columns. Thus steps have height one and cannot be consecutive, including when \(2l=1+g\). Their new height satisfies \(1\le w_c\le k-1\). At the crossing, \(Z(c,w_c)\le0<Z(c+1,w_c)\), giving precisely the weak F1 and strict F2 used later. |
| Derivative, `proof.md:39–44` | **CORRECT** | Zero extension of \(b_{k-1}\) handles \(j=0,k\) in the derivative identity. The \(y\)-difference contributes \(+1\) only at \((c,w_c)\). For **every** \(y=0,\ldots,k\), the \(w\)-difference contributes \(-1\) at \(w'=u(y)\), which is in the difference range \(0,\ldots,k-1\). This gives (1) with the displayed sign. |
| Polynomial and strictness, `proof.md:50–60` | **CORRECT** | Substituting \(b_{k-1}(j)=(k-j)b_k(j)/(kq)\) gives exactly \(q^{2k-1}P(p/q)/k\) for \(0<p<1\). The column degrees strictly increase, and each step skips exactly its negative term’s degree. Once \(P\ge0\), \(f\) is nonincreasing. Equality at two distinct points would make the polynomial constant on the intervening interval and hence everywhere, contradicting \(f(0)=1,\ f(1)=0\). This proves strictness on the closed interval. |
| Runs and allotments, `proof.md:64–76` | **CORRECT** | The row interval is open on the left and closed on the right because \(Z(y,w')>0\) and \(Z(y,w'+1)\le0\). A full such interval of length \(h\) contains at least \(\lfloor h\rfloor\) integers, including for integral \(h\). In a shared run of length \(r=c'-c\), the first allocation ends at \(c+\lceil r/2\rceil\); the second starts at \(c'-\lfloor r/2\rfloor+1=c+\lceil r/2\rceil+1\). There is no overlap. An exterior run can have length one and goes wholly to its sole step. With no steps there is no negative term to cover. |
| AM–GM, `proof.md:78–91` | **CORRECT** | The paired degrees are \(c+w-i\) and \(c+w+i\). For \(i=1\), using \((k-w+1)\binom{k}{w-1}=w\binom{k}{w}\) gives \(R_{-1}R_{+1}/L^2=A\). Moving from pair \(i\) to pair \(i+1\) multiplies this ratio by \((N_1-i)(N_2-i)/((N_1+i)(N_2+i))\), giving exactly \(P_i\). Since \(i\le m\le\min(c+1,k-c)\), all paired columns are in range. |
| Case split, `proof.md:95–105` | **CORRECT** | The integers satisfy either \(2w\ge c+1\) or \(2w\le c\). In Case 1, F2 gives \(2v>k-t\), so integrality gives the needed \(2v\ge k-t+1\), even for \(t=k\). In Case 2, F1 and \(gk>0\) give \(c/w<(1+g)/l\), hence \(s\le\rho\). Shared runs provide at least \(\lfloor s/2\rfloor\) owned columns on either side. For an exterior run the available count is exactly \(N_1\) or \(N_2\), as used in \(m_0\). |

**Lemma C — CORRECT** (`proof.md:107–136`). In (a), the conversion from \(c<(s+1)w\) to \(c+1\le(s+1)w\) uses integrality correctly. In (b), the final lower bound exceeds \(wH/2\) by \(w(N_2-1)/(2N_1N_2)\), which also covers \(N_2=1\). In (c), all product factors are in \([0,1]\), and summing \(i(i-1)/2\) gives exactly \((M^3-M)/6\). In (d1), \(s=2,3\) are covered by (a) alone. For \(s\ge4\), the stated bound exceeds one for both parities.

The rounding in (d2) works. There is also a short exact check that removes the approximate roots from this part of the proof. Take \(M=\lfloor X+1/2\rfloor\). In (d2), \(M\le\lfloor X\rfloor+1\le\lfloor s/2\rfloor<N_1\). For \(N_2\ge2\), \(X<\sqrt{2N_2}\le N_2\), so \(M\le N_2\). For \(N_2=1\), \(X<\sqrt2<3/2\) gives \(M=1\). Now \(2/3\le M/X\le4/3\): below \(X=3/2\) use \(M=1\), and above it use \(|M-X|\le1/2\). The concave cubic \(\psi\) takes values \(92/81\) and \(88/81\) at those two endpoints. Thus \(\psi(M/X)>1\), which is enough for the last inequality in (d2).

### Proposition 2 — CORRECT

For the stated parameters, \(u(y)=\lceil(1000+693y)/800\rceil-1\). Its eleven values are
\[
(1,2,2,3,4,5,6,7,8,9,9).
\]
Relative to \(W\le Y\), the event gains \((y,w)=(0,1),(1,2)\) and loses \((10,10)\). Writing \(b_j=\binom{10}{j}p^j(1-p)^{10-j}\), symmetry therefore gives
\[
f_{10}(p)=\frac{1+\sum_{j=0}^{10}b_j^2}{2}+b_0b_1+b_1b_2-b_{10}^2.
\]
The exact values in `proof.md:9–11` are
\[
f_{10}(1/2)=\frac{617125}{1048576},
\qquad
f_{10}(3/4)=\frac{659148839341}{1099511627776}.
\]
They give the stated decimal prefixes and the strict increase. This disproves unrestricted monotonicity without making any necessity claim about \(2l\le1+g\).

For the subsidiary derivative claim, the following is a reproducible integer check for exactly the 27 stated grid points. The sum is \(100^{21}p(1-p)f'_{10}(p)\) at \(p=a/100\), obtained by differentiating each event monomial. I did not run code or inspect `num/cex2.py`.

```python
from math import comb

u = (1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 9)
for a in range(52, 79):
    assert sum(
        (100*(y+w) - 20*a) * comb(10, y) * comb(10, w)
        * a**(y+w) * (100-a)**(20-y-w)
        for y in range(11) for w in range(u[y]+1)
    ) > 0
```

### Lean statement

- **Original question — CORRECT** (`Verify478827.lean:10–16`). Both `range (k + 1)` sums include \(0\) and \(k\). The first mass is \(\mathrm{Bin}(k,1-p)\), the second is \(\mathrm{Bin}(k,p)\), and multiplication encodes independence. The test uses strict `>`. `StrictAntiOn … (Set.Icc 0 1)` includes both endpoints and has the requested direction. The unused `hg0` is implied by `hl0` and `hlg`.
- **Stronger Theorem 1 — FIXABLE GAP in independent verification** (`Verify478827.lean:21–24`). The hypotheses and `StrictAntiOn` conclusion are correct. The function in that conclusion is `MO478827.fk k g l`. The supplied file contains `#print MO478827.fk`, but omits both its output and the definition from `All`. To make the check self-contained at the statement level, use the literal double sum from lines 12–15 as the target of the second `example`, with its current hypotheses and proof term. Successful elaboration would then check the connection directly.
- **CI and axioms — unverified from the attachments.** Lines 18–19 request the two relevant axiom reports. The reported successful build in `proof.md:157–161` used Lean v4.36. The supplied text does not establish compilation or the axiom output on Lean v4.33.1 / Mathlib `0df444a`.

I do not know a reference establishing this particular monotonicity theorem. The binomial derivative identity is the standard Bernstein-basis derivative identity. It gives the signed boundary sum in (1), but its sign still requires proof.

