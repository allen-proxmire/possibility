"""Independent referee checks for the audit of PAPERS/inertia_and_opposites.md and PAPERS/the_two_halves.md
and of GPT's review of them (2 January 2027).  Written without using GPT's script.  Units c = hbar = 1.
Numerical checks illustrate the line-by-line verification recorded in the note; they do not replace it.
Run: python3 -I audit_inertia_papers.py      (needs numpy and scipy)"""
import itertools, numpy as np
from numpy.linalg import eigvalsh, eigh, norm
from scipy.optimize import linprog
rng = np.random.default_rng(20270102); np.set_printoptions(precision=5, suppress=True); TOL = 1e-8
def herm(n, c=True): X = rng.normal(size=(n, n)) + (1j * rng.normal(size=(n, n)) if c else 0); return (X + X.conj().T) / 2
def bip(V): k, l = V.shape; Z = np.zeros((k + l, k + l), dtype=complex); Z[:k, k:] = V; Z[k:, :k] = V.conj().T; return Z
def groups(m, A):
    """Group equal signed levels (M diagonal). Returns distinct values, multiplicities d, T_ij = ||P_i A P_j||_F^2,
    D_i = 2 m_i sum_{j != i} T_ij/(m_i - m_j), r_i = tr(P_i A^2)."""
    m = np.asarray(m, float); vals = np.unique(m); G = (vals[:, None] == m[None, :]).astype(float); d = G.sum(1)
    T = G @ (abs(A)**2) @ G.T; dm = vals[:, None] - vals[None, :]; np.fill_diagonal(dm, 1.0); Toff = T - np.diag(np.diag(T))
    return vals, d, T, 2 * vals * (Toff / dm).sum(1), T.sum(1)
def mismatch(m):
    m = np.asarray(m, float); p, q = np.sort(m[m > 0]), np.sort(-m[m < 0])
    return np.max(abs(p - q) / (p + q)) if len(p) == len(q) else np.inf
X2 = np.array([[0, 1], [1, 0.]]); Y2 = np.array([[0, -1j], [1j, 0]]); Z2 = np.diag([1., -1]); I2 = np.eye(2)
def dirac(masses):
    M = np.kron(np.diag(masses), np.kron(Z2, I2)); n = len(masses)
    return M, [np.kron(np.eye(n), np.kron(X2, s)) for s in (X2, Y2, Z2)]

