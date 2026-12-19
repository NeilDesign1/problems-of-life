"""Under Newton's gravity, a pair's Kepler energy and squared spin change by at most L |z - z'| (node S2).

Question: the open step `the_gradient_bound_and_the_mean_value_inequality` of the leaf
s2-exit-margin-lipschitz (senamakel/three-body-problem), md sections 3 and 4: on a convex set K of
states of three bodies where the pair ab has gap between d and Delta and relative speed at most V,
|E_pair(z) - E_pair(z')| <= c sqrt(n^2 V^2 + k^2/d^4) |z - z'| and
|G(z) - G(z')| <= 2 c Delta V sqrt(Delta^2 + V^2) |z - z'| for z, z' in K.

Model: Newton's gravity with G = 1. A state is z = (q, Y, u, V) in Jacobi variables (q from body i
to body j, Y from their centre of mass to body k, u = q', V = Y'), |z|^2 = |q|^2 + |Y|^2 + |u|^2
+ |V|^2. The pair ab (masses ma, mb) has r = al q + be Y and v = al u + be V for its row (al, be):
(1, 0), (a, 1) or (-a2, 1) in the leaf, any row here; c = sqrt(al^2 + be^2). Its Kepler energy is
E_pair = n |v|^2/2 - k/|r|, the energy of motion of its relative motion (reduced mass
n = ma mb/(ma + mb), totum's interacting_bodies) plus its potential energy -k/|r| (k = ma mb),
and its squared spin per unit reduced mass is G = |r x v|^2. The energy bound is multiplied out by the
positive (ma + mb) |r| |r'| d^2, and |P| <= B is written P t <= B |t| for every number t.

Units: G = 1 and any consistent units of mass, length and time.

Goal covers: both bounds, in space, for every pair of states z, z' at which the pair's gap lies in
[d, Delta] and its speed is at most V. It assumes these only at z and z', not along the segment
between them, so it covers every convex K at once.
"""
from totum import *

raw = use("interacting_bodies")
ma = unknown("ma")  # the pair's two masses
mb = unknown("mb")
al = unknown("al")  # the pair's row: r = al q + be Y, v = al u + be V
be = unknown("be")
d = unknown("d")  # the floor on the pair's gap |r|
Dl = unknown("Dl")  # Delta, the ceiling on the pair's gap
vm = unknown("vm")  # V, the bound on the pair's relative speed |v|
t = unknown("t")  # any number, for the absolute value
q1 = unknown("q1")  # state z = (q, Y, u, V)
q2 = unknown("q2")
q3 = unknown("q3")
Y1 = unknown("Y1")
Y2 = unknown("Y2")
Y3 = unknown("Y3")
u1 = unknown("u1")
u2 = unknown("u2")
u3 = unknown("u3")
V1 = unknown("V1")
V2 = unknown("V2")
V3 = unknown("V3")
qc1 = unknown("qc1")  # state z' = (qc, Yc, uc, Vc)
qc2 = unknown("qc2")
qc3 = unknown("qc3")
Yc1 = unknown("Yc1")
Yc2 = unknown("Yc2")
Yc3 = unknown("Yc3")
uc1 = unknown("uc1")
uc2 = unknown("uc2")
uc3 = unknown("uc3")
Vc1 = unknown("Vc1")
Vc2 = unknown("Vc2")
Vc3 = unknown("Vc3")
r = [al * q1 + be * Y1, al * q2 + be * Y2, al * q3 + be * Y3]  # the pair's r and v at z
v = [al * u1 + be * V1, al * u2 + be * V2, al * u3 + be * V3]
rc = [al * qc1 + be * Yc1, al * qc2 + be * Yc2, al * qc3 + be * Yc3]  # and at z'
vc = [al * uc1 + be * Vc1, al * uc2 + be * Vc2, al * uc3 + be * Vc3]
gap = sqrt(r[0] ** 2 + r[1] ** 2 + r[2] ** 2)  # |r|
gapc = sqrt(rc[0] ** 2 + rc[1] ** 2 + rc[2] ** 2)  # |r'|
row = sqrt(al ** 2 + be ** 2)  # c, the row's length
# |z - z'|
dz = sqrt((q1 - qc1) ** 2 + (q2 - qc2) ** 2 + (q3 - qc3) ** 2 + (Y1 - Yc1) ** 2 + (Y2 - Yc2) ** 2
          + (Y3 - Yc3) ** 2 + (u1 - uc1) ** 2 + (u2 - uc2) ** 2 + (u3 - uc3) ** 2 + (V1 - Vc1) ** 2
          + (V2 - Vc2) ** 2 + (V3 - Vc3) ** 2)
