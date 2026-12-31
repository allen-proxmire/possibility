"""Exchange 57. Order and number, with no web of passage specified.
Places scattered at random with a fixed number per unit of space-time (taken for granted: a flat
space-time to scatter into). Between an event O and an event P, count
  N = places that O can reach and that can reach P;
  L = the longest succession of places, each reachable from the one before.
Compare both with the budget's sqrt(dt^2 - dx^2). One space dimension, c = 1. Needs numpy."""
import numpy as np, bisect
rng = np.random.default_rng(57)
rho = 400.0
def trial(T, X):
    U, V = T - X, T + X                       # light-cone extents of the region between O and P
    n = rng.poisson(rho*U*V/2)
    u, v = rng.uniform(0, U, n), rng.uniform(0, V, n)
    tails = []                                # longest chain = longest run increasing in both u and v
    for y in v[np.argsort(u)]:
        k = bisect.bisect_left(tails, y)
        if k == len(tails): tails.append(y)
        else: tails[k] = y
    return n, len(tails)
print("P reached from O at steady speed v after time T (by the scatterer's reckoning).")
print("    v      T    budget sqrt(T^2-X^2)    places between N    longest succession L    L / budget    N / budget^2")
for v, tau in [(0.0, 1.0), (0.6, 1.0), (0.9, 1.0), (0.99, 1.0), (0.0, 2.0), (0.8, 2.0)]:
    T = tau/np.sqrt(1 - v*v); r = np.array([trial(T, v*T) for _ in range(60)])
    print(f"  {v:5.2f} {T:6.3f} {tau:14.3f} {r[:,0].mean():22.1f} {r[:,1].mean():20.1f} {r[:,1].mean()/tau:15.2f} {r[:,0].mean()/tau**2:14.1f}")
print()
print("A bent route: O to P by way of a turning point, against the direct succession (budget 2.0 direct).")
for v in [0.0, 0.6, 0.9]:
    T = 1.0/np.sqrt(1 - v*v) if False else 1.0   # each leg takes time 1.0 at speed v out and back
    legs = np.array([trial(1.0, v*1.0)[1] + trial(1.0, v*1.0)[1] for _ in range(60)])
    direct = np.array([trial(2.0, 0.0)[1] for _ in range(60)])
    print(f"   out and back at speed {v:4.2f}: longest succession by way of the turn {legs.mean():6.1f}   direct {direct.mean():6.1f}   ratio {legs.mean()/direct.mean():5.3f}   budget ratio {np.sqrt(1-v*v):5.3f}")
