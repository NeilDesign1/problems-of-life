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
energy_lib = use("energy_bound")
spin_lib = use("spin_bound")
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


EL = energy_lib
SL = spin_lib

SUBST = [
    (EL.ma, ma), (EL.mb, mb), (EL.al, al), (EL.be, be),
    (EL.d, d), (EL.Dl, Dl), (EL.vm, vm),
    (EL.q1, q1), (EL.q2, q2), (EL.q3, q3),
    (EL.Y1, Y1), (EL.Y2, Y2), (EL.Y3, Y3),
    (EL.u1, u1), (EL.u2, u2), (EL.u3, u3),
    (EL.V1, V1), (EL.V2, V2), (EL.V3, V3),
    (EL.qc1, qc1), (EL.qc2, qc2), (EL.qc3, qc3),
    (EL.Yc1, Yc1), (EL.Yc2, Yc2), (EL.Yc3, Yc3),
    (EL.uc1, uc1), (EL.uc2, uc2), (EL.uc3, uc3),
    (EL.Vc1, Vc1), (EL.Vc2, Vc2), (EL.Vc3, Vc3),
]

SPIN_SUBST = [
    (SL.Rg1, r[0]), (SL.Rg2, r[1]), (SL.Rg3, r[2]),
    (SL.Vg1, v[0]), (SL.Vg2, v[1]), (SL.Vg3, v[2]),
    (SL.Rcg1, rc[0]), (SL.Rcg2, rc[1]), (SL.Rcg3, rc[2]),
    (SL.Vcg1, vc[0]), (SL.Vcg2, vc[1]), (SL.Vcg3, vc[2]),
    (SL.DeltaG, Dl), (SL.VmG, vm),
]

GIVEN = [
    ma > 0, mb > 0, d > 0, gap >= d, gapc >= d, gap <= Dl, gapc <= Dl, vm >= 0,
    v[0] ** 2 + v[1] ** 2 + v[2] ** 2 <= vm ** 2,
    vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2 <= vm ** 2,
]
EXAMPLE_Z = [ma == 1, mb == 1, al == 1, be == 0, d == 1, Dl == 2, vm == 1,
             q1 == 1, q2 == 0, q3 == 0, Y1 == 0, Y2 == 0, Y3 == 0, u1 == 0, u2 == 1, u3 == 0,
             V1 == 0, V2 == 0, V3 == 0, qc1 == 1, qc2 == 0, qc3 == 0, Yc1 == 0, Yc2 == 0,
             Yc3 == 0, uc1 == 0, uc2 == 1, uc3 == 0, Vc1 == 0, Vc2 == 0, Vc3 == 0]

de_expr = ((raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
           - ma * mb * (ma + mb) * (gapc - gap)) * d ** 2
le_expr = (row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2)
           * gap * gapc)
lg_expr = 2 * row * Dl * vm * sqrt(Dl ** 2 + vm ** 2)
fac_expr = (ma + mb) * gap * gapc * d ** 2
fac2_expr = (ma + mb) * d ** 2
dr2_expr = (r[0] - rc[0]) ** 2 + (r[1] - rc[1]) ** 2 + (r[2] - rc[2]) ** 2
dv2_expr = (v[0] - vc[0]) ** 2 + (v[1] - vc[1]) ** 2 + (v[2] - vc[2]) ** 2
dz2_expr = ((q1 - qc1) ** 2 + (q2 - qc2) ** 2 + (q3 - qc3) ** 2 + (Y1 - Yc1) ** 2 + (Y2 - Yc2) ** 2
            + (Y3 - Yc3) ** 2 + (u1 - uc1) ** 2 + (u2 - uc2) ** 2 + (u3 - uc3) ** 2 + (V1 - Vc1) ** 2
            + (V2 - Vc2) ** 2 + (V3 - Vc3) ** 2)
scale_expr = 2 * Dl * vm * sqrt(vm ** 2 + Dl ** 2)

Af, Bf = unknown("Af"), unknown("Bf")
Xe, Ye, Ze = unknown("Xe"), unknown("Ye"), unknown("Ze")
Xs, Ys = unknown("Xs"), unknown("Ys")


@theorem
def sqrt_factor_nonneg():
    with given(Af >= 0, Bf >= 0, example=[Af == 2, Bf == 3]):
        return show(Af * sqrt(Bf) == sqrt(Af ** 2 * Bf))


@theorem
def eq_mul():
    with given(Xe == Ye, example=[Xe == 2, Ye == 2, Ze == 3]):
        return show(Xe * Ze == Ye * Ze)


@theorem
def sqrt_le_from_sq():
    with given(Ys >= 0, Xs >= 0, Xs <= Ys ** 2, example=[Xs == 4, Ys == 3]):
        return show(sqrt(Xs) <= Ys)


