"""Exchange 38. (1) Is an energy valley under stretching enough for binding?
A finite-depth attraction. (2) Can a bound thing's own internal activity settle
where it is?  Units: hbar = 1. Needs numpy."""
import numpy as np
# ---------- 1. finite-depth attraction, separation coordinate r, reduced mass 1/2
N, L = 1400, 140.0
r = np.linspace(-L, L, N); dr = r[1] - r[0]
def hamiltonian(V0, a=1.0):
    V = -V0*np.exp(-r*r/(2*a*a))
    main = 2.0/dr**2 + V                    # kinetic: -(1/(2*mu)) d2/dr2 with mu = 1/2  ->  -d2/dr2
    H = np.diag(main) + np.diag(-np.ones(N-1)/dr**2, 1) + np.diag(-np.ones(N-1)/dr**2, -1)
    return H, V
def norm(p): return p/np.sqrt(np.sum(np.abs(p)**2)*dr)
def energy(p, H): return float(np.real(np.vdot(p, H @ p))*dr)
print("1. Finite-depth attraction (depth V0, width 1). Trial patterns stretched by a factor k.")
for V0, shape in [(2.0, "even"), (0.6, "even"), (2.0, "odd")]:
    H, V = hamiltonian(V0); E, W = np.linalg.eigh(H); W = W/np.sqrt(dr)
    nb = int(np.sum(E < 0))
    base = (lambda k: norm(np.exp(-r*r/(4*k*k)))) if shape == "even" else (lambda k: norm(r*np.exp(-r*r/(4*k*k))))
    ks = np.linspace(0.3, 6, 115); Es = np.array([energy(base(k), H) for k in ks])
    i = int(np.argmin(Es)); kmin = ks[i]; p = base(kmin)
    interior = 0 < i < len(ks) - 1
    c = W.T @ p*dr; bound = float(np.sum(np.abs(c[:nb])**2))
    T = 25.0; pt = W @ (np.exp(-1j*E*T)*c)
    out = float(np.sum(np.abs(pt[np.abs(r) > 12])**2)*dr)
    print(f"   depth {V0}, {shape:4s} pattern: bound states of the attraction {nb};"
          f" valley at k = {kmin:.2f} ({'a true minimum' if interior else 'no minimum inside the range'}), average energy there {Es[i]:+.4f}")
    print(f"      part of the pattern that is held {bound:.4f};  odds of separation beyond 12 after time {T:.0f}: {out:.4f}")

# ---------- 2. location of a bound thing
print()
print("2a. How slowly a free centre spreads: time for its spread to double, 2 M s^2 / hbar")
hbar = 1.054571817e-34
for name, M, sgm in [("electron, placed to 1 nm", 9.109e-31, 1e-9), ("large molecule (1e-24 kg), 1 nm", 1e-24, 1e-9),
                     ("dust grain (1e-15 kg), 1 nm", 1e-15, 1e-9), ("dust grain (1e-15 kg), 1 micron", 1e-15, 1e-6),
                     ("one gram, 1 micron", 1e-3, 1e-6)]:
    t = 2*M*sgm**2/hbar
    print(f"   {name:34s} {t:10.3e} s" + (f"  ({t/3.156e7:.2e} years)" if t > 3e7 else ""))

print()
print("2b. The whole thing on two routes. Fringe of the centre when the routes are recombined.")
print("   (i) every internal relationship evolves identically on both routes: fringe 1.000 at all times (the pattern stays a product)")
ts = [0, 1, 2, 3.1416, 4, 6.2832]
print("   (ii) one internal relationship turns at a different rate on the two routes (difference d = 1):")
print("        time   " + "  ".join(f"{t:6.3f}" for t in ts))
print("        fringe " + "  ".join(f"{abs(np.cos(t/2)):6.3f}" for t in ts) + "   odds of each route: 0.5, 0.5 throughout")
rng = np.random.default_rng(4)
for n in [3, 10, 30, 100]:
    d = rng.uniform(0.5, 1.5, n)
    vis = lambda t: float(np.prod(np.abs(np.cos(d*t/2))))
    tt = np.linspace(0.01, 2000, 400001); v = np.prod(np.abs(np.cos(np.outer(tt, d)/2)), axis=1)
    late = v[tt > 20]
    print(f"   (iii) {n:3d} internal relationships, differing rates: fringe at t=1 {vis(1):.3f}, t=3 {vis(3):.2e};"
          f" largest return between t=20 and t=2000: {late.max():.2e}")
print("   In every case the odds of the two routes stay 0.5, 0.5 and the whole pattern still holds both.")
