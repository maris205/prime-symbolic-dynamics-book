"""Sections 12.61-62: arithmetic checks for the exchanged-return signal.

Run from the repository root with Python 3.10+ and assertions enabled.
All comparisons use fractions. The closed-walk constants are checked by the
Section 12.57 certificate, and displayed decimals are informational only.
"""
from fractions import Fraction as F

from henon_graph_layers import check_bounds as check_walk_bounds


def odd_prime_bound(k):
    """Bound twice the odd-prime sum by using all odd integers from 7 on."""
    return F(2, 3**k) + F(2, 5**k) + F(1, (k-1)*5**(k-1))


def check_mixed_bounds():
    check_walk_bounds()

    # Lemma 12.185. The Schur complement first removes the odd block.
    norm = 2*F(".22")
    schur = norm**2/(2-norm**2)
    assert norm < F(1, 2) and schur < F(".108")
    assert odd_prime_bound(6) < F(".003")
    assert odd_prime_bound(7) < F(".001")
    square = F(".108")**2*F(".003")*F(".001")
    assert square < F("3.5e-8")

    # Theorem 12.186 (8) and (9), using pi < 22/7 from check_walk_bounds.
    angle = F(22, 7)/15
    assert 1-angle**2/2 > F(".97")
    averaging = (2*angle)**2*F("3.5e-8")/2
    assert averaging < F("3.1e-9")
    walk_error = F("2.8e-9")+F("5.3e-9")
    first = F(".97")*(F("1.96e-8")-walk_error)-F("3.1e-9")
    assert first > F("8e-9")
    # Only odd h >= 7 contribute to the remaining sum. Bound by all h >= 7.
    tail = walk_error/(3*6**3)+F("3.1e-9")/6
    assert tail < F(".54e-9")
    # The absolute cosine multiplier at odd h is 1/sqrt(2).
    unscaled = F("8e-9")-F(".54e-9")
    assert unscaled > 0 and unscaled**2 > 2*F("5e-9")**2

    for label, value in (("Schur factor upper", schur),
                         ("Mean square upper", square),
                         ("Averaging error upper", averaging),
                         ("First harmonic lower", first),
                         ("Other odd harmonics upper", tail)):
        print(f"{label:27} {float(value):.10e}")
    # Section 12.62. Direction with an input perturbation and the t=1 test.
    assert F("5.6")**2*2 < 8**2 and F(".54")**2 < 2*F(".4")**2
    assert F("5.6")*F(2, 15) > F(".4")+F(".3")
    pi = F(22, 7)
    mu = F("3.5e-8")
    remainder = F(".001")-pi**4*mu/3
    assert remainder > 0 and (2*pi)**2*mu*(pi**2/6-F(5, 4)) < remainder**2
    assert F(7, 16) > F(".661")**2
    print("All Section 12.61 and 12.62 rational bounds passed.")


if __name__ == "__main__":
    check_mixed_bounds()
