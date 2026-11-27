# gemini (382 s)

### Summary of Verdicts

| Part | Verdict | Key Finding |
| :--- | :--- | :--- |
| **§1. Reformulation ($W = k - X$, column tops, (F1)/(F2))** | **CORRECT** | All bounds, $k=1$ case, non-consecutive steps, and $Z(y,w)=0$ boundary checks hold. |
| **§2. Derivative formula (1)** | **CORRECT** | Summation by parts has zero boundary leakage; $0 \le u(y) \le n$ ensures every column contributes. |
| **§3. Polynomial $P(\alpha)$ in $\alpha = p/(1-p)$** | **CORRECT** | Factoring, degree separation, and polynomial non-constancy ($f(0)=1 \ne 0=f(1)$) are airtight. |
| **§4. Runs, allotments, and AM–GM criterion (2)** | **CORRECT** | Allotments are disjoint; half-open interval handles $Z=0$ cleanly; $R_{-i}R_{+i}/L^2 = A P_i$ is exact. |
| **§5. Case split & Case 1 ($2w \ge t$)** | **CORRECT** | Exhaustive integer split; integrality of $2v > k-t \Rightarrow 2v \ge k-t+1$ works cleanly. |
| **§5. Case 2 setup & Lemma C** | **CORRECT** | Every algebraic bound, cubic root, and boundary case ($N_2 \in \{1,2,3\}$) checks out. |
| **Proposition 2 (counterexample numbers)** | **CORRECT** | Exact hand computation confirms $f_{10}(1/2) = 617125/2^{20} \approx 0.588536 < 659148839341/4^{20} \approx 0.599492 = f_{10}(3/4)$ (minor presentation note: proof deferred to `num/cex2.py`). |
| **`Verify478827.lean` (Theorem 1 formalization)** | **FIXABLE GAP** | Lines 10–16 faithfully state the MO question ($g \ge l$), but lines 22–23 (Theorem 1, $2l \le 1+g$) leave `MO478827.fk` opaque instead of kernel-checking it against the explicit binomial sum. |

---

### Detailed Part-by-Part Review

#### 1. Reformulation via $W = k - X$ (`proof.md`, L17–35) — **CORRECT**
- **Law and event:** $W = k - X \sim \mathrm{Bin}(k,p)$ independent of $Y \sim \mathrm{Bin}(k,p)$, and $(1+g)(k-W) + lY > k \iff Z(Y,W) := gk + lY - (1+g)W > 0$. Exact.
- **$k=1$ (L24):** $Z(y,0) = g+ly > 0$ and $Z(y,1) = ly - 1 \le l - 1 < 0$ (since $2l \le 1+g < 2 \Rightarrow l < 1$). Thus $R = \{(0,0),(1,0)\}$ and $f_1(p) = (b_1(0)+b_1(1))b_1(0) = 1-p$, strictly decreasing on $[0,1]$.
- **Column tops & $Z(y,w)=0$ boundary (L26–31):** Since $Z(y,0) = gk+ly > 0$ (using $g>0$) and $Z(y,k) = ly - k \le (l-1)k < 0$ (using $l<1$), $0 \le u(y) \le n := k-1$ for all $y \in \{0..k\}$, and $(y,w) \in R \iff w \le u(y)$.
  - $u(y+1)-u(y) \in \{0,1\}$: $Z(y+1,u(y)) = Z(y,u(y))+l > 0$, while $Z(y+1,u(y)+2) = Z(y,u(y)+1) + l - (1+g) < 0$ since $Z(y,u(y)+1) \le 0$ and $l < 1+g$.
  - No consecutive steps, even at $2l = 1+g$ and $Z(y,u(y)+1) = 0$: $Z(y+2, u(y)+2) = Z(y, u(y)+1) + 2l - (1+g) \le 0$. Because membership in $R$ is strict ($Z > 0$), $Z(y+2,u(y)+2) = 0$ still excludes $(y+2, u(y)+2)$ from $R$, forcing $u(y+2) \le u(y)+1$.
  - $1 \le w_c \le n$: $w_c = u(c)+1 \ge 1$ and $w_c = u(c+1) \le n$.