print("PART 1-2.  THE EXACT THEOREM")
# (a) deficit identity, all non-commuting terms, by exact polynomial fitting of F(t) = tr[L H^2 - H^4/2], H = M + tA
worst = 0
for n in (2, 3, 5, 8):
    for case in range(60):
        M, A = herm(n), herm(n)
        if case % 3 == 1: M = np.diag(np.repeat(rng.normal(size=(n + 1) // 2), 2)[:n]).astype(complex)          # repeated levels
        if case % 3 == 2: M[:, 0] = 0; M[0, :] = 0                                                               # a zero level
        L = norm(M, 2)**2 + 0.7; ts = np.linspace(-1, 1, 7)
        F = [np.sum(L * eigvalsh(M + t * A)**2 - eigvalsh(M + t * A)**4 / 2) for t in ts]
        c2 = np.polyfit(ts, F, 4)[2]; W = L * np.eye(n) - M @ M; C = M @ A + A @ M
        worst = max(worst, abs(np.trace(W).real - c2 - (np.trace(W @ (np.eye(n) - A @ A)).real + norm(C)**2 / 2)))
print(f"  deficit identity  tr W - [t^2]F = tr[W(1-A^2)] + |MA+AM|_F^2/2 : worst error over 240 random cases {worst:.1e}")
# (b) equality <=> algebra
M, a3 = dirac([1., 1., 4.]); nvec = rng.normal(size=3); nvec /= norm(nvec); A = sum(u * v for u, v in zip(nvec, a3)); n = len(M)
def deficit(M, A): L = norm(M, 2)**2 + 1; W = L * np.eye(len(M)) - M @ M; return np.trace(W @ (np.eye(len(M)) - A @ A)).real + norm(M @ A + A @ M)**2 / 2
print(f"  Dirac stack (masses 1,1,4; random direction): deficit {deficit(M, A):.1e}; with A perturbed by 1e-3 and renormalised to norm 1: "
      f"{deficit(M, (lambda B: B / norm(B, 2))(A + 1e-3 * herm(n))):.2e} (> 0)")
Mz = np.diag([1., -1, 0, 0]); Az = np.zeros((4, 4)); Az[0, 1] = Az[1, 0] = 1; Az[2, 3] = Az[3, 2] = 1
print(f"  with zero levels (M = diag(1,-1,0,0)): deficit {deficit(Mz, Az):.1e}; A^2 = 1: {np.allclose(Az @ Az, np.eye(4))}; A maps the zero space to itself: {np.allclose(Az[2:, :2], 0)}")
# (c) the papers' own argument: weights m and m^3 on (*)
m = np.diag(M).real; vals, d, T, D, r = groups(m, A)
print(f"  papers' (*): D_i = d_i on the Dirac stack: {np.allclose(D, d)} ; sum_i D_i = tr A^2 = N: {np.isclose(D.sum(), n)} ; "
      f"sum_(i<j) T_ij (m_i+m_j)^2 = {sum(T[i, j] * (vals[i] + vals[j])**2 for i in range(len(vals)) for j in range(i)):.1e}")
# (d) half weights and the squared law; four-fold blocks
errs = []
for t in (-6., .7, 5.):
    E, V = eigh(M + t * A); pos = m > 0; errs.append(np.max(abs(np.sum(abs(V[pos])**2, 0) - (1 + abs(np.sqrt(np.maximum(E**2 - t * t, 0))) / E) / 2)))
    errs.append(np.max(abs(np.sort(E**2) - np.sort(m**2 + t * t))))
print(f"  weights of the two rest halves (1 +- |m|/E)/2 and E^2 = m^2 + t^2 at t = -6, 0.7, 5: worst error {max(errs):.1e}")
acomm = max(norm(a3[i] @ a3[j] + a3[j] @ a3[i] - 2 * (i == j) * np.eye(n)) for i in range(3) for j in range(3))
print(f"  three directions: A_iA_j + A_jA_i = 2 delta_ij to {acomm:.1e}; block of |m| = 1 has dimension {int(np.sum(abs(m) == 1))} (a multiple of 4)")
# (e) smallest-magnitude step, one-sided and group-mean only
i0 = np.argmin(abs(vals)); fac = 2 * vals[i0] / (vals[i0] - np.delete(vals, i0))
print(f"  smallest-magnitude group: factors 2m_i/(m_i-m_j) = {fac} (all <= 1, equal to 1 only at the opposite)")
# (f) two groups, no speed bound
x = 0.37; V = rng.normal(size=(2, 2)); Q, _ = np.linalg.qr(V); kap = 0.6
print("  two groups only, inertia in proportion kappa = 0.6, no speed bound: opposite energies with ||A||^2 =", round(norm(bip(np.sqrt(kap) * Q), 2)**2, 6),
      "; D/d =", groups([1, 1, -1, -1], bip(np.sqrt(kap) * Q))[3] / 2)

print("\nPART 3.  THE STABILITY THEOREM  |p_j - q_j|/(p_j + q_j) <= 5g,  g <= 1/256")
def check_chain(m, A, label):
    """Verify every inequality of the proof on one instance. Returns g and mismatch."""
    m = np.asarray(m, float); N = len(m); lam = norm(A, 2); a = A / max(1.0, lam); I = np.eye(N)
    vals, d, T, D, r = groups(m, a); assert np.allclose(np.diag(T), 0, atol=1e-12), "zero linear splitting required"
    g = np.maximum(d - D, 0).sum(); Mm = np.diag(m); C = Mm @ a + a @ Mm; ok = []
    ok.append(np.isclose(D.sum(), np.trace(a @ a).real)); ok.append(-TOL <= np.trace(I - a @ a).real <= g + TOL)
    ok.append(norm(C)**2 <= 2 * g * np.max(abs(m))**2 + TOL)                                            # (2)
    for pcut in np.unique(abs(vals)):                                                                    # cut identity (4), signs of crossing factors
        S = abs(vals) <= pcut; fac = (vals[None, ~S] + vals[S, None]) / (vals[None, ~S] - vals[S, None])
        cut = np.sum(T[np.ix_(S, ~S)] * fac); ok += [np.all(fac > 0), np.isclose(cut, np.sum((r - D)[S])), -TOL <= cut <= g + TOL]
    for u in (1e-3 * np.min(abs(m)), np.median(abs(m)), 10 * np.max(abs(m))):                            # (5)
        q = np.sqrt(m * m + u * u); ok.append(norm(u * C / q[:, None] / q[None, :])**2 <= 2 * g + TOL)
    if g <= 1 / 256:
        for s in np.r_[-np.logspace(-4, 4, 9) * np.median(abs(m)), np.logspace(-4, 4, 9) * np.median(abs(m))]:   # step 1
            Hs = Mm + s * a; ok.append(eigvalsh(Hs @ Hs - (1 - np.sqrt(2 * g) - g) * (Mm @ Mm + s * s * I))[0] > -TOL * (s * s + np.max(m * m)))
            ok.append(np.sum(eigvalsh(Hs) > 0) == np.sum(m > 0))
        ok.append(np.sum(m > 0) == np.sum(m < 0))
        pos, neg = np.sort(m[m > 0]), np.sort(-m[m < 0])
        for pcut in np.unique(abs(m)):                                                                   # step 2, at every cut
            idx = abs(m) <= pcut; Dm = np.diag(m[idx] / pcut); B = a[np.ix_(idx, idx)]; J = a[np.ix_(~idx, idx)]
            in0 = abs(m[idx]) <= 0.75 * pcut; ok.append(norm(J[:, in0])**2 <= 7 * g + TOL)
            for s in (-2, -1, -.3, .3, 1, 2):
                Xs = Dm + s * B; ok.append(np.sum(eigvalsh(Xs) > 0) == np.sum(m[idx] > 0))
                ok.append(eigvalsh(Xs @ Xs - (1 - np.sqrt(2 * g) - 8 * g - 64 / 73) * (Dm @ Dm + s * s * np.eye(idx.sum())))[0] > -TOL)
            # step 3 ingredients: intersection of positive subspaces of D+2B and D-2B has dimension >= b
            b = np.sum(m[idx] > 0) - np.sum(m[idx] < 0)
            if b > 0:
                Vp = [eigh(Dm + sg * 2 * B)[1][:, eigvalsh(Dm + sg * 2 * B) > 0] for sg in (1, -1)]
                dim_int = Vp[0].shape[1] + Vp[1].shape[1] - np.linalg.matrix_rank(np.hstack(Vp), tol=1e-9); ok.append(dim_int >= b)
        ok.append(np.max(abs(pos - neg) / (pos + neg)) <= 5 * g + TOL)
        for sign in (1, -1):                                                                             # step 3, carried out explicitly wherever p_j < q_j (and mirrored)
            ms = sign * m; pos, neg = np.sort(ms[ms > 0]), np.sort(-ms[ms < 0])
            for j in range(len(pos)):
                pj, qj = pos[j], neg[j]
                if not pj < qj: continue
                rho = (qj - pj) / (qj + pj); idx = abs(ms) <= pj; out = ~idx; Dm = np.diag(ms[idx] / pj); B = a[np.ix_(idx, idx)]; J = a[np.ix_(out, idx)]
                mid = (ms[out] < 0) & (abs(ms[out]) < qj); b = np.sum(ms[idx] > 0) - np.sum(ms[idx] < 0); ok += [b > 0, mid.sum() < b]
                Pr = []
                for sg in (1, -1):
                    w_, V_ = eigh(Dm + sg * 2 * B); Vp = V_[:, w_ > 0]; Pr.append(Vp @ Vp.conj().T)
                w_, V_ = eigh(Pr[0] + Pr[1]); Vint = V_[:, w_ > 2 - 1e-9]; ok.append(Vint.shape[1] >= b)
                Kc = J[mid] @ Vint                                                                          # constraints: Jv vanishes on the intervening negative rows
                if Kc.shape[0]:
                    _, sv, Vh = np.linalg.svd(Kc); null = Vh.conj().T[:, np.sum(sv > 1e-10):]
                else: null = np.eye(Vint.shape[1])
                ok.append(null.shape[1] >= 1); v = Vint @ null[:, 0]; v /= norm(v); ex = lambda Y: np.real(v.conj() @ Y @ v)
                Wm = np.eye(idx.sum()) + (Dm @ Dm - 3 * Dm) / 4; Jv2 = norm(J @ v)**2
                ok += [ex(Dm @ Dm + 4 * B @ B) <= 3 * ex(Dm) + TOL, ex(Wm) <= Jv2 + g + TOL, np.min(np.diag(Wm)) >= 0.5 - TOL]
                Jp = J[~mid]; outer = (ms[idx] < 0) & (abs(ms[idx]) > 0.75 * pj)
                ok.append(norm(Jp[:, ~outer])**2 <= g * max(7, 1 / rho) + TOL)
                kap = norm(Jp @ np.diag(np.diag(Wm)**-0.5), 2)**2; ok += [kap <= 64 / 109 + 2 * g * max(7, 1 / rho) + TOL, Jv2 <= kap * ex(Wm) + TOL, rho <= 5 * g + TOL]
    assert all(ok), (label, ok)
    return g, mismatch(m), len(ok)
tot = 0; worst_ratio = 0
# adversarial instances
inst = []
for rho in (1 / 256, 1 / 300, 1e-4):                                   # the two-level extremal: g = rho exactly, at the edge g = 1/256
    inst.append(("two levels, full coupling", [1., -(1 + rho) / (1 - rho)], bip(np.array([[1.]]))))
for ratio in (1e3, 1e8, 1e12):                                           # extreme mass ratios: independent two-level blocks, plus weak mixing between blocks
    rho = 1 / 900; q = (1 + rho) / (1 - rho); V = np.eye(3) + 1e-6 * rng.normal(size=(3, 3))
    inst.append((f"three pairs, mass ratio {ratio:.0e}", np.r_[[1 / ratio, 1., ratio], [-q / ratio, -q, -q * ratio]], bip(V)))
for gap in (1e-3, 1e-7, 1e-11):                                          # arbitrarily close levels, strong mixing of the close partners
    th = 0.7; V = np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]]); inst.append((f"close levels, spacing {gap:.0e}, partners rotated by 0.7 rad", [1., 1 + gap, -1., -(1 + gap)], bip(V)))