# --- energy half ---

@theorem
def de_identity():
    with given(*GIVEN, example=EXAMPLE_Z):
        lhs = (ma * mb / (ma + mb)) / 2 * (v[0] ** 2 + v[1] ** 2 + v[2] ** 2
                                            - (vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2)) \
            - ma * mb * (1 / gap - 1 / gapc)
        return show(de_expr == (ma + mb) * gap * gapc * d ** 2 * lhs)


@theorem
def energy_ab_dir():
    with given(*GIVEN, example=EXAMPLE_Z):
        lhs = (ma * mb / (ma + mb)) / 2 * (v[0] ** 2 + v[1] ** 2 + v[2] ** 2
                                            - (vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2)) \
            - ma * mb * (1 / gap - 1 / gapc)
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4) * (row * dz)
        energy_sub = EL.energy_abs_bound.where(SUBST)
        a_dir = show(lhs <= rhs, using=[energy_sub])
        b_dir = show(-lhs <= rhs, using=[energy_sub])
        return a_dir and b_dir


@theorem
def de_le_fac_rhs_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        lhs = (ma * mb / (ma + mb)) / 2 * (v[0] ** 2 + v[1] ** 2 + v[2] ** 2
                                            - (vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2)) \
            - ma * mb * (1 / gap - 1 / gapc)
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4) * (row * dz)
        fac_nonneg = show(fac_expr >= 0, using=[ma, mb, d, gap, gapc])
        scaled_a = show(fac_expr * lhs <= fac_expr * rhs, using=[energy_ab_dir, fac_nonneg])
        scaled_b = show(fac_expr * (-lhs) <= fac_expr * rhs, using=[energy_ab_dir, fac_nonneg])
        a = show(de_expr <= fac_expr * rhs, using=[scaled_a, de_identity])
        b = show(-de_expr <= fac_expr * rhs, using=[scaled_b, de_identity])
        return a and b


@theorem
def combine_core():
    with given(*GIVEN, example=EXAMPLE_Z):
        bx = (ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4
        factored = sqrt_factor_nonneg.where([(Af, fac2_expr), (Bf, bx)])
        inside_eq = show(
            fac2_expr ** 2 * bx == ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2
        )
        return show(
            fac2_expr * sqrt(bx) == sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2),
            using=[factored, inside_eq],
        )


@theorem
def fac_rhs_eq_le_dz():
    with given(*GIVEN, example=EXAMPLE_Z):
        bx = (ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4) * (row * dz)
        core = fac2_expr * sqrt(bx) == sqrt(
            ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2
        )
        show(core, using=[combine_core])
        with given(core, example=EXAMPLE_Z):
            scaled_core = eq_mul.where(
                [
                    (Xe, fac2_expr * sqrt(bx)),
                    (Ye, sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2)),
                    (Ze, row * gap * gapc * dz),
                ]
            )
            return show(
                fac_expr * rhs == le_expr * dz,
                using=[scaled_core],
            )


@theorem
def de_le_dz_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + (ma * mb) ** 2 / d ** 4) * (row * dz)
        de_step = de_expr <= fac_expr * rhs
        neg_de_step = -de_expr <= fac_expr * rhs
        show(de_step, using=[de_le_fac_rhs_bound])
        show(neg_de_step, using=[de_le_fac_rhs_bound])
        with given(de_step, example=EXAMPLE_Z):
            a = show(de_expr <= le_expr * dz, using=[fac_rhs_eq_le_dz])
        with given(neg_de_step, example=EXAMPLE_Z):
            b = show(-de_expr <= le_expr * dz, using=[fac_rhs_eq_le_dz])
        return a and b


@theorem
def energy_final():
    with given(*GIVEN, example=EXAMPLE_Z):
        de_cond = de_expr <= le_expr * dz
        neg_de_cond = -de_expr <= le_expr * dz
        show(de_cond, using=[de_le_dz_bound])
        show(neg_de_cond, using=[de_le_dz_bound])
        with given(de_cond, neg_de_cond, example=EXAMPLE_Z):
            every_e = EL.every_t_bound.where([(EL.At, de_expr), (EL.Bt, le_expr * dz), (EL.tv, t)])
            return show(de_expr * t <= le_expr * dz * sqrt(t ** 2), using=[every_e])


# --- spin half ---

@theorem
def gap_sq_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        ident = sqrt(r[0] ** 2 + r[1] ** 2 + r[2] ** 2) ** 2 == r[0] ** 2 + r[1] ** 2 + r[2] ** 2
        show(ident)
        with given(ident, example=EXAMPLE_Z):
            sqm = SL.sq_monotonic.where([(SL.Asm, gap), (SL.Bsm, Dl)])
            return show(r[0] ** 2 + r[1] ** 2 + r[2] ** 2 <= Dl ** 2, using=[sqm])


