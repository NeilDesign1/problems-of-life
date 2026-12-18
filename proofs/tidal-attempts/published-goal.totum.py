"""Newton's pull of a point mass: error of its linear and quadratic tidal approximations (node S1).

Question: the open step `taylor_remainders_A_and_B_along_the_segment` of the leaf
s1-tidal-force-and-potential-bounds-general (senamakel/three-body-problem), (A), (B) of its md
section 3 with the derivative bounds of section 2. By Newton's law a point mass pulls a body with
acceleration F(z) = z/|z|^3 (G times the mass = 1), z the vector from the body to the mass. Two
bodies that see the mass at Y and Y + h feel F(Y) and F(Y + h); DF(Y)h and D^2F(Y)[h,h] are the
first and second rates of F(Y + t h) in t, the terms of its linear and quadratic approximations.
Claim: |D^2F(z)[h,h]| <= 6 |h|^2/|z|^4 and |D^3F(z)[h,h,h]| <= 24 |h|^3/|z|^5 for z != 0 and
every h; and, with s = 1 - theta, 0 < theta < 1, |h| <= theta |Y|:
(A) |F(Y + h) - F(Y) - DF(Y)h| <= 3 |h|^2/(s |Y|)^4,
(B) |F(Y + h) - F(Y) - DF(Y)h - D^2F(Y)[h,h]/2| <= 4 |h|^3/(s |Y|)^5.

Model: Newton's law of gravity with G = 1 (totum's interacting_bodies.gravity). A unit mass sits
at Y = (x, y); body A at the origin feels F(Y), body B at (-r, 0) feels F(Y + h) with h = (r, 0).
The rates in t are those of A's pull while the mass moves at the constant velocity h (or (k, 0)).
Frame: h on the x-axis and Y in the same plane. Every pair Y, h in space is a rotation of one of
these, each vector here lies in their plane, and lengths do not change under rotations. A bound
|V| <= B is written V.(u, v) <= B |(u, v)| for every direction (u, v), the same claim.

Units: G = 1 and a point mass of 1 (so G m = 1), and any unit of length.

Goal covers: all four bounds in the frame above: (A), (B) for every Y != 0, every theta in (0, 1)
and every h = (r, 0) with 0 <= r <= theta |Y|; the derivative bounds for every z = Y != 0 and every
offset (k, 0), k of either sign. Other orientations are rotations of this frame, a step that is read
and not checked here. It does not take the derivative bounds as hypotheses for (A) and (B).
"""
from totum import *

raw = use("interacting_bodies")
x = unknown("x")  # Y = (x, y): the point mass seen from body A
y = unknown("y")
r = unknown("r")  # h = (r, 0): body A's place less body B's, r = |h|
k = unknown("k")  # (k, 0): any offset, for the two derivative bounds
s = unknown("s")  # s = 1 - theta, with |h| <= theta |Y|
u = unknown("u")  # (u, v): any direction, for the norms
v = unknown("v")
dist = sqrt(x ** 2 + y ** 2)  # |Y|
mass = raw.body(1, [x, y], [0, 0])  # the point mass, of mass 1, at Y
at_a = raw.body(1, [0, 0], [0, 0])  # body A, a unit test mass at the origin
at_b = raw.body(1, [-r, 0], [0, 0])  # body B, a unit test mass at -h: it sees the mass at Y + h
pull = raw.gravity(1)  # Newton's inverse-square pull, G = 1


def taylor_remainders_A_and_B_of_the_pull_goal():
    """|D^2F(z)[h,h]| <= 6 |h|^2/|z|^4, |D^3F(z)[h,h,h]| <= 24 |h|^3/|z|^5, and (A), (B) above.

    The pull F of a unit point mass (G = 1) and its first, second and third rates along an offset."""
    # Y != 0; 0 < s < 1; |h| <= (1 - s) |Y| squared, with r >= 0. The distance from body B to the
    # mass is above 0 by the others (|Y + h| >= s |Y|); it is said so that B's pull is defined.
    with given(dist > 0, s > 0, s < 1, r >= 0, r ** 2 <= (1 - s) ** 2 * (x ** 2 + y ** 2),
               sqrt((x + r) ** 2 + y ** 2) > 0,
               example=[x == 2, y == 0, r == 1, s == 1 / 2, k == 1, u == 1, v == 0]):
        fa = pull(at_a, mass)  # F(Y), the pull per unit mass on body A
        fb = pull(at_b, mass)  # F(Y + h), the pull per unit mass on body B
        w = sqrt(u ** 2 + v ** 2)  # |(u, v)|
        # DF(Y)h and D^2F(Y)[h,h]: first and second rates of A's pull as the mass moves at h = (r, 0).
        d1x = change(fa[0], [(x, r)])
        d1y = change(fa[1], [(x, r)])
        d2x = change(d1x, [(x, r)])
        d2y = change(d1y, [(x, r)])
        # D^2F(Y)[(k, 0), (k, 0)] and D^3F(Y)[(k, 0), (k, 0), (k, 0)]: the same with the velocity (k, 0).
        n2x = change(change(fa[0], [(x, k)]), [(x, k)])
        n2y = change(change(fa[1], [(x, k)]), [(x, k)])
        n3x = change(n2x, [(x, k)])
        n3y = change(n2y, [(x, k)])
        return (show(n2x * u + n2y * v <= 6 * k ** 2 / dist ** 4 * w)  # |D^2F(z)[h,h]| <= 6 |h|^2/|z|^4
                and show(n3x * u + n3y * v <= 24 * k ** 2 * sqrt(k ** 2) / dist ** 5 * w)  # 24 |h|^3/|z|^5
                and show((fb[0] - fa[0] - d1x) * u + (fb[1] - fa[1] - d1y) * v
                         <= 3 * r ** 2 / (s ** 4 * dist ** 4) * w)  # (A)
                and show((fb[0] - fa[0] - d1x - d2x / 2) * u + (fb[1] - fa[1] - d1y - d2y / 2) * v
                         <= 4 * r ** 3 / (s ** 5 * dist ** 5) * w))  # (B)


@theorem
def taylor_remainders_A_and_B_of_the_pull():
    # Goal: taylor_remainders_A_and_B_of_the_pull_goal() above, with the same given and the same claim.
    # The solver moves the body of taylor_remainders_A_and_B_of_the_pull_goal into this theorem and proves it there.
    return sorry("Prove the formal goal.")