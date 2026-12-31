"""Exchange 42. The energy of an interaction against the energy available for a
commitment. Object O: two connected places; agreeing pattern S (lower) and
opposing pattern A, energies -D/2 and +D/2. Responder R: a ladder of levels,
spacing 1, energy n. Units hbar = 1. Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
X2 = np.array([[0., 1], [1, 0]]); Z2 = np.diag([1., -1]); I2 = np.eye(2)

print("1. Object and a two-level responder in their lowest joint pattern, with an interaction between them.")
D, eps = 1.0, 3.0
HO = -(D/2)*X2; HR = np.diag([0., eps])
for lam in [0.0, 0.5, 2.0]:
    V = lam*np.kron(Z2, X2)                                # responder driven oppositely at the two places
    H = np.kron(HO, I2) + np.kron(I2, HR) + V
    E, W = np.linalg.eigh(H); G = W[:, 0]
    eV = G @ V @ G
    rises = []
    for j in range(2):
        Pj = np.kron(np.diag(np.eye(2)[j]), I2); v = Pj @ G; pj = v @ v; v = v/np.sqrt(pj)
        rises.append(v @ H @ v - E[0])
    print(f"   interaction strength {lam}: energy of the interaction {eV:+.3f}; energy available above the lowest: 0;"
          f" settling location raises the energy by {rises[0]:+.3f} or {rises[1]:+.3f}")

print()
print("2. A responder with stored energy: a ladder, and an interaction that conserves total energy exactly.")
N, m = 600, 4                                              # D = m level spacings
n = np.arange(N)
Tup = np.zeros((N, N)); Tup[n[m:], n[:-m]] = 1.0           # raise responder by m levels (takes energy D from the object)
Tdn = Tup.T
S, A = np.array([s, s]), np.array([s, -s])
PS, PA = np.outer(S, S), np.outer(A, A); sp, sm = np.outer(S, A), np.outer(A, S)   # sp: A -> S (object gives up D)
floor = np.diag((n < m)*1.0)
Q = np.eye(2*N) - np.kron(PS, floor)                       # 'energy is available': not (object lower AND responder within D of its floor)
base = np.kron(PS + PA, np.eye(N))
flip = np.kron(sp, Tup) + np.kron(sm, Tdn)                 # energy-conserving exchange
K = {1: 0.5*(base + flip) @ Q, 2: 0.5*(base - flip) @ Q}
K0 = np.kron(PS, floor)
Htot = np.kron(np.diag([0., 0.]), np.eye(N)) + np.kron(-(m/2)*PS + (m/2)*PA, np.eye(N)) + np.kron(I2, np.diag(n*1.0))
print("   total energy conserved by each outcome:", all(np.allclose(k @ Htot, Htot @ k) for k in (K[1], K[2], K0)))
tot = K[1].T @ K[1] + K[2].T @ K[2] + K0.T @ K0
core = np.kron(I2, np.diag(((n >= m) & (n < N - m))*1.0))
print("   the three outcomes exhaust the odds (away from the top of the ladder):", np.allclose(core @ tot @ core, core))

def resp(n0, sig):
    r = np.exp(-(n - n0)**2/(4*sig*sig)) if sig > 0 else (n == n0)*1.0
    return r/np.linalg.norm(r)
def report(obj, r):
    psi = np.kron(obj, r); out = {}
    p0 = float((K0 @ psi) @ (K0 @ psi))
    for j in (1, 2):
        v = K[j] @ psi; pj = float(v @ v)
        if pj < 1e-14: out[j] = (0.0, np.nan); continue
        M = v.reshape(2, N)/np.sqrt(pj); place = float(np.sum(M[j-1]**2))     # odds the object is at place j afterwards
        out[j] = (pj, place)
    return p0, out
print()
print("   Object in its lower pattern S. Responder: energy centred at n0, spread sig (cost of settling = 4 levels / 2).")
print("   responder                 opportunity unused   'found at 1'  'found at 2'   object really at the place found")
for name, n0, sig in [("at its floor", 0, 0), ("definite energy, n = 200", 200, 0), ("spread 2 about 200", 200, 2),
                      ("spread 8 about 200", 200, 8), ("spread 40 about 300", 300, 40), ("spread 2 about 3 (near floor)", 3, 2)]:
    p0, out = report(S, resp(n0, sig))
    print(f"   {name:28s} {p0:12.4f} {out[1][0]:14.4f} {out[2][0]:12.4f} {out[1][1]:20.4f}")
print()
print("   Object wholly at place 2. Odds of 'found at 1' (an empty place):")
p2 = np.array([0., 1.])
for name, n0, sig in [("definite energy, n = 200", 200, 0), ("spread 2 about 200", 200, 2), ("spread 8 about 200", 200, 8), ("spread 40 about 300", 300, 40)]:
    p0, out = report(p2, resp(n0, sig)); r = resp(n0, sig)
    print(f"   {name:28s} {out[1][0]:.5f}     (1 - likeness of the responder to itself shifted by the cost)/2 = {(1 - r @ Tup @ r)/2:.5f}")

print()
print("3. Energy accounts, responder spread 40 about 300, object in S:")
psi = np.kron(S, resp(300, 40)); e0 = psi @ Htot @ psi
for j in (1, 2):
    v = K[j] @ psi; v = v/np.linalg.norm(v); M = v.reshape(2, N)
    eo = float(np.trace(M.T @ (-(m/2)*PS + (m/2)*PA) @ M)); er = float(np.sum((M**2) @ n))
    print(f"   outcome {j}: total {v @ Htot @ v:.4f} (before {e0:.4f});  object {eo:+.4f} (before {-m/2:+.4f});  responder {er:.4f} (before {e0 + m/2:.4f})")

print()
print("4. An unsuccessful opportunity. Responder partly within the cost of its floor (spread 2 about 3), object in S:")
r = resp(3, 2); psi = np.kron(S, r); v = K0 @ psi; p0 = v @ v
print(f"   odds the opportunity goes unused {p0:.4f} = odds that the responder is within the cost of its floor {float(np.sum(r[:m]**2)):.4f}")
print(f"   afterwards the responder is within the cost of its floor with odds {float(np.sum((v.reshape(2, N)**2)[:, :m])/p0):.4f}; object still in S: {np.allclose(v.reshape(2, N)[0], v.reshape(2, N)[1])}")
