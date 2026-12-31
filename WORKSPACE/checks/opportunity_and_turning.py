"""Exchange 40. An opportunity to commit that passes without commitment;
a chance proportional to turning rate; dividing an opportunity in two.
dm = description by odds. Needs numpy."""
import numpy as np
def dm(v): return np.outer(v, v.conj())
g = 0.05                                    # chance per unit turning, for illustration only
w = np.array([1.0, 3.0])                    # two turning rates
c = np.sqrt([0.5, 0.5])

print("1. A pattern with two turning rates (1 and 3), each component linked to a distant partner's alternative a or b.")
print("   While an interaction is present for time t, component k commits at rate g*w_k (g = 0.05).")
print("   Partner's odds of (a, b), not sorted, according to what an unsuccessful opportunity does to the pattern:")
for t in [0, 2, 6]:
    q = 1 - np.exp(-g*w*t)                  # chance that component k, if it is the one, has committed by t
    unchanged = c**2*q + (1 - np.sum(c**2*q))*c**2
    weighted = c**2*q + c**2*(1 - q)
    print(f"   t = {t}:   pattern left unchanged {np.round(unchanged, 4)}     faster component made less likely {np.round(weighted, 4)}")
print("   (0.5, 0.5) is what the partner must find whatever is done at the object.)")

print()
print("2. Which dependences of the chance on the pattern are open to signalling?")
print("   A distant partner can leave a two-state marker as (0 or 1), or as (alike or opposed), or as a tilted pair:")
ens = {"0 or 1": [np.array([1., 0]), np.array([0., 1])], "alike or opposed": [np.array([1., 1])/np.sqrt(2), np.array([1., -1])/np.sqrt(2)],
       "tilted pair": [np.array([np.cos(.4), np.sin(.4)]), np.array([-np.sin(.4), np.cos(.4)])]}
X = np.array([[0., 1], [1, 0]])
tests = {"odds that the marker is '0'": lambda m: m[0]**2,
         "odds of 'alike'": lambda m: ((m[0] + m[1])**2)/2,
         "average turning rate (rates 1, 3 on '0', '1')": lambda m: m[0]**2*1 + m[1]**2*3,
         "degree of record under a flip": lambda m: np.sqrt(max(0, 1 - (m @ X @ m)**2)),
         "square of the odds of '0'": lambda m: m[0]**4,
         "how definite the marker is as 0-or-1": lambda m: abs(m[0]**2 - m[1]**2)}
print("   chance depends on                              average over the partner's two answers, for each reading     signal")
for name, f in tests.items():
    vals = [0.5*(f(e[0]) + f(e[1])) for e in ens.values()]
    print(f"   {name:46s} {np.round(vals, 4)}   {'none' if np.ptp(vals) < 1e-12 else 'YES'}")

print()
print("3. One opportunity of length t against two of length t/2  (t = 4; rates g*w_k = 0.05 and 0.15)")
t = 4.0; lam = g*w
print("   chance that a component of rate w_k has committed:")
lin = lambda tt: lam*tt; ex = lambda tt: 1 - np.exp(-lam*tt)
for name, q in [("proportional to time (g*w*t)", lin), ("waiting law (1 - exp(-g*w*t))", ex)]:
    one = q(t); two = 1 - (1 - q(t/2))**2
    print(f"   {name:32s} one interval {np.round(one, 5)}   two halves {np.round(two, 5)}   same: {np.allclose(one, two)}")
print("   relationship between the two components left in the unsorted description (1 = intact):")
def coh(n, rule):                            # n equal intervals
    rho = dm(c).astype(complex)
    for _ in range(n):
        s = np.exp(-lam*t/n); M = np.diag(np.sqrt(s))
        committed = np.diag(np.diag(rho)*(1 - s))
        if rule == "survivors re-weighted, relationship kept": rest = M @ rho @ M
        if rule == "survivors re-weighted, relationship scrambled": rest = np.diag(np.diag(M @ rho @ M))
        if rule == "pattern left unchanged": rest = rho*(1 - np.trace(committed).real)
        rho = committed + rest
    return abs(rho[0, 1])/0.5, np.real(np.diag(rho))
for rule in ["survivors re-weighted, relationship kept", "survivors re-weighted, relationship scrambled", "pattern left unchanged"]:
    r = [coh(n, rule) for n in (1, 2, 8)]
    print(f"   {rule:46s} 1, 2, 8 intervals: " + ", ".join(f"{x[0]:.4f}" for x in r) + f"   component odds after 8: {np.round(r[2][1], 4)}")
print(f"   expected for the first: exp(-(rate1 + rate2) t / 2) = {np.exp(-np.sum(lam)*t/2):.4f}")

print()
print("4. Turning rates at rest, m c^2 / hbar:")
hbar, c0 = 1.054571817e-34, 2.99792458e8
for name, m in [("electron", 9.1093837e-31), ("proton", 1.67262192e-27), ("dust grain 1e-15 kg", 1e-15)]:
    print(f"   {name:22s} {m*c0*c0/hbar:.3e} per second")
print("   light: no turning along its route (R34), so no chance of its own under this supposition.")
