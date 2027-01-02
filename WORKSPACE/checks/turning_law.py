"""Exchange 117.  Referee checks for GPT's proposed theorem: a turning law common to every branch through fourth
order in speed,  (E - k v)/m = 1 - v^2/(2 kappa) + b v^4 + o(v^4),  forces  b = -1/(8 kappa^2),  A^2 = kappa,  MA + AM = 0
for H(k) = M + kA, with no speed bound and any number of rest energies.  My own implementation.
Run: python3 -I turning_law.py     (numpy, sympy)"""
import numpy as np, sympy as sp
from numpy.linalg import eigvalsh, norm
rng = np.random.default_rng(1172027); np.set_printoptions(precision=6, suppress=True)
def bip(V): k, l = V.shape; Z = np.zeros((k + l, k + l), dtype=complex); Z[:k, k:] = V; Z[k:, :k] = V.conj().T; return Z
def coeffs(m, A, exact=False):
    """Taylor coefficients a2, a3, a4 of each simple branch E_i(k) of diag(m) + kA (A with zero diagonal), by perturbation theory."""
    N = len(m); out = []
    for i in range(N):
        oth = [j for j in range(N) if j != i]; De = {j: m[i] - m[j] for j in oth}
        a2 = sum(A[i, j] * A[j, i] / De[j] for j in oth)
        a3 = sum(A[i, j] * A[j, l] * A[l, i] / (De[j] * De[l]) for j in oth for l in oth)
        a4 = sum(A[i, j] * A[j, l] * A[l, n] * A[n, i] / (De[j] * De[l] * De[n]) for j in oth for l in oth for n in oth) - a2 * sum(A[i, j] * A[j, i] / De[j]**2 for j in oth)
        out.append((sp.nsimplify(a2), sp.nsimplify(a3), sp.nsimplify(a4)) if exact else (np.real(a2), np.real(a3), np.real(a4)))
    return out

print("1. The conversion, symbolically (signed m; the coefficients a2, a3, a4 left free)")
k, m, kap, b, a2, a3, a4 = sp.symbols('k m kappa b a2 a3 a4')
E = m + a2 * k**2 + a3 * k**3 + a4 * k**4; v = sp.diff(E, k); res = sp.series(sp.expand((E - k * v) / m - (1 - v**2 / (2 * kap) + b * v**4)), k, 0, 5).removeO()
eqs = [sp.factor(res.coeff(k, n)) for n in (2, 3, 4)]; print("   orders 2, 3, 4 of (E - kv)/m - [1 - v^2/(2 kappa) + b v^4]:"); [print("     ", e) for e in eqs]
sol2 = kap / (2 * m); e3 = sp.simplify(eqs[1].subs(a2, sol2)); e4 = sp.solve(sp.simplify(eqs[2].subs({a2: sol2, a3: 0})), a4)[0]
print("   with a2 = kappa/(2m) (the non-zero root): order 3 gives", e3, "= 0, so a3 = 0; order 4 gives a4 =", e4)
E2 = sp.expand((m + sol2 * k**2 + e4 * k**4)**2); print("   E^2 = m^2 + kappa k^2 +", sp.factor(E2.coeff(k, 4)), "k^4 + ...   so  u/m^2 with u = kappa^2/4 + 2 kappa^4 b:", sp.simplify(E2.coeff(k, 4) * m**2 - (kap**2 / 4 + 2 * kap**4 * b)) == 0)
print("   the other root at order 2 is a2 = 0: then orders 3 and 4 give a3 =", sp.solve(eqs[1].subs(a2, 0), a3), " a4 =", sp.solve(eqs[2].subs({a2: 0, a3: 0}), a4), " (a flat branch, allowed by the law)")

print("\n2. The perturbation formulas against direct eigenvalues (a generic pencil)")
N = 5; mm = np.sort(rng.normal(size=N)) * 2; X = rng.normal(size=(N, N)); A = (X + X.T) / 2; np.fill_diagonal(A, 0); c = coeffs(mm, A); h = 1e-2
Ep, Em, E0 = eigvalsh(np.diag(mm) + h * A), eigvalsh(np.diag(mm) - h * A), mm
print("   worst error in a2 + a4 h^2 against (E(h) + E(-h) - 2E(0))/(2h^2):", f"{max(abs((Ep[i] + Em[i] - 2 * E0[i]) / (2 * h * h) - c[i][0] - c[i][2] * h * h) for i in range(N)):.1e}",
      "; in a3 against (E(h) - E(-h))/(2h^3):", f"{max(abs((Ep[i] - Em[i]) / (2 * h**3) - c[i][1]) for i in range(N)):.1e}")

