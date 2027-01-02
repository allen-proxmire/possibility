"""Exchange 111. The ring of four, one fixed law, two persistent patterns with opposite link terms.
da/dt = k(d-b), db/dt = k(a-c), dc/dt = k(b-d), dd/dt = k(c-a).   Signs alone throughout parts 1-7.
Run: python3 -I four_ring_direction.py"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)
k = 1.0; S = np.roll(np.eye(4), 1, axis=0)          # S carries member n to n+1
A = k * (S - S.T); C = S + S.T                      # the law; and the neighbour-product form (link terms are k * psi C psi / 4 per link)
x = np.array([1, 1, 1, 1.]) / 2; y = np.array([1, -1, 1, -1.]) / 2
def U(G, t): w, V = np.linalg.eig(G); return (V @ np.diag(np.exp(w * t)) @ np.linalg.inv(V)).real
def links(v, kk=k): return np.array([2 * kk * v[n] * v[(n + 1) % 4] for n in range(4)])

print("1. Verification.")
print("   law applied to x:", A @ x, " to y:", A @ y, " -> both stationary")
print("   odds of each member: x", x**2, " y", y**2)
print("   link terms a->b, b->c, c->d, d->a:  x", links(x), "  y", links(y), " ; overlap of x and y:", x @ y)
print("   same patterns, law reversed (k -> -k): x", links(x, -k), " y", links(y, -k), " ; no passage (k = 0): x", links(x, 0), " y", links(y, 0))
print("   so 'which way' = (relative sign of neighbours) x (the law's handedness). The relative sign is the part belonging to the pattern.")

print("\n2. An examination with existing devices: even split on (a,b) and on (c,d), a coarse question, splits reversed.")
h = 1 / np.sqrt(2); D2 = np.array([[h, h], [h, -h]]); D = np.kron(np.eye(2), D2)      # real; undoes itself
print("   after the splits: x ->", D @ x, "  y ->", D @ y)
print("   coarse question 'outputs 1 or 3, or outputs 2 or 4?': x answers the first with odds", round(float(sum((D @ x)[[0, 2]]**2)), 6), "; y the second with odds", round(float(sum((D @ y)[[1, 3]]**2)), 6))
print("   splits reversed: x restored", np.allclose(D @ D @ x, x), "; y restored", np.allclose(D @ D @ y, y))

print("\n3. A responder that becomes related to the direction and not to the member.")
P13 = np.diag([1., 0, 1, 0]); P24 = np.diag([0., 1, 0, 1]); flip = np.array([[0, 1], [1, 0.]])
W = np.kron(D, np.eye(2)) @ (np.kron(P13, np.eye(2)) + np.kron(P24, flip)) @ np.kron(D, np.eye(2))   # responder flips if output is 2 or 4
r0 = np.array([1., 0])
for name, v in (("x", x), ("y", y)):
    out = (W @ np.kron(v, r0)).reshape(4, 2); print(f"   {name}: ring pattern left as {np.round(out[:, 0] if abs(out[:, 0]).sum() > 1e-9 else out[:, 1], 3)} ; responder odds (r0, r1) = {np.round((out**2).sum(0), 3)}")
ev = np.array([1, 0, 1, 0.]) / np.sqrt(2); out = (W @ np.kron(ev, r0)).reshape(4, 2)
print("   a pattern on the even members only, (1,0,1,0)/sqrt2, which is x+y:")
print("     before: member odds", ev**2, "; after the responder has become related: member odds", np.round((out**2).sum(1), 3), ", responder odds", np.round((out**2).sum(0), 3))
print("     member odds given responder r0:", np.round(out[:, 0]**2 / (out[:, 0]**2).sum(), 3), " given r1:", np.round(out[:, 1]**2 / (out[:, 1]**2).sum(), 3))
print("   the responder learns the direction and nothing about the member; 'even or odd members' and 'which direction' cannot both be kept sharp.")

print("\n4. A steady coupling: the responder is turned at a rate set by the neighbour products; the ring law keeps running.")
B = np.array([[0, -1], [1, 0.]]); g = 0.5; G = np.kron(A, np.eye(2)) + g * np.kron(C, B)
print("   joint law real and only turning:", np.allclose(G, -G.T), "; neighbour form commutes with the ring law:", np.allclose(A @ C, C @ A), "; C x =", C @ x, " C y =", C @ y)
for name, v in (("x", x), ("y", y)):
    for t in (0.5, 1.0):
        out = (U(G, t) @ np.kron(v, r0)).reshape(4, 2); resp = v @ out                      # responder's pattern, ring part projected on v
        print(f"   {name}, t = {t}: ring still exactly {name}: {np.allclose(out, np.outer(v, resp))} ; responder pattern {np.round(resp, 4)}")
print("   the ring pattern is stationary throughout, and the responder is turned one way for x and the other way for y.")

print("\n5. Is anything obtainable from the link terms that the neighbours' relative signs do not give?")
rng = np.random.default_rng(0); v = rng.normal(size=4); v /= np.linalg.norm(v)
print("   a general pattern: link terms", np.round(links(v), 4), " = 2k x products of neighbours", np.round(2 * k * v * np.roll(v, -1), 4))
print("   the link terms are the neighbour products times k. There is nothing else in them.")

print("\n6. Remove the link a-b: initial rate of change of the odds at a.")
Ac = A.copy(); Ac[0, 1] = Ac[1, 0] = 0
print("   from x:", round(float(2 * x[0] * (Ac @ x)[0]), 4), "; from y:", round(float(2 * y[0] * (Ac @ y)[0]), 4), " -> a local change of the arrangement also tells the two apart")

print("\n7. (With two components per contribution.)  Orientation with and without a reference.")
def R(th): return np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
th = 0.7; u = np.array([1., 0]); v2 = R(th) @ u; q = R(np.pi / 2)
def odds(u, v): return float(np.sum((u + v)**2)) / 4          # the two contributions brought together
for common in (0.0, 1.234, 2.9):
    uu, vv = R(common) @ u, R(common) @ v2
    print(f"   every contribution turned by {common:5.3f}: together {odds(uu, vv):.4f} ; together after a quarter turn of one {odds(q @ uu, vv):.4f} ; component of v along a fixed outside axis {vv[0]:+.4f}")
print(f"   (1 + cos th)/2 = {(1 + np.cos(th)) / 2:.4f} ; (1 + sin th)/2 = {(1 + np.sin(th)) / 2:.4f}")
print("   the components of one contribution RELATIVE TO the other are examinable. The components along an outside axis are not fixed by anything examinable.")
