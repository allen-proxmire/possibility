"""Exchange 119.  Referee checks for GPT's construction 'Can passage reveal its own clocks?'.
A two-route device; in one route a scalar kick exp(iq x) at time 0, free passage for time t, then exp(-iq(x - vt)).
My own implementation, including finite packets, which GPT's note does not treat.
Run: python3 -I passage_reveals_clocks.py     (numpy, scipy)"""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, matrix_rank
from scipy.linalg import expm
from scipy.optimize import brentq
np.set_printoptions(precision=6, suppress=True)
M = np.diag([3., 1.5, -1.]); A = np.array([[0, 0, np.sqrt(2 / 3)], [0, 0, np.sqrt(5 / 6)], [np.sqrt(2 / 3), np.sqrt(5 / 6), 0]])
H = lambda k: M + k * A
def br(i, k): es, U = eigh(H(k)); z = U[:, i]; return es[i], z, float(z @ A @ z)            # energy, state, speed of branch i (sorted: 0 lowest)
def kstat(i, v): return brentq(lambda k: br(i, k)[2] - v, -0.9, 0.9, xtol=1e-15)
def L(i, v): k = kstat(i, v); return br(i, k)[0] - v * k

print("1. The overlap formula against a direct calculation in the momentum picture")
p = 0.5; Es, w, vin = br(2, p); worst = 0
for v in (0, 0.03, 0.2):
    for q in np.linspace(-0.9, 0.3, 9):
        for t in (0.2, 1.7, 6.0):
            # test route: inner state w at momentum p+q evolves by H(p+q); return kick gives phase exp(+i q v t); reference route: exp(-i E* t) w
            test = np.exp(1j * q * v * t) * (expm(-1j * t * H(p + q)) @ w); ref = np.exp(-1j * Es * t) * w; C = np.vdot(ref, test)
            es, U = eigh(H(p + q)); formula = (abs(U.T @ w)**2) @ np.exp(-1j * t * (es - Es - v * q)); worst = max(worst, abs(C - formula))
print(f"   worst discrepancy over 81 settings: {worst:.1e}")
print("   the line frequency E_j(p+q) - E* - vq is stationary in q where E_j'(p+q) = v, and there equals L_j(v) - (E* - vp)")
for v in (0.0, 0.1):
    for i in range(3):
        k = kstat(i, v); h = 1e-5; om = lambda q: eigvalsh(H(p + q))[i] - Es - v * q
        print(f"     v = {v}, branch {np.diag(M)[::-1][2 - i] if False else ['-1', '1.5', '3'][i]:>3}: d(omega)/dq at the stationary kick = {(om(k - p + h) - om(k - p - h)) / (2 * h):+.1e} ; omega - [L_j(v) - (E* - vp)] = {om(k - p) - (L(i, v) - (Es - v * p)):+.1e}")
k1 = 0.37; e1, u1, _ = br(0, k1); print(f"   identity (E_j(k) - E*) <u_j(k), w> = (k - p) <u_j(k), A w>:  {(e1 - Es) * (u1 @ w):+.6f} = {(k1 - p) * (u1 @ A @ w):+.6f}")

print("\n2. The three-rate example, reproduced")
print("     v      weight on 3   on 1.5     on -1     (L_3 - L_-1)/(L_1.5 - L_-1)      8/5 + (441/500) v^4")
for v in (0, 0.01, 0.1, 0.2):
    wts = [abs(w @ br(i, kstat(i, v))[1])**2 for i in (2, 1, 0)]; ratio = (L(2, v) - L(0, v)) / (L(1, v) - L(0, v))
    print(f"   {v:5.2f}   {wts[0]:.6f}   {wts[1]:.6f}   {wts[2]:.6f}   {ratio:.9f}                   {1.6 + 441 / 500 * v**4:.9f}")

print("\n3. The accessible subspace: the smallest subspace containing the input and carried into itself by M and A")
def span_dim(Mm, Am, w0):
    S = w0.reshape(-1, 1) / norm(w0)
    while True:
        T = np.hstack([S, Mm @ S, Am @ S]); U, s, _ = np.linalg.svd(T, full_matrices=False); r = int(np.sum(s > 1e-10)); S2 = U[:, :r]
        if r == S.shape[1]: return r
        S = S2
print("   three rates, top branch at p = 0.5 as input: dimension", span_dim(M, A, w), "of 3 (every branch is reachable by scalar kicks and passage)")
# check by brute force: products of exp(-i t H(p_a)) applied to w
rng = np.random.default_rng(0); vecs = [w.astype(complex)]
for _ in range(12):
    x = w.astype(complex)
    for _ in range(3): x = expm(-1j * rng.uniform(0.1, 2) * H(rng.choice([0.1, 0.8]))) @ x
    vecs.append(x)
