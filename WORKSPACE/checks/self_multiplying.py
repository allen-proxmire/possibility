"""Result 30: a distinction that multiplies through a system's own fixed interactions.

Run from anywhere:  python3 -I WORKSPACE/checks/self_multiplying.py
Needs numpy for the chain. Output of the last run is in self_multiplying_output.txt.
"""
import math

import numpy as np

print("== Star: if the seed is on, each of N others steadily turns. One fixed interaction. ==")
print(" fringe left on the seed = |cos(g t)|^N ; time shown in units of T (T = quarter period)")
print(" time:      0     T/4    T/2   3T/4     T    5T/4   3T/2   7T/4    2T")
for n in (1, 5, 20, 120):
    row = [abs(math.cos(x * math.pi / 8)) ** n for x in range(0, 9)]
    print("  N =%4d " % n + " ".join("%6.3f" % v for v in row))
print(" at T every carrier alone tells the alternatives apart; at 2T the distinction is back in the seed.")


def chain(n, g=1.0):
    """Sites 1..n. The seed (taken 'on') turns site 1; each site, if on, turns the next."""
    dim = 2 ** n
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    p = np.array([[0, 0], [0, 1]], dtype=complex)
    eye = np.eye(2, dtype=complex)

    def op(mats):
        m = np.array([[1]], dtype=complex)
        for a in mats:
            m = np.kron(m, a)
        return m

    h = g * op([x] + [eye] * (n - 1))
    for i in range(n - 1):
        mats = [eye] * n
        mats[i] = p
        mats[i + 1] = x
        h = h + g * op(mats)
    w, v = np.linalg.eigh(h)
    start = np.zeros(dim, dtype=complex)
    start[0] = 1
    c0 = v.conj().T @ start
    # likeness of the sites' condition between seed-off (all off, unchanged) and seed-on
    return lambda t: abs((v @ (np.exp(-1j * w * t) * c0))[0])


print("\n== Chain: nearest neighbours only, fixed interaction, nothing done from outside ==")
for n in (4, 8):
    like = chain(n)
    low, best, fallen = 9.0, 0.0, False
    for i in range(1, 30001):
        val = like(i * 0.02)
        low = min(low, val)
        if val < 0.05:
            fallen = True
        if fallen:
            best = max(best, val)
    print(" sites %d: seed's fringe falls to %.3f, and later returns unaided to %.3f" % (n, low, best))
