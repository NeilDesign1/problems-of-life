"""Exact-fraction recomputation of the counterexample to c-f65a63e4576b's published goal.

Published problem.totum.py requires, given zero total energy and zero total momentum,
that d/dt(s12+s13+s23) >= m1*m2/R whenever s12+s13+s23 < R**2. This script checks that
bound at the problem's own published `example`. Every given/throughout hypothesis holds,
the goal is not yet true, and the required rate fails: dS/dt = 0 < by = 1/10.

See notes/lagrange-jacobi-three-body.md for the full writeup.
"""
from fractions import Fraction as F

m1 = m2 = m3 = F(1)
R = F(10)

x1, y1, z1 = F(0), F(0), F(0)
x2, y2, z2 = F(1), F(0), F(0)
x3, y3, z3 = F(2), F(0), F(0)

u1, v1, w1 = F(-5, 6), F(-1, 6), F(-1, 3)
u2, v2, w2 = F(5, 3), F(-1, 6), F(-1, 3)
u3, v3, w3 = F(-5, 6), F(1, 3), F(2, 3)

s12 = (x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2
s13 = (x1 - x3) ** 2 + (y1 - y3) ** 2 + (z1 - z3) ** 2
s23 = (x2 - x3) ** 2 + (y2 - y3) ** 2 + (z2 - z3) ** 2
S = s12 + s13 + s23

dS = (2 * ((x1 - x2) * (u1 - u2) + (y1 - y2) * (v1 - v2) + (z1 - z2) * (w1 - w2))
      + 2 * ((x1 - x3) * (u1 - u3) + (y1 - y3) * (v1 - v3) + (z1 - z3) * (w1 - w3))
      + 2 * ((x2 - x3) * (u2 - u3) + (y2 - y3) * (v2 - v3) + (z2 - z3) * (w2 - w3)))

by = m1 * m2 / R

U = m1 * m2 / s12.sqrt() if hasattr(s12, "sqrt") else None
# s12, s13, s23 are perfect squares here (1, 4, 1), so sqrt is exact.
import math
U = m1 * m2 / F(int(math.isqrt(s12.numerator)), int(math.isqrt(s12.denominator))) \
    + m1 * m3 / F(int(math.isqrt(s13.numerator)), int(math.isqrt(s13.denominator))) \
    + m2 * m3 / F(int(math.isqrt(s23.numerator)), int(math.isqrt(s23.denominator)))

T = (m1 * (u1 ** 2 + v1 ** 2 + w1 ** 2)
     + m2 * (u2 ** 2 + v2 ** 2 + w2 ** 2)
     + m3 * (u3 ** 2 + v3 ** 2 + w3 ** 2)) / 2

px = m1 * u1 + m2 * u2 + m3 * u3
py = m1 * v1 + m2 * v2 + m3 * v3
pz = m1 * w1 + m2 * w2 + m3 * w3

print("s12, s13, s23 =", s12, s13, s23)
print("S =", S, " R^2 =", R ** 2, " (goal not yet true:", S < R ** 2, ")")
print("dS/dt =", dS)
print("required by = m1*m2/R =", by)
print("dS/dt >= by ?", dS >= by, "  <-- FALSE: counterexample")
print("T =", T, " U =", U, " T - U (energy) =", T - U)
print("momentum =", (px, py, pz))
