"""Exchange 109. Persistence and change, with signs alone and with the angle.
'Signs alone': real contributions, odds are squares, every direction can be asked about,
change is a steady real turning exp(tA), A antisymmetric.  'With the angle': exp(-iHt), H symmetric.
Run: python3 -I persistence_and_change.py"""
import numpy as np
rng = np.random.default_rng(7); np.set_printoptions(precision=4, suppress=True)
ts = np.linspace(0, 40, 4001)
def flow_real(A):
    w, V = np.linalg.eig(A); Vi = np.linalg.inv(V); return lambda v: ((V[None] * np.exp(np.outer(ts, w))[:, None, :]) @ (Vi @ v))
def flow_angle(H):
    w, V = np.linalg.eigh(H); return lambda v: ((V[None] * np.exp(-1j * np.outer(ts, w))[:, None, :]) @ (V.conj().T @ v))
def swing(path, qs):                       # greatest change, over time, in the odds of any of the questions qs
    return max(np.ptp(np.abs(path @ q.conj())**2) for q in qs)
def questions(n, cplx=False, k=60):
    qs = rng.normal(size=(k, n)) + (1j * rng.normal(size=(k, n)) if cplx else 0); qs = list(qs / np.linalg.norm(qs, axis=1)[:, None])
    return qs + list(np.eye(n))

print("1. GPT's case: three real contributions, steady turning about (1,1,1).")
A = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0.]]) / np.sqrt(3); f = flow_real(A); Q = questions(3)
e = np.ones(3) / np.sqrt(3); a = np.array([1., 0, 0])
print(f"   the equal pattern: greatest swing in any odds {swing(f(e).real, Q):.1e}   (it persists; GPT is right)")
print(f"   the first alternative alone: {swing(f(a).real, Q):.3f}")
u = np.array([1., -1, 0]) / np.sqrt(2)
print(f"   equal pattern combined with another pattern: the combination's odds swing {swing(f((e + u) / np.sqrt(2)).real, Q):.3f}; with the equal part removed, the other swings {swing(f(u).real, Q):.3f}")
print("   the equal pattern's own contribution to every combination stays exactly as it was:", np.allclose(f(e).real, e))

print("\n2. Signs alone, in general: what persists is exactly what the law leaves wholly alone.")
for n in (3, 4, 5, 6, 7):
    M = rng.normal(size=(n, n)); A = M - M.T
    if n == 6: A[:, :2] = 0; A[:2, :] = 0          # a law that leaves two alternatives alone
    f = flow_real(A); Q = questions(n); w, V = np.linalg.eigh(A @ A.T); ker = V[:, w < 1e-9]
    out = [swing(f(v / np.linalg.norm(v)).real, Q) for v in rng.normal(size=(40, n))]
    inn = max([swing(f(ker @ c).real, Q) for c in rng.normal(size=(20, ker.shape[1]))]) if ker.shape[1] else None
    print(f"   {n} alternatives: left alone by the law: {ker.shape[1]} ; swing of combinations of those " + (f"{inn:.1e}" if inn is not None else "(none)") + f" ; least swing of 40 other patterns {min(out):.3f}")
print("   so persistent patterns never change in any relationship to one another, and nothing else persists.")

print("\n3. With the angle: every pattern is made of persistent ones, and all change is change between them.")
for n in (2, 3, 5):
    M = rng.normal(size=(n, n)); H = M + M.T; f = flow_angle(H); Q = questions(n, True); w, V = np.linalg.eigh(H)
    print(f"   {n} alternatives: {n} persistent patterns, greatest swing {max(swing(f(V[:, k]), Q) for k in range(n)):.1e} ; two of them combined swing {swing(f((V[:, 0] + V[:, 1]) / np.sqrt(2)), Q):.3f}")

