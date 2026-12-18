"""Partial progress on c-2b5604b99bba: Newton's pull, its tidal Taylor remainders (A), (B), and
the pointwise bounds on its second and third derivatives, |D^2F(z)[h,h]| <= 6|h|^2/|z|^4 and
|D^3F(z)[h,h,h]| <= 24|h|^3/|z|^5.

Status: the two pointwise derivative bounds (every z != 0, every h, h = (k, 0) for k of either
sign -- the published goal's own reduction of "every h" to the x-axis case) are proved here in
full, unconditionally, machine-checked by totum 0.6.0. The two Taylor-remainder claims (A), (B)
(the tidal-force approximation errors) are NOT proved: see notes/tidal-taylor-remainder.md for
the mathematical route (along_segment + taylor_bound, a segment-distance lemma, and a
Cauchy-Schwarz reduction of the vector bound to a scalar one) and the specific point at which
totum's taylor_bound stopped accepting the needed hint.
"""
from fractions import Fraction

from totum import *

x = unknown("x")
y = unknown("y")
r = unknown("r")
s = unknown("s")
t = unknown("t")
k = unknown("k")
u = unknown("u")
v = unknown("v")
dist = sqrt(x ** 2 + y ** 2)
dist2 = x ** 2 + y ** 2

raw = use("interacting_bodies")
at_a = raw.body(1, [0, 0], [0, 0])
mass = raw.body(1, [x, y], [0, 0])
pull = raw.gravity(1)


def _n3():
    """The exact closed forms of the x- and y-components of D^3F(z)[h,h,h] for h = (k, 0)."""
    N3x = -24 * x ** 4 + 72 * x ** 2 * y ** 2 - 9 * y ** 4
    N3y = 45 * x * y ** 3 - 60 * x ** 3 * y
    return N3x, N3y


@theorem
def second_derivative_bound():
    """|D^2F(z)[h,h]| <= 6|h|^2/|z|^4 for every z != 0 and every h = (k, 0), k of either sign.

    Projected onto every direction (u, v); that projected form is the same claim as the vector
    bound (it is the inequality |V| <= B written as V.(u,v) <= B|(u,v)| for every (u, v))."""
    with given(dist > 0, example=[x == 2, y == 0, k == 1, u == 1, v == 0]):
        fa = pull(at_a, mass)
        d1x = change(fa[0], [(x, k)])
        d1y = change(fa[1], [(x, k)])
        n2x = change(d1x, [(x, k)])
        n2y = change(d1y, [(x, k)])
        w = sqrt(u ** 2 + v ** 2)
        return show(n2x * u + n2y * v <= 6 * k ** 2 / dist ** 4 * w)


@theorem
def third_derivative_cs_squared_bound():
    """The squared form of the cubic bound: (N3x u + N3y v)^2 <= (24|z|^4)^2 (u^2+v^2), by the
    SOS identity 576|z|^8 - (N3x^2+N3y^2) = 45 y^2 |z|^2 (48x^4+24x^2y^2+11y^4) >= 0 and the
    Cauchy-Schwarz-equivalent algebraic identity (a^2+b^2)(p^2+q^2) - (ap+bq)^2 = (aq-bp)^2."""
    with given(dist > 0, example=[x == 2, y == 0, u == 1, v == 0]):
        N3x, N3y = _n3()
        norm_claim = N3x ** 2 + N3y ** 2 <= 576 * dist2 ** 4
        show(norm_claim)
        return show(
            (N3x * u + N3y * v) ** 2 <= (24 * dist ** 4) ** 2 * (u ** 2 + v ** 2),
            using=[norm_claim, N3x * v - N3y * u],
        )


@theorem
def clean_cubic_bound():
    """|D^3F(z)[h,h,h]| <= 24|h|^3|z| for unit h, the undivided (times |z|^7) form of the bound,
    for every z != 0, taking the square root of third_derivative_cs_squared_bound."""
    with given(dist > 0, example=[x == 2, y == 0, u == 1, v == 0]):
        N3x, N3y = _n3()
        return show(
            N3x * u + N3y * v <= 24 * dist ** 4 * sqrt(u ** 2 + v ** 2),
            using=[third_derivative_cs_squared_bound],
        )


def _n3_actual():
    """D^3F(z)[h,h,h] for h = (k, 0), k of either sign, as totum's own derivative of the pull."""
    fa = pull(at_a, mass)
    d1x = change(fa[0], [(x, k)])
    d1y = change(fa[1], [(x, k)])
    n2x = change(d1x, [(x, k)])
    n2y = change(d1y, [(x, k)])
    n3x = change(n2x, [(x, k)])
    n3y = change(n2y, [(x, k)])
    return n3x, n3y


