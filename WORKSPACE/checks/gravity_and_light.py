"""Results 51-55: oscillation against decay; falling from slowed turning; light bending; extra travel time.

Run from anywhere:  python3 -I WORKSPACE/checks/gravity_and_light.py
Needs numpy. Output of the last run is in gravity_and_light_output.txt.
"""
import math

import numpy as np

G = 6.67430e-11
c = 299792458.0
M_SUN = 1.98847e30
R_SUN = 6.957e8
AU = 1.495978707e11
GM = G * M_SUN

print("== Result 51: what unequal turning alone does ==")
ts = np.linspace(0, 40, 9)
two = np.abs(0.5 * np.exp(-1j * 1.0 * ts) + 0.5 * np.exp(-1j * 1.3 * ts)) ** 2
ms = np.linspace(1 - 4, 1 + 4, 400001)
w = 0.2
rho = (w / (2 * math.pi)) / ((ms - 1) ** 2 + (w / 2) ** 2)
rho /= rho.sum()
many = [abs(np.sum(rho * np.exp(-1j * ms * t))) ** 2 for t in ts]
print(" time:                    " + " ".join("%5.1f" % t for t in ts))
print(" two turning rates:       " + " ".join("%5.2f" % v for v in two) + "   (oscillates for ever)")
print(" a continuous spread:     " + " ".join("%5.2f" % v for v in many) + "   (falls away)")

print("\n== Result 53: matter takes the route of stationary turning ==")
g = 9.80665
T = 2.0


def extra_turning(a, n=200001):
    """Route x(t) = a t (T - t), thrown up and caught. Turning slower lower down: factor (1 + g x / c^2).
    Returns turning along the route minus T, in seconds. Written to avoid rounding loss."""
    t = np.linspace(0, T, n)
    x = a * t * (T - t)
    v = a * (T - 2 * t)
    f_minus_1 = 2 * g * x / c ** 2 + (g * x / c ** 2) ** 2 - v * v / c ** 2
    return np.trapezoid(np.expm1(0.5 * np.log1p(f_minus_1)), t)


trial = np.linspace(0, 10, 2001)
best = trial[int(np.argmax([extra_turning(a) for a in trial]))]
print(" thrown up and caught %.0f s later: turning is greatest for a = %.3f ; free fall gives g/2 = %.3f" % (T, best, g / 2))
print(" the gain over staying put is %.2e seconds" % (extra_turning(best) - extra_turning(0.0)))

print("\n== Result 54: light past the Sun, route of stationary travel time ==")


def bend(kappa, b):
    """Slowing fraction kappa * GM / (r c^2). Small-angle bending for a ray passing at distance b."""
    z = np.linspace(-2000 * b, 2000 * b, 4000001)
    return kappa * GM / c ** 2 * np.trapezoid(b / (b * b + z * z) ** 1.5, z)


def arcsec(rad):
    return math.degrees(rad) * 3600


print(" turning slowed near the mass, distance not stretched:  %.3f arcsec" % arcsec(bend(1, R_SUN)))
print(" distance stretched near the mass, turning not slowed:  %.3f arcsec" % arcsec(bend(1, R_SUN)))
print(" both, in equal measure:                                %.3f arcsec" % arcsec(bend(2, R_SUN)))
print(" observed at the Sun's edge:                            1.75 arcsec")

print("\n== Result 55: the same rule held fixed. Extra travel time ==")


def delay(kappa, r1, r2, b):
    return kappa * GM / c ** 3 * math.log((r1 + math.sqrt(r1 * r1 - b * b)) * (r2 + math.sqrt(r2 * r2 - b * b)) / (b * b))


d = delay(2, AU, 8.43 * AU, 1.6 * R_SUN)
print(" Earth to a craft at 8.43 AU, ray passing at 1.6 solar radii: one way %.0f microseconds, there and back %.0f" % (d * 1e6, 2 * d * 1e6))
print(" with turning slowed only (the half rule): there and back %.0f" % (2 * delay(1, AU, 8.43 * AU, 1.6 * R_SUN) * 1e6))

print("\n== The time quality alone, tested by clocks ==")
for h in (0.33, 22.5):
    print(" a clock raised %.2f m runs faster by a fraction %.2e" % (h, g * h / c ** 2))
print(" size of the effect at the Sun's edge, GM/(R c^2): %.2e" % (GM / (R_SUN * c * c)))
