from fractions import Fraction
from totum import *

a_cs, b_cs, p_cs, q_cs = unknown("a_cs"), unknown("b_cs"), unknown("p_cs"), unknown("q_cs")

@theorem
def cauchy_schwarz_2d():
    return show(a_cs * p_cs + b_cs * q_cs <= sqrt(a_cs ** 2 + b_cs ** 2) * sqrt(p_cs ** 2 + q_cs ** 2))

ax, ay, az = unknown("ax"), unknown("ay"), unknown("az")
bx, by, bz = unknown("bx"), unknown("by"), unknown("bz")

@theorem
def cross_product_bound_squared():
    cx = ay * bz - az * by
    cy = az * bx - ax * bz
    cz = ax * by - ay * bx
    return show(cx ** 2 + cy ** 2 + cz ** 2 <= (ax ** 2 + ay ** 2 + az ** 2) * (bx ** 2 + by ** 2 + bz ** 2))

@theorem
def cross_product_bound():
    cx = ay * bz - az * by
    cy = az * bx - ax * bz
    cz = ax * by - ay * bx
    norm_a = sqrt(ax ** 2 + ay ** 2 + az ** 2)
    norm_b = sqrt(bx ** 2 + by ** 2 + bz ** 2)
    return show(sqrt(cx ** 2 + cy ** 2 + cz ** 2) <= norm_a * norm_b, using=[cross_product_bound_squared])

Px, Py, Pz, Qx, Qy, Qz = unknown("Px"), unknown("Py"), unknown("Pz"), unknown("Qx"), unknown("Qy"), unknown("Qz")

@theorem
def triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        <= sqrt(Px ** 2 + Py ** 2 + Pz ** 2) + sqrt(Qx ** 2 + Qy ** 2 + Qz ** 2)
    )

@theorem
def reverse_triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        >= sqrt(Px ** 2 + Py ** 2 + Pz ** 2) - sqrt(Qx ** 2 + Qy ** 2 + Qz ** 2)
    )

Asm, Bsm = unknown("Asm"), unknown("Bsm")


@theorem
def sq_monotonic():
    """0 <= A <= B => A^2 <= B^2."""
    with given(Asm >= 0, Asm <= Bsm):
        return show(Asm ** 2 <= Bsm ** 2)


def _cross(ax_, ay_, az_, bx_, by_, bz_):
    return ay_ * bz_ - az_ * by_, az_ * bx_ - ax_ * bz_, ax_ * by_ - ay_ * bx_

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
def sqrtG_bound_g():
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        Rg_mag = sqrt(Rg1 ** 2 + Rg2 ** 2 + Rg3 ** 2) <= DeltaG
        show(Rg_mag, using=[DeltaG])
        Vg_mag = sqrt(Vg1 ** 2 + Vg2 ** 2 + Vg3 ** 2) <= VmG
        show(Vg_mag, using=[VmG])
        Rcg_mag = sqrt(Rcg1 ** 2 + Rcg2 ** 2 + Rcg3 ** 2) <= DeltaG
        show(Rcg_mag, using=[DeltaG])
        Vcg_mag = sqrt(Vcg1 ** 2 + Vcg2 ** 2 + Vcg3 ** 2) <= VmG
        show(Vcg_mag, using=[VmG])
        cb1 = cross_product_bound.where([(ax, Rg1), (ay, Rg2), (az, Rg3), (bx, Vg1), (by, Vg2), (bz, Vg3)])
        a = show(sqrt(Gg) <= DeltaG * VmG, using=[cb1, Rg_mag, Vg_mag])
        cb2 = cross_product_bound.where([(ax, Rcg1), (ay, Rcg2), (az, Rcg3), (bx, Vcg1), (by, Vcg2), (bz, Vcg3)])
        b = show(sqrt(Gcg) <= DeltaG * VmG, using=[cb2, Rcg_mag, Vcg_mag])
        return a and b


