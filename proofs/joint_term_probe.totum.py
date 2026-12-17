from totum import *

# Test: can a joint (non-separable) term for Ih,Rh fix the cross-term sign problem?
# On the degenerate slice x=1,p=1,y=q, we need a function h(y,v) (v=Rh/Rhx) whose
# derivative along the Rh,Ih dynamics is <=0 everywhere, matching h=0 only at y=v=1.
#
# Rh' = r1*Ih - (r2+mh)*Rh = Ihx*r1*y - Rhx*(r2+mh)*v, and Ihx*r1 = Rhx*(r2+mh) (:=F3/Rhx... )
# Let c = r1*Ihx = (r2+mh)*Rhx (the equilibrium recovery flux). Then Rh' = c*(y - v) [in Rhx units... ]
# Actually Rh' itself (not ratio) = c*y - c*v   [since r1*Ih = r1*Ihx*y = c*y, (r2+mh)*Rh=(r2+mh)*Rhx*v=c*v]
# So d/dt (v) = Rh'/Rhx = (c/Rhx)*(y-v).
#
# Try h(y,v) = (y-v)^2 /2 as the Rh-Ih joint term (quadratic in the MISMATCH, not in each alone).
# d/dt h = (y-v)*(y' - v').
# y' = Ih'/Ihx; on the degenerate slice, Ih' = 0 exactly (shown by hand in the writeup) UNLESS y=1.
# So this only helps exactly at the point we already understand. Let's just numerically test
# whether (y-v)^2 can be made to work as a Lyapunov piece combined with the AM-GM core, by
# checking the SIGN of its derivative symbolically via totum's `change`.

Ih, Rh = unknown("Ih", above=0), unknown("Rh", above=0)
Ihx, Rhx = unknown("Ihx", above=0), unknown("Rhx", above=0)
r1, r2, mh = unknown("r1", above=0), unknown("r2", above=0), unknown("mh", above=0)
Sh, Iv, bv, dl = unknown("Sh", above=0), unknown("Iv", above=0), unknown("bv", above=0), unknown("dl", above=0)

y = Ih / Ihx
v = Rh / Rhx

RATES = [
    (Ih, bv * Sh * Iv - (mh + dl + r1) * Ih),
    (Rh, r1 * Ih - (r2 + mh) * Rh),
]

h = (y - v) ** 2 / 2

@theorem
def joint_term_derivative():
    """What is d/dt[(y-v)^2/2] along the real dynamics, symbolically?"""
    with given(Ih > 0, Rh > 0, Ihx > 0, Rhx > 0, r1 > 0, r2 > 0, mh > 0,
               r1 * Ihx == (r2 + mh) * Rhx):
        rate = change(h, RATES)
        print("d/dt[(y-v)^2/2] =", rate)
        return True

@main
def go():
    pass
