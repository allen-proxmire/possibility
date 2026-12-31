"""Exchange 25. Binding and tension.
Stress taken as: minus the change of energy per fractional stretch of the
separations, the pattern otherwise left alone (slow, no heat in or out).
Units: c = 1. Standard library only."""
from math import sqrt

def slope(E, L, h=1e-6):            # L dE/dL
    return L*(E(L*(1+h)) - E(L*(1-h)))/(2*L*h)

print("1. Ideal spring, natural length 1, stiffness 1")
U = lambda L: 0.5*(L-1)**2
for name, L in [("stretched", 1.1), ("compressed", 0.9)]:
    print(f"   {name:10s} stored energy {U(L):.4f}   stress x length {-slope(U, L):+.4f}")

print("2. Free thing in a region of size L, keeping its count of waves (momentum ~ 1/L)")
print("   speed    -L dE/dL / E    travel share v^2")
for m, p in [(1, 0.0), (1, 0.5), (1, 2.0), (1, 20.0), (0, 1.0)]:
    E = lambda L: sqrt(m*m + (p/L)**2)
    v2 = p*p/(m*m + p*p)
    print(f"   {sqrt(v2):.4f} {-slope(E, 1.0)/E(1.0):14.4f} {v2:14.4f}")

print("3. Energy that goes as a power of the separation: E = c L^n")
for label, n, c in [("light in a box, n=-1", -1, 1), ("inverse-distance binding, n=-1, E<0", -1, -1),
                    ("cold matter, n=0", 0, 1), ("slow confined thing, n=-2", -2, 1),
                    ("the same per volume when stretched, n=+3 (all three ways)", 3, 1)]:
    E = lambda L: c*L**n
    print(f"   {label:58s} stress sum / energy = {-slope(E, 1.0)/E(1.0):+.3f}")

print("4. A bound thing: motion from confinement 1/(2a^2), inverse-distance binding -1/a")
E = lambda a: 0.5/a**2 - 1/a
K = lambda a: 0.5/a**2; B = lambda a: -1/a
lo, hi = 1.0, 5.0                      # find the stretched size with the same energy as a = 0.9
for _ in range(80):
    mid = (lo+hi)/2
    lo, hi = (mid, hi) if E(mid) < E(0.9) else (lo, mid)
for name, a in [("relaxed", 1.0), ("compressed", 0.9), ("stretched", lo)]:
    print(f"   {name:10s} size {a:.4f}  energy {E(a):+.5f}  motion {K(a):.4f}  binding {B(a):+.4f}"
          f"  stress x size {-slope(E, a):+.4f}  2*motion+binding {2*K(a)+B(a):+.4f}")

print("5. Same, but binding that is not inverse-distance: a spring, energy a^2/2")
E2 = lambda a: 0.5/a**2 + 0.5*a*a
for name, a in [("relaxed", 1.0), ("compressed", 0.8), ("stretched", 1.25)]:
    Kq, Bq = 0.5/a**2, 0.5*a*a
    print(f"   {name:10s} energy {E2(a):.5f}  motion {Kq:.4f}  binding energy {Bq:+.4f}"
          f"  stress x size {-slope(E2, a):+.4f}  2*motion+binding {2*Kq+Bq:+.4f}  2*motion-2*binding {2*Kq-2*Bq:+.4f}")
