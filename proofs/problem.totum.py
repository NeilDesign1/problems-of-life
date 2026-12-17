from fractions import Fraction

from totum import *

kinetics = use("kinetics")

# Every coordinate is a normalized mathematical stock. No empirical interpretation is supplied.

Sh, Ih, Rh, Sv, Iv = unknown("Sh"), unknown("Ih"), unknown("Rh"), unknown("Sv"), unknown("Iv")
Lh, mh, bv, r1, r2 = unknown("Lh"), unknown("mh"), unknown("bv"), unknown("r1"), unknown("r2")
dl, Lv, mv, bh = unknown("dl"), unknown("Lv"), unknown("mv"), unknown("bh")
Shx, Ihx, Rhx = unknown("Shx"), unknown("Ihx"), unknown("Rhx")
Svx, Ivx = unknown("Svx"), unknown("Ivx")
e = unknown("e")

GIVEN = [
    Lh > 0, mh > 0, bv > 0, r1 > 0, r2 > 0, dl >= 0, Lv > 0, mv > 0, bh > 0, e > 0,
    Shx > 0, Ihx > 0, Rhx > 0, Svx > 0, Ivx > 0,
    Lh - bv * Ivx * Shx - mh * Shx + r2 * Rhx == 0,
    bv * Ivx * Shx - (mh + dl + r1) * Ihx == 0,
    r1 * Ihx - (r2 + mh) * Rhx == 0,
    Lv - bh * Svx * Ihx - mv * Svx == 0,
    bh * Svx * Ihx - mv * Ivx == 0,
]
def stock_rates(Sh, Ih, Rh, Sv, Iv, Lh, bv, mh, r2, dl, r1, Lv, bh, mv):
    infection_into_Ih = kinetics.rate(bv, [Sh, Iv], [1, 1])
    return [
        (Sh, kinetics.rate(Lh, [], []) + kinetics.rate(r2, [Rh], [1]) - infection_into_Ih - kinetics.rate(mh, [Sh], [1])),
        (Ih, infection_into_Ih - kinetics.rate(mh + dl + r1, [Ih], [1])),
        (Rh, kinetics.rate(r1, [Ih], [1]) - kinetics.rate(mh + r2, [Rh], [1])),
        (Sv, kinetics.rate(Lv, [], []) - kinetics.rate(bh, [Sv, Ih], [1, 1]) - kinetics.rate(mv, [Sv], [1])),
        (Iv, kinetics.rate(bh, [Sv, Ih], [1, 1]) - kinetics.rate(mv, [Iv], [1])),
    ]

RATES = stock_rates(Sh, Ih, Rh, Sv, Iv, Lh, bv, mh, r2, dl, r1, Lv, bh, mv)

THROUGHOUT = [Sh > 0, Ih > 0, Rh > 0, Sv > 0, Iv > 0]
GOAL = (Sh - Shx)**2 + (Ih - Ihx)**2 + (Rh - Rhx)**2 + (Sv - Svx)**2 + (Iv - Ivx)**2 < e**2
BY = e
EXAMPLE = [
    Lh == Fraction(5, 2), mh == 1, bv == 2, r1 == 1, r2 == 1, dl == 0, Lv == 2, mv == 1, bh == 1,
    e == Fraction(1, 100),
    Shx == 1, Ihx == 1, Rhx == Fraction(1, 2), Svx == 1, Ivx == 1,
    Sh == 2, Ih == 2, Rh == 2, Sv == 2, Iv == 2,
]


@theorem
def malaria_nears_its_endemic_state():
    with given(*GIVEN, example=EXAMPLE):
        return sorry("open: prove eventual entry into every e-neighborhood of the stated rest state")