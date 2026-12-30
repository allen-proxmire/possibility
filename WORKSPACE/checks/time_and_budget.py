"""Results 41-45: three kinds of conservation, change inside an unchanging pattern, the budget rule.

Run from anywhere:  python3 -I WORKSPACE/checks/time_and_budget.py
Needs numpy. Output of the last run is in time_and_budget_output.txt.
"""
import math
from decimal import Decimal, getcontext

import numpy as np

rng = np.random.default_rng(3)


def pattern(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)


def likeness(a, b):
    return abs(np.vdot(a, b))


print("== Result 41: three different things ==")
n = 5
a, b = pattern(n), pattern(n)
u, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
print(" gradual linear mixing that conserves EVERY pattern's total:")
print("   total %.3f -> %.3f ; likeness of two patterns %.3f -> %.3f" % (
    np.linalg.norm(a) ** 2, np.linalg.norm(u @ a) ** 2, likeness(a, b), likeness(u @ a, u @ b)))
worst = 0.0
for _ in range(2000):
    w, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    x, y = pattern(n), pattern(n)
    worst = max(worst, abs(likeness(w @ x, w @ y) - likeness(x, y)))
print("   2000 such mixings: largest change in any likeness %.1e" % worst)
d = np.diag([2, 0.5, 1, 1, 1]).astype(complex)
one = np.array([0, 0, 1, 0, 0], dtype=complex)
print(" a mixing that conserves ONE pattern's total only: that total 1.00 -> %.2f ; another's 1.00 -> %.2f" % (
    np.linalg.norm(d @ one) ** 2, np.linalg.norm(d @ a) ** 2))
p = np.zeros((n, n))
p[0, 0] = 1
ca, cb = p @ a, p @ b
ca, cb = ca / np.linalg.norm(ca), cb / np.linalg.norm(cb)
print(" a commitment to one alternative: totals %.2f and %.2f ; likeness %.3f -> %.3f (two patterns have become one)" % (
    np.linalg.norm(ca) ** 2, np.linalg.norm(cb) ** 2, likeness(a, b), likeness(ca, cb)))
whole = np.exp(0.3j) * np.eye(n)
unequal = np.diag(np.exp(1j * np.array([0.3, 1.1, 2.0, 0.1, 0.7])))
reading = pattern(n)
print(" odds of some later reading: at first %.3f ; after the whole pattern turns together %.3f ; after unequal turning %.3f" % (
    likeness(reading, a) ** 2, likeness(reading, whole @ a) ** 2, likeness(reading, unequal @ a) ** 2))

print("\n== Result 43: change inside a pattern that does not change ==")
ticks = 8
step = np.diag([1, np.exp(2j * math.pi / ticks)])          # one step of the electron's two conditions
start = np.array([1, 1], dtype=complex) / math.sqrt(2)
joint = np.array([np.linalg.matrix_power(step, t) @ start for t in range(ticks)]) / math.sqrt(ticks)
stepped = np.zeros_like(joint)
for t in range(ticks):
    stepped[(t + 1) % ticks] = step @ joint[t]             # clock advances one tick AND electron takes one step
print(" likeness of the whole pattern with itself after one joint step: %.6f" % likeness(joint.ravel(), stepped.ravel()))
print(" odds the electron is found as it started, given the clock reads t:")
print("   " + "  ".join("t=%d: %.2f" % (t, likeness(start, joint[t]) ** 2 * ticks) for t in range(ticks)))

print("\n== Results 44-45: budget rule. turning along a route = (m c^2/hbar) * sqrt(dt^2 - dx^2/c^2) ==")
print(" a moving clock's turning per laboratory second, relative to one at rest:")
for beta in (0.1, 0.6, 0.99, 1.0):
    print("   speed %.2f c: %.4f" % (beta, math.sqrt(1 - beta * beta)))
getcontext().prec = 60
c = Decimal(299792458)
h = Decimal("6.62607015e-34")
hbar = h / (2 * Decimal(math.pi))
m_e = Decimal("9.1093837015e-31")
e = Decimal("1.602176634e-19")


def turning(m, t, x):
    return m * c * c / hbar * (t * t - x * x / (c * c)).sqrt()


energy = 54 * e
v = (2 * energy / m_e).sqrt()
t = Decimal("1e-9")
x = v * t
dx = Decimal("1e-12")
per_metre = abs(turning(m_e, t, x + dx) - turning(m_e, t, x - dx)) / (2 * dx)
wavelength = 2 * Decimal(math.pi) / per_metre
print(" electron given 54 volts: speed %.3e m/s" % float(v))
print("   wavelength from the rule (turning compared across neighbouring routes): %.3f angstrom" % float(wavelength * Decimal("1e10")))
print("   Davisson and Germer: crystal spacing 2.15 angstrom, peak at 50 degrees -> %.3f angstrom" % (2.15 * math.sin(math.radians(50))))
print(" light, mass zero: turning along its own route is 0 whatever the route.")