Md, ad = dirac([1., 1., 2.5]); inst.append(("degenerate groups (Dirac stack) with tied magnitudes", np.diag(Md).real, ad[0] + 0j))
Ap = ad[0] + 2e-5 * herm(12); Ap[np.abs(np.diag(Md).real[:, None] - np.diag(Md).real[None, :]) < 1e-12] = 0; inst.append(("degenerate groups, perturbed coupling", np.diag(Md).real, Ap))
for h in (0.03, 0.01):                                                   # GPT's family B, rescaled
    u = h * h; sg = np.array([1., -1]); p = 1 / (1 + sg * u); q = 1 / (1 + sg * u / 2); w = (1 + sg[:, None] * u + sg[None, :] * u / 2) / 2
    inst.append((f"family B, h = {h}", np.r_[p, -q], bip(np.array([[1, 1], [1, -1.]]) * np.sqrt((p[:, None] + q[None, :]) * w / 2))))
for label, m, A in inst:
    g, mis, k = check_chain(m, A, label); tot += k; worst_ratio = max(worst_ratio, mis / g if g > 0 else 0)
    print(f"  {label:58s} g = {g:.3e}  mismatch = {mis:.3e}  mismatch/g = {(mis / g if g > 0 else 0):.4f}   ({k} inequalities hold)")
