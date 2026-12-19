from fractions import Fraction

from totum import *

# --- generic lemmas, already validated ---

a_cs, b_cs, p_cs, q_cs = unknown("a_cs"), unknown("b_cs"), unknown("p_cs"), unknown("q_cs")


@theorem
def cauchy_schwarz_2d():
    return show(
        a_cs * p_cs + b_cs * q_cs <= sqrt(a_cs ** 2 + b_cs ** 2) * sqrt(p_cs ** 2 + q_cs ** 2)
    )


Av, Bv = unknown("Av"), unknown("Bv")


@theorem
def abs_le_from_sq():
    with given(Bv >= 0, Av ** 2 <= Bv ** 2, example=[Av == 1, Bv == 2]):
        a = show(Av <= Bv)
        b = show(-Av <= Bv)
        return a and b


At, Bt, tv = unknown("At"), unknown("Bt"), unknown("tv")


@theorem
def every_t_bound():
    with given(At <= Bt, -At <= Bt, example=[At == 1, Bt == 2, tv == 1]):
        return show(At * tv <= Bt * sqrt(tv ** 2))


Pt, Qt, Rt, St = unknown("Pt"), unknown("Qt"), unknown("Rt"), unknown("St")


@theorem
def transitivity_3():
    with given(Pt <= Qt, Qt <= Rt, Rt <= St):
        return show(Pt <= St)


Pm, Qm, Cm = unknown("Pm"), unknown("Qm"), unknown("Cm")


@theorem
def mul_nonneg():
    with given(Cm >= 0, Pm <= Qm):
        return show(Cm * Pm <= Cm * Qm)


Px, Py, Pz, Qx, Qy, Qz = (
    unknown("Px"), unknown("Py"), unknown("Pz"), unknown("Qx"), unknown("Qy"), unknown("Qz")
)


@theorem
def cauchy_schwarz_3d():
    return show(
        Px * Qx + Py * Qy + Pz * Qz <= sqrt(Px ** 2 + Py ** 2 + Pz ** 2) * sqrt(Qx ** 2 + Qy ** 2 + Qz ** 2)
    )


@theorem
def reverse_triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        >= sqrt(Px ** 2 + Py ** 2 + Pz ** 2) - sqrt(Qx ** 2 + Qy ** 2 + Qz ** 2)
    )


al_, be_ = unknown("al_"), unknown("be_")
p1_, p2_, p3_, q1_, q2_, q3_ = (
    unknown("p1_"), unknown("p2_"), unknown("p3_"), unknown("q1_"), unknown("q2_"), unknown("q3_")
)


@theorem
def row_combo_bound_squared():
    """|al*p + be*q|^2 <= (al^2+be^2) (|p|^2+|q|^2) for 3D vectors p, q."""
    lhs1 = al_ * p1_ + be_ * q1_
    lhs2 = al_ * p2_ + be_ * q2_
    lhs3 = al_ * p3_ + be_ * q3_
    return show(
        lhs1 ** 2 + lhs2 ** 2 + lhs3 ** 2
        <= (al_ ** 2 + be_ ** 2) * (p1_ ** 2 + p2_ ** 2 + p3_ ** 2 + q1_ ** 2 + q2_ ** 2 + q3_ ** 2)
    )


# --- the real problem's unknowns ---

ma, mb = unknown("ma"), unknown("mb")
al, be = unknown("al"), unknown("be")
d, Dl, vm = unknown("d"), unknown("Dl"), unknown("vm")
q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
V1, V2, V3 = unknown("V1"), unknown("V2"), unknown("V3")
qc1, qc2, qc3 = unknown("qc1"), unknown("qc2"), unknown("qc3")
Yc1, Yc2, Yc3 = unknown("Yc1"), unknown("Yc2"), unknown("Yc3")
uc1, uc2, uc3 = unknown("uc1"), unknown("uc2"), unknown("uc3")
Vc1, Vc2, Vc3 = unknown("Vc1"), unknown("Vc2"), unknown("Vc3")

