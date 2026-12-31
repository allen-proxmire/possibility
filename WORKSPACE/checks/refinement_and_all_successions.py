"""Exchange 60. Three separate things.
A. GPT's break of result 335: the SAME longest succession described in more and more segments.
B. Refinement: which measures of duration are independent of how finely a route is described?
C. (separate) Adding contributions over all successions: does it single out the greatest?
Places scattered evenly into a flat space and time (a test arrangement; taken for granted).
One space dimension, c = 1. Light-cone coordinates u = t - x, v = t + x. Needs numpy."""
import numpy as np, bisect
rng = np.random.default_rng(60)
def longest(u, v):
    o = np.argsort(u); vs = v[o]; tails, idx, prev = [], [], np.full(len(vs), -1)
    for k, y in enumerate(vs):
        p = bisect.bisect_left(tails, y)
        if p == len(tails): tails.append(y); idx.append(k)
        else: tails[p] = y; idx[p] = k
        prev[k] = idx[p-1] if p > 0 else -1
    c, k = [], idx[-1]
    while k >= 0: c.append(o[k]); k = prev[k]
    return c[::-1]

print("A. One longest succession from O to P, described in k segments (cut at places ON it).")
n = rng.poisson(2e5); u, v = rng.uniform(0, 2, n), rng.uniform(0, 2, n); c = longest(u, v)
cu, cv = np.concatenate([[0.0], u[c], [2.0]]), np.concatenate([[0.0], v[c], [2.0]])   # O, the chain, P
steps = len(cu) - 1
print(f"   places between O and P: {n};  the succession has {steps} direct steps.")
print("   segments    by number: sum of sqrt(places between segment ends) / sqrt(all)    by steps: sum of steps / all")
for k in (1, 10, 100, 400, steps):
    cuts = np.unique(np.round(np.linspace(0, steps, k + 1)).astype(int)); tot = 0.0
    for a, b in zip(cuts[:-1], cuts[1:]):
        tot += np.sqrt(((u > cu[a]) & (u < cu[b]) & (v > cv[a]) & (v < cv[b])).sum())
    print(f"   {k:8d} {tot/np.sqrt(n):38.3f} {float(np.diff(cuts).sum())/steps:42.3f}")

print()
print("B. A smaller web, so that every direct step can be listed.")
def web(tau, rho):
    m = rng.poisson(rho*tau*tau/2); uu = np.concatenate([[0.0], rng.uniform(0, tau, m), [tau]]); vv = np.concatenate([[0.0], rng.uniform(0, tau, m), [tau]])
    o = np.argsort(uu + vv); uu, vv = uu[o], vv[o]
    R = (uu[None, :] > uu[:, None]) & (vv[None, :] > vv[:, None]); Rf = R.astype(np.float32)
    return uu, vv, R, R & ~((Rf @ Rf) > 0)
def lengths(link, src):                                  # cnt[j, L] = number of successions of L direct steps from src to j
    N = link.shape[0]; cnt = np.zeros((N, 90)); cnt[src, 0] = 1
    for j in range(src + 1, N):
        p = np.where(link[:, j])[0]
        if len(p): cnt[j, 1:] = cnt[p, :-1].sum(axis=0)
    return cnt
print("   B1. Number of direct steps from O to P over ALL successions of direct steps: least, mean, greatest.")
print("       duration   density   places    least    mean    greatest     number of successions")
store = {}
for tau, rho in [(1.0, 750), (2.0, 750), (1.0, 3000), (2.0, 187.5)]:
    rows = []
    for _ in range(6):
        uu, vv, R, link = web(tau, rho); cnt = lengths(link, 0)[-1]; L = np.nonzero(cnt)[0]
        rows.append((len(uu) - 2, L.min(), (cnt*np.arange(90)).sum()/cnt.sum(), L.max(), cnt.sum()))
        store[(tau, rho)] = (uu, vv, R, link)
    r = np.array(rows).mean(axis=0)
    print(f"       {tau:6.1f} {rho:9.1f} {r[0]:8.0f} {r[1]:8.1f} {r[2]:8.1f} {r[3]:9.1f} {r[4]:22.3g}")
