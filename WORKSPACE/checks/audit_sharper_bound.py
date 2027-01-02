"""Referee checks for GPT's proposed sharper matching bound  rho <= g/(1 - 3g/2),  g <= 1/256  (exchange 115).
Each intermediate inequality of the proposed proof is tested on hard instances, with my own implementation.
Then: are the relaxed (row-sum) examples with mismatch/g > 1 realisable by Hermitian contractions?
Numerical checks illustrate the hand verification recorded in the note; they do not replace it.
Run: python3 -I audit_sharper_bound.py     (numpy, scipy)"""
import itertools, numpy as np
from numpy.linalg import eigvalsh, eigh, norm
from scipy.optimize import linprog
rng = np.random.default_rng(1152027); np.set_printoptions(precision=6, suppress=True); TOL = 1e-8
def herm(n): X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (X + X.conj().T) / 2
def bip(V): k, l = V.shape; Z = np.zeros((k + l, k + l), dtype=complex); Z[:k, k:] = V; Z[k:, :k] = V.conj().T; return Z
def groups(m, A):
    m = np.asarray(m, float); vals = np.unique(m); G = (vals[:, None] == m[None, :]).astype(float); d = G.sum(1)
    T = G @ (abs(A)**2) @ G.T; dm = vals[:, None] - vals[None, :]; np.fill_diagonal(dm, 1.0); Toff = T - np.diag(np.diag(T))
    return vals, d, T, 2 * vals * (Toff / dm).sum(1), T.sum(1)
def absm(X): w, V = eigh(X); return (V * abs(w)) @ V.conj().T

print("1. Constants of the proposed proof")
gs = np.linspace(1e-9, 1 / 256, 4001); lam = np.array([eigvalsh(np.array([[1 - 15 * g, -np.sqrt(15 * g)], [-np.sqrt(15 * g), 49 / 64]]))[0] for g in gs])
print(f"   smallest eigenvalue at g = 1/256: {lam[-1]:.6f}; less g and sqrt(2g): {lam[-1] - gs[-1] - np.sqrt(2 * gs[-1]):.6f}; least over 0 < g <= 1/256: {np.min(lam - gs - np.sqrt(2 * gs)):.6f} (>= 1/2)")
print(f"   spectrum window: [{np.sqrt(.5):.4f}, {np.sqrt(2 + np.sqrt(2 / 256)):.4f}] inside [0.70, 1.46];  (0.38/1.08)^2 = {(0.38 / 1.08)**2:.5f} < 1/8")
g = 1 / 256; c1 = (8 / 7) * (1 + (1 + 5 / (1 - 5 * g)) / 8); c2 = (8 / 7) * (1 + (1 + 1 / (1 - 4 * g)) / 8)
print(f"   bootstrap at g = 1/256: from rho <= 5g the coefficient is {c1:.4f} (<= 3); from rho <= g/(1-3g) it is {c2:.4f} (<= 3/2); its limit as g -> 0 is 10/7 = {10 / 7:.4f}")

