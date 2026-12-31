"""Exchange 52. Infinitely many relationships, finite total contribution?
Places scattered at random in space-time (one space dimension), density rho.
A place's 'near' earlier places: those with 0 < interval^2 < eps.
A pattern of rest rate m and rapidity eta contributes, from an earlier place at
separation D = (dt, dx), an angle  p.D = m (cosh eta dt - sinh eta dx).
Sum over near earlier places:  S = sum  w * exp(-i p.D).
Units c = hbar = 1. Needs numpy."""
import numpy as np
rng = np.random.default_rng(31)
rho, eps, m, T = 20.0, 0.25, 1.0, 10.0
def near_places(X, rho=rho):
    """earlier places within the strip, out to distance X either side (scattered in the band that contains the strip)"""
    n = rng.poisson(rho*2*X*1.0)
    dx = rng.uniform(-X, X, n); dt = np.abs(dx) + rng.uniform(0, 1.0, n)
    keep = (dt*dt - dx*dx) < eps
    return dt[keep], dx[keep]
def stats(fn, X, trials=300):
    v = np.array([fn(*near_places(X)) for _ in range(trials)])
    return v.mean(), np.sqrt(np.mean(np.abs(v - v.mean())**2)), np.sqrt(np.mean(np.abs(v - v.mean())**2))/np.sqrt(trials)
def own(eta): return lambda dt, dx: np.cosh(eta)*dt - np.sinh(eta)*dx       # the pattern's own time across the separation
def S(eta_pattern, eta_cut=None, cut=True):
    def f(dt, dx):
        ph = np.exp(-1j*m*own(eta_pattern)(dt, dx))
        w = np.exp(-own(eta_pattern if eta_cut is None else eta_cut)(dt, dx)/T) if cut else 1.0
        return np.sum(w*ph)
    return f
fmt = lambda z: f"{z.real:+.3f}{z.imag:+.3f}i"

print("1. No weighting beyond 'near'. Pattern at rest. Sum over all near earlier places out to distance X:")
print("        X     places counted (mean)    sum (mean)        scatter from one web to another")
for X in [10, 100, 1000, 10000]:
    cnt = np.mean([len(near_places(X)[0]) for _ in range(100)])
    mu, sd, se = stats(S(0.0, cut=False), X, 200)
    print(f"   {X:6d} {cnt:18.1f}        {fmt(mu):>16s} {sd:22.3f}")
print("   The mean settles (far contributions cancel by the pattern's own turning). The scatter keeps growing with the count.")

print()
print("2. Weight each relationship by the pattern's OWN time across it: w = exp(-own time / 10).")
for eta in [0.0, 1.5]:
    X = 12*T*np.exp(abs(eta))
    mu, sd, se = stats(S(eta), X, 2000)
    print(f"   pattern moving with rapidity {eta}:  sum {fmt(mu)}  (+/- {se:.3f});  scatter between webs {sd:.3f}")
print("   Same within error: no state of rest is singled out. The total is finite.")

print()
print("3. Weight instead by time in ONE universal state of rest (rapidity 0), whatever the pattern's motion:")
for eta in [0.0, 1.5]:
    X = 12*T*np.exp(abs(eta))
    mu, sd, se = stats(S(eta, eta_cut=0.0), X, 2000)
    print(f"   pattern moving with rapidity {eta}:  sum {fmt(mu)}  (+/- {se:.3f})")
print("   Different: the universal rest shows.")

print()
print("4. Two patterns at once (rapidity 0 and 1.5), added. Is the sum of the whole the whole of the sums?")
X = 12*T*np.exp(1.5)
def both_separately(dt, dx): return S(0.0)(dt, dx) + S(1.5)(dt, dx)
def both_by_average_motion(dt, dx):
    eta_avg = 0.75                                    # the motion of the pair taken together
    return S(0.0, eta_cut=eta_avg)(dt, dx) + S(1.5, eta_cut=eta_avg)(dt, dx)
for name, fn in [("each weighted by its own motion", both_separately), ("both weighted by their joint motion", both_by_average_motion)]:
    mu, sd, se = stats(fn, X, 2000); print(f"   {name:40s} {fmt(mu)}  (+/- {se:.3f})")
print("   Relationship between the two patterns: each by its own motion, the two totals are equal (item 2), so their relation is kept on average.")
d = np.array([S(0.0)(*pl) - S(1.5)(*pl) for pl in (near_places(X) for _ in range(300))])
print(f"   In one particular web the two totals differ by about {np.sqrt(np.mean(np.abs(d)**2)):.3f} (against a total of size {abs(stats(S(0.0), 12*T, 300)[0]):.3f}).")

print("   That scatter falls as the places become more numerous. Scatter / total, pattern at rest, by density of places:")
for r in [20.0, 200.0, 2000.0]:
    v = np.array([S(0.0)(*near_places(12*T, r)) for _ in range(150)])
    print(f"      density {r:6.0f}:  {np.sqrt(np.mean(np.abs(v - v.mean())**2))/abs(v.mean()):.3f}")

print()
print("5. Light. No rest, no own time. Moving right with frequency 1: angle = (dt - dx). Weight by that angle (the only thing it has):")
def light(cut):
    def f(dt, dx):
        a = dt - dx
        return np.sum((np.exp(-a/T) if cut else 1.0)*np.exp(-1j*a))
    return f
print("        X     sum (mean)        scatter      places along its own route still counting fully (angle < 0.1)")
for X in [10, 100, 1000, 10000]:
    mu, sd, se = stats(light(True), X, 200)
    cnt = np.mean([np.sum((pl[0] - pl[1]) < 0.1) for pl in (near_places(X) for _ in range(100))])
    print(f"   {X:6d}   {fmt(mu):>16s} {sd:10.3f} {cnt:18.2f}")
print("   The total grows without limit: along the light's own route nothing cancels and nothing is cut off.")
