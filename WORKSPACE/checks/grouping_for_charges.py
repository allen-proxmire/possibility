"""Exchange 29. Rechecking the shape-factor rule; grouping for charges;
directions. Units: c = 1. Standard library only."""
from math import sqrt, cos, cosh, pi, copysign

print("1. The shape-factor rule of exchange 28, along-the-field test at several gaps (plate 1 x 1)")
U = lambda Q, d, x, y: Q*Q*d/(x*y)*(1 + 5*(d/sqrt(x*y) - 0.1)**2)
def along(U, d, h=1e-6):
    u = U(1, d, 1, 1)
    al = -(U(1, d*(1+h), 1, 1) - U(1, d*(1-h), 1, 1))/(2*h)/u
    ac = -(U(1, d, 1+h, 1) - U(1, d, 1-h, 1))/(2*h)/u
    tau = 1 - al - 2*ac
    cl = lambda v, p: -(2*(1 + v*v*p)/(1 - v*v) - tau)
    return al, cl(.6, al)/cl(0, 0), cl(.9, al)/cl(0, 0)
print("   gap    pull along / energy   cloud 0.6c / rest   0.9c / rest    (want -1, 1, 1)")
for d in [0.05, 0.1, 0.2, 0.4]:
    a, r6, r9 = along(U, d)
    print(f"   {d:<5} {a:14.4f} {r6:18.4f} {r9:14.4f}")

print()
print("2. A nonlinear way of combining contributions along a line:  a (+) b = cube root of (a^3 + b^3)")
cr = lambda x: copysign(abs(x)**(1/3), x)
op = lambda a, b: cr(a**3 + b**3)
a, b, c, lam = 0.7, -1.9, 2.3, 3.7
print(f"   grouping:     (a+b)+c = {op(op(a,b),c):.6f}   a+(b+c) = {op(a,op(b,c)):.6f}")
print(f"   order:        a+b = {op(a,b):.6f}   b+a = {op(b,a):.6f}")
print(f"   cancellation: a+(-a) = {op(a,-a):.6f}")
print(f"   scale:        (ka)+(kb) = {op(lam*a,lam*b):.6f}   k(a+b) = {lam*op(a,b):.6f}")
print("   N equal charges at one place, each contributing 1 to the push on a small test charge:")
for N in [1, 2, 8, 27]:
    tot = 0.0
    for _ in range(N): tot = op(tot, 1.0)
    print(f"      N = {N:<3} cube rule {tot:.4f}    plain adding {N}")

print()
print("3. Directions. Two equal contributions at angle t either side of a line: resultant = 2 x size x g(t).")
print("   Grouping requires g(s+t) + g(s-t) = 2 g(s) g(t). Candidates:")
cands = [("cos t", lambda t: cos(t)), ("cos 3t", lambda t: cos(3*t)), ("cos 5t", lambda t: cos(5*t)),
         ("cosh t", lambda t: cosh(t)), ("1 (ignore direction)", lambda t: 1.0), ("1 - 2t/pi", lambda t: 1 - 2*t/pi)]
for name, g in cands:
    worst = max(abs(g(s+t) + g(s-t) - 2*g(s)*g(t)) for s in [.1,.4,.9,1.3] for t in [.2,.5,.7])
    opp = g(pi/2)
    early = [round(k*pi/200, 4) for k in range(1, 100) if g(k*pi/200)*g((k-1)*pi/200) < 0 or abs(g(k*pi/200)) < 1e-12]
    print(f"   {name:22s} equation error {worst:.1e}   exact opposites cancel: {'yes' if abs(opp) < 1e-12 else 'no':3s}"
          f"   cancels before opposite: {'at ' + str(early[0]) + ' rad' if early else 'never'}")