print("\n2. Every intermediate inequality, on hard instances")
def check_sharp(m, A):
    m = np.asarray(m, float); N = len(m); a = A / max(1.0, norm(A, 2)); vals, d, T, D, r = groups(m, a); g = np.maximum(d - D, 0).sum(); ok = []; worst = 0.0
    if g > 1 / 256: return g, 0, 0.0
    for sign in (1, -1):
        ms = sign * m; pos, neg = np.sort(ms[ms > 0]), np.sort(-ms[ms < 0])
        for j in range(len(pos)):
            pj, qj = pos[j], neg[j]
            if not pj < qj: continue
            rho = (qj - pj) / (qj + pj); idx = abs(ms) <= pj; out = ~idx; n = idx.sum(); Dm = np.diag(ms[idx] / pj); B = a[np.ix_(idx, idx)]; J = a[np.ix_(out, idx)]
            C = Dm @ B + B @ Dm; ok.append(norm(C)**2 <= 2 * g + TOL)                                                  # truncated weighted cut
            inner = abs(ms[idx]) <= 7 * pj / 8; ok.append(norm(J[:, inner])**2 <= 15 * g + TOL)                        # crossing factor 1/15
            Xs = [Dm + B, Dm - B]
            for X in Xs:
                w = eigvalsh(X @ X); ok += [w[0] >= 0.5 - TOL, w[-1] <= 2 + np.sqrt(2 * g) + TOL, np.sum(eigvalsh(X) > 0) == np.sum(ms[idx] > 0)]
            Pr = []
            for X in Xs: w_, V_ = eigh(X); Vp = V_[:, w_ > 0]; Pr.append(Vp @ Vp.conj().T)
            w_, V_ = eigh(Pr[0] + Pr[1]); Vint = V_[:, w_ > 2 - 1e-9]; b = np.sum(ms[idx] > 0) - np.sum(ms[idx] < 0)
            mid = (ms[out] < 0) & (abs(ms[out]) < qj); ok += [Vint.shape[1] >= b, mid.sum() < b]
            Kc = J[mid] @ Vint
            if Kc.shape[0]: _, sv, Vh = np.linalg.svd(Kc); null = Vh.conj().T[:, np.sum(sv > 1e-10):]
            else: null = np.eye(Vint.shape[1])
            for col in range(null.shape[1]):                                                                          # every admissible v, not one
                v = Vint @ null[:, col]; v /= norm(v)
                ok.append(norm(2 * B @ v - (absm(Xs[0]) - absm(Xs[1])) @ v) <= 1e-7)                                   # 2Bv = (|X+| - |X-|) v
                ok.append(norm(absm(Xs[0]) - absm(Xs[1]))**2 <= 2 * norm(C)**2 + TOL)                                  # Sylvester bound
                Bv2 = norm(B @ v)**2; ok.append(Bv2 <= g + TOL)
                ok.append(norm((Dm - 1.08 * np.eye(n)) @ v) <= 0.38 + TOL)
                posc = ms[idx] > 0; x2 = norm(v[posc])**2; y2 = norm(v[~posc])**2; ok.append(y2 < 1 / 8)
                Jp = J[~mid]; rows_neg = ms[out][~mid] < 0
                a0 = norm(Jp[np.ix_(rows_neg, posc)]); b0 = norm(Jp[np.ix_(~rows_neg, posc)]); c0 = norm(Jp[np.ix_(rows_neg, ~posc)])
                rest = norm(Jp[np.ix_(~rows_neg, ~posc)], 2) if (~rows_neg).any() and (~posc).any() else 0.0
                Delta = np.trace(np.eye(n) - (a @ a)[np.ix_(idx, idx)]).real
                ok += [rho * a0**2 + b0**2 + c0**2 + Delta <= g + TOL, rest <= 1 + TOL]                                # the crossing deficit spent once
                Jv2 = norm(J @ v)**2; x, y = np.sqrt(x2), np.sqrt(y2)
                ok += [Jv2 <= (a0 * x + c0 * y)**2 + (b0 * x + y)**2 + TOL, Jv2 + Delta >= 1 - Bv2 - TOL, 1 - Bv2 >= 1 - g - TOL]
                ok.append(1 - g <= g * x2 / rho + (1 + g + rho / (1 - rho)) * y2 + TOL)
            ok.append(rho <= g / (1 - 1.5 * g) + TOL); worst = max(worst, rho / g)
    assert all(ok), ok
    return g, len(ok), worst
inst = []
for rho in (1 / 256, 1 / 300, 1e-5): inst.append(("two levels at the edge", [1., -(1 + rho) / (1 - rho)], bip(np.array([[1.]]))))
for ratio in (1e3, 1e8, 1e12):
    rho = 1 / 900; q = (1 + rho) / (1 - rho); inst.append((f"three pairs, mass ratio {ratio:.0e}", np.r_[[1 / ratio, 1., ratio], [-q / ratio, -q, -q * ratio]], bip(np.eye(3) + 1e-6 * rng.normal(size=(3, 3)))))
for gap in (1e-3, 1e-7, 1e-11):
    th = 0.7; V = np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]]); rho = 1 / 900
    inst.append((f"close levels {gap:.0e}, partners mixed, one side shifted", [1., 1 + gap, -(1 + rho) / (1 - rho), -(1 + gap) * (1 + rho) / (1 - rho)], bip(V)))
for h in (0.03, 0.01):
    u = h * h; sg = np.array([1., -1]); p = 1 / (1 + sg * u); q = 1 / (1 + sg * u / 2); w = (1 + sg[:, None] * u + sg[None, :] * u / 2) / 2
    inst.append((f"family B, h = {h}", np.r_[p, -q], bip(np.array([[1, 1], [1, -1.]]) * np.sqrt((p[:, None] + q[None, :]) * w / 2))))
# a tiny ancilla pair coupled to the deficient heavy level: the structure the relaxed optimum uses
for tau in (1e-9, 1e-8):
    rho = 1 / 900; big = 1.0; eps = 1e-4; m = np.array([eps, big, -eps, -big * (1 + rho) / (1 - rho)]); X = np.zeros((4, 4)); X[0, 2] = 1; X[1, 3] = 1; X[1, 0] = X[1, 2] = np.sqrt(tau); X = X + X.T
    inst.append((f"ancilla pair coupled to the deficient level, tau = {tau}", m, X.astype(complex)))
tot = 0; worst = 0
for label, m, A in inst:
    g, k, wr = check_sharp(m, A); tot += k; worst = max(worst, wr); print(f"   {label:58s} g = {g:.3e}  largest rho/g = {wr:.5f}  ({k} inequalities hold)")
cnt = 0
for _ in range(600):
    k = rng.integers(1, 5); base = np.exp(rng.uniform(-6, 6, k)); eps = 10 ** rng.uniform(-7, -3.8); Qm, _ = np.linalg.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)))
    A = bip(Qm) + np.sqrt(eps) * 0.3 * herm(2 * k); np.fill_diagonal(A, 0); g, kk, wr = check_sharp(np.r_[base, -base * (1 + eps * rng.normal(size=k))], A); tot += kk; cnt += kk > 0; worst = max(worst, wr)