print("   brute force, span of 12 random products of exp(-itH(p_a)), t > 0, two momenta:", matrix_rank(np.array(vecs).T, tol=1e-9))
X = np.array([[0, 1], [1, 0.]]); Mp = np.diag([1., -1., 2.5, -2.5]); Ap = np.kron(np.eye(2), X); w1 = eigh(Mp + 0.5 * Ap)[1][:, 3]
print("   two separate paired blocks (rest energies 1,-1 and 2.5,-2.5), input in one block: dimension", span_dim(Mp, Ap, w1), "of 4 (the other block is out of reach)")
w_rest = np.array([1., 0, 0]); print("   three rates, input at rest on the level 3: dimension", span_dim(M, A, w_rest), "of 3")
# a suitable pre- and post-sequence makes every line visible
es, U = eigh(H(0.2)); Wop = expm(-1j * 0.9 * H(0.8)); Vop = expm(-1j * 0.4 * H(0.1))
print("   weights |<w, V P_j W w>| of the three lines at one setting of the sequences:", np.round([abs(np.vdot(w, Vop @ np.outer(U[:, j], U[:, j]) @ Wop @ w)) for j in range(3)], 4))

print("\n4. Finite packets (not in GPT's note): the signal of each line, averaged over a packet of momentum width s")
def line(j, q, v, t, pc, s, n=801):
    ks = np.linspace(pc - 5 * s, pc + 5 * s, n); g2 = np.exp(-(ks - pc)**2 / (2 * s * s)); g2 /= g2.sum(); tot = 0
    for kq, wt in zip(ks, g2):
        e0, w0, _ = br(2, kq); e, u, _ = br(j, kq + q); tot += wt * abs(u @ w0)**2 * np.exp(-1j * t * (e - e0 - v * q))
    return tot
s = 0.01
for label, v, pc in (("input travelling at the apparatus speed v", br(2, 0.5)[2], 0.5), ("input NOT travelling at the apparatus speed (v = 0.1)", 0.1, 0.5)):
    print(f"   {label}:")
    for j, name in ((0, "-1"), (1, "1.5")):
        q = kstat(j, v) - pc; a0 = abs(line(j, q, v, 0.0, pc, s)); row = [abs(line(j, q, v, t, pc, s)) / a0 for t in (50., 200., 800.)]
        print(f"      line of branch {name:>3} at its stationary kick: surviving fraction of the signal at t = 50, 200, 800: {np.round(row, 3)}")
print("   so with real packets the input must itself travel at the speed v of the pattern: the stationary kick is then the one that keeps the two routes together.")
v = br(2, 0.5)[2]; j = 0; q = kstat(j, v) - 0.5; t1, t2 = 100., 140.
ph = lambda t: np.angle(line(j, q, v, t, 0.5, s)); slope = -(np.unwrap([ph(t) for t in np.linspace(t1, t2, 401)])[-1] - np.unwrap([ph(t) for t in np.linspace(t1, t2, 401)])[0]) / (t2 - t1)
print(f"   frequency read from a packet over t = 100..140 against the ideal stationary value: {slope:.6f} against {L(0, v) - L(2, v):.6f}  (difference {slope - (L(0, v) - L(2, v)):+.1e}, from the spread of momenta)")

print("\n5. What reading the fourth-order term would take (orders of magnitude, units of the example)")
for v in (0.1, 0.3):
    dev = 441 / 500 * v**4 / 1.6; Om = abs(L(2, v) - L(0, v)); T = 1 / (Om * dev); curv = abs((br(0, kstat(0, v) + 1e-3)[2] - br(0, kstat(0, v) - 1e-3)[2]) / 2e-3)
    dk = np.sqrt(2 / (curv * T)); dkk = abs(kstat(2, v) - kstat(0, v))
    print(f"   v = {v}: fractional size of the fourth-order term {dev:.1e}; waiting time needed ~ {T:.0f}; momentum spread allowed ~ {dk:.3f}, so packet length ~ {1 / dk:.0f};"
          f" the two branches' momenta differ by {dkk:.3f}, i.e. their relative phase winds once every {2 * np.pi / dkk:.0f} along the packet")
print("   the packet spans about one winding or more. Where 'at once' lies along a moving packet then enters at leading order.")
print("\nAll checks completed.")
