"""Referee checks for GPT's proposed exact bound  rho <= g  (exchange 116).
The proof is by contradiction (it supposes rho > g), so its intermediate inequalities cannot be tested as written:
no instance satisfies the supposition.  They are tested in the following generalised form, which the hand check
shows is what Sections 2-5 actually use:  subtract any kappa < rho (in place of g) from the crossing factor of the
selected block, and put  s = G - kappa*alpha^2,  G the actual total deficit.  Every estimate of Sections 2-5 and the
last display of Section 6 before s = g(1-alpha^2) is used must then hold.  My own implementation.
Run: python3 -I audit_exact_bound.py   (numpy)"""
import numpy as np
from numpy.linalg import eigvalsh, eigh, norm
rng = np.random.default_rng(1162027); TOL = 1e-9
def herm(n): X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (X + X.conj().T) / 2
def bip(V): k, l = V.shape; Z = np.zeros((k + l, k + l), dtype=complex); Z[:k, k:] = V; Z[k:, :k] = V.conj().T; return Z
def absm(X): w, V = eigh(X); return (V * abs(w)) @ V.conj().T
def fro(X): return norm(X) if X.size else 0.0
def check(m, A, frac=0.999):
    m = np.asarray(m, float); N = len(m); a = A / max(1.0, norm(A, 2)); T = abs(a)**2
    same = np.abs(m[:, None] - m[None, :]) < 1e-14; assert np.allclose(a[same], 0, atol=1e-12)
    dm = m[:, None] - m[None, :]; dm[same] = 1.0; Dl = 2 * m * (np.where(same, 0, T) / dm).sum(1)
    vals = np.unique(m); G = sum(max((m == v).sum() - Dl[m == v].sum(), 0) for v in vals); ok = {}; worst = 0.0
    if not (1e-7 < G <= 1 / 256): return G, 0, 0.0, {}          # below 1e-7 the deficit itself is lost in rounding
    I_N = np.eye(N)
    for sign in (1, -1):
        ms = sign * m; pos, neg = np.sort(ms[ms > 0]), np.sort(-ms[ms < 0])
        if len(pos) != len(neg): raise AssertionError("counts")
        for j in range(len(pos)):
            p, q = pos[j], neg[j]
            if not p < q: continue
            rho = (q - p) / (q + p); worst = max(worst, rho / G); kap = frac * min(rho, G)
            idx = abs(ms) <= p; out = ~idx; n = idx.sum(); d = ms[idx] / p; D = np.diag(d); B = a[np.ix_(idx, idx)]; J = a[np.ix_(out, idx)]
            H = np.eye(n) - (a @ a)[np.ix_(idx, idx)]; Delta = np.trace(H).real; R = np.eye(n) - B @ B; S = np.diag(np.sign(d)); So = np.diag(np.sign(ms[out]))
            C = D @ B + B @ D; Xp, Xm = D + B, D - B
            def put(name, lhs, rhs):
                ok.setdefault(name, []).append(lhs <= rhs + TOL + 1e-7 * abs(rhs))
            put("(2) ||C||_F^2 <= 2g", fro(C)**2, 2 * G)
            for X in (Xp, Xm):
                put("(2) X^2 >= 1/2", 0.5, eigvalsh(X @ X)[0]); ok.setdefault("(2) inertia kept", []).append(np.sum(eigvalsh(X) > 0) == np.sum(d > 0))
            for t in (-1, -.5, .25, 1):
                put("Sec 1 compressed square", (1 - np.sqrt(2 * G) - 16 * G - 64 / 113) * 0.0, eigvalsh((D + t * B) @ (D + t * B) - (1 - np.sqrt(2 * G) - 16 * G - 64 / 113) * (D @ D + t * t * np.eye(n)))[0])
            posc = d > 0; rows = ms[out]; sel = (rows < 0) & (abs(rows) >= q); mid = (rows < 0) & (abs(rows) < q)
            alpha = fro(J[np.ix_(sel, posc)]); beta = fro(J[np.ix_(rows > 0, posc)]); gamma = fro(J[np.ix_(rows < 0, ~posc)])
            s = G - kap * alpha**2; ok.setdefault("rho alpha^2 <= g", []).append(rho * alpha**2 <= G + 1e-13); put("Delta + beta^2 + gamma^2 <= s", Delta + beta**2 + gamma**2, s)
            # residual crossing weights
            z = abs(rows)[:, None] / p; r = abs(d)[None, :]; opp = np.sign(rows)[:, None] != np.sign(d)[None, :]
            h = np.where(opp, (z - r) / (z + r), (z + r) / (z - r)); hp = h.copy(); selblock = sel[:, None] & posc[None, :]; hp[selblock] -= kap
            ok.setdefault("h' >= (1-kappa^2)(1-r)/2", []).append(np.all(hp >= (1 - kap**2) * (1 - r) / 2 - 1e-12))
            put("Delta + sum h' T <= s", Delta + np.sum(hp * abs(J)**2), s)
            ok.setdefault("multipliers of F <= 4h'", []).append(np.all(np.where(opp, (1 - r)**2, (1 + r)**2) <= 4 * hp + 1e-12))
            put("tr R(1-|D|) <= 2.01 s", np.trace(R @ (np.eye(n) - abs(D))).real, 2.01 * s)
            put("||(S-D)R||_F <= sqrt(2.01 s)", fro((S - D) @ R), np.sqrt(2.01 * s))
            F = J @ D + So @ J; put("||F||_F <= 2 sqrt s", fro(F), 2 * np.sqrt(s))
            put("identity [D,J*J] = F*J - J*F", fro(D @ J.conj().T @ J - J.conj().T @ J @ D - (F.conj().T @ J - J.conj().T @ F)), 0)
            put("(A) ||[D,R]||_F <= 4.125 sqrt s", fro(D @ R - R @ D), 4.125 * np.sqrt(s))
            L = np.eye(n) - D @ D + s * np.eye(n); Lh = np.diag(np.sqrt(np.diag(L))); Lmh = np.diag(1 / np.sqrt(np.diag(L)))
            put("||R L^(1/2)||^2 <= 5.02 s", norm(R @ Lh, 2)**2, 5.02 * s); put("s ||L^-1/2 C L^-1/2||_F^2 <= 2g", s * fro(Lmh @ C @ Lmh)**2, 2 * G)
            put("(B) ||RCR||_F <= 0.45 sqrt s", fro(R @ C @ R), 0.45 * np.sqrt(s))
            U, V = absm(Xp), absm(Xm); Z = (U - V) / 2; K = (U + V) / 2
            put("identity UZ + ZV = C", fro(U @ Z + Z @ V - C), 0); put("identity K^2 + Z^2 = D^2 + B^2", fro(K @ K + Z @ Z - D @ D - B @ B), 0)
            put("||Z||_F <= sqrt g", fro(Z), np.sqrt(G))
            for Y, nm in ((U, "U"), (V, "V"), (K, "K"), (Z, "Z")): put(f"||[R,{nm}]||_F <= 4.125 sqrt s", fro(R @ Y - Y @ R), 4.125 * np.sqrt(s))
            put("||RZR||_F <= 0.683 sqrt s", fro(R @ Z @ R), (0.45 + 8.25 / 16) / np.sqrt(2) * np.sqrt(s)); put("||R^2 Z||_F <= 5 sqrt s", fro(R @ R @ Z), 5 * np.sqrt(s))
            Pr = []
            for X in (Xp, Xm): w_, V_ = eigh(X); Vp = V_[:, w_ > 0]; Pr.append(Vp @ Vp.conj().T)
            w_, V_ = eigh(Pr[0] + Pr[1]); Vint = V_[:, w_ > 2 - 1e-9]; b = np.sum(d > 0) - np.sum(d < 0)
            ok.setdefault("intersection dim >= b > intervening rows", []).append(Vint.shape[1] >= b > mid.sum())
            Kc = J[mid] @ R @ R @ Vint                                                    # the constraint is imposed through J R^2 v
            if Kc.shape[0]: _, sv, Vh = np.linalg.svd(Kc); null = Vh.conj().T[:, np.sum(sv > 1e-11):]
            else: null = np.eye(Vint.shape[1])
            ok.setdefault("a vector exists", []).append(null.shape[1] >= 1)
            for col in range(null.shape[1]):
                v = Vint @ null[:, col]; v /= norm(v); put("Bv = Zv", norm(B @ v - Z @ v), 0); put("Dv = Kv", norm(D @ v - K @ v), 0)
                nn = norm(R @ R @ v); put("n >= 127/128", 127 / 128, nn); w = R @ R @ v / nn
                put("intervening rows of Jw vanish", fro(J[mid] @ w), 0)
                put("||Bw|| <= 6 sqrt s", norm(B @ w), 6 * np.sqrt(s)); put("||Zw|| <= 14 sqrt s", norm(Z @ w), 14 * np.sqrt(s))
                put("||(D-K)w|| <= 17 sqrt s", norm((D - K) @ w), 17 * np.sqrt(s)); put("||(S-D)w|| <= 1.5 sqrt s", norm((S - D) @ w), 1.5 * np.sqrt(s))
                put("||(1-K)w|| <= 6 sqrt s", norm(w - K @ w), 6 * np.sqrt(s))
                x2 = norm(w[posc])**2; y = norm(w[~posc]); put("y <= 13 sqrt s", y, 13 * np.sqrt(s))
                put("1 = |Bw|^2 + |Jw|^2 + <w,Hw>", abs(norm(B @ w)**2 + norm(J @ w)**2 + np.real(w.conj() @ H @ w) - 1), 0)
                put("(1 - alpha^2) x^2 <= (37 + 26 sqrt2) s", (1 - alpha**2) * x2, (37 + 26 * np.sqrt(2)) * s)
            ok.setdefault("THEOREM rho <= g", []).append(rho <= G + 1e-12)
    return G, sum(len(v) for v in ok.values()), worst, ok
