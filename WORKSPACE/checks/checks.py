"""Numerical checks for the claims in RESULTS.md.

Run from anywhere:  python3 -I WORKSPACE/checks/checks.py
Standard library only. Output of the last run is in output.txt.
Each section names the result it supports.
"""
import cmath
import math
import random

random.seed(1)


def unit(deg):
    return cmath.exp(1j * math.radians(deg))


def odds(*angles_deg):
    """Odds at a spot for routes of size 1 with the given angles (add, then square)."""
    return abs(sum(unit(a) for a in angles_deg)) ** 2


def fringe(fn):
    """Fringe strength (max-min)/(max+min) of fn as route B's angle goes round."""
    v = [fn(unit(k)) for k in range(360)]
    return (max(v) - min(v)) / (max(v) + min(v))


print("== Result 6: order alone does not give adding ==")
comb = lambda x, y: x + y + x * y * (x + y)
print(" order ignored:      ", comb(2, 5) == comb(5, 2))
print(" nothing does nothing:", comb(3, 0) == 3)
print(" opposites cancel:   ", comb(3, -3) == 0)
print(" (1 with 1) with -1 =", comb(comb(1, 1), -1))
print(" 1 with (1 with -1) =", comb(1, comb(1, -1)))

print("\n== Result 8: the cubing device against the two halves of linearity ==")
cube = lambda x: x ** 3
print(" cube the total, bundle of 1 and 1:   ", cube(1 + 1))
print(" cube the total, one route carrying 2:", cube(2), " -> R15 holds")
print(" whole routes would add to:           ", cube(1) + cube(1), " -> R19 broken by cube-the-total")
print(" cube each route, then add:           ", cube(1) + cube(1), " -> R19 holds, R15 broken")

print("\n== Result 9: which power is conserved ==")
print(" linear rotation-like mixing, worst change in total of |w|^p:")
for p in (1, 1.5, 2, 3, 4):
    worst = 0.0
    for t in range(0, 91, 5):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        n = (abs(c) ** p + abs(s) ** p) ** (1 / p)
        c, s = c / n, s / n  # so each single alternative keeps total 1
        for v in ((1, 1), (1, -1), (1, 0.3)):
            w = (c * v[0] - s * v[1], s * v[0] + c * v[1])
            worst = max(worst, abs(sum(abs(q) ** p for q in w) - sum(abs(q) ** p for q in v)))
    print("   p =", p, " worst change", round(worst, 4))
print(" non-linear mixing (stretch, rotate, stretch back), worst change:")
for p in (1, 3, 4):
    st = lambda x: math.copysign(abs(x) ** (p / 2), x)
    un = lambda x: math.copysign(abs(x) ** (2 / p), x)
    worst = 0.0
    for t in range(0, 360, 7):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        for v in ((1, 1), (1, -1), (1, 0.3)):
            a, b = st(v[0]), st(v[1])
            w = (un(c * a - s * b), un(s * a + c * b))
            worst = max(worst, abs(sum(abs(q) ** p for q in w) - sum(abs(q) ** p for q in v)))
    print("   p =", p, " worst change", round(worst, 12))

print("\n== Result 10: pairs fix the triple ==")
print(" angles 0, 90, 180: pairs", round(odds(0, 90), 3), round(odds(90, 180), 3),
      round(odds(0, 180), 3), " all three", round(odds(0, 90, 180), 3))
worst = 0.0
for _ in range(100000):
    a, b, c = (random.uniform(0, 360) for _ in range(3))
    worst = max(worst, abs(odds(a, b, c) - (odds(a, b) + odds(b, c) + odds(a, c) - 3)))
print(" worst error of the rule over 100000 random angle sets:", worst)

print("\n== Result 11: two pairs limit the third (one angle only) ==")
worst = 0.0
for _ in range(100000):
    a, b, c = (random.uniform(0, 360) for _ in range(3))
    x, y, z = (math.cos(math.radians(t)) for t in (a - b, b - c, c - a))
    worst = max(worst, abs(x * x + y * y + z * z - 2 * x * y * z - 1))
print(" closure relation, worst error:", worst)
print(" angles 0, 90, 0  : AB", round(odds(0, 90), 3), " BC", round(odds(90, 0), 3), " AC", round(odds(0, 0), 3))
print(" angles 0, 90, 180: AB", round(odds(0, 90), 3), " BC", round(odds(90, 180), 3), " AC", round(odds(0, 180), 3))
# polarization counterexample: contributions are (horizontal, vertical) pairs
A, B, C = (1, 0), (0, 1), (1j, 0)
pair = lambda p, q: abs(p[0] + q[0]) ** 2 + abs(p[1] + q[1]) ** 2
print(" polarization counterexample: AB", pair(A, B), " BC", pair(B, C), " AC", round(pair(A, C), 3))