@theorem
def gapc_sq_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        ident = sqrt(rc[0] ** 2 + rc[1] ** 2 + rc[2] ** 2) ** 2 == rc[0] ** 2 + rc[1] ** 2 + rc[2] ** 2
        show(ident)
        with given(ident, example=EXAMPLE_Z):
            sqm = SL.sq_monotonic.where([(SL.Asm, gapc), (SL.Bsm, Dl)])
            return show(rc[0] ** 2 + rc[1] ** 2 + rc[2] ** 2 <= Dl ** 2, using=[sqm])


@theorem
def spin_abs_bound_real():
    with given(*GIVEN, example=EXAMPLE_Z):
        gap_sq_claim = r[0] ** 2 + r[1] ** 2 + r[2] ** 2 <= Dl ** 2
        gapc_sq_claim = rc[0] ** 2 + rc[1] ** 2 + rc[2] ** 2 <= Dl ** 2
        show(gap_sq_claim, using=[gap_sq_bound])
        show(gapc_sq_claim, using=[gapc_sq_bound])
        dl_nonneg = show(Dl >= 0)
        with given(gap_sq_claim, gapc_sq_claim, dl_nonneg, example=EXAMPLE_Z):
            spin_sub = SL.spin_abs_bound.where(SPIN_SUBST)
            scale_here = 2 * Dl * vm * sqrt(vm ** 2 + Dl ** 2)
            a = show(G - Gc <= scale_here * sqrt(dr2_expr + dv2_expr), using=[spin_sub])
            b = show(Gc - G <= scale_here * sqrt(dr2_expr + dv2_expr), using=[spin_sub])
            return a and b


@theorem
def dr_dv_norm_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        row_dz_nonneg = show(row * dz >= 0, using=[al, be])
        dr_dv_nonneg = show(dr2_expr + dv2_expr >= 0)
        dv_dr_placed = EL.dv_dr_joint_bound.where(SUBST)
        row_sq_ident = show(row ** 2 == al ** 2 + be ** 2)
        dz_sq_ident = show(dz ** 2 == dz2_expr)
        step_a = show(dr2_expr + dv2_expr <= row ** 2 * dz2_expr, using=[dv_dr_placed, row_sq_ident])
        with given(step_a, example=EXAMPLE_Z):
            step_b = show(dr2_expr + dv2_expr <= row ** 2 * dz ** 2, using=[dz_sq_ident])
        with given(step_b, example=EXAMPLE_Z):
            sl = sqrt_le_from_sq.where([(Xs, dr2_expr + dv2_expr), (Ys, row * dz)])
            return show(sqrt(dr2_expr + dv2_expr) <= row * dz, using=[sl, row_dz_nonneg, dr_dv_nonneg])


@theorem
def spin_le_lg_bound():
    with given(*GIVEN, example=EXAMPLE_Z):
        scale_nonneg = show(scale_expr >= 0, using=[Dl, vm])
        scaled_spin = show(
            scale_expr * sqrt(dr2_expr + dv2_expr) <= scale_expr * (row * dz),
            using=[dr_dv_norm_bound, scale_nonneg],
        )
        lg_eq = show(scale_expr * (row * dz) == lg_expr * dz)
        g_step = G - Gc <= scale_expr * (row * dz)
        gc_step = Gc - G <= scale_expr * (row * dz)
        show(g_step, using=[spin_abs_bound_real, scaled_spin])
        show(gc_step, using=[spin_abs_bound_real, scaled_spin])
        with given(g_step, example=EXAMPLE_Z):
            a = show(G - Gc <= lg_expr * dz, using=[lg_eq])
        with given(gc_step, example=EXAMPLE_Z):
            b = show(Gc - G <= lg_expr * dz, using=[lg_eq])
        return a and b


@theorem
def spin_final():
    with given(*GIVEN, example=EXAMPLE_Z):
        g_cond = G - Gc <= lg_expr * dz
        gc_cond = Gc - G <= lg_expr * dz
        show(g_cond, using=[spin_le_lg_bound])
        show(gc_cond, using=[spin_le_lg_bound])
        with given(g_cond, gc_cond, example=EXAMPLE_Z):
            every_s = EL.every_t_bound.where([(EL.At, G - Gc), (EL.Bt, lg_expr * dz), (EL.tv, t)])
            return show((G - Gc) * t <= lg_expr * dz * sqrt(t ** 2), using=[every_s])


@theorem
def pair_energy_and_spin_lipschitz():
    with given(*GIVEN, example=EXAMPLE_Z):
        show(de_expr * t <= le_expr * dz * sqrt(t ** 2), using=[energy_final])
        show((G - Gc) * t <= lg_expr * dz * sqrt(t ** 2), using=[spin_final])
        return pair_energy_and_spin_lipschitz_goal()