inst = []
for rho in (1 / 256, 1 / 300, 1e-5): inst.append(("two levels, full coupling (rho = g)", [1., -(1 + rho) / (1 - rho)], bip(np.array([[1.]]))))
for eps in (1e-3, 1e-5, 1e-7):                       # near-extremal: the two-level case slightly disturbed, with a tiny pair and a far pair beside it
    rho = 1 / 400; q = (1 + rho) / (1 - rho); m = np.r_[[1e-4, 1., 50.], [-1e-4, -q, -50.]]; A = bip(np.eye(3)) + eps * herm(6); np.fill_diagonal(A, 0); inst.append((f"near the extremal, disturbance {eps:.0e}", m, A))
for ratio in (1e3, 1e8, 1e12):
    rho = 1 / 900; q = (1 + rho) / (1 - rho); inst.append((f"three pairs, mass ratio {ratio:.0e}", np.r_[[1 / ratio, 1., ratio], [-q / ratio, -q, -q * ratio]], bip(np.eye(3) + 1e-6 * rng.normal(size=(3, 3)))))
for gap in (1e-3, 1e-7, 1e-11):
    th = 0.7; V = np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]]); rho = 1 / 900
    inst.append((f"close levels {gap:.0e}, partners mixed", [1., 1 + gap, -(1 + rho) / (1 - rho), -(1 + gap) * (1 + rho) / (1 - rho)], bip(V)))
