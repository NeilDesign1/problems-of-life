from totum import *

x, p, y, q = unknown("x", above=0), unknown("p", above=0), unknown("y", above=0), unknown("q", above=0)


@theorem
def four_term_am_gm():
    """1/x + 1/p + x q / y + p y / q >= 4 for x,p,y,q > 0, since the four terms' product is 1."""
    with given(x > 0, p > 0, y > 0, q > 0):
        return show(
            1 / x + 1 / p + x * q / y + p * y / q >= 4,
            using=[x - 1, p - 1, x * q - y, p * y - q, y - q, x - p],
        )


@main
def check_it():
    print("ok")
