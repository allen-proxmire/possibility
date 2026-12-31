"""Exchange 37. Binding and relationship. Two distinguishable patterns on a line,
equal masses m = 1, hbar = 1. Centre X = (x1 + x2)/2, separation r = x1 - x2.
'Relationship' = 1 - (definiteness of one member alone), 0 for a product (R60).
Needs numpy."""
import numpy as np
N, L = 400, 40.0
x = np.linspace(-L, L, N); dx = x[1] - x[0]
X1, X2 = np.meshgrid(x, x, indexing="ij"); Xc = (X1 + X2)/2; Rr = X1 - X2
def gauss_free(u, var0, mass, t):                 # freely spreading packet, started with variance var0
    a = var0 + 1j*t/(2*mass)                       # complex width: variance grows as var0 + (t/(2 mass))^2/var0
    return (2*np.pi*a*a.conjugate()/var0)**-0.25*np.exp(-u*u/(4*a))*np.exp(0j)
def measures(psi):
    psi = psi/np.sqrt(np.sum(np.abs(psi)**2)*dx*dx)
    P = np.abs(psi)**2*dx*dx
    m = lambda f: float(np.sum(P*f))
    vX = m(Xc**2) - m(Xc)**2; vr = m(Rr**2) - m(Rr)**2
    sv = np.linalg.svd(psi*dx, compute_uv=False); pur = float(np.sum(sv**4))
    return vX, vr, 1 - pur

s2 = 1.0                                           # variance of the separation in the bound pattern
bound_rel = lambda: np.exp(-Rr**2/(4*s2))
print("A. Bound pair, no external confinement. Centre free to spread; separation held by the attraction.")
print("   Centre started with exactly the spread independence needs (variance of X = variance of r / 4).")
print("   time    var of centre   var of separation   relationship")
for t in [0, 1, 2, 4, 8]:
    psi = gauss_free(Xc, s2/4, 2.0, t)*bound_rel()
    vX, vr, rel = measures(psi); print(f"   {t:4.1f} {vX:13.3f} {vr:16.3f} {rel:15.4f}")
print("   Centre started sharper or broader than that:")
for v0 in [0.05, 0.25, 1.0, 4.0]:
    vX, vr, rel = measures(gauss_free(Xc, v0, 2.0, 0)*bound_rel()); print(f"   var of centre {vX:5.2f}   var of separation {vr:5.2f}   relationship {rel:.4f}")

print()
print("B. For independent patterns, spreads add. Limits on the centre's spread, given the separation's, masses m1, m2:")
for m1, m2 in [(1, 1), (1, 3), (1, 1836)]:
    mu1, mu2 = m1/(m1 + m2), m2/(m1 + m2)
    print(f"   masses {m1}:{m2}   var of centre must lie between {min(mu1, mu2)**2:.2e} and {max(mu1, mu2)**2:.4f} times var of separation")
worst = 0; rng = np.random.default_rng(2)
for _ in range(200):                               # random independent pairs (products of two packets)
    a, b, c, d = rng.uniform(.3, 3, 2).tolist() + rng.uniform(-3, 3, 2).tolist()
    psi = np.exp(-(X1 - c)**2/(4*a))*np.exp(-(X2 - d)**2/(4*b))*np.exp(1j*(0.7*X1 - 0.4*X2))
    vX, vr, rel = measures(psi); worst = max(worst, rel)
print(f"   200 random independent pairs: relationship at most {worst:.1e}")

print()
print("C. Unbound and independent: two free packets. Separation spreads; relationship stays nil.")
for t in [0, 2, 8]:
    psi = gauss_free(X1 - 3, 0.5, 1.0, t)*gauss_free(X2 + 3, 0.5, 1.0, t)
    vX, vr, rel = measures(psi); print(f"   time {t:3.0f}   var of separation {vr:8.3f}   relationship {rel:.4f}")

print()
print("D. Related and unbound: the bound pair of A at time 4, then the attraction is removed.")
print("   Each member then moves freely by itself. time counted from the removal:")
for t in [0, 1, 2, 4]:
    centre = gauss_free(Xc, s2/4, 2.0, 4 + t)       # the centre was free all along
    rel_part = gauss_free(Rr, s2, 0.5, t)           # separation: reduced mass 1/2, now free
    vX, vr, rel = measures(centre*rel_part); print(f"   time {t:3.0f}   var of separation {vr:8.3f}   relationship {rel:.4f}")

print()
print("E. What holds: energy of the separation part when every separation is stretched by a factor k (R51)")
K, U = 1/(8*0.5*s2)*1.0, None                      # motion energy of the separation: hbar^2/(8 mu var), mu = 1/2
K = 1/(8*0.5*s2); Ubind = K                        # harmonic attraction at balance: binding part equals motion part
print("   k      bound: motion/k^2 + binding*k^2    pull part of stress    after removal: motion/k^2   pull part")
for k in [0.8, 0.9, 1.0, 1.1, 1.25]:
    print(f"   {k:4.2f} {K/k**2 + Ubind*k**2:22.4f} {-2*Ubind*k**2:22.4f} {K/k**2:22.4f} {0.0:14.1f}")