print("\n4. GPT's arrangement: device, steady passage, device reversed.  Device: the even split D (a real, signs-only device).")
D = np.array([[1, 1], [1, -1.]]) / np.sqrt(2); g = 1.0
print("   D is real and undoes itself:", np.allclose(D @ D, np.eye(2)))
Ar = np.array([[0, -g], [g, 0.]]); H = np.array([[0, g], [g, 0.]])
def Ur(t): return np.array([[np.cos(g * t), -np.sin(g * t)], [np.sin(g * t), np.cos(g * t)]])
def Uc(t): w, V = np.linalg.eigh(H); return V @ np.diag(np.exp(-1j * w * t)) @ V.T
tt = np.linspace(0, 6, 601)
for name, U in (("signs alone   ", Ur), ("with the angle", Uc)):
    own = np.ptp([abs((D @ U(t) @ D @ np.array([1., 0]))[0])**2 for t in tt])          # route 1 alone: does it stay on route 1?
    comb = [abs((D @ D @ U(t) @ D @ D @ np.array([1., 0]))[0])**2 for t in tt]         # both routes, recombined by a second split
    both = [abs((D @ (D @ U(t) @ D) @ D @ np.array([1., 0]))[0])**2 for t in tt]
    print(f"   {name}: swing in a lone route's own odds {own:.3f} ; swing in the odds after the routes are recombined {np.ptp(both):.3f}")
print("   with the angle the arrangement is: each route kept, turned at rates", np.round(np.linalg.eigvalsh(H), 2), "-> nothing passes between routes, and how they combine changes.")
print("   with signs alone the same arrangement simply passes possibility between the two routes.")

print("\n5. Complete cancellation with more than one rate (correcting result 793).")
def closest(rates, T=60, n=600001):
    t = np.linspace(1e-6, T, n); d = np.sqrt(sum(2 + 2 * np.cos(r * t) for r in rates) / len(rates)); i = np.flatnonzero(d < d.min() + 1e-4)[0]; return d[i], t[i]
for rates in ((1, 3), (1, 3, 5), (3, 5), (1, 2), (1, 2, 3), (2, 6), (1, 2 ** 0.5)):
    d, t = closest(rates); print(f"   rates {tuple(round(float(r), 3) for r in rates)}: closest approach to the exact opposite {d:.4f} at t = {t:.4f}" + ("   reached" if d < 1e-4 else ""))
print("   reached exactly when every rate present is an odd multiple of one common rate, and no part is left alone.")

print("\n6. Kinds of persistence.")
print("   an unsorted even collection of the two alternatives, signs alone, passage going on: odds of every question stay 1/2:",
      np.allclose([[0.5 * (q @ Ur(t) @ np.array([1., 0]))**2 + 0.5 * (q @ Ur(t) @ np.array([0, 1.]))**2 for t in tt[::50]] for q in questions(2)], 0.5))
Hd = np.diag([0., 1.]); fa = flow_angle(Hd); v = np.array([1, 1]) / np.sqrt(2)
print(f"   with the angle, two alternatives with no passage and unequal rates: odds of each alternative swing {swing(fa(v), list(np.eye(2))):.1e} ; odds of 'sum or difference' swing {swing(fa(v), [np.array([1, 1]) / np.sqrt(2)]):.3f}")

print("\n7. A break: signs alone, a ring of 5 places, a steady law that carries every pattern round whole.")
S = np.roll(np.eye(5), 1, axis=0); w, V = np.linalg.eig(S); A5 = (V @ np.diag(np.log(w)) @ np.linalg.inv(V))
print("   the law's generator is real:", np.allclose(A5.imag, 0), "; and only turns:", np.allclose(A5.real, -A5.real.T))
lump = np.array([0.1, 0.7, 0.6, 0.2, 0.0]); lump /= np.linalg.norm(lump)
def at(t): return (V @ np.diag(np.exp(np.log(w) * t)) @ np.linalg.inv(V) @ lump).real
print("   a lump at time 0:", at(0)); print("   at time 1:       ", at(1)); print("   at time 2:       ", at(2))
print(f"   its form persists exactly at whole steps; its odds at a given place swing {np.ptp([at(t)[1]**2 for t in np.linspace(0, 5, 501)]):.3f}")
print("   so signs alone do allow a thing that keeps its form while its relationship to places changes: by passage.")
