# A solid uniform ball sliding across a level lane under dry (Coulomb) kinetic friction.
# u_size is the speed |u| of the ball's point of contact with the lane: u = v + spin x (-R z).
# Newton's second law and the torque of friction (size mu*m*g) on a uniform solid sphere
# (I = 2/5 m R^2) give |u| a rate of exactly -(7/2) mu g -- mass m and radius R cancel out of
# that net rate, which is why only mu and g appear below. Source: approved proposal
# c-77b8b1efcae2 ("How long does a spinning ball slide and curve before it rolls straight on?").
# This formalizes only the bounded-time piece of that claim (sliding stops within |u| / (7/2 mu
# g)); the exact stopping time, the exact velocity reached, and that the ball then rolls
# unchanged forever are not expressible as one show/lasts/happens/reaches goal and are left for
# the scope note.
mu = unknown("mu")
g = unknown("g")
ux = unknown("ux")
uy = unknown("uy")
u_size = unknown("u_size")
SEVEN_HALVES = 7 / 2


@theorem
def ball_stops_sliding():
    with given(mu > 0, g > 0, u_size > 0):
        RATES = [(ux, -SEVEN_HALVES * mu * g * ux / u_size), (uy, -SEVEN_HALVES * mu * g * uy / u_size),
                 (u_size, -SEVEN_HALVES * mu * g)]
        return happens(ux ** 2 + uy ** 2 == 0, RATES, counts_down=u_size, by=SEVEN_HALVES * mu * g,
                        throughout=[u_size ** 2 == ux ** 2 + uy ** 2])
