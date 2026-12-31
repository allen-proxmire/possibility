"""Exchange 54. (1) The 400-place web of exchange 53 rebuilt: do the permitted
links allow exact conservation? What does the whole-web rule do? (2) Arrival
channels. (3) Successive layers. (4) A web of threads. (5) Light: places both
reachable from the emission and able to reach the receiver. Needs numpy."""
import numpy as np, sys
sys.setrecursionlimit(10000)
Lc, tau, wd = 200.0, 37.3, 0.5
rng = np.random.default_rng(41)
def web(N): return np.sort(rng.uniform(0, Lc, N)), np.sort(rng.uniform(0, Lc, N))
for N in (400, 4000, 40000):
    for _ in range(3): web(N)
ya, xb = web(400)                                         # the same web as in all_destinations.py
d = (xb[:, None] - tau - ya[None, :] + Lc/2) % Lc - Lc/2
M = np.exp(-d*d/(2*wd*wd))
def matching(adj, n_left, n_right):
    match_r = [-1]*n_right
    def try_(u, seen):
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                if match_r[v] < 0 or try_(match_r[v], seen): match_r[v] = u; return True
        return False
    size = sum(try_(u, [False]*n_right) for u in range(n_left))
    return size, match_r
print("1. The 400-place web of exchange 53, rebuilt.")
for cut in [1.0, 1.5, 2.5]:
    perm = np.abs(d) < cut
    adj = [list(np.nonzero(perm[:, y])[0]) for y in range(400)]      # earlier place y -> permitted later places
    size, match_r = matching(adj, 400, 400)
    none = sum(1 for a in adj if not a)
    # a set of earlier places with too few destinations: those reachable by alternating paths from an unmatched earlier place
    matched_l = set(m for m in match_r if m >= 0); free = [u for u in range(400) if u not in matched_l]
    Sset, Tset = set(), set()
    if free:
        stack = [free[0]]; Sset.add(free[0])
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in Tset:
                    Tset.add(v); w = match_r[v]
                    if w >= 0 and w not in Sset: Sset.add(w); stack.append(w)
    U_, sv, Vh = np.linalg.svd(M); U = U_ @ Vh
    off = float(np.sum(np.abs(U[~perm])**2)/np.sum(np.abs(U)**2))
    print(f"   links permitted within {cut}: earlier places that can each be given a destination of their own: {size} of 400;"
          f" with no destination at all: {none}")
    if free: print(f"      example: {len(Sset)} earlier places sharing only {len(Tset)} permitted destinations")
    print(f"      the whole-web rule puts {off:.1%} of its weight on pairs that are NOT permitted links")

print()
print("2. Arrival channels kept: each earlier place splits its possibility among its own links; a later place keeps them apart.")
perm = np.abs(d) < 1.5
a = np.exp(-((ya - 100)**2)/(2*15.0**2))*np.exp(1j*0.3*ya); b = np.exp(-((ya - 100)**2)/(2*15.0**2))*np.exp(1j*0.35*ya)
W = np.where(perm, M, 0.0); col = np.sqrt((W**2).sum(axis=0)); ok = col > 0
Wn = np.where(ok[None, :], W/np.where(ok, col, 1.0)[None, :], 0.0)        # each column: weights with squares summing to one
la, lb = Wn*a[None, :], Wn*b[None, :]                                     # amplitudes on links (later place, earlier place)
print(f"   total odds after / before: {np.sum(np.abs(la)**2)/np.sum(np.abs(a[ok])**2):.12f};  relation kept: {np.allclose(np.sum(la.conj()*lb), np.vdot(a[ok], b[ok]))}")
print(f"   possibilities before: {int(ok.sum())} places;  after: {int(perm.sum())} links  (earlier places with no link: {int((~ok).sum())})")

print()
print("3. Successive layers of 400 places, links within 1.5 after the travel. Each place: links arriving, links leaving.")
layers = [np.sort(rng.uniform(0, Lc, 400)) for _ in range(8)]
def links(y, x): return np.abs((x[:, None] - tau - y[None, :] + Lc/2) % Lc - Lc/2) < 1.5
P = [links(layers[i], layers[i + 1]) for i in range(7)]
din = P[2].sum(axis=1); dout = P[3].sum(axis=0)           # for the places of layer 3
print(f"   arriving: mean {din.mean():.2f}; leaving: mean {dout.mean():.2f};  places with fewer leaving than arriving: {np.mean(dout < din):.1%};"
      f"  arrivals that cannot be passed on separately: {np.sum(np.maximum(din - dout, 0))} of {din.sum()}")
paths = np.ones(400)
print("   if instead every arrival is kept apart for ever, the number of possibilities is the number of routes:")
for i in range(7):
    paths = P[i].astype(float) @ paths
    print(f"      after layer {i + 1}: {paths.sum():.3e}")

print()
print("4. A web of threads: 30 threads leaning one way and 30 the other on a ring; a place is where two cross: two arrive, two leave.")
nR = nL = 30; th = 0.3
mix = np.array([[np.cos(th), 1j*np.sin(th)], [1j*np.sin(th), np.cos(th)]])
r1 = rng.normal(size=nR + nL) + 1j*rng.normal(size=nR + nL); r2 = rng.normal(size=nR + nL) + 1j*rng.normal(size=nR + nL)
n1, n2, ov = np.vdot(r1, r1).real, np.vdot(r2, r2).real, np.vdot(r1, r2)
events = 0
for step in range(2000):                                  # crossings in a random order consistent with the threads' order
    i = rng.integers(nR); j = nR + rng.integers(nL)
    for v in (r1, r2): v[[i, j]] = mix @ v[[i, j]]
    events += 1
print(f"   after {events} crossings: total odds {np.vdot(r1, r1).real/n1:.12f}, {np.vdot(r2, r2).real/n2:.12f};"
      f" relation kept: {np.allclose(np.vdot(r1, r2), ov)};  possibilities: {nR + nL} throughout")

print()
print("5. Light from an emission to a receiver a distance r away, the receiver within interval^2 = 0.2 of the emission.")
print("   Intermediate places must be reachable from the emission AND able to reach the receiver (density 20):")
rho = 20.0
for r in [10, 100, 1000, 10000]:
    dtr = np.sqrt(r*r + 0.2); cnt_strict, cnt_old = [], []
    for _ in range(300):
        n = rng.poisson(rho*(r + 2)*1.2); x = rng.uniform(-1, r + 1, n); t = x + rng.uniform(-0.1, 1.1, n)
        fut = (t > 0) & (t*t - x*x > 0)                                   # reachable from the emission
        past = (dtr - t > 0) & ((dtr - t)**2 - (r - x)**2 > 0)            # able to reach the receiver
        near_rec = past & ((dtr - t)**2 - (r - x)**2 < 0.25) & ((dtr - t) - (r - x) < 0.1) & (x > 0)
        cnt_strict.append(np.sum(fut & past)); cnt_old.append(np.sum(near_rec))
    print(f"      r = {r:6d}:  both conditions {np.mean(cnt_strict):5.2f}  (expected density x interval^2 / 2 = {rho*0.2/2:.2f});"
          f"   near the receiver's side only, as before: {np.mean(cnt_old):5.2f}")
