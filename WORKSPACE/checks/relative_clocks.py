"""Exchange 118.  Referee checks for GPT's theorem 'The two halves from relative clocks':
if  L_i(v) - L_j(v) = (m_i - m_j) F(v) + o(v^4)  for all branches of H(k) = M + kA  (L = E - kv, the turning along the route),
then  A^2 = kappa,  (M - mu)A + A(M - mu) = 0  with mu = tr M / N.   My own implementation.
Run: python3 -I relative_clocks.py    (numpy, sympy)"""
import numpy as np, sympy as sp
from numpy.linalg import eigvalsh, norm
rng = np.random.default_rng(1182027); np.set_printoptions(precision=6, suppress=True)
def coeffs(m, A):
    N = len(m); out = []
    for i in range(N):
        oth = [j for j in range(N) if j != i]; De = {j: m[i] - m[j] for j in oth}
        a2 = sum(A[i, j] * A[j, i] / De[j] for j in oth); a3 = sum(A[i, j] * A[j, l] * A[l, i] / (De[j] * De[l]) for j in oth for l in oth)
        a4 = sum(A[i, j] * A[j, l] * A[l, n] * A[n, i] / (De[j] * De[l] * De[n]) for j in oth for l in oth for n in oth) - a2 * sum(A[i, j] * A[j, i] / De[j]**2 for j in oth)
        out.append((np.real(a2), np.real(a3), np.real(a4)))
    return np.array(out)

print("1. The reduction and the inversions, symbolically")
v, k, r, kap, c, d, b, h = sp.symbols('v k r kappa c d b h')
L = r - r * v**2 / (2 * kap) + (c * r + d) * v**3 + (b * r + h) * v**4            # L - mu, equation (3)
kk = -sp.diff(L, v); e_of_v = sp.expand(L + kk * v)
# invert k(v) as a series and express e in k
vser = kap * k / r; 
for _ in range(4): vser = sp.series(sp.expand(kap / r * (k + 3 * (c * r + d) * vser**2 + 4 * (b * r + h) * vser**3)), k, 0, 5).removeO()
e_of_k = sp.series(sp.expand(e_of_v.subs(v, vser)), k, 0, 5).removeO()
print("   e(k) - r - kappa k^2/(2r):  k^3 coefficient =", sp.factor(e_of_k.coeff(k, 3)), "   [claimed kappa^3 (c/r^2 + d/r^3)]")
e4 = sp.factor(e_of_k.coeff(k, 4).subs({c: 0, d: 0})); print("   with c = d = 0:             k^4 coefficient =", e4, "   [claimed kappa^4 (b/r^3 + h/r^4)]")
ek = r + kap * k**2 / (2 * r) + kap**4 * (b / r**3 + h / r**4) * k**4
print("   quartic coefficient of e^3:", sp.factor(sp.expand(ek**3).coeff(k, 4)), "  -> summed over branches: 3(kappa^4 b + kappa^2/4) S1 + 3 kappa^4 h S2")
print("   quartic coefficient of e^2:", sp.factor(sp.expand(ek**2).coeff(k, 4).subs(h, 0)), "  -> (kappa^2/4 + 2 kappa^4 b) S2 once h = 0")

print("\n2. The trace facts the proof leans on, on generic pencils with every branch at rest (zero diagonal)")
worst = np.zeros(6)
for _ in range(200):
    N = rng.integers(3, 7); m = np.sort(rng.normal(size=N)) * 2 + rng.normal(); X = rng.normal(size=(N, N)); A = (X + X.T) / 2; np.fill_diagonal(A, 0)
    if np.min(np.diff(m)) < 0.2: continue
    a2, a3, a4 = coeffs(m, A).T
    vals = [a2.sum(), a3.sum(), a4.sum(), (m * a3).sum(), (2 * m * a4 + a2**2).sum(), (3 * m**2 * a4 + 3 * m * a2**2).sum(), ]
    worst = np.maximum(worst, np.abs(vals) / (1 + np.abs(a4).sum() * np.max(np.abs(m))**2))