cnt = 0
for _ in range(400):                                                     # random near-exact instances with all kinds of perturbation
    k = rng.integers(1, 5); base = np.exp(rng.uniform(-6, 6, k)); eps = 10 ** rng.uniform(-7, -3.8)
    p = base; q = base * (1 + eps * rng.normal(size=k)); Qm, _ = np.linalg.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)))
    A = bip(Qm) + np.sqrt(eps) * 0.3 * herm(2 * k); np.fill_diagonal(A, 0)
    g, mis, kk = check_chain(np.r_[p, -q], A, "random"); tot += kk; cnt += g <= 1 / 256
    if g <= 1 / 256 and g > 0: worst_ratio = max(worst_ratio, mis / g)
print(f"  400 random near-paired instances ({cnt} with g <= 1/256): every inequality of the proof holds. Total inequalities checked: {tot}")
print(f"  largest mismatch/g met with an actual contraction: {worst_ratio:.4f}   (the theorem allows 5)")
# relaxation: keep only the row sums r_i <= 1
def lp_least_g(m):
    N = len(m); pairs = list(itertools.combinations(range(N), 2)); L = len(pairs); c = np.r_[np.zeros(L), np.ones(N)]; Aub = []; bub = []
    for i in range(N):
        row = np.zeros(L + N); row2 = np.zeros(L + N)
        for k, (x, y) in enumerate(pairs):
            if i in (x, y): j = y if x == i else x; row[k] = -2 * m[i] / (m[i] - m[j]); row2[k] = 1
        row[L + i] = -1; Aub += [row, row2]; bub += [-1, 1]
    return linprog(c, A_ub=np.array(Aub), b_ub=np.array(bub), bounds=[(0, None)] * (L + N), method="highs",
                   options=dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10)).fun
