"""Exchange 28. 'Every layer alike' split in two.
 S: identical arrangements joined side by side: energies add.
 G: each additional thickness of gap adds the same energy.
Tests from before: cloud ratio along, cloud ratio sideways, uniform scaling.
Units: c = 1. Standard library only."""
from math import sqrt, log, pi

def tests(U, Q=1.0, d=0.1, Lx=1.0, Ly=1.0, h=1e-6):
    u = U(Q, d, Lx, Ly)
    al = -(U(Q, d*(1+h), Lx, Ly) - U(Q, d*(1-h), Lx, Ly))/(2*h)/u       # stress along / energy density
    ac = -(U(Q, d, Lx*(1+h), Ly) - U(Q, d, Lx*(1-h), Ly))/(2*h)/u
    tau = 1 - al - 2*ac
    cl = lambda v, p: -(2*(1 + v*v*p)/(1 - v*v) - tau)
    along = cl(.6, al)/cl(0, 0); side = cl(.6, ac)/cl(0, 0)
    scale = U(Q, 2*d, 2*Lx, 2*Ly)/u
    S = U(2*Q, d, 2*Lx, Ly)/u            # two joined side by side: should be 2
    G = (U(Q, 3*d, Lx, Ly) - U(Q, 2*d, Lx, Ly))/(U(Q, 2*d, Lx, Ly) - U(Q, d, Lx, Ly))   # should be 1
    return along, side, scale, S, G

rules = [
 ("charge^2 gap / area",                       lambda Q, d, x, y: Q*Q*d/(x*y)),
 ("charge^3 gap / area",                       lambda Q, d, x, y: Q**3*d/(x*y)),
 ("charge^4 gap / area",                       lambda Q, d, x, y: Q**4*d/(x*y)),
 ("charge^2 gap/area x shape factor",          lambda Q, d, x, y: Q*Q*d/(x*y)*(1 + 5*(d/sqrt(x*y) - 0.1)**2)),
]
print("rule                                along   sideways  all doubled  joined side by side  next thickness")
print("                                 (want 1) (want 2.125) (want 0.5)     (S wants 2)        (G wants 1)")
for name, U in rules:
    a, s, sc, S, G = tests(U)
    print(f"{name:34s} {a:6.3f} {s:9.3f} {sc:10.3f} {S:16.3f} {G:16.3f}")

print()
print("Does the pattern at a place care how much arrangement lies elsewhere?")
print("Each bit of charge contributes as 1/distance^p; contributions add. Sheet of radius R, point at height h above its centre.")
def field(p, R, h, n=200000):
    tot = 0.0
    for i in range(n):                   # rings, midpoint rule in log-ish spacing
        r = R*(i + .5)/n
        tot += h/(r*r + h*h)**((p + 1)/2)*2*pi*r*(R/n)
    return tot
print("  p    R=10,h=0.1   R=100,h=0.1   R=100,h=0.2    wider sheet matters?   height matters?")
for p in [1, 2, 3]:
    f1, f2, f3 = field(p, 10, .1), field(p, 100, .1), field(p, 100, .2)
    print(f"  {p} {f1:12.4f} {f2:13.4f} {f3:13.4f} {'yes' if abs(f2/f1 - 1) > .02 else 'no':>16s} {'yes' if abs(f3/f2 - 1) > .02 else 'no':>20s}")

print()
print("Adding energies versus adding contributions (energy = square of the summed contribution, per volume)")
E = 1.0
print(f"  one arrangement:                          {E*E:.1f}")
print(f"  two side by side (different places):      {E*E + E*E:.1f}   energies add")
print(f"  two overlaid (same place, same sense):    {(E + E)**2:.1f}   contributions add first; cross term {2*E*E:.1f}")
print(f"  two overlaid (same place, opposite):      {(E - E)**2:.1f}   cross term {-2*E*E:.1f}")
