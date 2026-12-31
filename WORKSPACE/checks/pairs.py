"""Exchange 31. Two independent patterns, each of one definite energy.
Each member's arrow lives in a plane and a delay turns it at its own rate.
The joint arrow is built from products of member arrows (alternatives of one
member, the other fixed, add). No complex multiplication is assumed: the
joint space is the plain real product of the two planes, 4 dimensions.
Needs numpy."""
import numpy as np
I2 = np.eye(2); J = np.array([[0., -1], [1, 0]])
X = np.kron(J, I2)            # quarter turn of member A, acting on the pair
Y = np.kron(I2, J)            # quarter turn of member B
P = X @ Y
rot = lambda th: np.cos(th)*I2 + np.sin(th)*J
print("X.X = -1:", np.allclose(X@X, -np.eye(4)), "  Y.Y = -1:", np.allclose(Y@Y, -np.eye(4)),
      "  X, Y commute:", np.allclose(X@Y, Y@X), "  (XY)^2 = +1:", np.allclose(P@P, np.eye(4)))
agree = (np.eye(4) - P)/2      # part where X = Y  (quarter turns agree)
differ = (np.eye(4) + P)/2     # part where X = -Y (quarter turns disagree)
print("on the 'agree' part X = Y:", np.allclose(X@agree, Y@agree), "; on the 'differ' part X = -Y:", np.allclose(X@differ, -Y@differ))
print("dimensions:", int(round(np.trace(agree))), "and", int(round(np.trace(differ))))

def rates(wA, wB, proj):
    G = (wA*X + wB*Y) @ proj
    ev = np.linalg.eigvals(G).imag
    return sorted(set(np.round(np.abs(ev[np.abs(ev) > 1e-12]), 9))) or [0.0]
print()
print("Rate at which the joint pattern turns when the whole experiment is delayed")
print("  member rates    agree part    differ part    energies add requires")
for wA, wB in [(1, 1), (1, 3), (2, 5)]:
    print(f"  {wA}, {wB}            {rates(wA, wB, agree)[0]:<10}    {rates(wA, wB, differ)[0]:<10}     {wA + wB}")

rng = np.random.default_rng(5)
a = rng.normal(size=2); b = rng.normal(size=2); ab = np.kron(a, b)
print()
print("A product arrow a (x) b holds both parts: sizes^2", round(float(ab@agree@ab), 4), "and", round(float(ab@differ@ab), 4),
      " (each half of", round(float(ab@ab), 4), ")")

print()
print("Equal energies; each member makes a quarter turn. Joint pattern against an undelayed alternative (likeness, +1 same, -1 reversed):")
Tq = np.kron(rot(np.pi/2), rot(np.pi/2))
for name, proj in [("agree part only", agree), ("differ part only (rival)", differ), ("whole real product (rival)", np.eye(4))]:
    v = proj @ ab
    print(f"  {name:28s} {float(v @ Tq @ v)/float(v @ v):+.4f}")
print("Turning member A alone a quarter turn versus member B alone:")
for name, proj in [("agree part", agree), ("differ part", differ)]:
    v = proj @ ab; vA = np.kron(rot(np.pi/2), I2) @ v; vB = np.kron(I2, rot(np.pi/2)) @ v
    print(f"  {name:12s} likeness of the two results {float(vA @ vB)/float(v @ v):+.4f}")

print()
print("What the surviving product is. Read each plane's arrow (x, y) as x + iy, only to compare:")
ca, cb = complex(*a), complex(*b)
v = agree @ ab; w = differ @ ab
# coordinates in the agree part: basis e1 = (1,0,0,-1)/sqrt2, e2 = (0,1,1,0)/sqrt2
e1 = np.array([1, 0, 0, -1])/np.sqrt(2); e2 = np.array([0, 1, 1, 0])/np.sqrt(2)
f1 = np.array([1, 0, 0, 1])/np.sqrt(2); f2 = np.array([0, 1, -1, 0])/np.sqrt(2)
print("  agree part :", np.round(np.sqrt(2)*np.array([v@e1, v@e2]), 6), "   a times b            :", np.round([ (ca*cb).real, (ca*cb).imag], 6))
print("  differ part:", np.round(np.sqrt(2)*np.array([w@f1, w@f2]), 6), "   a times b-reflected  :", np.round([(ca.conjugate()*cb).real, (ca.conjugate()*cb).imag], 6))
print("  sizes multiply (odds of independent things multiply):", round(float(2*v@v), 6), "=", round(float((a@a)*(b@b)), 6))

print()
print("Fringe of the pair against a common delay, unequal energies 1 and 3: strengths at each rate")
ds = np.linspace(0, 2*np.pi, 512, endpoint=False)
for name, proj in [("agree part", agree), ("whole real product", np.eye(4))]:
    v = proj @ ab
    fr = np.array([v @ np.kron(rot(1*d), rot(3*d)) @ v for d in ds])/float(v@v)
    h = np.abs(np.fft.rfft(fr))/len(fr)*2
    print(f"  {name:20s}", ", ".join(f"rate {k}: {h[k]:.2f}" for k in range(1, 6) if h[k] > 1e-6))