best = 0; nlp = 0
for _ in range(1500):
    k = rng.integers(2, 5); base = np.sort(np.exp(rng.uniform(-3, 3, k))); rel = 10 ** rng.uniform(-3.5, -1.8)
    m = np.r_[base, -base * (1 + rel * rng.normal(size=k))]
    if np.min(abs(m[:, None] - m[None, :]) + 1e9 * np.eye(2 * k)) < 1e-9: continue
    g = lp_least_g(m); nlp += 1
    if 1e-5 < g <= 1 / 256: best = max(best, mismatch(m) / g)
print(f"  relaxed problem (only tr(P_i a^2) <= d_i kept; least g by linear programming, {nlp} random level sets): largest mismatch/g = {best:.4f}")
for sig in ([1, 1, -1], [1, 1, 1, -1], [1, 1, 1, -1, -1]):
    lo = min(lp_least_g(np.array(sig) * np.exp(rng.uniform(-3, 3, len(sig)))) for _ in range(150))
    print(f"  unequal counts {sig}: least relaxed g over 150 level sets = {lo:.4f}   (the theorem needs only > 1/256 = 0.0039)")
print(f"  constants: 1 - sqrt(2g) - 8g - 64/73 at g = 1/256 = {1 - np.sqrt(2 / 256) - 8 / 256 - 64 / 73:.5f} (> 0);  64/109 + 2g/(5g) + 2g at g = 1/256 = {64 / 109 + 0.4 + 2 / 256:.5f} (< 1);"
      f"  64/109 + 14g + 2g = {64 / 109 + 16 / 256:.5f} (< 1)")

