"""Exchange 49. (1) Three places with identical turning rates and opposite
passage. (2) If every alternative's energy can be adjusted independently, a
continuous change cannot alter passage odds. (3) The frequency of commitment.
hbar = c = 1. Needs numpy."""
import numpy as np
from itertools import combinations
rng = np.random.default_rng(8)
def ring(phi):                                   # three places in a ring; going round once adds an angle phi
    h = np.zeros((3, 3), dtype=complex); a = -np.exp(1j*phi/3)
    for j in range(3): h[(j + 1) % 3, j] = a; h[j, (j + 1) % 3] = np.conj(a)
    return h
def odds(H, t, start=0):
    E, W = np.linalg.eigh(H); v = W @ (np.exp(-1j*E*t)*W.conj().T[:, start]); return np.abs(v)**2
def minors(H):
    n = len(H); return np.array([np.linalg.det(H[np.ix_(c, c)]).real for r in range(1, n + 1) for c in combinations(range(n), r)])

print("1. Three places in a ring. Going once round adds an angle +1.2 or -1.2 to a contribution.")
Hp, Hm = ring(1.2), ring(-1.2)
print("   rates of turning (energies):  +:", np.round(np.linalg.eigvalsh(Hp), 4), "  -:", np.round(np.linalg.eigvalsh(Hm), 4))
print("   started at place 1; odds of places (1, 2, 3):")
for t in [0.4, 0.8, 1.2]:
    print(f"   t = {t}:   +: {np.round(odds(Hp, t), 4)}    -: {np.round(odds(Hm, t), 4)}")
print("   Now let each place's energy be adjusted by its own fixed amount, (0.3, -0.5, 0.9):")
D = np.diag([0.3, -0.5, 0.9])
print("   energies:  +:", np.round(np.linalg.eigvalsh(Hp + D), 4), "  -:", np.round(np.linalg.eigvalsh(Hm + D), 4), "  (still identical)")

print()
print("2. Adjusting each alternative's energy separately: what it can and cannot detect. Four places, a random arrangement H.")
n = 4; A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); H = (A + A.conj().T)/2
ph = np.exp(1j*rng.uniform(0, 2*np.pi, n)); H_relabel = np.diag(ph) @ H @ np.diag(ph).conj()
Q = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]; H_mixed = Q @ H @ Q.conj().T
H_flip = H.T
D = np.diag(rng.normal(size=n))
print("   arrangement compared with H                      same energies   same energies after adjusting   same passage odds")
for name, K in [("each alternative's contribution turned by its own angle", H_relabel),
                ("alternatives mixed together (same energies)", H_mixed), ("every round trip reversed (the mirror arrangement)", H_flip)]:
    s0 = np.allclose(np.linalg.eigvalsh(K), np.linalg.eigvalsh(H)); s1 = np.allclose(np.linalg.eigvalsh(K + D), np.linalg.eigvalsh(H + D))
    po = all(np.allclose(odds(K, t, s), odds(H, t, s)) for t in (0.3, 1.1) for s in range(n))
    print(f"   {name:52s} {str(s0):15s} {str(s1):30s} {po}")
print("   So adjusting the energies exposes any mixing of alternatives. It cannot expose the mirror arrangement.")

print()
print("3. A continuous change from the ring with +1.2 to the ring with -1.2 must pass through other rings on the way:")
for phi in [1.2, 0.6, 0.0, -0.6, -1.2]:
    print(f"   angle {phi:+.1f}: energies with the adjustment (0.3, -0.5, 0.9): {np.round(np.linalg.eigvalsh(ring(phi) + np.diag([0.3, -0.5, 0.9])), 4)}")

print()
print("4. Frequency of commitment. A thing with a commitment rate of 1 per 1000 of its own turns when at rest (illustration).")
print("   speed   own turns in one unit of outside time   commitments per own turn if the rate is fixed in own time   if fixed in outside time")
for u in [0.0, 0.6, 0.9, 0.99]:
    gam = 1/np.sqrt(1 - u*u); own = 1/gam
    print(f"   {u:4.2f} {own:28.4f} {0.001:40.6f} {0.001*gam:38.6f}")