# G = |r x v|^2 at z and at z'
G = ((r[1] * v[2] - r[2] * v[1]) ** 2 + (r[2] * v[0] - r[0] * v[2]) ** 2
     + (r[0] * v[1] - r[1] * v[0]) ** 2)
Gc = ((rc[1] * vc[2] - rc[2] * vc[1]) ** 2 + (rc[2] * vc[0] - rc[0] * vc[2]) ** 2
      + (rc[0] * vc[1] - rc[1] * vc[0]) ** 2)
# A body of mass ma mb moving at v: its energy of motion ma mb |v|^2/2 is (ma + mb) n |v|^2/2.
moving = raw.body(ma * mb, r, v)
moving_c = raw.body(ma * mb, rc, vc)


def pair_energy_and_spin_lipschitz_goal():
    """|E_pair(z) - E_pair(z')| <= c sqrt(n^2 V^2 + k^2/d^4) |z - z'|, |G(z) - G(z')| <= 2 c Delta V
    sqrt(Delta^2 + V^2) |z - z'|, when at z and at z' the pair's gap is in [d, Delta] and speed <= V."""
    # Positive masses; d > 0; at z and at z': d <= |r| <= Delta and |v|^2 <= V^2, with V >= 0.
    with given(ma > 0, mb > 0, d > 0, gap >= d, gapc >= d, gap <= Dl, gapc <= Dl, vm >= 0,
               v[0] ** 2 + v[1] ** 2 + v[2] ** 2 <= vm ** 2,
               vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2 <= vm ** 2,
               example=[ma == 1, mb == 1, al == 1, be == 0, d == 1, Dl == 2, vm == 1,
                        q1 == 1, q2 == 0, q3 == 0, Y1 == 0, Y2 == 0, Y3 == 0, u1 == 0, u2 == 1, u3 == 0,
                        V1 == 0, V2 == 0, V3 == 0, qc1 == 1, qc2 == 0, qc3 == 0, Yc1 == 0, Yc2 == 0,
                        Yc3 == 0, uc1 == 0, uc2 == 1, uc3 == 0, Vc1 == 0, Vc2 == 0, Vc3 == 0]):
        # (ma + mb) |r| |r'| d^2 (E_pair(z) - E_pair(z')), with E_pair = n |v|^2/2 - ma mb/|r|.
        de = ((raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
              - ma * mb * (ma + mb) * (gapc - gap)) * d ** 2
        # (ma + mb) |r| |r'| d^2 c sqrt(n^2 V^2 + k^2/d^4), with n = ma mb/(ma + mb), k = ma mb.
        le = (row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2)
              * gap * gapc)
        lg = 2 * row * Dl * vm * sqrt(Dl ** 2 + vm ** 2)  # 2 c Delta V sqrt(Delta^2 + V^2)
        return (show(de * t <= le * dz * sqrt(t ** 2))  # the energy bound
                and show((G - Gc) * t <= lg * dz * sqrt(t ** 2)))  # the spin bound


@theorem
def pair_energy_and_spin_lipschitz():
    # Goal: pair_energy_and_spin_lipschitz_goal() above, with the same given and the same claim.
    # The solver moves the body of pair_energy_and_spin_lipschitz_goal into this theorem and proves it there.
    return sorry("Prove the formal goal.")