r1, r2, r3 = al * q1 + be * Y1, al * q2 + be * Y2, al * q3 + be * Y3
v1, v2, v3 = al * u1 + be * V1, al * u2 + be * V2, al * u3 + be * V3
rc1, rc2, rc3 = al * qc1 + be * Yc1, al * qc2 + be * Yc2, al * qc3 + be * Yc3
vc1, vc2, vc3 = al * uc1 + be * Vc1, al * uc2 + be * Vc2, al * uc3 + be * Vc3

gap = sqrt(r1 ** 2 + r2 ** 2 + r3 ** 2)
gapc = sqrt(rc1 ** 2 + rc2 ** 2 + rc3 ** 2)
row = sqrt(al ** 2 + be ** 2)
dz2 = (
    (q1 - qc1) ** 2 + (q2 - qc2) ** 2 + (q3 - qc3) ** 2
    + (Y1 - Yc1) ** 2 + (Y2 - Yc2) ** 2 + (Y3 - Yc3) ** 2
    + (u1 - uc1) ** 2 + (u2 - uc2) ** 2 + (u3 - uc3) ** 2
    + (V1 - Vc1) ** 2 + (V2 - Vc2) ** 2 + (V3 - Vc3) ** 2
)
dz = sqrt(dz2)

GIVEN = [
    ma > 0, mb > 0, d > 0, gap >= d, gapc >= d, gap <= Dl, gapc <= Dl, vm >= 0,
    v1 ** 2 + v2 ** 2 + v3 ** 2 <= vm ** 2, vc1 ** 2 + vc2 ** 2 + vc3 ** 2 <= vm ** 2,
]
EXAMPLE = [
    ma == 1, mb == 1, al == 1, be == 0, d == 1, Dl == 4, vm == 2,
    q1 == 1, q2 == 0, q3 == 0, Y1 == 0, Y2 == 0, Y3 == 0, u1 == 0, u2 == 1, u3 == 0,
    V1 == 0, V2 == 0, V3 == 0, qc1 == 1, qc2 == 0, qc3 == 0, Yc1 == 0, Yc2 == 0,
    Yc3 == 0, uc1 == 0, uc2 == 1, uc3 == 0, Vc1 == Fraction(1, 2), Vc2 == 0, Vc3 == 0,
]
EXAMPLE[21] = (qc3 == Fraction(1, 10))


@theorem
def dv_dr_joint_bound():
    """|v-v'|^2 + |r-r'|^2 <= row^2 dz^2."""
    with given(*GIVEN, example=EXAMPLE):
        dv2 = (v1 - vc1) ** 2 + (v2 - vc2) ** 2 + (v3 - vc3) ** 2
        dr2 = (r1 - rc1) ** 2 + (r2 - rc2) ** 2 + (r3 - rc3) ** 2
        v_bound = row_combo_bound_squared.where(
            [
                (al_, al), (be_, be),
                (p1_, u1 - uc1), (p2_, u2 - uc2), (p3_, u3 - uc3),
                (q1_, V1 - Vc1), (q2_, V2 - Vc2), (q3_, V3 - Vc3),
            ]
        )
        r_bound = row_combo_bound_squared.where(
            [
                (al_, al), (be_, be),
                (p1_, q1 - qc1), (p2_, q2 - qc2), (p3_, q3 - qc3),
                (q1_, Y1 - Yc1), (q2_, Y2 - Yc2), (q3_, Y3 - Yc3),
            ]
        )
        return show(dv2 + dr2 <= (al ** 2 + be ** 2) * dz2, using=[v_bound, r_bound])


@theorem
def triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        <= sqrt(Px ** 2 + Py ** 2 + Pz ** 2) + sqrt(Qx ** 2 + Qy ** 2 + Qz ** 2)
    )


