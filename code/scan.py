# Random (g, l) scan of the sign of f_k'(p) (floating point), using NOTE.md eq. (1):
#   -f'(p)/k = D(p) = sum_y b_k(y) b_{k-1}(u(y)) - sum_{steps c} b_{k-1}(c) b_k(u(c)+1),
# whose identity with the derivative of f is checked exactly in verify.py.
# usage: scan.py k1,k2,... N seed mode ; mode A: 0 < g < 1, 0 < l <= (1+g)/2 ; mode B: 0 < g < 1, (1+g)/2 < l < 1.
# For each k prints min over the p grid and over N random (g, l) of D(p) / (positive part of D(p)), and the number
# of instances (g, l) with D(p) < 0 at some grid point (f increasing there). Grid points where the positive part
# underflows (< 1e-250; only for large k and p near 0 or 1) are skipped.
import sys, numpy as np
from scipy.stats import binom
rng = np.random.default_rng(int(sys.argv[3]))
ps = np.concatenate([np.logspace(-6, -1, 20), np.linspace(0.1, 0.9, 161), 1 - np.logspace(-6, -1, 20)[::-1]])
ks = [int(x) for x in sys.argv[1].split(',')]; N = int(sys.argv[2]); mode = sys.argv[4]
for k in ks:
    n = k - 1
    Bk = np.array([binom.pmf(np.arange(k + 1), k, p) for p in ps])   # b_k(j), j = 0..k
    Bn = np.array([binom.pmf(np.arange(n + 1), n, p) for p in ps])   # b_{k-1}(j), j = 0..k-1
    worst = (9, None); cnt = 0; bad = 0
    while cnt < N:
        g, l = rng.uniform(0, 1, 2)
        if mode == 'A' and not (2 * l <= 1 + g): continue
        if mode == 'B' and not (2 * l > 1 + g): continue
        cnt += 1
        y = np.arange(k + 1)
        u = np.ceil((g * k + l * y) / (1 + g)).astype(int) - 1          # column tops (ties have probability 0)
        assert u.min() >= 0 and u.max() <= n
        steps = [c for c in range(k) if u[c + 1] == u[c] + 1]
        pos = (Bk * Bn[:, u]).sum(axis=1)
        neg = sum(Bn[:, c] * Bk[:, u[c] + 1] for c in steps) if steps else 0 * pos
        ok = pos > 1e-250                                                 # skip grid points where pmfs underflow
        r = np.where(ok, (pos - neg) / np.where(ok, pos, 1), 9); i = r.argmin()
        if r[i] < -1e-9: bad += 1
        if r[i] < worst[0]: worst = (float(r[i]), (round(float(g), 4), round(float(l), 4), round(float(ps[i]), 4)))
    print(mode, "k", k, "min D/D+", round(worst[0], 4), "at (g,l,p)", worst[1], "instances with f' > 0:", bad,
          "of", N, flush=True)