for h in (0.03, 0.01):
    u = h * h; sg = np.array([1., -1]); pp = 1 / (1 + sg * u); qq = 1 / (1 + sg * u / 2); w = (1 + sg[:, None] * u + sg[None, :] * u / 2) / 2
    inst.append((f"family B, h = {h}", np.r_[pp, -qq], bip(np.array([[1, 1], [1, -1.]]) * np.sqrt((pp[:, None] + qq[None, :]) * w / 2))))
for tau in (1e-9, 1e-8):
    rho = 1 / 900; m = np.array([1e-4, 1.0, -1e-4, -(1 + rho) / (1 - rho)]); X = np.zeros((4, 4)); X[0, 2] = 1; X[1, 3] = 1; X[1, 0] = X[1, 2] = np.sqrt(tau); inst.append((f"tiny pair coupled to the deficient level, tau = {tau}", m, (X + X.T).astype(complex)))
tot = 0; worst = 0; names = {}
print("Every estimate of the proposed proof, in the generalised form described above")
for label, m, A in inst:
    G, k, wr, ok = check(m, A); tot += k; worst = max(worst, wr)
    bad = [nm for nm, v in ok.items() if not all(v)]; assert not bad, (label, bad)
    for nm, v in ok.items(): names[nm] = names.get(nm, 0) + len(v)
    print(f"   {label:52s} g = {G:.3e}  largest rho/g = {wr:.6f}  ({k} checks hold)")
cnt = 0
for it in range(800):
    k = rng.integers(1, 5); base = np.exp(rng.uniform(-6, 6, k)); eps = 10 ** rng.uniform(-7, -3.8); Qm, _ = np.linalg.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)))
    A = bip(Qm) + np.sqrt(eps) * 0.3 * herm(2 * k); np.fill_diagonal(A, 0); G, kk, wr, ok = check(np.r_[base, -base * (1 + eps * rng.normal(size=k))], A, frac=rng.choice([0.5, 0.9, 0.999]))
    bad = [nm for nm, v in ok.items() if not all(v)]; assert not bad, ("random", it, bad); tot += kk; cnt += kk > 0; worst = max(worst, wr)
    for nm, v in ok.items(): names[nm] = names.get(nm, 0) + len(v)
print(f"   800 random near-paired instances ({cnt} within range): all hold.")
print(f"Total checks: {tot} over {len(names)} distinct estimates; none fails. Largest rho/g met: {worst:.6f}")
print("Constants: 1 - sqrt(2g) - 16g - 64/113 at g = 1/256 =", round(1 - np.sqrt(2 / 256) - 16 / 256 - 64 / 113, 5), "(> 0);  5.02*sqrt(2/256) =", round(5.02 * np.sqrt(2 / 256), 4), "(<= 0.45);",
      " (0.45 + 8.25/16)/sqrt2 + 4.125 =", round((0.45 + 8.25 / 16) / np.sqrt(2) + 4.125, 4), "(<= 5);  (3 + 6 + 14/16)/(1 + 1/sqrt2) =", round((3 + 6 + 14 / 16) / (1 + 1 / np.sqrt(2)), 4), "(< 6);")
print("           (6 + 17 + 1.5)/2 =", (6 + 17 + 1.5) / 2, "(<= 13);  37 + 26 sqrt2 =", round(37 + 26 * np.sqrt(2), 3), "(< 74);  74/256 + 169/256 =", round(243 / 256, 4), "(< 1: the contradiction)")
print("All assertions passed.")
