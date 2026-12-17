# Toomre-style gas-disc fragmentation (dimensionless form; units omitted so k, the ripple's
# wavenumber, can serve as lasts()'s own clock). S: surface density, c: sound speed, K:
# epicyclic frequency, piG: pi times the gravitational constant (one symbol, since totum's
# pi is inexact). For k >= 0, the squared growth rate of a ring-shaped ripple of wavenumber
# k is w2(k) = c^2 k^2 - 2 piG S k + K^2 (Armitage 2022, Lecture notes on accretion disk
# physics, section II.E, arXiv:2201.07262), which grows exponentially exactly where
# w2(k) < 0.
#
# Given c K >= piG S, letting k run forward from 0, w2(k) never falls below 0: lasts() shows
# this holds for every k from then on, not only at one chosen point. Since the minimum of
# w2 over k >= 0 sits at k = piG S / c^2 with value K^2 - (piG S / c)^2, which is
# nonnegative exactly when c K >= piG S, this is the stability half of the known threshold:
# no ripple anywhere grows when c K >= piG S. Source: approved proposal c-6a0c508228c4.
S = unknown("S")
c = unknown("c")
K = unknown("K")
piG = unknown("piG")
k = unknown("k")


@theorem
def a_thin_gas_disc_never_fragments():
    with given(S > 0, c > 0, K > 0, piG > 0, c * K >= piG * S):
        RATES = [(k, 1)]
        w2 = c ** 2 * k ** 2 - 2 * piG * S * k + K ** 2
        return lasts(RATES, always=[], never_falls=[w2 >= 0, k >= 0])
