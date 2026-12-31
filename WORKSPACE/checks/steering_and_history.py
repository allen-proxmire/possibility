"""Exchange 36. The rival 'half-turn in one survivor only when the answer was
uncertain', confronted with a distant partner who can prepare A's pattern
conditionally. A has routes 0,1,2; coarse question: 'on 2' or 'among 0,1'.
Pair pattern  PSI = p (x) |0>_B + q (x) |1>_B,  p = part of a within routes 0,1,
q = part on route 2.  B either reads its route or recombines its two routes.
Needs numpy."""
import numpy as np
rng = np.random.default_rng(17)
s = 1/np.sqrt(2)
P = np.diag([1., 1, 0]); HALF = np.diag([1., -1, 1])
EXIT = np.array([[s, s, 0], [s, -s, 0], [0, 0, 1]])
B_read = np.eye(2); B_rec = np.array([[s, s], [s, -s]])

def conditional(a, Bdev):
    p, q = P @ a, (np.eye(3) - P) @ a
    PSI = np.outer(p, [1, 0]) + np.outer(q, [0, 1])         # PSI[a_route, b_route]
    out = []
    for y in range(2):
        alpha = PSI @ Bdev[y]; py = float(alpha @ alpha)
        out.append((py, alpha/np.sqrt(py)))
    return out
def uncertain(v): t = float((P @ v) @ (P @ v)); return 1e-12 < t < 1 - 1e-12
def leave(v, rule, alone=False):
    """What the coarse commitment leaves of one pattern v, outcome 'among 0,1' (unnormalised)."""
    k = P @ v
    if rule == "kept as it is": return k
    if rule == "half-turn if uncertain": return HALF @ k if uncertain(v) else k
    if rule == "half-turn if uncertain and prepared alone": return HALF @ k if (uncertain(v) and alone) else k
def later(a, Bdev, rule, D):
    """A's unconditioned odds for a later device D after the coarse outcome 'among 0,1'."""
    tot = np.zeros(3)
    for py, alpha in conditional(a, Bdev):
        tot += py*(D @ leave(alpha, rule))**2
    return tot

a = np.sqrt([.5, .3, .2])
print("The pattern used in the A-alone counterexample: contributions", np.round(a, 4))
print("B recombines: A's conditional patterns", [(round(py, 3), np.round(al, 4)) for py, al in conditional(a, B_rec)])
print("B reads its route: A's conditional patterns", [(round(py, 3), np.round(al, 4)) for py, al in conditional(a, B_read)])
print()
print("A's later exit odds (+, -), not sorted by B's answer:")
print("   rule                                        B reads route      B recombines     B can signal?")
for rule in ["kept as it is", "half-turn if uncertain", "half-turn if uncertain and prepared alone"]:
    r1 = later(a, B_read, rule, EXIT)[:2]; r2 = later(a, B_rec, rule, EXIT)[:2]
    print(f"   {rule:42s} {np.round(r1, 4)}  {np.round(r2, 4)}   {'YES' if not np.allclose(r1, r2) else 'no'}")
print("   A alone, same pattern, never linked:")
for rule in ["kept as it is", "half-turn if uncertain", "half-turn if uncertain and prepared alone"]:
    print(f"   {rule:42s} {np.round((EXIT @ leave(a, rule, alone=True))[:2]**2, 4)}")

print()
print("Arbitrary patterns: 2000 random patterns a and random later devices; rival = turn route 1 by an angle t when uncertain")
def gap(t):
    worst = 0
    T = lambda v: (np.diag([1, np.cos(t), 1]) @ P @ v if uncertain(v) else P @ v)
    for _ in range(2000):
        a = rng.normal(size=3); a /= np.linalg.norm(a)
        D = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        o = []
        for Bdev in (B_read, B_rec):
            tot = np.zeros(3)
            for py, al in conditional(a, Bdev):
                k = T(al); n0 = np.linalg.norm(P @ al); n1 = np.linalg.norm(k)
                k = k*(n0/n1) if n1 > 1e-12 else k           # keep the odds of the outcome as the square rule gives them
                tot += py*(D @ k)**2
            o.append(tot)
        worst = max(worst, np.max(np.abs(o[0] - o[1])))
    return worst
for t in [0.0, 0.1, 0.5, np.pi]:
    print(f"   angle {t:.3f}: largest difference B can cause in A's later odds {gap(t):.4f}")

print()
print("Is the conditionally prepared pattern exactly the solitary one? 2000 random a: largest mismatch",
      f"{max(np.linalg.norm(conditional(a_, B_rec)[0][1] - a_) for a_ in [v/np.linalg.norm(v) for v in rng.normal(size=(2000, 3))]):.1e}")
