from totum import *

raw = use("interacting_bodies")
energy_lib = use("energy_bound")
spin_lib = use("spin_bound")

ma, mb = energy_lib.ma, energy_lib.mb
al, be = energy_lib.al, energy_lib.be
d, Dl, vm = energy_lib.d, energy_lib.Dl, energy_lib.vm
q1, q2, q3 = energy_lib.q1, energy_lib.q2, energy_lib.q3
Y1, Y2, Y3 = energy_lib.Y1, energy_lib.Y2, energy_lib.Y3
u1, u2, u3 = energy_lib.u1, energy_lib.u2, energy_lib.u3
V1, V2, V3 = energy_lib.V1, energy_lib.V2, energy_lib.V3
qc1, qc2, qc3 = energy_lib.qc1, energy_lib.qc2, energy_lib.qc3
Yc1, Yc2, Yc3 = energy_lib.Yc1, energy_lib.Yc2, energy_lib.Yc3
uc1, uc2, uc3 = energy_lib.uc1, energy_lib.uc2, energy_lib.uc3
Vc1, Vc2, Vc3 = energy_lib.Vc1, energy_lib.Vc2, energy_lib.Vc3

r1, r2, r3 = energy_lib.r1, energy_lib.r2, energy_lib.r3
v1, v2, v3 = energy_lib.v1, energy_lib.v2, energy_lib.v3
rc1, rc2, rc3 = energy_lib.rc1, energy_lib.rc2, energy_lib.rc3
vc1, vc2, vc3 = energy_lib.vc1, energy_lib.vc2, energy_lib.vc3

gap, gapc, row, dz = energy_lib.gap, energy_lib.gapc, energy_lib.row, energy_lib.dz
dz2 = energy_lib.dz2

GIVEN = energy_lib.GIVEN
EXAMPLE = energy_lib.EXAMPLE

t = unknown("t")

r = [r1, r2, r3]
v = [v1, v2, v3]
rc = [rc1, rc2, rc3]
vc = [vc1, vc2, vc3]

G = (r[1] * v[2] - r[2] * v[1]) ** 2 + (r[2] * v[0] - r[0] * v[2]) ** 2 + (r[0] * v[1] - r[1] * v[0]) ** 2
Gc = (rc[1] * vc[2] - rc[2] * vc[1]) ** 2 + (rc[2] * vc[0] - rc[0] * vc[2]) ** 2 + (rc[0] * vc[1] - rc[1] * vc[0]) ** 2

moving = raw.body(ma * mb, r, v)
moving_c = raw.body(ma * mb, rc, vc)


# ---------------------------------------------------------------------------
# energy half
# ---------------------------------------------------------------------------

@theorem
def de_identity():
    """de == (ma+mb) gap gapc d^2 * (n/2(|v|^2-|v'|^2) - k(1/gap-1/gapc))."""
    with given(*GIVEN, example=EXAMPLE):
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        lhs = (ma * mb / (ma + mb)) / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2)) \
            - energy_lib.k_ * (1 / gap - 1 / gapc)
        return show(de == (ma + mb) * gap * gapc * d ** 2 * lhs)


Af, Bf = unknown("Af"), unknown("Bf")
Xe, Ye, Ze = unknown("Xe"), unknown("Ye"), unknown("Ze")


@theorem
def sqrt_factor_nonneg():
    """Af >= 0, Bf >= 0 => Af sqrt(Bf) == sqrt(Af^2 Bf)."""
    with given(Af >= 0, Bf >= 0, example=[Af == 2, Bf == 3]):
        return show(Af * sqrt(Bf) == sqrt(Af ** 2 * Bf))


@theorem
def eq_mul():
    """Xe == Ye => Xe Ze == Ye Ze."""
    with given(Xe == Ye, example=[Xe == 2, Ye == 2, Ze == 3]):
        return show(Xe * Ze == Ye * Ze)


@theorem
def combine_core():
    """fac sqrt(n^2 vm^2 + k^2/d^4) == sqrt(ma^2 mb^2 vm^2 d^4 + ma^2 mb^2 (ma+mb)^2)."""
    with given(*GIVEN, example=EXAMPLE):
        fac = (ma + mb) * d ** 2
        bexpr = (ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4
        factored = sqrt_factor_nonneg.where([(Af, fac), (Bf, bexpr)])
        inside_eq = show(
            fac ** 2 * bexpr == ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2
        )
        return show(
            fac * sqrt(bexpr) == sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2),
            using=[factored, inside_eq],
        )


