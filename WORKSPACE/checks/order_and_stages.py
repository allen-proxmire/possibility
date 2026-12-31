"""Exchange 35. Can 'separated commitments may be counted in either order' (R61)
with 'settling in stages' for ONE pattern (R63) protect the relationships of a
linked pair?  Pair: joint alternatives 00, 11, 22 with contributions sqrt(.5,.3,.2).
A: first settles '2 or not 2' (coarse), then its exit after recombining routes 0,1.
B: one complete commitment, with a device of our choosing. Needs numpy."""
import numpy as np
w = np.sqrt([.5, .3, .2]); PSI = np.diag(w)             # PSI[a, b]
s = 1/np.sqrt(2)
A_exit = np.array([[s, s, 0], [s, -s, 0], [0, 0, 1]])    # rows: exit +, exit -, route 2
B_dev = {"recombine 0,1 (answers +, -, route 2)": np.array([[s, s, 0], [s, -s, 0], [0, 0, 1]]),
         "recombine 1,2 (answers route 0, +', -')": np.array([[1, 0, 0], [0, s, s], [0, s, -s]]),
         "recombine all three": np.array([[1, 1, 1]/np.sqrt(3), [s, -s, 0], [1, 1, -2]/np.sqrt(6)])}
P01 = np.diag([1., 1, 0]); HALF = np.diag([1., -1, 1])

def direct_exit(alpha):                 # odds of A's exits for one pattern, exit settled directly
    return (A_exit @ alpha)**2
def B_first(Bm, mode):
    """Count B first. For each B answer y: A is then one pattern alpha_y. Apply to A alone:
       mode 'stages': coarse-then-exit has the odds of the exit directly (R63)
       mode 'weak'  : only if the coarse answer is certain is it known to change nothing; else unknown (nan)."""
    T = np.zeros((3, 2))                # rows y; columns A exit +, - (with coarse answer 'not 2')
    need = []
    for y in range(3):
        alpha = PSI @ Bm[y]; py = float(alpha @ alpha)
        if py < 1e-15: need.append("-"); continue
        a = alpha/np.sqrt(py); p_not2 = float(a[:2] @ a[:2])
        certain = p_not2 < 1e-12 or p_not2 > 1 - 1e-12
        need.append("certain" if certain else f"uncertain ({p_not2:.3f})")
        if mode == "weak" and not certain: T[y] = np.nan
        else: T[y] = py*direct_exit(a)[:2]
    return T, need
def A_first(Bm, rule):
    """Count A's coarse commitment first, with a proposed rule for what it leaves, then A's exit and B's answer."""
    J = P01 @ PSI                                    # surviving joint contributions
    if rule == "kept as it is": pass
    elif rule == "half-turn in one": J = HALF @ J
    elif rule == "half-turn only if the answer was uncertain":
        p = float(np.sum(J**2))/float(np.sum(PSI**2))
        if 1e-12 < p < 1 - 1e-12: J = HALF @ J
    if rule == "secret record":
        T = np.zeros((3, 2))
        for r in range(2):
            Jr = np.diag(np.eye(3)[r]) @ J; T += ((A_exit @ Jr @ Bm.T)**2).T[:, :2]
        return T
    return ((A_exit @ J @ Bm.T)**2).T[:, :2]

for name, Bm in B_dev.items():
    print("B's device:", name)
    Ts, need = B_first(Bm, "stages"); Tw, _ = B_first(Bm, "weak")
    print("   given B's answer, A's coarse answer is:", need)
    print("   joint odds (rows: B's answer; columns: A not-2 and exit +, exit -)")
    print("   B first + stages for A alone :", np.round(Ts.ravel(), 4))
    print("   B first + weak rule only     :", np.round(Tw.ravel(), 4))
    print("   from the joint totals        :", np.round(((A_exit @ PSI @ Bm.T)**2).T[:, :2].ravel(), 4))
    for rule in ["kept as it is", "half-turn in one", "secret record", "half-turn only if the answer was uncertain"]:
        Ta = A_first(Bm, rule)
        print(f"   A first, rule '{rule}': agrees with B-first: {np.allclose(Ta, Ts)}")
    print()

print("An unlinked pattern: A alone with contributions sqrt(.5,.3,.2) on routes 0,1,2 (B unrelated, any B answer leaves A as it was)")
a = w.copy()
print("   exit settled directly              :", np.round(direct_exit(a)[:2], 4))
for rule, K in [("kept as it is", P01), ("half-turn only if the answer was uncertain", HALF @ P01)]:
    print(f"   coarse first, rule '{rule}': {np.round(((A_exit @ K @ a)**2)[:2], 4)}")
print("   For this pattern no answer of B makes A's coarse answer certain, so the order rule and the weak rule never apply.")

print()
print("Weak rule with adding preserved: a fixed action K for the outcome 'not 2' must leave every pattern within routes 0,1 unchanged.")
for name, K in [("kept as it is", P01), ("half-turn in one", HALF @ P01)]:
    v = np.array([s, s, 0]); out = K @ v
    print(f"   {name:18s} pattern (0 and 1 alike) -> likeness to itself afterwards {float(out @ v)/np.linalg.norm(out):+.3f}")