@theorem
def sum_sqrtG_bound():
    """sqrt(Gg) + sqrt(Gcg) <= 2 DeltaG VmG."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(sqrt(Gg) + sqrt(Gcg) <= 2 * DeltaG * VmG, using=[sqrtG_bound_g])

@theorem
def cross_diff_identity_g():
    dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
    eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
    a = show(Cxg - Ccxg == dCx + eCx)
    b = show(Cyg - Ccyg == dCy + eCy)
    c = show(Czg - Cczg == dCz + eCz)
    return a and b and c

@theorem
def rev_cross_bound_g():
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [(Px, Cxg), (Py, Cyg), (Pz, Czg), (Qx, Ccxg - Cxg), (Qy, Ccyg - Cyg), (Qz, Cczg - Czg)]
        )
        ident = cross_diff_identity_g
        return show(
            sqrt(Gg) - sqrt(Gcg) <= sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2),
            using=[rev, ident],
        )

Cm_, Pm_, Qm_ = unknown("Cm_"), unknown("Pm_"), unknown("Qm_")


@theorem
def mul_nonneg_g():
    with given(Cm_ >= 0, Pm_ <= Qm_):
        return show(Cm_ * Pm_ <= Cm_ * Qm_)


POS_EXAMPLE = [
    DeltaG == 2, VmG == 2,
    Rg1 == 1, Rg2 == 0, Rg3 == Fraction(1, 10), Vg1 == 0, Vg2 == 1, Vg3 == 0,
    Rcg1 == 1, Rcg2 == 0, Rcg3 == 0, Vcg1 == 0, Vcg2 == 1, Vcg3 == 0,
]


POS_EXAMPLE = [
    DeltaG == 2, VmG == 2,
    Rg1 == 1, Rg2 == 0, Rg3 == Fraction(1, 10), Vg1 == 0, Vg2 == 1, Vg3 == 0,
    Rcg1 == 1, Rcg2 == 0, Rcg3 == 0, Vcg1 == 0, Vcg2 == 1, Vcg3 == 0,
]


@theorem
def spin_step1_case_pos():
    """Case sqrt(Gg) >= sqrt(Gcg)."""
    with given(*SPIN_GIVEN, sqrt(Gg) >= sqrt(Gcg), example=POS_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        sum_sqrtG = sqrt(Gg) + sqrt(Gcg)
        rev_claim = sqrt(Gg) - sqrt(Gcg) <= diffC_norm
        show(rev_claim, using=[rev_cross_bound_g])
        with given(rev_claim):
            mul1 = mul_nonneg_g.where([(Cm_, sum_sqrtG), (Pm_, sqrt(Gg) - sqrt(Gcg)), (Qm_, diffC_norm)])
            step_a = show(
                (sqrt(Gg) - sqrt(Gcg)) * sum_sqrtG <= diffC_norm * sum_sqrtG,
                using=[mul1],
            )
        sum_claim = sum_sqrtG <= 2 * DeltaG * VmG
        show(sum_claim, using=[sum_sqrtG_bound])
        with given(sum_claim):
            mul2 = mul_nonneg_g.where([(Cm_, diffC_norm), (Pm_, sum_sqrtG), (Qm_, 2 * DeltaG * VmG)])
            step_b = show(
                diffC_norm * sum_sqrtG <= diffC_norm * (2 * DeltaG * VmG),
                using=[mul2],
            )
        return step_a and step_b


@theorem
def neg_lhs_nonpos():
    with given(*SPIN_GIVEN, sqrt(Gg) < sqrt(Gcg), example=SPIN_EXAMPLE):
        sum_sqrtG = sqrt(Gg) + sqrt(Gcg)
        neg_part = sqrt(Gg) - sqrt(Gcg) <= 0
        show(neg_part)
        mul = mul_nonneg_g.where([(Cm_, sum_sqrtG), (Pm_, sqrt(Gg) - sqrt(Gcg)), (Qm_, 0)])
        return show((sqrt(Gg) - sqrt(Gcg)) * sum_sqrtG <= 0, using=[mul, neg_part])


@theorem
def neg_rhs_nonneg():
    with given(*SPIN_GIVEN, sqrt(Gg) < sqrt(Gcg), example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        return show(diffC_norm * (2 * DeltaG * VmG) >= 0, using=[DeltaG, VmG])


@theorem
def spin_step1_case_neg():
    """Case sqrt(Gg) < sqrt(Gcg)."""
    with given(*SPIN_GIVEN, sqrt(Gg) < sqrt(Gcg), example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        sum_sqrtG = sqrt(Gg) + sqrt(Gcg)
        return show(
            (sqrt(Gg) - sqrt(Gcg)) * sum_sqrtG <= diffC_norm * (2 * DeltaG * VmG),
            using=[neg_lhs_nonpos, neg_rhs_nonneg],
        )


@theorem
def spin_step1_bound():
    """(sqrt(Gg)-sqrt(Gcg))(sqrt(Gg)+sqrt(Gcg)) <= diffC_norm (2 DeltaG VmG)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        sum_sqrtG = sqrt(Gg) + sqrt(Gcg)
        if sqrt(Gg) >= sqrt(Gcg):
            with given(sqrt(Gg) >= sqrt(Gcg)):
                return show(
                    (sqrt(Gg) - sqrt(Gcg)) * sum_sqrtG <= diffC_norm * (2 * DeltaG * VmG),
                    using=[spin_step1_case_pos],
                )
        else:
            with given(sqrt(Gg) < sqrt(Gcg)):
                return show(
                    (sqrt(Gg) - sqrt(Gcg)) * sum_sqrtG <= diffC_norm * (2 * DeltaG * VmG),
                    using=[spin_step1_case_neg],
                )


