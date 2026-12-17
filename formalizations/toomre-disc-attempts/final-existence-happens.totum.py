# Toomre-style gas-disc fragmentation (dimensionless form; units are omitted here so that k,
# the ripple's wavenumber, can serve as happens()'s own clock -- totum's existential tool,
# "something comes true in the end"). S: surface density, c: sound speed, K: epicyclic
# frequency, piG: pi times the gravitational constant (kept as one symbol since totum's own
# pi is inexact). For k >= 0, |k| = k, so the squared growth rate of a ring-shaped ripple of
# wavenumber k is w2(k) = c^2 k^2 - 2 piG S k + K^2 (Armitage 2022, Lecture notes on
# accretion disk physics, section II.E, arXiv:2201.07262), which grows exponentially exactly
# where w2(k) < 0.
#
# Given c K < piG S, let k sweep from 0 up to piG S / c^2, the one wavenumber that minimizes
# w2 over k >= 0. w2 is negative there, since that minimum value is K^2 - (piG S / c)^2 < 0
# exactly when c K < piG S. happens() shows that a quantity reaching that minimum from above
# at a steady pace must have been negative at some wavenumber along the way: an existence
# proof for the known instability threshold, not a value checked at one chosen point only.
# Source: approved proposal c-6a0c508228c4.
S = unknown("S")
c = unknown("c")
K = unknown("K")
piG = unknown("piG")
k = unknown("k")


@theorem
def a_thin_gas_disc_can_fragment():
    with given(S > 0, c > 0, K > 0, piG > 0, c * K < piG * S):
        vertex = piG * S / c ** 2
        RATES = [(k, 1)]
        w2 = c ** 2 * k ** 2 - 2 * piG * S * k + K ** 2
        return happens(w2 < 0, RATES, counts_down=vertex - k, by=1, throughout=[k >= 0, k <= vertex])
