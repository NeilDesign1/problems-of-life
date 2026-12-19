from fractions import Fraction

from totum import *

a_cs, b_cs, p_cs, q_cs = unknown("a_cs"), unknown("b_cs"), unknown("p_cs"), unknown("q_cs")


@theorem
def cauchy_schwarz_2d():
    return show(
        a_cs * p_cs + b_cs * q_cs <= sqrt(a_cs ** 2 + b_cs ** 2) * sqrt(p_cs ** 2 + q_cs ** 2)
    )


Pm, Qm, Cm = unknown("Pm"), unknown("Qm"), unknown("Cm")


@theorem
def mul_nonneg():
    with given(Cm >= 0, Pm <= Qm):
        return show(Cm * Pm <= Cm * Qm)


Pt, Qt, Rt, St = unknown("Pt"), unknown("Qt"), unknown("Rt"), unknown("St")


@theorem
def transitivity_3():
    with given(Pt <= Qt, Qt <= Rt, Rt <= St):
        return show(Pt <= St)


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
def cross_diff_identity_g():
    dCx, dCy, dCz = _cross(Rg1 - Rcg1, Rg2 - Rcg2, Rg3 - Rcg3, Vg1, Vg2, Vg3)
    eCx, eCy, eCz = _cross(Rcg1, Rcg2, Rcg3, Vg1 - Vcg1, Vg2 - Vcg2, Vg3 - Vcg3)
    a = show(Cxg - Ccxg == dCx + eCx)
    b = show(Cyg - Ccyg == dCy + eCy)
    c = show(Czg - Cczg == dCz + eCz)
    return a and b and c


@theorem
def diffC_bound_g():
    """|(r x v) - (r' x v')| <= |r-r'| VmG + DeltaG |v-v'|."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        Vg_mag = sqrt(Vg1 ** 2 + Vg2 ** 2 + Vg3 ** 2) <= VmG
        show(Vg_mag, using=[VmG])
        Rcg_mag = sqrt(Rcg1 ** 2 + Rcg2 ** 2 + Rcg3 ** 2) <= DeltaG
        show(Rcg_mag, using=[DeltaG])
        dC = cross_product_bound.where(
            [(ax, Rg1 - Rcg1), (ay, Rg2 - Rcg2), (az, Rg3 - Rcg3), (bx, Vg1), (by, Vg2), (bz, Vg3)]
        )
        eC = cross_product_bound.where(
            [(ax, Rcg1), (ay, Rcg2), (az, Rcg3), (bx, Vg1 - Vcg1), (by, Vg2 - Vcg2), (bz, Vg3 - Vcg3)]
        )
        tri = triangle_3d.where(
            [
                (Px, (Rg2 - Rcg2) * Vg3 - (Rg3 - Rcg3) * Vg2),
                (Py, (Rg3 - Rcg3) * Vg1 - (Rg1 - Rcg1) * Vg3),
                (Pz, (Rg1 - Rcg1) * Vg2 - (Rg2 - Rcg2) * Vg1),
                (Qx, Rcg2 * (Vg3 - Vcg3) - Rcg3 * (Vg2 - Vcg2)),
                (Qy, Rcg3 * (Vg1 - Vcg1) - Rcg1 * (Vg3 - Vcg3)),
                (Qz, Rcg1 * (Vg2 - Vcg2) - Rcg2 * (Vg1 - Vcg1)),
            ]
        )
        ident = cross_diff_identity_g
        return show(
            sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
            <= sqrt(dRg2) * VmG + DeltaG * sqrt(dVg2),
            using=[dC, eC, tri, ident, Vg_mag, Rcg_mag],
        )


@theorem
def cs_bound_g():
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        cs = cauchy_schwarz_2d.where([(a_cs, VmG), (b_cs, DeltaG), (p_cs, sqrt(dRg2)), (q_cs, sqrt(dVg2))])
        return show(
            sqrt(dRg2) * VmG + DeltaG * sqrt(dVg2) <= sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[cs],
        )


@theorem
def sqrtG_bound_g():
    """sqrt(Gg) <= DeltaG VmG, sqrt(Gcg) <= DeltaG VmG."""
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
        cb2 = cross_product_bound.where(
            [(ax, Rcg1), (ay, Rcg2), (az, Rcg3), (bx, Vcg1), (by, Vcg2), (bz, Vcg3)]
        )
        b = show(sqrt(Gcg) <= DeltaG * VmG, using=[cb2, Rcg_mag, Vcg_mag])
        return a and b


@theorem
def sum_sqrtG_bound():
    """sqrt(Gg) + sqrt(Gcg) <= 2 DeltaG VmG."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        a = sqrt(Gg) <= DeltaG * VmG
        b = sqrt(Gcg) <= DeltaG * VmG
        return show(sqrt(Gg) + sqrt(Gcg) <= 2 * DeltaG * VmG, using=[sqrtG_bound_g])