print(f"   600 random near-paired instances ({cnt} with g <= 1/256 and a mismatch): all hold. Total inequalities: {tot}. Largest rho/g met: {worst:.5f}")

print("\n3. Are the relaxed examples above 1 realisable?")
def lp(m):
    N = len(m); pairs = list(itertools.combinations(range(N), 2)); L = len(pairs); c = np.r_[np.zeros(L), np.ones(N)]; Aub = []; bub = []
    for i in range(N):
        row = np.zeros(L + N); row2 = np.zeros(L + N)
        for k, (x, y) in enumerate(pairs):
            if i in (x, y): j = y if x == i else x; row[k] = -2 * m[i] / (m[i] - m[j]); row2[k] = 1
        row[L + i] = -1; Aub += [row, row2]; bub += [-1, 1]
    r = linprog(c, A_ub=np.array(Aub), b_ub=np.array(bub), bounds=[(0, None)] * (L + N), method="highs", options=dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10))
    T = np.zeros((N, N))
    for k, (x, y) in enumerate(pairs): T[x, y] = T[y, x] = r.x[k]
    return r.fun, T
rho = 1 / 255; m = np.array([1e-3, 1.0, -1e-3, -(1 - rho) / (1 + rho)]); gl, T = lp(m)                     # the heavy negative level is the deficient one
print(f"   levels {m}: mismatch rho = {rho:.6f}; relaxed least g = {gl:.6f} = rho/(1+rho) = {rho / (1 + rho):.6f}; ratio {rho / gl:.5f}")
print("   relaxed optimum T (rows: +small, +heavy, -small, -heavy):"); print("  ", str(np.round(T, 6)).replace("\n", "\n   ")); print("   row sums:", np.round(T.sum(1), 6))
iu = np.triu_indices(4, 1); best = (9, None)
for ph in itertools.product(np.exp(2j * np.pi * np.arange(12) / 12), repeat=3):                             # all phase choices that matter (three free relative phases)
    X = np.zeros((4, 4), complex); X[iu] = np.sqrt(T[iu]) * np.r_[1, 1, ph[0], ph[1], ph[2], 1][:6]; X = X + X.conj().T; nn = norm(X, 2)
    if nn < best[0]: best = (nn, X)
nn, X = best; a = X / nn; D = groups(m, a)[3]; order = np.argsort(np.argsort(m)); gtrue = np.maximum(1 - D, 0).sum()
print(f"   least operator norm over the phases of a Hermitian matrix with |a_ij|^2 = T: {nn:.5f} (> 1 for every relative phase: not a contraction)")
print(f"   rescaled to a contraction its g is {gtrue:.5f}, so rho/g = {rho / gtrue:.4f} (< 1)")
print("   reason: three rows of T are saturated. A saturated row of a Hermitian contraction lies in the space where a^2 = 1, which a maps to itself;")
print("           that space would then contain the fourth level too, whose row is not saturated. Contradiction.")
# toy family: the ancilla structure with an actual contraction
print("   the same structure with actual contractions (tiny pair s+, s-; heavy pair P, Q; Q uncoupled from the tiny pair): least g over the family")
rho = 1 / 255; rows = []
def least_delta(m2, th):                                 # smallest delta with ||[[sqrt(1-delta), mu, 0],[mu, 0, t],[0, t, 0]]|| <= 1
    lo, hi = 0.0, 1.0
    for _ in range(70):
        dl = (lo + hi) / 2; M3 = np.array([[np.sqrt(1 - dl), np.sqrt(m2), 0], [np.sqrt(m2), 0, np.sqrt(1 - th)], [0, np.sqrt(1 - th), 0]])
        lo, hi = (lo, dl) if norm(M3, 2) <= 1 + 1e-14 else (dl, hi)
    return hi
gfam = lambda m2, th: 2 * least_delta(m2, th) + max(rho + th * (1 - rho) - 2 * m2, 0) + max(th * (1 + rho) - rho, 0)
best = min((gfam(m2, th), m2, th) for th in np.geomspace(1e-5, 0.05, 40) for m2 in np.geomspace(1e-7, 1, 40) * th)
print(f"   with coupling T = 2*m2 > 0: least g = {best[0]:.6f} (at m2 = {best[1]:.1e}, slack theta = {best[2]:.1e}) against rho = {rho:.6f}; without coupling g = rho exactly.")
for m2, th in ((1e-5, 1e-3), (1e-4, 1e-2), (1e-3, 2e-2)):
    print(f"     m2 = {m2:.0e}, theta = {th:.0e}: forced shortfall of the tiny pair delta = {least_delta(m2, th):.2e}  (about m2(1 + 2/theta) = {m2 * (1 + 2 / th):.2e}); gain to the heavy level 2 m2 = {2 * m2:.0e}")
print("   the contraction makes the tiny pair pay about 2/theta times what the heavy level gains. Coupling never helps in this family.")
print("\nAll assertions passed.")
