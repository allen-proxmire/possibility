"""Exchange 53. (1) One web, ALL destinations: are total odds and the relation
between two patterns kept? (2) Light from a finite emission. (3) Passage that
depends on the source's motion, against history-independence.
Needs numpy."""
import numpy as np
rng = np.random.default_rng(41)

print("1. One web. Earlier places and later places scattered at random round a ring of length 200.")
print("   Each later place receives from the earlier places it is near to (after the travel), weight falling off over a width 0.5.")
Lc, tau, wd, s0 = 200.0, 37.3, 0.5, 15.0
def web(N):
    return np.sort(rng.uniform(0, Lc, N)), np.sort(rng.uniform(0, Lc, N))
def apply(ya, xb, a):
    out = np.zeros(len(xb), dtype=complex)
    ext_y = np.concatenate([ya - Lc, ya, ya + Lc]); ext_a = np.concatenate([a, a, a])
    lo = np.searchsorted(ext_y, xb - tau - 5*wd); hi = np.searchsorted(ext_y, xb - tau + 5*wd)
    for i in range(len(xb)):
        d = xb[i] - tau - ext_y[lo[i]:hi[i]]
        out[i] = np.sum(np.exp(-d*d/(2*wd*wd))*ext_a[lo[i]:hi[i]])
    return out
def pattern(y, k): return np.exp(-((y - 100.0)**2)/(2*s0*s0))*np.exp(1j*k*y)
print("   places in each layer   total odds after / before          relation between two patterns: size before -> after     change of angle")
for N in [400, 4000, 40000]:
    rho = N/Lc; mu = rho*np.sqrt(2*np.pi)*wd; var = rho*np.sqrt(np.pi)*wd; c2 = 1/(mu*mu + var)
    res = []
    for trial in range(3):
        ya, xb = web(N); a1, a2 = pattern(ya, 0.30), pattern(ya, 0.35)
        b1, b2 = apply(ya, xb, a1), apply(ya, xb, a2)
        sm = lambda k: np.exp(k*k*wd*wd)            # the rule's own smoothing of a pattern of that wavelength, removed
        r1 = sm(0.30)*c2*np.vdot(b1, b1).real/np.vdot(a1, a1).real; r2 = sm(0.35)*c2*np.vdot(b2, b2).real/np.vdot(a2, a2).real
        o_before = np.vdot(a1, a2)/np.sqrt(np.vdot(a1, a1).real*np.vdot(a2, a2).real)
        o_after = np.vdot(b1, b2)/np.sqrt(np.vdot(b1, b1).real*np.vdot(b2, b2).real)
        extra = np.angle(o_after/o_before)
        res.append((r1, r2, abs(o_before), abs(o_after), extra))
    for r in res:
        print(f"   {N:8d}            {r[0]:.4f}, {r[1]:.4f}                       {r[2]:.4f} -> {r[3]:.4f} {r[4]:28.4f}")
print("   For comparison, the scatter at ONE destination is about", ", ".join(f"{np.sqrt(np.sqrt(np.pi)*wd*N/Lc)/(np.sqrt(2*np.pi)*wd*N/Lc):.2f}" for N in (400, 4000, 40000)), "of the total there.")

print()
print("   Can the rule be made to keep odds exactly in this one web? Rescale it on the web as a whole (N = 400):")
ya, xb = web(400)
ext = (xb[:, None] - tau - ya[None, :] + Lc/2) % Lc - Lc/2
M = np.exp(-ext*ext/(2*wd*wd))
Uu, sv, Vh = np.linalg.svd(M); U = Uu @ Vh
a1, a2 = pattern(ya, 0.30), pattern(ya, 0.35)
print(f"      spread of the original rule's stretching factors: smallest {sv.min():.2e}, largest {sv.max():.3f}")
print(f"      rescaled rule: total odds after / before {np.vdot(U @ a1, U @ a1).real/np.vdot(a1, a1).real:.12f};  relation kept exactly: {np.allclose(np.vdot(U @ a1, U @ a2), np.vdot(a1, a2))}")
close = np.abs(ext) < 0.05
print(f"      weight between places at (nearly) the same separation: original rule varies by {np.std(M[close])/np.mean(M[close]):.3f}; rescaled rule by {np.std(U[close])/abs(np.mean(U[close])):.3f}")

print()
print("2. Light from a finite emission at one event. Places on its route between the source and a receiver a distance r away")
print("   (density 20 per unit of space-time, near = interval^2 < 0.25):")
rho, eps = 20.0, 0.25
for r in [10, 100, 1000, 10000]:
    cnt = []
    for _ in range(200):
        n = rng.poisson(rho*r*1.0); dx = rng.uniform(0, r, n); dt = dx + rng.uniform(0, 1.0, n)   # back along the route from the receiver
        cnt.append(np.sum((dt*dt - dx*dx < eps) & (dt - dx < 0.1/1.0)))
    print(f"      r = {r:6d}:  {np.mean(cnt):6.2f} places  (finite; there are none before the emission)")

print()
print("3. Suppose light's passage is weighted by its SOURCE's own time. Two beams, identical now (same frequency, same direction),")
print("   one from a source at rest, one from a source that was moving (rapidity 1.5) and emitted at a frequency that arrives the same.")
T = 10.0
def total(eta_s, X, trials=400):
    v = []
    for _ in range(trials):
        n = rng.poisson(rho*2*X*1.0); dx = rng.uniform(-X, X, n); dt = np.abs(dx) + rng.uniform(0, 1.0, n)
        k = (dt*dt - dx*dx) < eps; dt, dx = dt[k], dx[k]
        own = np.cosh(eta_s)*dt - np.sinh(eta_s)*dx
        v.append(np.sum(np.exp(-own/T)*np.exp(-1j*(dt - dx))))
    v = np.array(v); return v.mean(), np.std(v)/np.sqrt(trials)
for eta_s in [0.0, 1.5]:
    m_, e_ = total(eta_s, 12*T*np.exp(abs(eta_s)))
    print(f"      source rapidity {eta_s}:  total at a destination {m_.real:+.3f}{m_.imag:+.3f}i  (+/- {e_:.3f})")