print("\n== Result 12: a faint record ==")
print(" likeness  fringe  fringe^2+telling^2")
for like in (1, 0.9, 0.6, 0.3, 0):
    rest = math.sqrt(1 - like * like)
    # joint weights at the spot: (marker like A's, marker different)
    f = fringe(lambda b: abs(1 + b * like) ** 2 + abs(b * rest) ** 2)
    telling = math.sqrt(1 - like * like)
    print("  ", like, "    ", round(f, 3), "  ", round(f * f + telling * telling, 3))

print("\n== Results 13, 16: what a marker event settles (perfect record) ==")
r = 1 / math.sqrt(2)
print(" no sorting:                              fringe", round(fringe(lambda b: 1 + abs(b) ** 2), 3))
print(" marker read blurred, pile 'plus':        fringe", round(fringe(lambda b: abs((1 + b) * r) ** 2), 3))
print(" marker read blurred, pile 'minus':       fringe", round(fringe(lambda b: abs((1 - b) * r) ** 2), 3))
print(" marker read route-telling, pile 'A':     fringe", round(fringe(lambda b: 1.0), 3))
print(" committed to the route, then read blurred: fringe",
      round(fringe(lambda b: (abs(1) ** 2 + abs(b) ** 2) / 2), 3))

print("\n== Result 18: faint records multiply ==")
print(" likeness per marker, markers, cancellation left")
for like, n in ((0.99, 1), (0.99, 10), (0.99, 100), (0.99, 1000), (0.999, 10000)):
    ln = like ** n
    # only the outcome 'every marker like A's' receives both routes; B's weight there is like**n
    f = fringe(lambda b: abs(1 + b * ln) ** 2 + (1 - ln * ln) * abs(b) ** 2)
    print("  ", like, n, round(f, 6))

print("\n== Result 19: erasing needs every marker ==")
both = lambda s1, s2: (lambda b: abs((1 + s1 * s2 * b) / 2) ** 2)
print(" two perfect markers, both read blurred, pile (+,+): fringe", round(fringe(both(1, 1)), 3))
print(" one read blurred, the other unread, pile (+):       fringe",
      round(fringe(lambda b: both(1, 1)(b) + both(1, -1)(b)), 3))
for like in (0.9, 0.5, 0.1):
    rest = math.sqrt(1 - like * like)
    f = fringe(lambda b: abs(1 + like * b) ** 2 / 2 + abs(rest * b) ** 2 / 2)
    print(" unread marker of likeness", like, "-> pile fringe", round(f, 3))

print("\n== Result 20: which alternatives survive another 'where' record ==")
print(" 'where' alternative, read again: same answer with chance 1.0")
# plus = (m_A + m_B)/sqrt2; after a where-record: r|A>|nA> + r|B>|nB>; chance of 'plus' again:
print(" blurred alternative, read again: same answer with chance", round(abs(r * r) ** 2 * 2, 3))

print("\n== Result 28: many separate carriers, each alone telling the alternatives apart ==")
# a|A, 0...0> + b|B, 1...1>. Blurred reading of every carrier, all signs '+': weight (a + b)/2^(N/2).
# Leaving one carrier unread sums over its two signs.
for n in (1, 5, 20, 120):
    all_read = fringe(lambda b: abs(1 + b) ** 2 / 2.0 ** n)
    one_left = fringe(lambda b: (abs(1 + b) ** 2 + abs(1 - b) ** 2) / 2.0 ** n)
    print(" carriers", n, " all recombined: fringe", round(all_read, 3), "  one left out:", round(one_left, 3))

print("\n== Result 36: location settled at a steady rate while two routes are held apart ==")
for k in (0.1, 1, 3, 10):
    print(" expected settlings during the flight: %4.1f -> cancellation left %.3f" % (k, math.exp(-k)))

print("\n== Result 38: settling 'it exists' when 'it exists' has no rival ==")
ra, rb = 1 / math.sqrt(2), cmath.exp(0.7j) / math.sqrt(2)
p_exists = abs(ra) ** 2 + abs(rb) ** 2
print(" odds of 'exists': %.3f ; odds at a spot before %.4f, after %.4f" % (
    p_exists, abs(ra + rb) ** 2, abs(ra + rb) ** 2 / p_exists))

print("\n== Result 40: 'has it changed yet?' settled N times during a change that would complete ==")
for n in (1, 4, 16, 64, 1000):
    print(" settled %4d times: chance it never changed = %.3f" % (n, math.cos(math.pi / (2 * n)) ** (2 * n)))