@theorem
def le_dz_identity():
    """le dz == (ma+mb) gap gapc d^2 * row sqrt(n^2 vm^2 + k^2/d^4) dz."""
    with given(*GIVEN, example=EXAMPLE):
        fac = (ma + mb) * d ** 2
        bexpr = (ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4
        core = fac * sqrt(bexpr) == sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2)
        show(core, using=[combine_core])
        with given(core, example=EXAMPLE):
            scaled = eq_mul.where(
                [
                    (Xe, fac * sqrt(bexpr)),
                    (Ye, sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2)),
                    (Ze, row * gap * gapc * dz),
                ]
            )
            return show(
                fac * sqrt(bexpr) * (row * gap * gapc * dz)
                == sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2) * (row * gap * gapc * dz),
                using=[scaled],
            )


@theorem
def de_le_fac_rhs_bound():
    """de <= fac rhs, fac = (ma+mb) gap gapc d^2."""
    with given(*GIVEN, example=EXAMPLE):
        lhs = (ma * mb / (ma + mb)) / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2)) \
            - energy_lib.k_ * (1 / gap - 1 / gapc)
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4) * (row * dz)
        fac = (ma + mb) * gap * gapc * d ** 2
        a = show(lhs <= rhs, using=[energy_lib.energy_abs_bound])
        fac_nonneg = show(fac >= 0, using=[ma, mb, d, gap, gapc])
        scaled = show(fac * lhs <= fac * rhs, using=[a, fac_nonneg])
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        return show(de <= fac * rhs, using=[scaled, de_identity])


@theorem
def neg_de_le_fac_rhs_bound():
    """-de <= fac rhs."""
    with given(*GIVEN, example=EXAMPLE):
        lhs = (ma * mb / (ma + mb)) / 2 * (v1 ** 2 + v2 ** 2 + v3 ** 2 - (vc1 ** 2 + vc2 ** 2 + vc3 ** 2)) \
            - energy_lib.k_ * (1 / gap - 1 / gapc)
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4) * (row * dz)
        fac = (ma + mb) * gap * gapc * d ** 2
        a = show(-lhs <= rhs, using=[energy_lib.energy_abs_bound])
        fac_nonneg = show(fac >= 0, using=[ma, mb, d, gap, gapc])
        scaled = show(fac * (-lhs) <= fac * rhs, using=[a, fac_nonneg])
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        return show(-de <= fac * rhs, using=[scaled, de_identity])


@theorem
def fac_rhs_eq_le_dz():
    """fac rhs == le dz."""
    with given(*GIVEN, example=EXAMPLE):
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4) * (row * dz)
        fac = (ma + mb) * gap * gapc * d ** 2
        le = row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2) * gap * gapc
        return show(fac * rhs == le * dz, using=[le_dz_identity])


@theorem
def de_le_dz_bound():
    """de <= le dz."""
    with given(*GIVEN, example=EXAMPLE):
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4) * (row * dz)
        fac = (ma + mb) * gap * gapc * d ** 2
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        le = row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2) * gap * gapc
        step1 = de <= fac * rhs
        show(step1, using=[de_le_fac_rhs_bound])
        with given(step1, example=EXAMPLE):
            return show(de <= le * dz, using=[fac_rhs_eq_le_dz])


@theorem
def neg_de_le_dz_bound():
    """-de <= le dz."""
    with given(*GIVEN, example=EXAMPLE):
        rhs = sqrt((ma * mb / (ma + mb)) ** 2 * vm ** 2 + energy_lib.k_ ** 2 / d ** 4) * (row * dz)
        fac = (ma + mb) * gap * gapc * d ** 2
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        le = row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2) * gap * gapc
        step1 = -de <= fac * rhs
        show(step1, using=[neg_de_le_fac_rhs_bound])
        with given(step1, example=EXAMPLE):
            return show(-de <= le * dz, using=[fac_rhs_eq_le_dz])


@theorem
def energy_goal():
    """de t <= le dz sqrt(t^2)."""
    with given(*GIVEN, example=EXAMPLE):
        de = (
            (raw.energy_of_motion([moving]) - raw.energy_of_motion([moving_c])) * gap * gapc
            - ma * mb * (ma + mb) * (gapc - gap)
        ) * d ** 2
        le = row * sqrt(ma ** 2 * mb ** 2 * vm ** 2 * d ** 4 + ma ** 2 * mb ** 2 * (ma + mb) ** 2) * gap * gapc
        every = energy_lib.every_t_bound.where(
            [(energy_lib.At, de), (energy_lib.Bt, le * dz), (energy_lib.tv, t)]
        )
        return show(de * t <= le * dz * sqrt(t ** 2), using=[every])
