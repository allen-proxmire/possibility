"""Exchange 116.  Where could 'inertia equal to rest energy' come from, without the relativistic law, the Dirac algebra or pairing?
Route by a budget: a wave packet's own turning along its route, E - k v with v = dE/dk, is its rest turning m times a
universal function f(v) of its speed.  Then L = -m f(v) is its Lagrangian, and its inertia at rest is -m f''(0).
Run: python3 -I inertia_origin.py"""
import numpy as np
from numpy.linalg import eigvalsh, norm
rng = np.random.default_rng(5); np.set_printoptions(precision=5, suppress=True)
print("1. From a universal slowing function f(v) to the dispersion: k = -m f'(v), E = m (f - v f')")
for name, f, df, kap in (("f = sqrt(1 - v^2)          ", lambda v: np.sqrt(1 - v * v), lambda v: -v / np.sqrt(1 - v * v), 1.0),
                         ("f = 1 - v^2/2 (no top speed)", lambda v: 1 - v * v / 2, lambda v: -v, 1.0),
                         ("f = cos(v)                  ", np.cos, lambda v: -np.sin(v), 1.0),
                         ("f = sqrt(1 - v^2/0.49)      ", lambda v: np.sqrt(1 - v * v / .49), lambda v: -v / .49 / np.sqrt(1 - v * v / .49), 0.49)):
    for m in (0.7, -0.7):
        v = 1e-3; k = -m * df(v); E = m * (f(v) - v * df(v)); print(f"   {name} m = {m:+.1f}: m x curvature of E(k) at rest = {m * 2 * (E - m) / k**2:.5f}   (-1/f''(0) = {kap})")
print("   the rest energy times the curvature is the same number for every m of either sign: it is fixed by f alone.")
print("\n2. Is the premise met by waves we have?  Own turning E - k dE/dk, divided by m, against speed, for each branch")
def branches(M, A, ks):
    out = []
    for k in ks:
        h = 1e-5; E = eigvalsh(M + k * A); v = (eigvalsh(M + (k + h) * A) - eigvalsh(M + (k - h) * A)) / (2 * h); out.append((E, v))
    return out
X = np.array([[0, 1], [1, 0.]]); Z = np.diag([1., -1])
for label, M, A in (("two rates 1, -1, passing of strength 1 (Dirac's form)  ", 1.0 * Z, X),
                    ("two rates 1, -1, passing of strength 0.7             ", 1.0 * Z, 0.7 * X),
                    ("three rates 3, 1.5, -1 (right inertia, speed 1.22)   ", np.diag([3., 1.5, -1.]), np.array([[0, 0, np.sqrt(2 / 3)], [0, 0, np.sqrt(5 / 6)], [np.sqrt(2 / 3), np.sqrt(5 / 6), 0]]))):
    m0 = np.sort(np.diag(M)); rows = []
    for k in (0.05, 0.3, 1.0):
        E, v = branches(M, A, [k])[0]; rows.append(" ".join(f"(v={vv:+.3f}: {(e - k * vv) / mm:.4f})" for e, vv, mm in zip(E, v, m0)))
    print(f"   {label}"); [print("       k =", kk, ":", r) for kk, r in zip((0.05, 0.3, 1.0), rows)]
print("   Dirac's form: every branch gives the same function sqrt(1 - v^2) of its speed. Strength 0.7: the same function of v/0.7.")
print("   three lopsided rates: the branches give different functions of speed. They share only the curvature at rest.")
print("\n3. Two rates and one proportion, nothing about speed assumed (the earlier argument 'opposites traced', re-derived)")
for (d1, d2, kap) in ((1, 1, 0.49), (2, 2, 1.7), (3, 3, 0.2)):
    Q, _ = np.linalg.qr(rng.normal(size=(d1, d1)) + 1j * rng.normal(size=(d1, d1))); A = np.zeros((d1 + d2, d1 + d2), complex); A[:d1, d1:] = np.sqrt(kap) * Q; A[d1:, :d1] = np.sqrt(kap) * Q.conj().T
    M = np.diag(np.r_[np.ones(d1), -np.ones(d2)]); E = lambda k: eigvalsh(M + k * A); curv = (E(1e-3) + E(-1e-3) - 2 * E(0)) / 1e-6
    print(f"   {d1}+{d2} states at +1 and -1, proportion kappa = {kap}: m x curvature = {np.round(np.diag(M).real[np.argsort(np.diag(M).real)] * curv, 4)} ; top speed^2 = {norm(A, 2)**2:.4f} = kappa")
print("   with two rates the proportion IS the square of that matter's own limiting speed. It is not a further input.")
print("   (that two rates with one proportion must be opposite, in equal numbers, is the rank argument checked in note 102.)")