print("   B2. Refine O->P by one place B. Is measure(O,P) = measure(O,B) + measure(B,P)?  (duration 2, density 750, one web)")
uu, vv, R, link = store[(2.0, 750)]; N = len(uu); c0 = lengths(link, 0)
def meas(cnt_row):
    L = np.nonzero(cnt_row)[0]; return L.min(), (cnt_row*np.arange(90)).sum()/cnt_row.sum(), L.max()
whole = meas(c0[-1])
# a place on a greatest succession, a place on a least succession, and a typical place
def on_extreme(pick):
    best = None
    for B in range(1, N - 1):
        if not (R[0, B] and R[B, N-1]): continue
        a = meas(c0[B]); b = meas(lengths(link, B)[-1])
        if a[pick] + b[pick] == whole[pick]: best = (B, a, b)
        if best and abs(uu[B] + vv[B] - 2.0) < 0.3: break
    return best
print(f"       whole:                                least {whole[0]}   mean {whole[1]:.2f}   greatest {whole[2]}")
for name, pick in (("B on a greatest succession", 2), ("B on a least succession   ", 0)):
    B, a, b = on_extreme(pick)
    print(f"       {name}:  least {a[0]}+{b[0]}={a[0]+b[0]}   mean {a[1]:.2f}+{b[1]:.2f}={a[1]+b[1]:.2f}   greatest {a[2]}+{b[2]}={a[2]+b[2]}")

print()
print("C. Adding contributions over all successions (kept separate from B).")
print("   C1. Every succession of direct steps contributes a turn of th per step, all with equal weight.")
print("       Net turning of the sum, as an equivalent number of steps (net angle / th, for small th), against least, mean, greatest:")
for tau, rho in [(1.0, 750), (2.0, 750)]:
    uu, vv, R, link = store[(tau, rho)]; cnt = lengths(link, 0)[-1]; L = np.nonzero(cnt)[0]; th = 0.01
    S = (cnt*np.exp(1j*th*np.arange(90))).sum()
    print(f"       duration {tau}: equivalent steps {np.angle(S)/th:6.2f}   (least {L.min()}, mean {(cnt*np.arange(90)).sum()/cnt.sum():.2f}, greatest {L.max()});  share of successions within 2 steps of the greatest: {cnt[L.max()-2:].sum()/cnt.sum():.1e}")
print("   C2. Every succession of places (direct steps or not) contributes a fixed factor per step and per place passed:")
print("       1/2 per step, -m^2/density per intermediate place (Johnston's weights, from memory).  m = 4, density 600.")
print("       Sum from O to a place at rest a duration tau later, against (1/2) J0(m tau), which turns at the budget's rate:")
mm, rho, tmax = 4.0, 600.0, 2.0
J0 = lambda z: np.mean(np.cos(z*np.sin(np.linspace(0, np.pi, 4001))))
taus = np.array([0.3, 0.6, 0.9, 1.2, 1.38, 1.6, 2.0]); acc = np.zeros((10, len(taus)))
for w in range(10):
    m_ = rng.poisson(rho*tmax*tmax/2); uu = np.concatenate([[0.0], taus, rng.uniform(0, tmax, m_)]); vv = np.concatenate([[0.0], taus, rng.uniform(0, tmax, m_)])
    C = ((uu[None, :] > uu[:, None]) & (vv[None, :] > vv[:, None])).astype(float)
    row = np.linalg.solve((np.eye(len(uu)) + (mm*mm/rho)*0.5*C).T, 0.5*C[0])      # K = (1/2) C (1 + (m^2/2 rho) C)^-1, row from O
    acc[w] = row[1:1+len(taus)]
print("       tau        sum over successions          (1/2) J0(m tau)")
for j, tt in enumerate(taus):
    print(f"       {tt:4.2f} {acc[:, j].mean():14.3f} +- {acc[:, j].std()/np.sqrt(10):.3f} {0.5*J0(mm*tt):18.3f}")