@theorem
def cross_diff_term1_bound():
    """|(r-r') x v| <= sqrt(dRg2) VmG."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        cb = cross_product_bound.where(
            [(ax, Rg1 - Rcg1), (ay, Rg2 - Rcg2), (az, Rg3 - Rcg3), (bx, Vg1), (by, Vg2), (bz, Vg3)]
        )
        Vg_mag = sqrt(Vg1 ** 2 + Vg2 ** 2 + Vg3 ** 2) <= VmG
        show(Vg_mag, using=[VmG])
        mul = mul_nonneg_g.where(
            [(Cm_, sqrt(dRg2)), (Pm_, sqrt(Vg1 ** 2 + Vg2 ** 2 + Vg3 ** 2)), (Qm_, VmG)]
        )
        return show(
            sqrt(
                ((Rg2 - Rcg2) * Vg3 - (Rg3 - Rcg3) * Vg2) ** 2
                + ((Rg3 - Rcg3) * Vg1 - (Rg1 - Rcg1) * Vg3) ** 2
                + ((Rg1 - Rcg1) * Vg2 - (Rg2 - Rcg2) * Vg1) ** 2
            )
            <= sqrt(dRg2) * VmG,
            using=[cb, Vg_mag, mul],
        )


@theorem
def cross_diff_term2_bound():
    """|r' x (v-v')| <= DeltaG sqrt(dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        eC = cross_product_bound.where(
            [(ax, Rcg1), (ay, Rcg2), (az, Rcg3), (bx, Vg1 - Vcg1), (by, Vg2 - Vcg2), (bz, Vg3 - Vcg3)]
        )
        Rcg_mag = sqrt(Rcg1 ** 2 + Rcg2 ** 2 + Rcg3 ** 2) <= DeltaG
        show(Rcg_mag, using=[DeltaG])
        mul = mul_nonneg_g.where(
            [(Cm_, sqrt(dVg2)), (Pm_, sqrt(Rcg1 ** 2 + Rcg2 ** 2 + Rcg3 ** 2)), (Qm_, DeltaG)]
        )
        return show(
            sqrt(
                (Rcg2 * (Vg3 - Vcg3) - Rcg3 * (Vg2 - Vcg2)) ** 2
                + (Rcg3 * (Vg1 - Vcg1) - Rcg1 * (Vg3 - Vcg3)) ** 2
                + (Rcg1 * (Vg2 - Vcg2) - Rcg2 * (Vg1 - Vcg1)) ** 2
            )
            <= DeltaG * sqrt(dVg2),
            using=[eC, Rcg_mag, mul],
        )


@theorem
def diffC_rewrite_g():
    """(Cxg-Ccxg,...) == (dCx+eCx,...) as a vector-norm identity."""
    dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
    eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
    return show(
        sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        == sqrt((dCx + eCx) ** 2 + (dCy + eCy) ** 2 + (dCz + eCz) ** 2),
        using=[cross_diff_identity_g],
    )


@theorem
def diffC_tri_bound():
    """|diffC| <= |(r-r') x v| + |r' x (v-v')|."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
        eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
        tri = triangle_3d.where(
            [(Px, dCx), (Py, dCy), (Pz, dCz), (Qx, eCx), (Qy, eCy), (Qz, eCz)]
        )
        return show(
            sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
            <= sqrt(dCx ** 2 + dCy ** 2 + dCz ** 2) + sqrt(eCx ** 2 + eCy ** 2 + eCz ** 2),
            using=[tri, diffC_rewrite_g],
        )


@theorem
def diffC_sum_bound():
    """|(r-r') x v| + |r' x (v-v')| <= sqrt(dRg2) VmG + DeltaG sqrt(dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
        eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
        return show(
            sqrt(dCx ** 2 + dCy ** 2 + dCz ** 2) + sqrt(eCx ** 2 + eCy ** 2 + eCz ** 2)
            <= sqrt(dRg2) * VmG + DeltaG * sqrt(dVg2),
            using=[cross_diff_term1_bound, cross_diff_term2_bound],
        )


@theorem
def diffC_bound_claim_thm():
    """|diffC| <= sqrt(dRg2) VmG + DeltaG sqrt(dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(
            sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
            <= sqrt(dRg2) * VmG + DeltaG * sqrt(dVg2),
            using=[diffC_tri_bound, diffC_sum_bound],
        )


@theorem
def cs_claim_thm():
    """sqrt(dRg2) VmG + DeltaG sqrt(dVg2) <= sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        cs = cauchy_schwarz_2d.where([(a_cs, VmG), (b_cs, DeltaG), (p_cs, sqrt(dRg2)), (q_cs, sqrt(dVg2))])
        return show(
            sqrt(dRg2) * VmG + DeltaG * sqrt(dVg2) <= sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[cs],
        )


@theorem
def diffC_final_bound():
    """|diffC| <= sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(
            sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
            <= sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[diffC_bound_claim_thm, cs_claim_thm],
        )


@theorem
def spin_step2_bound():
    """|diffC| (2 DeltaG VmG) <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        return show(
            diffC_norm * (2 * DeltaG * VmG)
            <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[diffC_final_bound, DeltaG, VmG],
        )


@theorem
def sq_diff_identity_g():
    """Gg - Gcg == (sqrt(Gg)-sqrt(Gcg)) (sqrt(Gg)+sqrt(Gcg))."""
    id1 = sqrt(Gg) ** 2 == Gg
    show(id1)
    id2 = sqrt(Gcg) ** 2 == Gcg
    show(id2)
    return show(
        Gg - Gcg == (sqrt(Gg) - sqrt(Gcg)) * (sqrt(Gg) + sqrt(Gcg)),
        using=[id1, id2],
    )


@theorem
def gg_minus_gcg_le_diffC_pos():
    """Case sqrt(Gg) >= sqrt(Gcg): Gg - Gcg <= |diffC| (2 DeltaG VmG)."""
    with given(*SPIN_GIVEN, sqrt(Gg) >= sqrt(Gcg), example=POS_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        return show(
            Gg - Gcg <= diffC_norm * (2 * DeltaG * VmG),
            using=[sq_diff_identity_g, spin_step1_case_pos],
        )


@theorem
def gg_minus_gcg_le_diffC_neg():
    """Case sqrt(Gg) < sqrt(Gcg): Gg - Gcg <= |diffC| (2 DeltaG VmG)."""
    with given(*SPIN_GIVEN, sqrt(Gg) < sqrt(Gcg), example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        return show(
            Gg - Gcg <= diffC_norm * (2 * DeltaG * VmG),
            using=[sq_diff_identity_g, spin_step1_case_neg],
        )


@theorem
def rev_cross_bound_g_swap():
    """sqrt(Gcg) - sqrt(Gg) <= |diffC|."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [(Px, Ccxg), (Py, Ccyg), (Pz, Cczg), (Qx, Cxg - Ccxg), (Qy, Cyg - Ccyg), (Qz, Czg - Cczg)]
        )
        ident = cross_diff_identity_g
        return show(
            sqrt(Gcg) - sqrt(Gg) <= sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2),
            using=[rev, ident],
        )


@theorem
def spin_step1_case_pos_swap():
    """Case sqrt(Gcg) >= sqrt(Gg): (sqrt(Gcg)-sqrt(Gg))(sqrt(Gcg)+sqrt(Gg)) <= |diffC|(2 DeltaG VmG)."""
    with given(*SPIN_GIVEN, sqrt(Gcg) >= sqrt(Gg), example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        sum_sqrtG = sqrt(Gg) + sqrt(Gcg)
        rev_claim = sqrt(Gcg) - sqrt(Gg) <= diffC_norm
        show(rev_claim, using=[rev_cross_bound_g_swap])
        with given(rev_claim):
            mul1 = mul_nonneg_g.where([(Cm_, sum_sqrtG), (Pm_, sqrt(Gcg) - sqrt(Gg)), (Qm_, diffC_norm)])
            step_a = show((sqrt(Gcg) - sqrt(Gg)) * sum_sqrtG <= diffC_norm * sum_sqrtG, using=[mul1])
        sum_claim = sum_sqrtG <= 2 * DeltaG * VmG
        show(sum_claim, using=[sum_sqrtG_bound])
        with given(sum_claim):
            mul2 = mul_nonneg_g.where([(Cm_, diffC_norm), (Pm_, sum_sqrtG), (Qm_, 2 * DeltaG * VmG)])
            step_b = show(diffC_norm * sum_sqrtG <= diffC_norm * (2 * DeltaG * VmG), using=[mul2])
        return step_a and step_b


@theorem
def gcg_minus_gg_le_diffC_real():
    """Case sqrt(Gcg)>=sqrt(Gg): Gcg - Gg <= |diffC| (2 DeltaG VmG)."""
    with given(*SPIN_GIVEN, sqrt(Gcg) >= sqrt(Gg), example=SPIN_EXAMPLE):
        diffC_norm = sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
        id1 = sqrt(Gcg) ** 2 == Gcg
        show(id1)
        id2 = sqrt(Gg) ** 2 == Gg
        show(id2)
        ident_claim = Gcg - Gg == (sqrt(Gcg) - sqrt(Gg)) * (sqrt(Gcg) + sqrt(Gg))
        show(ident_claim, using=[id1, id2])
        return show(
            Gcg - Gg <= diffC_norm * (2 * DeltaG * VmG),
            using=[ident_claim, spin_step1_case_pos_swap],
        )


@theorem
def gcg_minus_gg_real_bound():
    """Case sqrt(Gcg)>=sqrt(Gg): Gcg - Gg <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, sqrt(Gcg) >= sqrt(Gg), example=SPIN_EXAMPLE):
        return show(
            Gcg - Gg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[gcg_minus_gg_le_diffC_real, spin_step2_bound],
        )


@theorem
def gcg_le_gg_trivial():
    """Case sqrt(Gg)>=sqrt(Gcg): Gcg - Gg <= 0."""
    with given(*SPIN_GIVEN, sqrt(Gg) >= sqrt(Gcg), example=POS_EXAMPLE):
        id1 = sqrt(Gg) ** 2 == Gg
        show(id1)
        id2 = sqrt(Gcg) ** 2 == Gcg
        show(id2)
        sqm = sq_monotonic.where([(Asm, sqrt(Gcg)), (Bsm, sqrt(Gg))])
        return show(Gcg - Gg <= 0, using=[sqm, id1, id2])


@theorem
def target_nonneg():
    """2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2) >= 0."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2) >= 0, using=[DeltaG, VmG])


@theorem
def gcg_minus_gg_trivial_bound():
    """Case sqrt(Gg)>=sqrt(Gcg): Gcg - Gg <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, sqrt(Gg) >= sqrt(Gcg), example=POS_EXAMPLE):
        return show(
            Gcg - Gg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[gcg_le_gg_trivial, target_nonneg],
        )


@theorem
def spin_abs_bound():
    """|Gg - Gcg| <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        if sqrt(Gg) >= sqrt(Gcg):
            with given(sqrt(Gg) >= sqrt(Gcg)):
                a = show(
                    Gg - Gcg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
                    using=[gg_minus_gcg_le_diffC_pos, spin_step2_bound],
                )
                b = show(
                    Gcg - Gg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
                    using=[gcg_minus_gg_trivial_bound],
                )
                return a and b
        else:
            with given(sqrt(Gg) < sqrt(Gcg)):
                a = show(
                    Gg - Gcg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
                    using=[gg_minus_gcg_le_diffC_neg, spin_step2_bound],
                )
                b = show(
                    Gcg - Gg <= 2 * DeltaG * VmG * sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
                    using=[gcg_minus_gg_real_bound],
                )
                return a and b