- **(F1) & (F2) (L34–35):** $(c,w) \notin R \iff (1+g)w \ge gk + lc$; $(t,w) \in R \iff (1+g)w < gk + lt \iff (1+g)(k-w) > k - lt$. Exact.

#### 2. Derivative formula (`proof.md`, L37–46) — **CORRECT**
- $b'_k(j) = k(b_n(j-1) - b_n(j))$ holds for all $j \in \{0..k\}$ under the convention $b_n(-1) = b_n(k) = 0$.
- Summation by parts (L40) has no leftover boundary terms precisely because $b_n(-1) = b_n(n+1) = 0$, with $y', w'$ running over $\{0..n\}$ (making those ranges explicit in L40 would be slightly cleaner).
- For $y' \in \{0..n\}$ and $w \in \{0..k\}$, $1_R(y'+1,w) - 1_R(y',w) = 1$ iff $y'$ is a step and $w = w_{y'}$ (which lies in $\{1..n\} \subset \{0..k\}$).
- For $y \in \{0..k\}$ and $w' \in \{0..n\}$, $1_R(y,w'+1) - 1_R(y,w') = -1$ iff $w' = u(y)$ (which lies in $\{0..n\}$ by §1).
- Edge case of zero steps (possible when $lk$ is tiny): the second sum in (1) is empty ($0$), $P(\alpha) > 0$, and everything goes through vacuously.

#### 3. Polynomial $P(\alpha)$ in $\alpha = p/(1-p)$ (`proof.md`, L48–60) — **CORRECT**
- For $p \in (0,1)$, $q = 1-p > 0$, $\alpha = p/q > 0$, $b_k(j) = \binom{k}{j} q^k \alpha^j$ and $b_n(j) = \frac{k-j}{k}\binom{k}{j} q^{k-1} \alpha^j$ for $0 \le j \le n$, giving $D(p) = \frac{q^{2k-1}}{k} P(\alpha)$ identically.
- Degrees of positive terms $d(y) = y + u(y)$ strictly increase by $1$ across non-steps and jump by $2$ across steps, with step $c$'s negative term at the skipped degree $c + w_c = d(c) + 1$.
- Reduction to $P(\alpha) \ge 0$ for $\alpha > 0$ (L59–60): $f'(p) \le 0$ on $(0,1)$ implies $f$ is antitone on $[0,1]$. At $p=0$, $(0,0) \in R \Rightarrow f(0)=1$; at $p=1$, $(k,k) \notin R \Rightarrow f(1)=0$. Since $f$ is a non-constant polynomial, it cannot be constant on any nondegenerate subinterval $[a,b] \subset [0,1]$, hence $f$ is strictly decreasing on $[0,1]$.

#### 4. Runs, allotments, and AM–GM (`proof.md`, L62–91) — **CORRECT**
- **Integrality & $Z=0$ in runs (L64–70):** $u(y) = w' \iff Z(y,w') > 0 \text{ and } Z(y,w'+1) \le 0 \iff y \in \bigl(\frac{(1+g)w'-gk}{l},\,\frac{(1+g)(w'+1)-gk}{l}\bigr]$ (intersected with $\{0..k\}$; L64 slightly omits "$\cap \{0..k\}$", which L69–70 immediately addresses for interior runs). Because the interval is half-open $(a, a+L]$ with $L = (1+g)/l \ge 2$, the integer count is $\lfloor a+L \rfloor - \lfloor a \rfloor \ge \lfloor L \rfloor = \rho \ge 2$ unconditionally—even if either endpoint is an integer (i.e., $Z(y,w')=0$ or $Z(y,w'+1)=0$).
- **Full rows:** If $c_{\mathrm{prev}} < c$ are consecutive steps, then $u(c_{\mathrm{prev}}) = w-2$ and $u(c+1) = w$, so every integer $y$ in the interval of row $w-1$ satisfies $c_{\mathrm{prev}} < y < c+1$, hence lies in $\{c_{\mathrm{prev}}+1, \dots, c\} \subset [0,k]$. Thus $c - c_{\mathrm{prev}} \ge \rho \ge 2$.
- **Disjointness and boundary ranges (L72–76):** If the steps are $0 \le c_1 < \dots < c_r \le k-1$, the runs partition $\{0..k\}$ into $[0,c_1], [c_1+1,c_2], \dots, [c_r+1,k]$. Each interior run $[c+1,c']$ of length $\mathrm{len} = c'-c \ge \rho \ge 2$ splits cleanly into $[c+1, c+\lceil \mathrm{len}/2 \rceil]$ (for $c$) and $[c'-\lfloor \mathrm{len}/2 \rfloor+1, c']$ (for $c'$), which are disjoint since $\lceil \mathrm{len}/2 \rceil + \lfloor \mathrm{len}/2 \rfloor = \mathrm{len}$. Boundary runs $[0,c_1]$ ($n_L = c_1+1 \ge 1$) and $[c_r+1,k]$ ($n_R = k-c_r \ge 1$) go to $c_1$ and $c_r$ respectively. Hence all owned monomial sets across steps are pairwise disjoint, $1 \le m = \min(n_L, n_R) \le \min(c+1, k-c)$, and for $i \in \{1..m\}$ we have $c-i+1 \in \{0..c\}$ with $u(c-i+1)=w-1$ and $c+i \in \{c+1..k\}$ with $u(c+i)=w$.
  - *(Lean simplification note, L156–157)*: using symmetric windows of width $\min(\lfloor \rho/2 \rfloor, c+1, k-c)$ is also disjoint because $2\lfloor \rho/2 \rfloor \le \rho \le c'-c$, and still contains $m_0$.
- **AM–GM algebra (L78–88):**
  - $(k-w+1)\binom{k}{w-1} = w\binom{k}{w}$ and $\binom{k}{c+1} = \frac{k-c}{c+1}\binom{k}{c}$ give $R_{-1}R_{+1}/L^2 = \frac{w(k-w)}{(c+1)(k-c)} = A$.
  - For $1 \le i < m$, $\frac{R_{-(i+1)}}{R_{-i}} = \frac{\binom{k}{c-i}}{\binom{k}{c-i+1}} = \frac{c+1-i}{k-c+i}$ and $\frac{R_{+(i+1)}}{R_{+i}} = \frac{\binom{k}{c+i+1}}{\binom{k}{c+i}} = \frac{k-c-i}{c+1+i}$, matching $P_{i+1}/P_i$ exactly.

#### 5. Case Split and Case 1 (`proof.md`, L93–98) — **CORRECT**
- $2w \ge t = c+1$ vs. $2w \le c$ is an exact integer partition (note $c \in \{0,1\}$ always falls in Case 1 since $w \ge 1$).
- In Case 1 ($i=1$ only, valid since $m \ge 1$): (F2) gives $v > \frac{k-lt}{1+g}$, and
  $$\frac{k-lt}{1+g} - \frac{k-t}{2} = \frac{(1-g)k + (1+g-2l)t}{2(1+g)} > 0$$
  (using $g < 1$ and $2l \le 1+g$). Hence $2v > k-t$, so by integrality $2v \ge k-t+1 \ge 1$, giving $4wv = (2w)(2v) \ge t(k-t+1)$, i.e., $2\sqrt{A} \ge 1$.

#### 6. Case 2 Setup and Lemma C (`proof.md`, L100–138) — **CORRECT**
- **Setup (L100–105):** From $2w \le c$, $s := \lfloor c/w \rfloor \ge 2$. By (F1), $lc \le (1+g)w - gk < (1+g)w$, so $c/w < (1+g)/l$ and $s \le \rho$. Every case of shared/unshared left/right run gives $n_L, n_R \ge m_0 := \min(\lfloor s/2 \rfloor, N_1, N_2) \ge 1$. Since $m \le \min(N_1, N_2)$, all factors in $P_i$ are strictly positive for $1 \le i \le m$, so restricting to any $1 \le M \le m_0$ is valid.
- **Lemma C preliminaries (L111):** $N_1 = c+1 \ge 3$ and $N_2 = k-c \ge 1$, so $H = 1/N_1 + 1/N_2 \le 4/3 < 2$ and $X = \sqrt{2/H} \ge \sqrt{3/2} > 1$.
- **(a) (L113):** $w < c \Rightarrow k-w > k-c = N_2 \Rightarrow A \ge w/N_1$. Since $c < (s+1)w$ are integers, $N_1 = c+1 \le (s+1)w$, so $w/N_1 \ge 1/(s+1)$. Exact.
- **(b) (L115):** $2w \le c \Rightarrow k-w = N_2 + c - w \ge N_2 + (N_1-1)/2$, hence $A \ge w\bigl(\frac{1}{N_1} + \frac{1}{2N_2} - \frac{1}{2N_1N_2}\bigr) \ge w\bigl(\frac{1}{2N_1} + \frac{1}{2N_2}\bigr) = \frac{wH}{2}$ since $\frac{1}{2N_1} \ge \frac{1}{2N_1N_2} \iff N_2 \ge 1$. Exact.
- **(c) (L117–119):** For $0 \le j \le N$, $\sqrt{(N-j)/(N+j)} \ge (N-j)/N \iff N^2(N-j) \ge (N-j)^2(N+j)$, true since $N^2 \ge N^2 - j^2$. For $1 \le j \le M-1 < \min(N_1,N_2)$, all factors $1 - j/N_r \in (0,1)$, so Weierstrass' product inequality gives $\sqrt{P_i} \ge 1 - H\frac{i(i-1)}{2}$ unconditionally (even if the RHS is negative). Summing $\sum_{i=1}^M \binom{i}{2} = \binom{M+1}{3} = (M^3-M)/6$ gives (c). Exact.
- **(d1) $\lfloor s/2 \rfloor \le \lfloor X \rfloor$ (L121–127):**
  - $M = \lfloor s/2 \rfloor$ ($\max(1, \cdot)$ is redundant since $s \ge 2$). $M \le c/2 < N_1$; for $M \ge 2$, $M \le \lfloor X \rfloor \le X < \sqrt{2N_2}$ (since $H > 1/N_2$), which forces $N_2 \ge 2$ and $\sqrt{2N_2} \le N_2$. Thus $1 \le M \le m_0$.
  - $M=1$ ($s \in \{2,3\}$): $2\sqrt{A} \ge 2/\sqrt{s+1} \ge 1$.
  - $M \ge 2$ ($s \ge 4$): $HM^2 \le HX^2 = 2 \Rightarrow \sum_{i=1}^M \sqrt{P_i} > M(1 - HM^2/6) \ge 2M/3$. Then $2\sqrt{A}\sum \sqrt{P_i} \ge \frac{4\lfloor s/2 \rfloor}{3\sqrt{s+1}}$, which is $8/(3\sqrt{5}) \approx 1.193$ ($s=4$), $8/(3\sqrt{6}) \approx 1.089$ ($s=5$), and $\ge \frac{2(s-1)}{3\sqrt{s+1}} \ge \frac{10}{3\sqrt{7}} \approx 1.260$ ($s \ge 6$; $\frac{(s-1)^2}{s+1} = s - 3 + \frac{4}{s+1}$ is strictly increasing for $s > 1$). Exact.
- **(d2) $\lfloor s/2 \rfloor \ge \lfloor X \rfloor + 1$ (L129–136):**
  - $\psi(\theta) = 2\theta - \frac{2}{3}\theta^3$ increases on $(0,1]$ from $0$ to $4/3$ and decreases on $[1,\sqrt{3})$ to $0$, so $\psi \ge 1$ on $[\theta_1,\theta_2]$. Direct check of $2\theta^3 - 6\theta + 3 = 0$ confirms $\theta_1 \approx 0.557875$ and $\theta_2 \approx 1.384367$, matching `proof.md`.
  - When $\lfloor X \rfloor / X < \theta_1$: $1 \le \lfloor X \rfloor < \theta_1 X \Rightarrow X > 1/\theta_1 \approx 1.7925 > 1.792$, and $X - 1 < \lfloor X \rfloor < \theta_1 X \Rightarrow X < 1/(1-\theta_1) \approx 2.2618 < 2.262$. Since $\lfloor X \rfloor = 2 \Rightarrow 2/X > 2/2.262 > 0.884 > \theta_1$, necessarily $\lfloor X \rfloor = 1$, $X \in (1/\theta_1, 2)$, $M = 2$, and $\theta = 2/X \in (1, 2\theta_1) \subset (1, 1.116) \subset [\theta_1, \theta_2]$.
  - $1 \le M \le m_0$: $M \le \lfloor X \rfloor + 1 \le \lfloor s/2 \rfloor < N_1$. For $M \le N_2$: $X < \sqrt{2N_2}$, so for $N_2 \ge 4$, $M \le X+1 < \sqrt{2N_2}+1 \le N_2$ (as $N_2^2 - 4N_2 + 1 \ge 1 > 0$); for $N_2=3$, $X < \sqrt{6} \Rightarrow \lfloor X \rfloor \le 2 \Rightarrow M \le 3$; for $N_2=2$, $X < 2 \Rightarrow \lfloor X \rfloor \le 1 \Rightarrow M \le 2$; for $N_2=1$, $X < \sqrt{2} < 1/\theta_1 \Rightarrow \lfloor X \rfloor / X = 1/X > 1/\sqrt{2} > \theta_1$, so the first branch applies and $M = \lfloor X \rfloor = 1$.
  - Final bound: by (b) and $w \ge 1$, $\sqrt{A} \ge 1/X$. The lower bound $M - (M^3-M)/(3X^2) > M(1-\theta^2/3) > 0$ (since $\theta \le \theta_2 < \sqrt{3}$), justifying multiplying by $2\sqrt{A} \ge 2/X$, yielding $\psi(\theta) + \frac{2\theta}{3X^2} \ge \psi(\theta) \ge 1$. Exact.
- *Tiny remark-level omission (L141–143):* Section 6 lists where $g < 1$, $l < 1$, $2l \le 1+g$, and $gk \ge 0$ enter, but omits that strict $g > 0$ is needed in §1 for $Z(0,0) = gk > 0$ (giving $u(0) \ge 0$ and $f(0) = 1$; at $g = 0$, $f(0) = 0$ and $f$ is not decreasing).

#### 7. Proposition 2's Numbers (`proof.md`, L9–12) — **CORRECT**
Independent exact calculation for $k=10$, $g=1/7$, $l=99/100$:
- $Z(y,w) > 0 \iff 800w < 1000 + 693y$, which yields column tops
  $$u(0..10) = (1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 9).$$
- Compared to $\{w \le y\}$, $R$ adds $(0,1)$ and $(1,2)$ and removes $(10,10)$. By i.i.d. symmetry $P(W \le Y) = \frac{1}{2} + \frac{1}{2}\sum_{j=0}^{10} b_{10}(j)^2$, so
  $$f_{10}(p) = \tfrac{1}{2} + \tfrac{1}{2}\sum_{j=0}^{10} b_{10}(j)^2 + b_{10}(0)b_{10}(1) + b_{10}(1)b_{10}(2) - b_{10}(10)^2.$$
- At $p = 1/2$: $\sum \binom{10}{j}^2 = \binom{20}{10} = 184756$, so
  $$f_{10}(1/2) = \frac{524288 + 92378 + 10 + 450 - 1}{2^{20}} = \frac{617125}{1048576} \approx 0.58853626.$$
  Matches `0.58853…`.
- At $p = 3/4$: with $c_j = \binom{10}{j} 3^j$ ($c_0=1, c_1=30, c_2=405, c_3=3240, c_4=17010, c_5=61236, c_6=153090, c_7=262440, c_8=295245, c_9=196830, c_{10}=59049$; $\sum c_j = 1048576 = 4^{10}$), we get $\sum c_j^2 = 225759595348$, $c_0 c_1 + c_1 c_2 = 12180$, $c_{10}^2 = 3486784401$, and
  $$f_{10}(3/4) = \frac{1}{2} + \frac{112879797674 + 12180 - 3486784401}{4^{20}} = \frac{659148839341}{1099511627776} \approx 0.59949237.$$
  Matches `0.59949…`.
- Minor presentation notes: (i) the proof of Proposition 2 is not written out in `proof.md` (only deferred to `num/cex2.py`), though the 5-line derivation above makes it completely self-contained; (ii) "$f'_{10}(p) > 0$ for $p = 0.52, \dots, 0.78$" (L10) is slightly ambiguous between sample points at step $0.01$ and the entire interval $[0.52, 0.78]$ (the sign transitions around $0.52$ and $0.78$ are consistent with the competition between $\frac{1}{2}\frac{d}{dp}P(W=Y) > 0$ on $(1/2,1)$ and $-20p^{19}$).

#### 8. Faithfulness of `Verify478827.lean` — **FIXABLE GAP**
- **First `example` (MO 478827 question, L10–16) — CORRECT:**
  - Hypotheses `hk : 1 ≤ k`, `hg0 : 0 < g`, `hg1 : g < 1`, `hl0 : 0 < l`, `hl1 : l < 1`, `hlg : g ≥ l` literally match the MO 478827 statement.
  - The double sum over `x ∈ range (k + 1)` and `y ∈ range (k + 1)` with `((k.choose x : ℝ) * (1 - p) ^ x * p ^ (k - x)) * ((k.choose y : ℝ) * p ^ y * (1 - p) ^ (k - y))` and predicate `(1 + g) * (x : ℝ) + l * (y : ℝ) > (k : ℝ)` accurately encodes $P((1+g)X + lY > k)$ for independent $X \sim \mathrm{Bin}(k,1-p)$, $Y \sim \mathrm{Bin}(k,p)$, including endpoints $p=0,1$ via Lean's `0 ^ 0 = 1` and exact `ℕ` subtraction `k - x`, `k - y` on `range (k + 1)`.
  - `StrictAntiOn ... (Set.Icc (0 : ℝ) 1)` faithfully encodes strict decreasingness on $[0,1]$.
- **Second `example` (Theorem 1 under $2l \le 1+g$, L22–23) — FIXABLE GAP:**
  - Hypotheses `hk : 1 ≤ k`, `hg0 : 0 < g`, `hg1 : g < 1`, `hl0 : 0 < l`, `hl2 : 2 * l ≤ 1 + g` faithfully match Theorem 1.
  - **Gap:** The conclusion states `StrictAntiOn (MO478827.fk k g l) (Set.Icc 0 1)` without unfolding `MO478827.fk`! Relying on a human to inspect `#print MO478827.fk` (L24) does not make `Verify478827.lean` a kernel-checked independent restatement of Theorem 1 (whereas L10–16 *does* force definitional equality with the explicit sum).
  - **Fix:** Replace `MO478827.fk k g l` in L23 with the same explicit double sum used in L12–15 (or define a local `private def` in `Verify478827.lean` and use it in both examples).
- **Additional scope/CI notes:**
  - `proof.md` (L149–150) reports building `All.lean` on Lean v4.36.0 (`pequalnp-proofs` Mathlib), whereas CI checks Lean v4.33.1 / Mathlib `0df444a`; compatibility of `All.lean` with v4.33.1 is unverified from these files alone.
  - Proposition 2 is not stated in `Verify478827.lean`.

---

### Is This Result Known?

- Monotonicity of probabilities of **monotone** events in i.i.d. Bernoulli variables (e.g., single binomial tails or positive linear combinations of same-parameter binomials) is classical via stochastic dominance / monotone coupling and Russo's formula (L. Russo, *On the critical percolation probabilities*, Z. Wahrscheinlichkeitstheorie verw. Gebiete 56 (1981), 229–237).
- Here the event $\{(1+g)X + lY > k\} = \{lY - (1+g)W > -gk\}$ is **non-monotone** in the i.i.d. $\mathrm{Bin}(k,p)$ variables $(Y,W)$ (increasing in $Y$, decreasing in $W$), so coupling/stochastic-dominance tools do not apply—and indeed monotonicity fails for $2l > 1+g$ (e.g., $l = 1+g$ approaches $\mathbb{P}(W \le Y) = \frac{1+\mathbb{P}(W=Y)}{2}$, which is *increasing* on $[1/2,1]$).
- The derivative identity (1) is standard from $b'_k(j) = k(b_{k-1}(j-1) - b_{k-1}(j))$ (and was already noted by the MO asker). I am **not** aware of an existing published reference proving this specific monotonicity theorem for $\mathbb{P}((1+g)X + lY > k)$ under $2l \le 1+g$ or using this AM–GM allotment reduction.