print("\nPART 4.  FINITE SCALE AND SHARPNESS")
def family(name, h):
    u = h * h
    if name == "A": p = q = np.array([1., 2.]); V = np.array([[np.sqrt(1 - 2 * u / 3), h], [-h, np.sqrt(1 - 4 * u / 3)]])
    else:
        sg = np.array([1., -1]); p = 1 / (1 + sg * u); q = 1 / (1 + sg * u / 2); w = (1 + sg[:, None] * u + sg[None, :] * u / 2) / 2
        V = np.array([[1, 1], [1, -1.]]) * np.sqrt((p[:, None] + q[None, :]) * w / 2)
    return np.r_[p, -q], bip(V).real
print("  the gap in the original speed step: R(t) = B t^2 sin(wt) obeys |R| <= B t^2 for every w, but its slope B t^2 w cos(wt) is unbounded in w.")
print("  family  h        D_i (exact inertia)      mismatch/h^2  |A^2-1|/h^2  |MA+AM|_F/h  (||A||-1)/h^2  B/h^3   peak speed   eps^(2/3)-scaled: mismatch, |A^2-1|;  eps^(1/3): |C|_F")
rows = {}
for name in "AB":
    for h in (0.02, 0.01, 0.005, 0.0025):
        m, A = family(name, h); vals, d, T, D, r = groups(m, A); lam = norm(A, 2); c0 = 0.02; Tt = c0 / h
        def f_and_df(t):                                 # odd, f = t up to Tt, slope falls smoothly to 1/lam by 2Tt and stays
            x = abs(t) / Tt - 1
            if x <= 0: J, dJ = 0., 0.
            elif x < 1: J, dJ = x**3 - x**4 / 2, 3 * x * x - 2 * x**3
            else: J, dJ = x - .5, 1.
            return t - np.sign(t) * (1 - 1 / lam) * Tt * J, 1 - (1 - 1 / lam) * dJ
        peak = 0; Bneed = 0
        for t in np.r_[np.linspace(-3 * Tt, 3 * Tt, 2401), [30 * Tt, 300 * Tt, -300 * Tt]]:
            f, df = f_and_df(t); E, Vv = eigh(np.diag(m) + f * A); sl = df * np.real(np.einsum('ij,ik,kj->j', Vv.conj(), A, Vv))
            peak = max(peak, np.max(abs(sl))); Bneed = max(Bneed, abs(f - t) * lam / t**2 if t != 0 else 0)
        eps = Bneed * np.max(abs(m)); C = np.diag(m) @ A + A @ np.diag(m)
        rows[(name, h)] = (mismatch(m), norm(A @ A - np.eye(4), 2), norm(C), eps)
        print(f"    {name}   {h:7.4f}  {np.round(D, 9)}  {mismatch(m) / h**2:9.5f}  {norm(A @ A - np.eye(4), 2) / h**2:10.5f}  {norm(C) / h:10.5f}  {(lam - 1) / h**2:10.5f}  {Bneed / h**3:7.3f}  {peak:.9f}"
              f"   {mismatch(m) / eps**(2 / 3):8.4f} {norm(A @ A - np.eye(4), 2) / eps**(2 / 3):8.4f} {norm(C) / eps**(1 / 3):8.4f}")
sl = lambda name, k: np.polyfit(np.log([rows[(name, h)][3] for h in (0.02, 0.01, 0.005, 0.0025)]), np.log([rows[(name, h)][k] for h in (0.02, 0.01, 0.005, 0.0025)]), 1)[0]
print(f"  fitted exponents in eps = B m*:  family B list mismatch {sl('B', 0):.3f} (2/3);  family A |A^2-1| {sl('A', 1):.3f} (2/3);  family A |MA+AM| {sl('A', 2):.3f} (1/3)")
# bound (6) on the modified models
for name in "AB":
    h = 0.01; m, A = family(name, h); lam = norm(A, 2); N = 4; ms = np.max(abs(m)); Bc = (lam - 1) * h / 0.02 * lam; eps = Bc * ms
    s = ms * eps**(-1 / 3); rr = ms / s; U = 2 * rr * np.sqrt(2 * N * 2 * eps) + (4 * N + 1) * rr * rr + 10 * Bc * s
    print(f"  bound (6), family {name}, h = 0.01: actual ||A|| - 1 = {lam - 1:.3e} <= U = {U:.3e}")

