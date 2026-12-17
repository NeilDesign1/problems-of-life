from totum import *

mu = unknown('mu')
g = unknown('g')
ux = unknown('ux')
uy = unknown('uy')
u_size = unknown('u_size')
SEVEN_HALVES = 7 / 2


def ball_stops_sliding_goal():
    """What ball_stops_sliding has to show. Move this body into the theorem and prove it there."""
    with given(mu > 0, g > 0, u_size > 0):
        RATES = [(ux, -SEVEN_HALVES * mu * g * ux / u_size), (uy, -SEVEN_HALVES * mu * g * uy / u_size), (u_size, -SEVEN_HALVES * mu * g)]
        return happens(ux ** 2 + uy ** 2 == 0, RATES, counts_down=u_size, by=SEVEN_HALVES * mu * g, throughout=[u_size ** 2 == ux ** 2 + uy ** 2])


@theorem
def ball_stops_sliding():
    # Goal: ball_stops_sliding_goal() above, with the same given and the same claim.
    return sorry("Prove the formal goal.")