"""One isolated survivor at u=1. Directed interval for the common linear term.

The fixed log(6) subtractions in logs() cancel. They are never evaluated.
A single survivor cannot modify the adjacent pair parameter, so both
parameter schedules give the same coefficient. Run with Python 3.10+.
"""

from fractions import Fraction

from henon_primorial_certificate import logs
from henon_sieve_local_certificate import D
from henon_twin_multiplier import display


def coefficient(n):
    # H_n is the mean of the two phase logs over a group of two raw steps.
    # The extra division by two reports a per-raw-step value.
    k = n+2
    a, b = logs(0, k, 1)
    assert (a, b) == logs(0, k, -1)
    lower, upper = -2*k*b, -2*k*a
    for j in range(k):
        for phase in (1, -1):
            x, y = logs(1 << j, k, phase)
            lower += x
            upper += y
    scale = 4*D
    q = Fraction(30, 59)
    r = q*q
    # Each new layer has norm <= (45/22)(q^j+q^(j-2)); subtract
    # its all-zero value, then divide by two and sum its j+2 offsets.
    tail = Fraction(45, 22)*q**n*(1+r)*((n+4)/(1-r)+2*r/(1-r)**2)
    units = -((-tail.numerator*scale)//tail.denominator)
    assert lower <= upper
    print(n, "finite:", display((lower, upper), scale, 18))
    print(n, "limit: ", display((lower-units, upper+units), scale, 18))
    return lower-units, upper+units


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep all checks enabled.")
    first = coefficient(42)
    last = coefficient(60)
    assert max(first[0], last[0]) <= min(first[1], last[1])
    assert last[1] < 0 or last[0] > 0