print("\nPART 5.  RELAXING THE ASSUMPTIONS")
for xx in (0.5,):
    A = bip(np.array([[np.sqrt((1 + xx) / 2)]])); print(f"  inertia asked of the upper branch only: levels 1, -{xx}: D = {groups([1., -xx], A)[3][::-1]}, ||A|| = {norm(A, 2):.4f}")
A = bip(np.array([[np.sqrt(.5)]])); print(f"  a zero level left unconstrained: levels 1, 0: D of the massive one = {groups([1., 0.], A)[3][1]:.4f}, ||A|| = {norm(A, 2):.4f}, no opposite")
kv = np.array([.6, 0, .8]); H3 = np.zeros((4, 4)); H3[0, 1:] = H3[1:, 0] = kv / np.sqrt(2); e = lambda t: eigvalsh(np.diag([.7, 0, 0, 0]) + t * H3)[-1]
print(f"  one massive state with a triplet of zero states in three dimensions (m = 0.7): m E'' = {0.7 * (e(1e-3) + e(-1e-3) - 2 * e(0)) / 1e-6:.5f}, top speed {norm(H3, 2):.4f}")
A = np.zeros((3, 3)); A[0, 2] = A[2, 0] = np.sqrt(2 / 3); A[1, 2] = A[2, 1] = np.sqrt(5 / 6)
print(f"  no speed bound: levels 3, 1.5, -1: D = {groups([3., 1.5, -1.], A)[3][::-1]}, ||A|| = {norm(A, 2):.5f} = sqrt(3/2)")
print(f"  same, scaled to norm 1: D = {groups([3., 1.5, -1.], A * np.sqrt(2 / 3))[3][::-1]}  (a common proportion 2/3, still unpaired)")
ts = np.linspace(1e-3, 3, 600); mm = 0.8; print(f"  single branch E = sqrt(m^2+t^2): least B with |E - m| <= B t^2 is {np.max((np.sqrt(mm * mm + ts * ts) - mm) / ts**2):.5f} = 1/(2m) = {1 / (2 * mm):.5f}, so B m = 1/2")
A3 = np.kron(A, X2); M3 = np.kron(np.diag([3., 1.5, -1.]), I2); vals, d, T, D, r = groups(np.diag(M3), A3)
print(f"  lifted to three directions by tensoring with Pauli matrices: D/d = {D / d}, ||A|| = {norm(A3, 2):.5f}")
print("  referee's additions:")
bad = 0
for _ in range(2000):                                   # zero slope need not be assumed: D_i >= 1 with ||A|| <= 1 forces A_ii = 0 at the least level
    n = rng.integers(2, 6); m = np.exp(rng.uniform(-2, 2, n)) * rng.choice([-1, 1], n); A = herm(n); A /= norm(A, 2); T = abs(A)**2; i = np.argmin(abs(m))
    Di = 2 * m[i] * sum(T[i, j] / (m[i] - m[j]) for j in range(n) if j != i); bad += Di > 1 - T[i, i] + 1e-12
print(f"    least level: D_i <= 1 - |A_ii|^2 in 2000 random contractions ({bad} exceptions). So D_i >= 1 and ||A|| <= 1 already give zero slope.")
V = np.diag([np.sqrt(1.5), np.sqrt(0.5)]); A = bip(V); vals, d, T, D, r = groups([1., 1., -1., -1.], A)
print(f"    group means only: levels 1,1,-1,-1 with unequal couplings: D = {D} = d, tr(P_i A^2) = {r} = d, paired; but ||A|| = {norm(A, 2):.4f} and A^2 != 1.")
print("    so pairing of the lists needs only the group means of inertia and of squared speed; the algebra needs every branch, or ||A|| <= 1.")
print("\nAll assertions passed.")
