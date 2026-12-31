"""Exchange 47. Two distant patterns with an interaction that changes only
their relative turning. Each pattern has two steady alternatives (0 and 1) with
its own energies; the interaction adds turning according to whether the two
alternatives agree. hbar = 1. Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
Z = np.diag([1., -1]); X = np.array([[0., 1], [1, 0]]); I2 = np.eye(2)
eA, eB, k = 0.7, 1.1, 0.4
HA, HB = (eA/2)*np.kron(Z, I2), (eB/2)*np.kron(I2, Z)
V_turn = k*np.kron(Z, Z)                                # turning only
V_pass = k*np.kron(X, X)                                # for contrast: lets energy pass between them
REC = np.array([[s, s], [s, -s]])
def evolve(H, psi, t):
    E, W = np.linalg.eigh(H); return W @ (np.exp(-1j*E*t)*(W.conj().T @ psi))
def B_exit(psi, t):                                     # B's own turning undone, then its alternatives recombined
    M = psi.reshape(2, 2)*np.exp(1j*(eB/2)*t*np.array([1, -1]))[None, :]
    rB = M.T @ M.conj(); q = np.array([s, 1j*s])          # recombined after a quarter turn on one alternative
    return float(np.real(q.conj() @ rB.T @ q))
plus = np.array([s, s]); preps = {"alternative 0": np.array([1., 0]), "alternative 1": np.array([0., 1]), "both, alike": plus}
for name, V in [("turning-only interaction", V_turn), ("interaction that lets energy pass (for contrast)", V_pass)]:
    H = HA + HB + V
    print(name)
    print("   A prepared as        time    B's odds at a chosen exit   A's own energy   B's own energy   interaction energy")
    for pa_name, pa in preps.items():
        for t in [0.0, 1.0, 2.0]:
            psi = evolve(H, np.kron(pa, plus).astype(complex), t)
            ea = float(np.real(np.vdot(psi, HA @ psi))); eb = float(np.real(np.vdot(psi, HB @ psi))); ev = float(np.real(np.vdot(psi, V @ psi)))
            print(f"   {pa_name:16s} {t:6.1f} {B_exit(psi, t):22.4f} {ea:18.4f} {eb:16.4f} {ev:16.4f}")
    print(f"   each one's own energy kept exactly (commutes): A {np.allclose(H @ HA, HA @ H)}, B {np.allclose(H @ HB, HB @ H)}")
    print()
print("Turning-only: B's odds at that exit should be (1 - sin(2 k t))/2 with A on alternative 0, (1 + sin(2 k t))/2 with A on alternative 1, 1/2 with A on both:")
print("  ", [(round(float((1 - np.sin(2*k*t))/2), 4), round(float((1 + np.sin(2*k*t))/2), 4)) for t in (0, 1, 2)])
