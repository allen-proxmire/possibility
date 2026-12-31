"""Exchange 59.
Part A. Completeness relative to an origin; exclusive outcomes against unreachable places.
Part B. Two routes between the same emission O and reunion P. Recover their durations from order
        and number alone; the budget sqrt(dt^2-dx^2) is used ONLY as the answer to check against.
Places scattered at random into a flat space and time (taken for granted). One space dimension, c = 1.
Needs numpy."""
import numpy as np, bisect
from collections import deque
rng = np.random.default_rng(59)

print("PART A")
N = 1400; t = rng.uniform(0, 1, N); x = rng.uniform(0, 2, N)
t[0], x[0] = 0.05, 1.0; t[1], x[1] = 0.05, 1.15                     # two origins O and O'
R = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = R.astype(np.float32)
link = R & ~((Rf @ Rf) > 0)
S = np.where(link[0])[0]
print(f" first steps from O: {len(S)} places.  pairs of them with one reachable from the other: {int(R[np.ix_(S, S)].sum())}")
print("   every succession of direct steps from O begins with exactly one of them (by definition of a direct step).")
fut = R[0].copy(); F = fut & (t >= 0.5)
pred_before = (link & (fut | (np.arange(N) == 0))[:, None] & (t < 0.5)[:, None]).any(axis=0)
E = np.where(F & pred_before)[0]
print(f" places where a succession from O can first pass the dividing moment: {len(E)}.  pairs with one reachable from the other: {int(R[np.ix_(E, E)].sum())}")
print("   'first passes the dividing moment at y' is one outcome per succession, yet these places are not mutually unreachable.")
def reach(src, banned):
    seen = np.zeros(N, bool); seen[src] = True; q = deque([src])
    while q:
        i = q.popleft()
        for j in np.where(link[i])[0]:
            if not seen[j] and not banned[j]: seen[j] = True; q.append(j)
    return seen
ban = np.zeros(N, bool); ban[S] = True
common = R[0] & R[1] & (np.abs(x - 1.07) < 0.4)
print(f" another origin O' beside O. Places in the future of both: {int(common.sum())}.")
print(f"   reachable from O  by direct steps avoiding O's first steps: {int((reach(0, ban) & common).sum())}")
print(f"   reachable from O' by direct steps avoiding O's first steps: {int((reach(1, ban) & common).sum())}")

print()
print("PART B")
def longest(u, v, chain=False):
    o = np.argsort(u); vs = v[o]; tails, idx, prev = [], [], np.full(len(vs), -1)
    for k, y in enumerate(vs):
        p = bisect.bisect_left(tails, y)
        if p == len(tails): tails.append(y); idx.append(k)
        else: tails[p] = y; idx[p] = k
        prev[k] = idx[p-1] if p > 0 else -1
    if not chain: return len(tails)
    c, k = [], idx[-1]
    while k >= 0: c.append(o[k]); k = prev[k]
    return len(tails), c[::-1]

print(" B1. Which function of number adds along the direct succession? (fixes the power without a formula)")
print("     O to P at rest, duration 2. M = the middle place of the longest succession.")
print("     density   N(O,P)    N(O,M)/N(O,P)   N(M,P)/N(O,P)    power p with r1^p + r2^p = 1")
for rho in (1e3, 1e4, 1e5):
    out = []
    for _ in range(12):
        n = rng.poisson(rho*2.0); u, v = rng.uniform(0, 2, n), rng.uniform(0, 2, n)
        L, c = longest(u, v, True); m = c[len(c)//2]
        r1 = ((u < u[m]) & (v < v[m])).sum()/n; r2 = ((u > u[m]) & (v > v[m])).sum()/n
        lo, hi = 0.1, 2.0
        for _ in range(50):
            mid = (lo + hi)/2
            if r1**mid + r2**mid > 1: lo = mid
            else: hi = mid
        out.append((n, r1, r2, lo))
    o = np.array(out).mean(axis=0); sd = np.array(out)[:, 3].std()/np.sqrt(12)
    print(f"     {rho:7.0f} {o[0]:9.0f} {o[1]:14.3f} {o[2]:15.3f} {o[3]:18.3f} +- {sd:.3f}")

print()
print(" B2. Two routes from O to P (P is O's place 2.0 later). Route 1 direct. Route 2 by way of a turning place W.")
print("     duration of a leg, two ways:  (i) longest succession L;  (ii) square root of the number of places between its ends.")
print("     Reported: route 2 / route 1.   The budget's ratio is the answer to check against.")
print("     density    W at (time, place)     by longest succession    by number     budget")
for rho in (1e3, 1e4, 1e5, 4e5):
    for (tw, xw) in [(1.0, 0.6), (1.0, 0.9), (0.5, 0.4)]:
        rl, rn = [], []
        for _ in range(8 if rho < 2e5 else 3):
            n = rng.poisson(rho*2.0); u, v = rng.uniform(0, 2, n), rng.uniform(0, 2, n)
            uw, vw = tw - xw, tw + xw
            a = (u < uw) & (v < vw); b = (u > uw) & (v > vw)
            rl.append((longest(u[a], v[a]) + longest(u[b], v[b]))/longest(u, v))
            rn.append((np.sqrt(a.sum()) + np.sqrt(b.sum()))/np.sqrt(n))
        bud = (np.sqrt(tw**2 - xw**2) + np.sqrt((2 - tw)**2 - xw**2))/2
        print(f"     {rho:7.0f}      ({tw:3.1f}, {xw:3.1f}) {np.mean(rl):22.3f} {np.mean(rn):18.3f} {bud:11.3f}")

print()
print(" B3. Two bent routes compared with each other (neither direct), density 100000: W1 = (1.0, 0.3), W2 = (1.0, 0.8).")
rl, rn = [], []
for _ in range(8):
    n = rng.poisson(2e5); u, v = rng.uniform(0, 2, n), rng.uniform(0, 2, n); d = []
    for (tw, xw) in [(1.0, 0.3), (1.0, 0.8)]:
        uw, vw = tw - xw, tw + xw; a = (u < uw) & (v < vw); b = (u > uw) & (v > vw)
        d.append((longest(u[a], v[a]) + longest(u[b], v[b]), np.sqrt(a.sum()) + np.sqrt(b.sum())))
    rl.append(d[1][0]/d[0][0]); rn.append(d[1][1]/d[0][1])
print(f"     route 2 / route 1:  by longest succession {np.mean(rl):.3f}   by number {np.mean(rn):.3f}   budget {np.sqrt(1-0.64)/np.sqrt(1-0.09):.3f}")