@theorem
def kinetic_term_bound():
    """|v|^2 - |v'|^2 <= 2 vm |v - v'|, given |v| <= vm, |v'| <= vm."""
    with given(*GIVEN, example=EXAMPLE):
        dv2 = (v1 - vc1) ** 2 + (v2 - vc2) ** 2 + (v3 - vc3) ** 2
        cs = cauchy_schwarz_3d.where(
            [(Px, v1 - vc1), (Py, v2 - vc2), (Pz, v3 - vc3), (Qx, v1 + vc1), (Qy, v2 + vc2), (Qz, v3 + vc3)]
        )
        tri = triangle_3d.where([(Px, v1), (Py, v2), (Pz, v3), (Qx, vc1), (Qy, vc2), (Qz, vc3)])
        ident = (
            (v1 - vc1) * (v1 + vc1) + (v2 - vc2) * (v2 + vc2) + (v3 - vc3) * (v3 + vc3)
            == v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2)
        )
        show(ident)
        v_mag = sqrt(v1 ** 2 + v2 ** 2 + v3 ** 2) <= vm
        show(v_mag, using=[vm])
        vc_mag = sqrt(vc1 ** 2 + vc2 ** 2 + vc3 ** 2) <= vm
        show(vc_mag, using=[vm])
        return show(
            v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2) <= 2 * vm * sqrt(dv2),
            using=[cs, tri, ident, v_mag, vc_mag],
        )


@theorem
def potential_term_bound():
    """1/gap - 1/gap' <= |r - r'| / d^2, given gap, gap' >= d > 0."""
    with given(*GIVEN, example=EXAMPLE):
        dr2 = (r1 - rc1) ** 2 + (r2 - rc2) ** 2 + (r3 - rc3) ** 2
        rev = reverse_triangle_3d.where(
            [(Px, rc1), (Py, rc2), (Pz, rc3), (Qx, r1 - rc1), (Qy, r2 - rc2), (Qz, r3 - rc3)]
        )
        # rev: |rc + (r - rc)| >= |rc| - |r - r'|, i.e. |r| >= |r'| - |r - r'|, i.e. gap >= gapc - sqrt(dr2)
        return show(1 / gap - 1 / gapc <= sqrt(dr2) / d ** 2, using=[rev, d, gap, gapc])


ma_, mb_ = unknown("ma_"), unknown("mb_")


dv2_ = (v1 - vc1) ** 2 + (v2 - vc2) ** 2 + (v3 - vc3) ** 2
dr2_ = (r1 - rc1) ** 2 + (r2 - rc2) ** 2 + (r3 - rc3) ** 2
k_ = ma * mb


def _n_():
    return ma * mb / (ma + mb)


@theorem
def naive_energy_bound():
    with given(*GIVEN, example=EXAMPLE):
        kin = kinetic_term_bound
        pot_swap = potential_term_bound.where(
            [
                (q1, qc1), (q2, qc2), (q3, qc3), (qc1, q1), (qc2, q2), (qc3, q3),
                (Y1, Yc1), (Y2, Yc2), (Y3, Yc3), (Yc1, Y1), (Yc2, Y2), (Yc3, Y3),
            ]
        )
        return show(
            _n_() / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2))
            - k_ * (1 / gap - 1 / gapc)
            <= _n_() * vm * sqrt(dv2_) + k_ / d ** 2 * sqrt(dr2_),
            using=[kin, pot_swap],
        )


@theorem
def cs_energy_bound():
    with given(*GIVEN, example=EXAMPLE):
        cs = cauchy_schwarz_2d.where(
            [(a_cs, _n_() * vm), (b_cs, k_ / d ** 2), (p_cs, sqrt(dv2_)), (q_cs, sqrt(dr2_))]
        )
        return show(
            _n_() * vm * sqrt(dv2_) + k_ / d ** 2 * sqrt(dr2_)
            <= sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * sqrt(dv2_ + dr2_),
            using=[cs],
        )


@theorem
def final_energy_bound():
    with given(*GIVEN, example=EXAMPLE):
        mono = sqrt(dv2_ + dr2_) <= row * dz
        show(mono, using=[dv_dr_joint_bound, row, dz])
        mul = mul_nonneg.where(
            [(Cm, sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4)), (Pm, sqrt(dv2_ + dr2_)), (Qm, row * dz)]
        )
        return show(
            sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * sqrt(dv2_ + dr2_)
            <= sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * (row * dz),
            using=[mul, mono],
        )


@theorem
def energy_diff_bound():
    """n/2 (|v|^2-|v'|^2) - k(1/gap - 1/gap') <= row sqrt(n^2 vm^2 + k^2/d^4) dz,
    n = ma mb/(ma+mb), k = ma mb."""
    with given(*GIVEN, example=EXAMPLE):
        return show(
            _n_() / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2))
            - k_ * (1 / gap - 1 / gapc)
            <= sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * (row * dz),
            using=[naive_energy_bound, cs_energy_bound, final_energy_bound],
        )