@theorem
def third_derivative_k3_nonneg():
    with given(dist > 0, k >= 0, example=[x == 2, y == 0, k == 1, u == 1, v == 0]):
        n3x, n3y = _n3_actual()
        w = sqrt(u ** 2 + v ** 2)
        return show(n3x * u + n3y * v <= 24 * k ** 3 / dist ** 5 * w, using=[clean_cubic_bound, k])


@theorem
def third_derivative_k3_neg():
    with given(dist > 0, k < 0, example=[x == 2, y == 0, k == -1, u == 1, v == 0]):
        n3x, n3y = _n3_actual()
        w = sqrt(u ** 2 + v ** 2)
        flipped = clean_cubic_bound.where([(u, -u), (v, -v)])
        return show(n3x * u + n3y * v <= -24 * k ** 3 / dist ** 5 * w, using=[flipped, -k])


@theorem
def third_derivative_bound():
    """|D^3F(z)[h,h,h]| <= 24|h|^3/|z|^5 for every z != 0 and every h = (k, 0), k of either sign."""
    with given(dist > 0, example=[x == 2, y == 0, k == 1, u == 1, v == 0]):
        n3x, n3y = _n3_actual()
        w = sqrt(u ** 2 + v ** 2)
        if k >= 0:
            with given(k >= 0):
                eq = sqrt(k ** 2) == k
                show(eq)
                return show(
                    n3x * u + n3y * v <= 24 * k ** 2 * sqrt(k ** 2) / dist ** 5 * w,
                    using=[third_derivative_k3_nonneg, eq],
                )
        else:
            with given(k < 0):
                eq = sqrt(k ** 2) == -k
                show(eq)
                return show(
                    n3x * u + n3y * v <= 24 * k ** 2 * sqrt(k ** 2) / dist ** 5 * w,
                    using=[third_derivative_k3_neg, eq],
                )


A1, A2, B1, B2 = unknown("A1"), unknown("A2"), unknown("B1"), unknown("B2")
Ab, Db, Eb = unknown("Ab"), unknown("Db"), unknown("Eb")


@theorem
def reverse_triangle_2d():
    return show(
        sqrt((A1 + B1) ** 2 + (A2 + B2) ** 2) >= sqrt(A1 ** 2 + A2 ** 2) - sqrt(B1 ** 2 + B2 ** 2)
    )


@theorem
def bound_by_scaled_root():
    with given(Db >= 0, Eb >= 0, Ab ** 2 <= Db ** 2 * Eb):
        return show(Ab <= Db * sqrt(Eb))


@theorem
def tr_root_eq():
    with given(t >= 0, r >= 0):
        return show(sqrt((t * r) ** 2 + 0 ** 2) == t * r)


@theorem
def dist_minus_tr_bound():
    with given(dist > 0, t >= 0, r >= 0, example=[x == 2, y == 0, t == Fraction(1, 2), r == 1]):
        rt = reverse_triangle_2d.where([(A1, x), (A2, y), (B1, t * r), (B2, 0)])
        eq = tr_root_eq
        return show(sqrt((x + t * r) ** 2 + y ** 2) >= dist - t * r, using=[rt, eq])


@theorem
def r_le_scaled_dist():
    with given(
        s < 1, r >= 0, r ** 2 <= (1 - s) ** 2 * dist2,
        example=[x == 2, y == 0, r == 1, s == Fraction(1, 2)],
    ):
        bound = bound_by_scaled_root.where([(Ab, r), (Db, 1 - s), (Eb, dist2)])
        return show(r <= (1 - s) * dist, using=[bound])


@theorem
def segment_stays_beyond_sR():
    """Md-style segment geometry: with s = 1 - theta, r <= theta|Y| and 0 <= t <= 1 give
    |Y + t h| >= s|Y| along the whole segment from Y to Y + h, h = (r, 0)."""
    with given(
        dist > 0, s > 0, s < 1, r >= 0, r ** 2 <= (1 - s) ** 2 * dist2, t >= 0, t <= 1,
        example=[x == 2, y == 0, r == 1, s == Fraction(1, 2), t == Fraction(1, 2)],
    ):
        far = dist_minus_tr_bound
        close = r_le_scaled_dist
        return show(sqrt((x + t * r) ** 2 + y ** 2) >= s * dist, using=[far, close, t])
