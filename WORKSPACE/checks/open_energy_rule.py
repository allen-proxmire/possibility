"""Exchange 27. The capacitor reversed: the field's energy rule left open.
Trial rules: energy = const * Q^a * d^m * (Lx*Ly)^b   (d = gap, Lx, Ly = plate sides).
Stresses from the energy response (R51); clouds from the amount rule (R47).
The electromagnetic answer is a=2, m=1, b=-1; it is not assumed anywhere.
Units: c = 1. Standard library only."""
def stresses(m, b):                 # in units of the energy density
    return -m, -b, -b               # along the field, across, across
def cloud(v, p_move, tau):          # volume, units: -(2*reckoned energy - turning part)
    return -(2*(1 + v*v*p_move)/(1 - v*v) - tau)

rules = [("a=2 m=1 b=-1", 2, 1, -1), ("a=1 m=1 b=0", 1, 1, 0), ("a=3 m=1 b=-2", 3, 1, -2),
         ("a=1.5 m=1 b=-.5", 1.5, 1, -.5), ("a=2 m=2 b=-2", 2, 2, -2), ("a=2 m=.5 b=-.5", 2, .5, -.5),
         ("a=2 m=-1 b=0", 2, -1, 0), ("a=2 m=3 b=-2", 2, 3, -2)]
print("rule               stresses         along: 0.6c/rest 0.9c/rest   across: 0.6c/rest  0.9c/rest   scale: energy x")
print("                   al  ac  ac                                     (target 2.125)   (9.526)      when all doubled")
for name, a, m, b in rules:
    pa, px, py = stresses(m, b); tau = 1 - pa - px - py
    rest = cloud(0, 0, tau)
    def ratio(v, p):
        return cloud(v, p, tau)/rest if abs(rest) > 1e-12 else float('nan')
    al = (ratio(.6, pa), ratio(.9, pa)); ac = (ratio(.6, px), ratio(.9, px))
    okA = all(abs(x - 1) < 1e-9 for x in al)
    okS = abs(ac[0] - 2.125) < 1e-9 and abs(ac[1] - 1.81/0.19) < 1e-9
    print(f"{name:18s} {pa:+.1f} {px:+.1f} {py:+.1f}   {al[0]:8.3f} {al[1]:8.3f} {'pass' if okA else 'FAIL'}"
          f"   {ac[0]:8.3f} {ac[1]:8.3f} {'pass' if okS else 'FAIL'}     {2.0**(m + 2*b):6.3f}")

print()
print("Each layer of the gap alike, set by charge per area:  energy = area * gap * f(charge/area)")
print("Trial f = (charge/area)^n.  All separations doubled, charge fixed:")
for n in [1, 1.5, 2, 2.5, 3]:
    U = lambda s: (s*s)*s*(1/(s*s))**n          # area*gap*f, with Q = 1
    print(f"   n = {n:<4}  energy x {U(2.0)/U(1.0):.4f}   {'<- halves: no scale of its own' if abs(U(2.0)/U(1.0) - .5) < 1e-12 else ''}")

print()
print("Prediction from n = 2 (not using the earlier charged-cloud numbers), at-rest value set to -400:")
pa, px, py = stresses(1, -1); tau = 1 - pa - px - py; rest = cloud(0, 0, tau)
for lab, p in [("along", pa), ("across", px)]:
    for v in [.6, .9]:
        print(f"   {lab:6s} {v}c   {-400*cloud(v, p, tau)/rest:9.1f}")
print("   earlier, from the geometry round a charge: along -400.0, -400.0; across -850.0, -3810.5")

print()
print("Break: a rule with a built-in scale, f = s^2 (1 + (s/s0)^2), s0 = 1. All separations doubled:")
for s in [0.01, 0.1, 1.0, 3.0]:
    f = lambda x: x*x*(1 + x*x)
    print(f"   charge per area {s:<5} energy x {8*f(s/4)/f(s):.4f}")
