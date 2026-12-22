from totum import *

raw = use("interacting_bodies")
energy_lib = use("energy_bound")
spin_lib = use("spin_bound")

ma, mb = energy_lib.ma, energy_lib.mb
al, be = energy_lib.al, energy_lib.be
d, Dl, vm = energy_lib.d, energy_lib.Dl, energy_lib.vm
r1, r2, r3 = energy_lib.r1, energy_lib.r2, energy_lib.r3
v1, v2, v3 = energy_lib.v1, energy_lib.v2, energy_lib.v3
rc1, rc2, rc3 = energy_lib.rc1, energy_lib.rc2, energy_lib.rc3
vc1, vc2, vc3 = energy_lib.vc1, energy_lib.vc2, energy_lib.vc3
gap, gapc, row, dz = energy_lib.gap, energy_lib.gapc, energy_lib.row, energy_lib.dz
dr2_, dv2_ = energy_lib.dr2_, energy_lib.dv2_

GIVEN = energy_lib.GIVEN
EXAMPLE = energy_lib.EXAMPLE

t = unknown("t")

r = [r1, r2, r3]
v = [v1, v2, v3]
rc = [rc1, rc2, rc3]
vc = [vc1, vc2, vc3]

G = (r[1] * v[2] - r[2] * v[1]) ** 2 + (r[2] * v[0] - r[0] * v[2]) ** 2 + (r[0] * v[1] - r[1] * v[0]) ** 2
Gc = (rc[1] * vc[2] - rc[2] * vc[1]) ** 2 + (rc[2] * vc[0] - rc[0] * vc[2]) ** 2 + (rc[0] * vc[1] - rc[1] * vc[0]) ** 2


@theorem
def gap_sq_bound():
    """r1^2+r2^2+r3^2 <= Dl^2."""
    with given(*GIVEN, example=EXAMPLE):
        ident = sqrt(r1 ** 2 + r2 ** 2 + r3 ** 2) ** 2 == r1 ** 2 + r2 ** 2 + r3 ** 2
        show(ident)
        with given(ident, example=EXAMPLE):
            sqm = spin_lib.sq_monotonic.where([(spin_lib.Asm, gap), (spin_lib.Bsm, Dl)])
            return show(r1 ** 2 + r2 ** 2 + r3 ** 2 <= Dl ** 2, using=[sqm])


@theorem
def gapc_sq_bound():
    """rc1^2+rc2^2+rc3^2 <= Dl^2."""
    with given(*GIVEN, example=EXAMPLE):
        ident = sqrt(rc1 ** 2 + rc2 ** 2 + rc3 ** 2) ** 2 == rc1 ** 2 + rc2 ** 2 + rc3 ** 2
        show(ident)
        with given(ident, example=EXAMPLE):
            sqm = spin_lib.sq_monotonic.where([(spin_lib.Asm, gapc), (spin_lib.Bsm, Dl)])
            return show(rc1 ** 2 + rc2 ** 2 + rc3 ** 2 <= Dl ** 2, using=[sqm])


@theorem
def spin_abs_bound_real():
    """|G - Gc| <= 2 Dl vm sqrt(vm^2+Dl^2) sqrt(dr2_+dv2_)."""
    with given(*GIVEN, example=EXAMPLE):
        gap_sq_claim = r1 ** 2 + r2 ** 2 + r3 ** 2 <= Dl ** 2
        show(gap_sq_claim, using=[gap_sq_bound])
        gapc_sq_claim = rc1 ** 2 + rc2 ** 2 + rc3 ** 2 <= Dl ** 2
        show(gapc_sq_claim, using=[gapc_sq_bound])
        dl_nonneg_claim = Dl >= 0
        show(dl_nonneg_claim)
        with given(gap_sq_claim, gapc_sq_claim, dl_nonneg_claim, example=EXAMPLE):
            placed = spin_lib.spin_abs_bound.where(
                [
                    (spin_lib.Rg1, r1), (spin_lib.Rg2, r2), (spin_lib.Rg3, r3),
                    (spin_lib.Vg1, v1), (spin_lib.Vg2, v2), (spin_lib.Vg3, v3),
                    (spin_lib.Rcg1, rc1), (spin_lib.Rcg2, rc2), (spin_lib.Rcg3, rc3),
                    (spin_lib.Vcg1, vc1), (spin_lib.Vcg2, vc2), (spin_lib.Vcg3, vc3),
                    (spin_lib.DeltaG, Dl), (spin_lib.VmG, vm),
                ]
            )
            scale_here = 2 * Dl * vm * sqrt(vm ** 2 + Dl ** 2)
            a = show(G - Gc <= scale_here * sqrt(dr2_ + dv2_), using=[placed])
            b = show(Gc - G <= scale_here * sqrt(dr2_ + dv2_), using=[placed])
            return a and b


Xs, Ys = unknown("Xs"), unknown("Ys")


@theorem
def sqrt_le_from_sq():
    """Ys >= 0, Xs >= 0, Xs <= Ys^2 => sqrt(Xs) <= Ys."""
    with given(Ys >= 0, Xs >= 0, Xs <= Ys ** 2, example=[Xs == 4, Ys == 3]):
        return show(sqrt(Xs) <= Ys)


@theorem
def dr_dv_norm_bound():
    """sqrt(dr2_+dv2_) <= row dz."""
    with given(*GIVEN, example=EXAMPLE):
        row_dz_nonneg = row * dz >= 0
        show(row_dz_nonneg, using=[al, be])
        dr_dv_nonneg = dr2_ + dv2_ >= 0
        show(dr_dv_nonneg)
        sl = sqrt_le_from_sq.where([(Xs, dr2_ + dv2_), (Ys, row * dz)])
        return show(
            sqrt(dr2_ + dv2_) <= row * dz,
            using=[sl, energy_lib.dv_dr_joint_bound, row_dz_nonneg, dr_dv_nonneg],
        )


@theorem
def spin_goal():
    """(G - Gc) t <= lg dz sqrt(t^2), lg = 2 row Dl vm sqrt(Dl^2+vm^2)."""
    with given(*GIVEN, example=EXAMPLE):
        lg = 2 * row * Dl * vm * sqrt(Dl ** 2 + vm ** 2)
        scale = 2 * Dl * vm * sqrt(vm ** 2 + Dl ** 2)
        scale_nonneg = scale >= 0
        show(scale_nonneg, using=[Dl, vm])
        dr_dv = sqrt(dr2_ + dv2_) <= row * dz
        show(dr_dv, using=[dr_dv_norm_bound])
        scaled = show(scale * sqrt(dr2_ + dv2_) <= scale * (row * dz), using=[dr_dv, scale_nonneg])
        lg_eq = scale * (row * dz) == lg * dz
        show(lg_eq)
        g_minus_gc = show(G - Gc <= scale * sqrt(dr2_ + dv2_), using=[spin_abs_bound_real])
        gc_minus_g = show(Gc - G <= scale * sqrt(dr2_ + dv2_), using=[spin_abs_bound_real])
        a = show(G - Gc <= lg * dz, using=[g_minus_gc, scaled, lg_eq])
        b = show(-(G - Gc) <= lg * dz, using=[gc_minus_g, scaled, lg_eq])
        every = energy_lib.every_t_bound.where(
            [(energy_lib.At, G - Gc), (energy_lib.Bt, lg * dz), (energy_lib.tv, t)]
        )
        return show((G - Gc) * t <= lg * dz * sqrt(t ** 2), using=[every, a, b])
