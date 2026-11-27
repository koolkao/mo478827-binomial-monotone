# Proposition 2 (exact rational arithmetic): k = 10, g = 1/7, l = 99/100.
# f(p) = P((1+g) X + l Y > k), X ~ Bin(k, 1-p), Y ~ Bin(k, p) independent (the question's form), and the same
# value from the form w(p) = P((1+g) X' < g k + l Y), X', Y iid Bin(k, p) (eq. (3.2) of arXiv:2107.08423).
from fractions import Fraction as F
from math import comb
k, g, l = 10, F(1, 7), F(99, 100)
def b(k, q, j): return comb(k, j) * q**j * (1 - q)**(k - j)
def f(p):
    return sum(b(k, 1 - p, x) * b(k, p, y) for x in range(k + 1) for y in range(k + 1) if (1 + g) * x + l * y > k)
def w(p):
    return sum(b(k, p, x) * b(k, p, y) for x in range(k + 1) for y in range(k + 1) if (1 + g) * x < g * k + l * y)
for p in (F(1, 2), F(3, 4)):
    assert f(p) == w(p)
    print("f(%s) = %s = %.6f" % (p, f(p), float(f(p))))
print("f(1/2) < f(3/4):", f(F(1, 2)) < f(F(3, 4)))
# column tops u(y) = max{w : g k + l y - (1+g) w > 0}
u = [max(v for v in range(k + 1) if g * k + l * y - (1 + g) * v > 0) for y in range(k + 1)]
print("u(0..10) =", u)
# sign of f'(p) at p = a/100: 100^21 p (1-p) f'(p) is the integer below (event in the (y, w = k - x) variables)
def dsign(a):
    return sum((100 * (y + v) - 20 * a) * comb(k, y) * comb(k, v) * a**(y + v) * (100 - a)**(20 - y - v)
               for y in range(k + 1) for v in range(u[y] + 1))
pos = [a for a in range(1, 100) if dsign(a) > 0]
print("f'(a/100) > 0 exactly for a in", pos)
