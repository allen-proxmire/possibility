"""Exchange 110. Is there circulation in a pattern that persists?  Signs alone unless stated.
GPT's rule: da/dt = k(c-b), db/dt = k(a-c), dc/dt = k(b-a).
Run: python3 -I circulation_and_balance.py"""
import numpy as np
rng = np.random.default_rng(3); np.set_printoptions(precision=4, suppress=True)
def ring(N, k=1.0, cut=None):                   # d psi_n/dt = k(psi_{n-1} - psi_{n+1}); link terms J(n->n+1) = 2k psi_n psi_{n+1}
    A = np.zeros((N, N))
    for n in range(N):
        if cut != (n, (n + 1) % N): A[(n + 1) % N, n] += k; A[n, (n + 1) % N] -= k
    return A
def U(A, t): w, V = np.linalg.eig(A); return (V @ np.diag(np.exp(w * t)) @ np.linalg.inv(V)).real
def J(A, v): N = len(v); return np.array([2 * A[(n + 1) % N, n] * v[n] * v[(n + 1) % N] for n in range(N)])
k = 1.0; A = ring(3, k); s = 1 / np.sqrt(3); e = np.array([s, s, s])

print("1. The equal pattern of three.  Rate of change of each alternative's odds, term by term (in from behind, out ahead):")
j = J(A, e); print("   link terms a->b, b->c, c->a:", j, "; net rate at each alternative:", np.round(np.roll(j, 1) - j, 12))
print("   every term is 2k/3; every sum is zero.")
print("   For any pattern, the sum of the link terms round the ring stays fixed, and equals k((a+b+c)^2 - total):")
for _ in range(3):
    v = rng.normal(size=3); print("     ", [round(float(J(A, U(A, t) @ v).sum()), 6) for t in (0, .7, 2.9)], " formula:", round(float(k * (v.sum()**2 - v @ v)), 6))
print("   so the circulation is fixed by the odds of one question (is it the equal pattern?) and the total. It is not a further quantity.")

print("\n2. A small local disturbance: add 0.01 at a, look shortly after (t = 0.1).")
d0 = np.array([0.01, 0, 0])
for kk in (1.0, -1.0):
    Ak = ring(3, kk); r = U(Ak, .1) @ (e + d0) - e; r0 = U(Ak, .1) @ d0
    print(f"   k = {kk:+.0f}: change at a, b, c with the pattern present {np.round(r, 5)} ; the same disturbance with no pattern present {np.round(r0, 5)}")
print("   the response has a direction, it reverses with the law, and it is the same whether or not the persistent pattern is there.")
print("   change in the ODDS at b:  with the pattern", round(((U(A, .1) @ (e + d0))[1])**2 - s * s, 6), "; without", round(((U(A, .1) @ d0)[1])**2, 8), " (the pattern makes the disturbance's sign show)")

print("\n3. Remove the link a-b, starting from the equal pattern: initial rate of change of the odds at a, b, c.")
for kk in (1.0, 0.0):
    Ac = ring(3, kk, cut=(0, 1)); print(f"   k = {kk:.0f}:", np.round(2 * e * (Ac @ e), 4))
print("   with k = 0 (no capacity for passage) nothing starts. With k = 1 the balance was of two terms of 2/3, and one is now missing.")

print("\n4. Two, three and more alternatives in a ring (for 2: a single link).  Persistent patterns and their link terms.")
A2 = np.array([[0, -k], [k, 0.]]); print("   2: patterns left alone by the law:", 2 - np.linalg.matrix_rank(A2), "-> no pattern persists; the one link term 2k ab must vanish for the odds to stay")
for N in (3, 4, 5, 6):
    AN = ring(N); w, V = np.linalg.eigh(AN @ AN.T); ker = V[:, w < 1e-9]; cs = []
    for th in np.linspace(0, np.pi, 181):
        v = ker @ (np.array([np.cos(th), np.sin(th)])[:ker.shape[1]] if ker.shape[1] > 1 else np.array([1.])); v /= np.linalg.norm(v); jj = J(AN, v)
        if np.allclose(jj, jj[0]): cs.append(jj[0] * N)
    print(f"   {N}: persistent patterns: a family of dimension {ker.shape[1]} ; circulation (link term x N) ranges over [{min(cs):+.3f}, {max(cs):+.3f}]")
x = np.array([1, 1, 1, 1.]) / 2; y = np.array([1, -1, 1, -1.]) / 2; A4 = ring(4)
print("   4: patterns", x, "and", y, ": same odds everywhere, link terms", J(A4, x), "and", J(A4, y), "; overlap", x @ y)
Ach = np.array([[0, -k, 0], [k, 0, -k], [0, k, 0.]]); w, V = np.linalg.eigh(Ach @ Ach.T); v = V[:, 0]
print("   3 in a line (no ring): the persistent pattern is", np.round(v, 4), "with link terms", np.round([2 * k * v[0] * v[1], 2 * k * v[1] * v[2]], 6), "-> persistence, no circulation")

print("\n5. With the angle, three in a ring, a law with no handedness (plain passage both ways).")
H = -(np.roll(np.eye(3), 1, 0) + np.roll(np.eye(3), -1, 0)); om = np.exp(2j * np.pi / 3)
for name, v in (("equal", np.ones(3)), ("stage advancing round", om ** np.arange(3)), ("stage retreating round", om ** -np.arange(3))):
    v = v / np.sqrt(3); print(f"   {name:24s}: persists: {np.allclose(H @ v, (v.conj() @ H @ v) * v)} ; link current {[round(float(2 * np.imag(np.conj(v[(n + 1) % 3]) * H[(n + 1) % 3, n] * v[n])), 4) for n in range(3)]}")
print("   here the direction of circulation belongs to the pattern, not to the law. With signs alone (part 2) it belonged to the law.")
print("   two alternatives, with the angle: link current in the two persistent patterns:", [round(float(2 * np.imag(np.conj(v[1]) * 1.0 * v[0])), 4) for v in (np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2))])

print("\n6. The turning of one contribution, written as two real components: da/dt = -w b, db/dt = w a.")
w_ = 1.0; tt = np.linspace(0, 6, 7); a, b = np.cos(w_ * tt), np.sin(w_ * tt)
print("   a^2      :", np.round(a * a, 3)); print("   b^2      :", np.round(b * b, 3)); print("   a^2 + b^2:", np.round(a * a + b * b, 3), "; term passing between the components 2w ab:", np.round(2 * w_ * a * b, 3))
print("   the same law as passage between two alternatives. The difference is only that no question asks which component.")