@theorem
def energy_abs_bound():
    """|n/2 (|v|^2-|v'|^2) - k(1/gap - 1/gap')| <= row sqrt(n^2 vm^2 + k^2/d^4) dz."""
    with given(*GIVEN, example=EXAMPLE):
        swapped = energy_diff_bound.where(
            [
                (q1, qc1), (q2, qc2), (q3, qc3), (qc1, q1), (qc2, q2), (qc3, q3),
                (Y1, Yc1), (Y2, Yc2), (Y3, Yc3), (Yc1, Y1), (Yc2, Y2), (Yc3, Y3),
                (u1, uc1), (u2, uc2), (u3, uc3), (uc1, u1), (uc2, u2), (uc3, u3),
                (V1, Vc1), (V2, Vc2), (V3, Vc3), (Vc1, V1), (Vc2, V2), (Vc3, V3),
            ]
        )
        a = show(
            _n_() / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2))
            - k_ * (1 / gap - 1 / gapc)
            <= sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * (row * dz),
            using=[energy_diff_bound],
        )
        b = show(
            -(
                _n_() / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2))
                - k_ * (1 / gap - 1 / gapc)
            )
            <= sqrt(_n_() ** 2 * vm ** 2 + k_ ** 2 / d ** 4) * (row * dz),
            using=[swapped],
        )
        return a and b




def _cross(ax, ay, az, bx, by, bz):
    return ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx


Rg1, Rg2, Rg3 = unknown("Rg1"), unknown("Rg2"), unknown("Rg3")
Vg1, Vg2, Vg3 = unknown("Vg1"), unknown("Vg2"), unknown("Vg3")
Rcg1, Rcg2, Rcg3 = unknown("Rcg1"), unknown("Rcg2"), unknown("Rcg3")
Vcg1, Vcg2, Vcg3 = unknown("Vcg1"), unknown("Vcg2"), unknown("Vcg3")
DeltaG, VmG = unknown("DeltaG"), unknown("VmG")

Cxg, Cyg, Czg = _cross(Rg1, Rg2, Rg3, Vg1, Vg2, Vg3)
Ccxg, Ccyg, Cczg = _cross(Rcg1, Rcg2, Rcg3, Vcg1, Vcg2, Vcg3)
Gg = Cxg ** 2 + Cyg ** 2 + Czg ** 2
Gcg = Ccxg ** 2 + Ccyg ** 2 + Cczg ** 2
dRg2 = (Rg1 - Rcg1) ** 2 + (Rg2 - Rcg2) ** 2 + (Rg3 - Rcg3) ** 2
dVg2 = (Vg1 - Vcg1) ** 2 + (Vg2 - Vcg2) ** 2 + (Vg3 - Vcg3) ** 2

SPIN_GIVEN = [
    DeltaG >= 0, VmG >= 0,
    Rg1 ** 2 + Rg2 ** 2 + Rg3 ** 2 <= DeltaG ** 2,
    Rcg1 ** 2 + Rcg2 ** 2 + Rcg3 ** 2 <= DeltaG ** 2,
    Vg1 ** 2 + Vg2 ** 2 + Vg3 ** 2 <= VmG ** 2,
    Vcg1 ** 2 + Vcg2 ** 2 + Vcg3 ** 2 <= VmG ** 2,
]
SPIN_EXAMPLE = [
    DeltaG == 2, VmG == 2,
    Rg1 == 1, Rg2 == 0, Rg3 == 0, Vg1 == 0, Vg2 == 1, Vg3 == 0,
    Rcg1 == 1, Rcg2 == 0, Rcg3 == Fraction(1, 10), Vcg1 == 0, Vcg2 == 1, Vcg3 == 0,
]


@theorem
def cross_diff_identity_g():
    dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
    eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
    a = show(Cxg - Ccxg == dCx + eCx)
    b = show(Cyg - Ccyg == dCy + eCy)
    c = show(Czg - Cczg == dCz + eCz)
    return a and b and c