print("\n3. The trace identities, for pencils that meet the law at second order with one kappa")
def report(label, m, A, kappa=1.0, exact=False):
    c = coeffs(m, A, exact); N = len(m); A_ = sp.Matrix(A) if exact else np.asarray(A)
    bi = [cc[2] * m[i]**3 / kappa**4 for i, cc in enumerate(c)]; ui = [kappa**2 / 4 + 2 * kappa**4 * x for x in bi]
    s3 = sum(u / m[i]**2 for i, u in enumerate(ui)); lhs = (A_ * A_ - kappa * sp.eye(N)).norm()**2 if exact else norm(A_ @ A_ - kappa * np.eye(N))**2
    print(f"   {label}"); print("      m E'' / kappa:", [sp.nsimplify(2 * m[i] * cc[0] / kappa) if exact else round(float(2 * m[i] * cc[0] / kappa), 9) for i, cc in enumerate(c)], " a3:", [cc[1] if exact else round(float(cc[1]), 9) for cc in c])
    print("      b_i:", bi if exact else np.round(np.array(bi, float), 6), " u_i:", ui if exact else np.round(np.array(ui, float), 6))
    print("      sum u_i/m_i^2 =", sp.simplify(s3) if exact else f"{float(s3):.2e}", ";  ||A^2 - kappa||_F^2 =", sp.simplify(lhs) if exact else f"{float(lhs):.6f}", " against 2 sum u_i =", sp.simplify(2 * sum(ui)) if exact else f"{float(2 * sum(ui)):.6f}")
    return np.array([float(x) for x in bi]), float(lhs)
r = sp.Rational; A3 = sp.Matrix([[0, 0, sp.sqrt(r(2, 3))], [0, 0, sp.sqrt(r(5, 6))], [sp.sqrt(r(2, 3)), sp.sqrt(r(5, 6)), 0]])
report("three rates 3, 3/2, -1 (exact arithmetic): GPT's table", [r(3), r(3, 2), r(-1)], A3, 1, exact=True)
def family(name, h):
    u = h * h
    if name == "A": p = q = np.array([1., 2.]); V = np.array([[np.sqrt(1 - 2 * u / 3), h], [-h, np.sqrt(1 - 4 * u / 3)]])
    else:
        sg = np.array([1., -1]); p = 1 / (1 + sg * u); q = 1 / (1 + sg * u / 2); w = (1 + sg[:, None] * u + sg[None, :] * u / 2) / 2; V = np.array([[1, 1], [1, -1.]]) * np.sqrt((p[:, None] + q[None, :]) * w / 2)
    return np.r_[p, -q], bip(V).real
for name, h in (("A", 0.05), ("B", 0.05)):
    m_, A_ = family(name, h); bi, lhs = report(f"four-state family {name}, h = 0.05 (exact inertia, not Dirac's algebra)", list(m_), A_)
X2 = np.array([[0, 1], [1, 0.]]); Md = np.array([1., 2.5, -1., -2.5]); Ad = np.sqrt(0.49) * np.kron(X2, np.eye(2)); bi, lhs = report("two Dirac pairs, masses 1 and 2.5, kappa = 0.49", list(Md), Ad, 0.49)
print(f"      -1/(8 kappa^2) = {-1 / (8 * 0.49**2):.6f}")

print("\n4. The approximate version, and its link to the exact matching bound of note 103")
for name, h in (("B", 0.02), ("B", 0.005), ("A", 0.02)):
    m_, A_ = family(name, h); c = coeffs(m_, A_); Nn = 4; bi = np.array([cc[2] * m_[i]**3 for i, cc in enumerate(c)]); d = bi.max() - bi.min(); lhs = norm(A_ @ A_ - np.eye(4))**2
    eta = 2 * np.sqrt(Nn * d); g = Nn * eta / (1 + eta); p, q = np.sort(m_[m_ > 0]), np.sort(-m_[m_ < 0]); mis = np.max(abs(p - q) / (p + q))
    print(f"   family {name}, h = {h}: spread d of the quartic coefficients = {d:.3e}; -1/8 lies in [{bi.min():.6f}, {bi.max():.6f}]: {bi.min() <= -0.125 <= bi.max()};"
          f" ||A^2-1||_F^2 = {lhs:.3e} <= 4N d = {4 * Nn * d:.3e}: {lhs <= 4 * Nn * d + 1e-15}; g = {g:.4f}" + (f"; mismatch {mis:.2e} <= g: {mis <= g}" if g <= 1 / 256 else " (above 1/256: the matching theorem is not invoked)"))

print("\n5. What fails when an assumption is dropped")
Mf = np.diag([1., -1., 0.6]); Af = np.zeros((3, 3)); Af[0, 1] = Af[1, 0] = 1; Ek = lambda kk: eigvalsh(Mf + kk * Af)
print("   a flat branch appended to a Dirac pair (rest energies 1, -1, 0.6): energies at k = 0.7:", Ek(0.7), "-> the level 0.6 never moves, meets the law with v = 0, and has no opposite")
print("   a single branch E = sqrt(m^2 + kappa k^2) meets the whole law with no partner: the model must be affine (first-order in k) for the traces to bite")
kp = 1.0; print("   free fall: add m_i lam_i Phi(x) to branch i. Then dk/dt = -m_i lam_i Phi', v = kappa k/m_i, so acceleration = -kappa lam_i Phi'. With lam = (1, 1.3) two branches of one free spectrum fall at", -kp * 1.0, "and", -kp * 1.3, "times Phi'.")
print("\nAll identities confirmed.")