@theorem
def rev_cross_bound_g():
    """sqrt(Gg) - sqrt(Gcg) <= |diffC|."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [
                (Px, Cxg), (Py, Cyg), (Pz, Czg),
                (Qx, Ccxg - Cxg), (Qy, Ccyg - Cyg), (Qz, Cczg - Czg),
            ]
        )
        ident = cross_diff_identity_g
        return show(
            sqrt(Gg) - sqrt(Gcg)
            <= sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2),
            using=[rev, ident],
        )


@theorem
def diffC_final_bound():
    """|diffC| <= sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(
            sqrt((Cxg - Ccxg) ** 2 + (Cyg - Ccyg) ** 2 + (Czg - Cczg) ** 2)
            <= sqrt(VmG ** 2 + DeltaG ** 2) * sqrt(dRg2 + dVg2),
            using=[diffC_bound_g, cs_bound_g],
        )


@theorem
def sq_diff_identity_g():
    """Gg - Gcg == (sqrt(Gg) - sqrt(Gcg)) (sqrt(Gg) + sqrt(Gcg))."""
    with given(*SPIN_GIVEN, example=SPIN_EXAMPLE):
        return show(Gg - Gcg == (sqrt(Gg) - sqrt(Gcg)) * (sqrt(Gg) + sqrt(Gcg)))




# --- NEXT STEP (not yet passing as of this checkpoint) ---
#
# Everything above this line is verified (`python -m totum --evidence spin_bound_wip.totum.py`
# with everything below removed checks clean). What's left: combine rev_cross_bound_g (sqrt(Gg) -
# sqrt(Gcg) <= diffC_norm), sum_sqrtG_bound (sqrt(Gg)+sqrt(Gcg) <= 2 DeltaG VmG), and
# diffC_final_bound into one inequality:
#
#     (sqrt(Gg)-sqrt(Gcg))(sqrt(Gg)+sqrt(Gcg)) <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2) sqrt(dRg2+dVg2)
#
# then use sq_diff_identity_g to restate that as Gg - Gcg <= ... (the spin claim, one direction;
# the other direction needs the same thing with Gg, Gcg swapped, same as energy_abs_bound's swap
# trick in energy_bound.totum.py).
#
# Last attempt (timed out, not an error -- just needs splitting further, per the checkpoint note
# in notes/kepler-lipschitz-checkpoint.md): combining the product-of-two-bounds step
# ((sqrt(Gg)-sqrt(Gcg))*(sqrt(Gg)+sqrt(Gcg)) <= diffC_norm*(2 DeltaG VmG), from rev_cross_bound_g
# + sum_sqrtG_bound) and the final mul_nonneg-scaling step in one theorem was too much at once.
# Try them as two fully separate theorems (each its own @theorem with the same SPIN_GIVEN/
# SPIN_EXAMPLE), the same way naive_energy_bound / cs_energy_bound / final_energy_bound were split
# in energy_bound.totum.py, before combining those two theorems' results in a third.