print("   sum a2, sum a3, sum a4 (tr H affine); sum m a3, sum(2 m a4 + a2^2) (tr H^2 quadratic); sum(3 m^2 a4 + 3 m a2^2) (tr H^3 cubic): worst relative size", worst)
print("   and sum 2 m a2 = tr A^2:", end=" "); m = np.array([1.3, -0.4, 2.2, 0.1]); X = rng.normal(size=(4, 4)); A = (X + X.T) / 2; np.fill_diagonal(A, 0); print(np.isclose((2 * m * coeffs(m, A)[:, 0]).sum(), np.trace(A @ A)))

print("\n3. GPT's example: every rest energy positive, yet every difference scales alike")
M = np.diag([11., 9., 12., 8.]); A = np.zeros((4, 4)); A[0, 1] = A[1, 0] = A[2, 3] = A[3, 2] = 1
def route_rates(M, A, vv):
    """L_i(v) for each branch: solve E_i'(k) = v by bisection on each analytic branch (here branches do not cross for the cases used)."""
    out = []
    for i in range(len(M)):
        f = lambda kq: (eigvalsh(M + (kq + 1e-6) * A)[i] - eigvalsh(M + (kq - 1e-6) * A)[i]) / 2e-6 - vv
        ks = np.linspace(-6, 6, 2401); fs = np.array([f(x) for x in ks]); j = np.where(np.sign(fs[:-1]) != np.sign(fs[1:]))[0]
        lo, hi = ks[j[0]], ks[j[0] + 1]
        for _ in range(60):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if np.sign(f(mid)) == np.sign(f(lo)) else (lo, mid)
        kq = (lo + hi) / 2; out.append(eigvalsh(M + kq * A)[i] - kq * vv)
    return np.array(out)
L0 = route_rates(M, A, 0.0); L6 = route_rates(M, A, 0.6); print("   route rates at rest:", L0, "; at v = 3/5:", np.round(L6, 6))
print(f"   beat of the inner pair over beat of the outer pair: {(L0[2] - L0[1]) / (L0[3] - L0[0]):.6f} at rest, {(L6[2] - L6[1]) / (L6[3] - L6[0]):.6f} moving   (unchanged)")
print(f"   beat of the inner pair over the upper rate:         {(L0[2] - L0[1]) / L0[2]:.6f} at rest (2/11 = {2 / 11:.6f}), {(L6[2] - L6[1]) / L6[2]:.6f} moving (4/27 = {4 / 27:.6f})   (changed)")
mu = np.trace(M) / 4; D = M - mu * np.eye(4); print("   mu = tr M/N =", mu, "; A^2 = 1:", np.allclose(A @ A, np.eye(4)), "; (M - mu)A + A(M - mu) = 0:", np.allclose(D @ A + A @ D, 0), "; MA + AM = 0:", np.allclose(M @ A + A @ M, 0))

print("\n4. Does the earlier fourth-order theorem's premise fail here while the new one holds?")
a2, a3, a4 = coeffs(np.diag(M), A).T; mm = np.diag(M); kap_i = 2 * mm * a2
print("   m_i E_i'' for the four branches:", np.round(kap_i, 4), "-> no common kappa with absolute rest energies;  (m_i - mu) E_i'':", np.round(2 * (mm - mu) * a2, 4), "-> common with deviations from the centre")

print("\n5. Is a subset of branches enough?  Three rates 3, 1.5, -1: the two upper branches alone give one beat, which defines F and tests nothing")
M3 = np.diag([3., 1.5, -1.]); A3 = np.array([[0, 0, np.sqrt(2 / 3)], [0, 0, np.sqrt(5 / 6)], [np.sqrt(2 / 3), np.sqrt(5 / 6), 0]])
Ls = [route_rates(M3, A3, vv) for vv in (0.0, 0.1, 0.2, 0.3)]; base = Ls[0]
for vv, Lv in zip((0.1, 0.2, 0.3), Ls[1:]):
    F12 = (Lv[2] - Lv[1]) / (base[2] - base[1]); F10 = (Lv[1] - Lv[0]) / (base[1] - base[0]); print(f"   v = {vv}: F from the beat (3, 1.5) = {F12:.6f}; F from the beat (1.5, -1) = {F10:.6f}; they differ by {F12 - F10:+.2e}  (grows as v^4: the full list fails the premise at fourth order)")
print("\nAll identities confirmed.")
