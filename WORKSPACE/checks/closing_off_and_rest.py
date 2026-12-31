"""Exchange 50. (1) Closing off alternatives: the shorter proof, and whether
closing off follows from what is on trial. (2) Can a preferred state of motion
arise from the relationships themselves?  hbar = c = 1. Needs numpy."""
import numpy as np
from itertools import combinations
rng = np.random.default_rng(12)
def ring(phi):
    h = np.zeros((3, 3), dtype=complex); a = -np.exp(1j*phi/3)
    for j in range(3): h[(j + 1) % 3, j] = a; h[j, (j + 1) % 3] = np.conj(a)
    return h + np.diag([0.2, -0.1, 0.4])
def sub_spectra(H):
    n = len(H); out = []
    for r in range(1, n + 1):
        for cset in combinations(range(n), r): out.extend(np.linalg.eigvalsh(H[np.ix_(cset, cset)]))
    return np.array(out)

print("1. Closing off alternatives and reading the survivors' rates of turning (no adjustable energies).")
n = 4; A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); H = (A + A.conj().T)/2
ph = np.exp(1j*rng.uniform(0, 2*np.pi, n)); Hg = np.diag(ph) @ H @ np.diag(ph).conj()
Q = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]; Hm = Q @ H @ Q.conj().T
print("   compared with a random four-place arrangement:      same rates for every way of closing off")
for name, K in [("each alternative turned by its own angle", Hg), ("alternatives mixed (same rates with all open)", Hm), ("the mirror arrangement", H.T)]:
    print(f"   {name:50s} {np.allclose(sub_spectra(K), sub_spectra(H))}")
print("   three-place ring, +1.2 against -1.2:                 ", np.allclose(sub_spectra(ring(1.2)), sub_spectra(ring(-1.2))))
print("   ring +1.2 against ring +0.6 (on the way to the mirror):", np.allclose(sub_spectra(ring(1.2)), sub_spectra(ring(0.6))))

print()
print("2. Does closing off leave the survivors as they were? Survivors: places 1 and 2 of the ring (+1.2). Place 3 closed off.")
Hr = ring(1.2); S = [0, 1]; PS = np.diag([1., 1, 0]).astype(complex); target = Hr[np.ix_(S, S)]
def U(Hm, t):
    E, W = np.linalg.eigh(Hm); return W @ np.diag(np.exp(-1j*E*t)) @ W.conj().T
t = 2.0; Utarget = U(target, t)
print("   (a) by a wall: a large energy L on the closed place. Survivors' rates, and how far their evolution is from 'unchanged':")
print("       unchanged survivors would have rates", np.round(np.linalg.eigvalsh(target), 5))
for L in [10, 100, 1000, 10000]:
    Hw = Hr + L*np.diag([0, 0, 1.0]); E = np.linalg.eigvalsh(Hw)[:2]
    print(f"       L = {L:6d}: rates {np.round(E, 5)}")
print("   (b) by repeated ideal commitments to 'among the survivors or not', each keeping the survivors as they are:")
for steps in [4, 16, 64, 256, 1024]:
    step = PS @ U(Hr, t/steps) @ PS; tot = np.linalg.matrix_power(step, steps)[np.ix_(S, S)]
    surv = float(np.linalg.norm(tot @ np.array([1, 0]))**2)
    print(f"       {steps:5d} commitments in time {t}: odds of still being among the survivors {surv:.4f};  distance from unchanged-survivor evolution {np.linalg.norm(tot - Utarget):.4f}")

print()
print("3. A web of relationships with a grain: a row of places one unit apart, pattern with rest rate m = 0.1.")
print("   Energy E(k) = sqrt(m^2 + 4 sin^2(k/2)); the budget would give sqrt(m^2 + k^2).  k = turns per unit distance (momentum).")
m = 0.1
print("       k      E on the web   E by the budget   E^2 - k^2 (budget: 0.0100)   speed on the web   speed by the budget")
for k in [0.01, 0.1, 0.5, 1.0, 2.0, 3.0]:
    E = np.sqrt(m*m + 4*np.sin(k/2)**2); Eb = np.sqrt(m*m + k*k)
    print(f"   {k:6.2f} {E:13.5f} {Eb:15.5f} {E*E - k*k:20.5f} {np.sin(k)/E:21.5f} {k/Eb:18.5f}")
