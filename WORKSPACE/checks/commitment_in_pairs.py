"""Exchange 33. Commitment by one member of a related pair.
Pattern: four joint alternatives 00, 01, 10, 11 equal, with 11 reversed.
'route' = which route; 'exit' = which exit after that member's routes are recombined.
No update rule is assumed: several are tried. Needs numpy."""
import numpy as np
R = np.array([[1, 1], [1, -1]])/np.sqrt(2); I = np.eye(2)
rev = np.array([1, 1, 1, -1])/2.0
prod = np.array([1, 1, 1, 1])/2.0
basis = {"route": I, "exit": R}        # rows are the alternatives
lab = {"route": ["route 0", "route 1"], "exit": ["exit +", "exit -"]}

print("1. What does B hold about A?   (pattern with 11 reversed)")
for qa in ["route", "exit"]:
    for qb in ["route", "exit"]:
        J = np.abs(np.kron(basis[qa], basis[qb]) @ rev)**2
        print(f"   A's {qa:5s} against B's {qb:5s}: odds of the four pairings {np.round(J, 3)}"
              f"   {'<- go together exactly' if np.allclose(sorted(J), [0, 0, .5, .5]) else ''}")

def commit(psi, who, q, n=2):
    """who commits (0 = A, 1 = B) to an alternative of kind q. Returns list of (odds, pattern of the other)."""
    M = psi.reshape(2, 2) if who == 0 else psi.reshape(2, 2).T
    out = []
    for a in range(2):
        phi = basis[q][a] @ M
        p = float(phi @ phi); out.append((p, phi/np.sqrt(p) if p > 1e-15 else phi))
    return out

print()
print("2. One member commits; what is then open and what is certain about the other (surviving part kept as it is)")
for who, other in [(0, "B"), (1, "A")]:
    me = "AB"[who]
    for q in ["route", "exit"]:
        for a, (p, phi) in enumerate(commit(rev, who, q)):
            r = np.abs(phi)**2; e = np.abs(R @ phi)**2
            print(f"   {me} commits to {lab[q][a]} (odds {p:.2f}):  {other}'s route odds {np.round(r, 2)}   {other}'s exit odds {np.round(e, 2)}")

print()
print("3. Does the order matter?  Joint odds of (A's route, B's exit), counted A first and B first")
A_first = np.array([[p*abs((R @ phi)[b])**2 for b in range(2)] for p, phi in commit(rev, 0, "route")])
B_first = np.array([[p*abs(phi[a])**2 for a in range(2)] for p, phi in commit(rev, 1, "exit")]).T
print("   A first:", np.round(A_first.ravel(), 3), "  B first:", np.round(B_first.ravel(), 3), "  from the joint totals:",
      np.round(np.abs(np.kron(I, R) @ rev)**2, 3))

print()
print("4. Rival rules for what A's commitment does to the rest.  (dm = description by odds for every device)")
def dm(v): return np.outer(v, v.conj())
def reduced_B(psi): M = psi.reshape(2, -1); return M.T @ M.conj()
def rules(psi, q):
    M = psi.reshape(2, -1); prior = reduced_B(psi); d = prior.shape[0]
    res = {}
    keep, scr, nothing, reset = [], [], [], []
    for a in range(2):
        phi = basis[q][a] @ M; p = float(np.vdot(phi, phi).real)
        if p < 1e-15: continue
        rho = dm(phi/np.sqrt(p))
        keep.append((p, rho))
        if d == 2: s = np.diag(np.diag(rho))
        else:                                  # three things: scramble the relations among B's routes only
            s = rho.copy().reshape(2, 2, 2, 2); s[0, :, 1, :] = 0; s[1, :, 0, :] = 0; s = s.reshape(4, 4)
        scr.append((p, s)); nothing.append((p, prior))
        plus = np.ones(d)/np.sqrt(d); reset.append((p, dm(plus)))
    return {"keep the surviving part as it is": keep, "also settle or scramble B's routes": scr,
            "nothing follows for the rest": nothing, "reset the rest to a fixed pattern": reset}, prior
print("   rule                                 B's unconditioned odds unchanged?        odds of (A route 1, B exit +)")
print("                                        product pattern   reversed pattern       (joint total is zero)")
for name in ["keep the surviving part as it is", "also settle or scramble B's routes", "nothing follows for the rest", "reset the rest to a fixed pattern"]:
    oks = []
    for psi in [prod, rev]:
        ok = True
        for q in ["route", "exit"]:
            rs, prior = rules(psi, q)
            ok &= np.allclose(sum(p*rho for p, rho in rs[name]), prior)
        oks.append(ok)
    rs, _ = rules(rev, "route")
    p1, rho1 = rs[name][1]; plusB = R[0]
    print(f"   {name:36s} {str(oks[0]):17s} {str(oks[1]):22s} {p1*float(plusB @ rho1 @ plusB):.3f}")

print()
print("5. Three things.")
def tie2(rho):                          # measure of the B-C relationship when the pair has a definite pattern
    rB = rho.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3); return 2*(1 - np.trace(rB @ rB).real)
chain = np.array([(-1)**(a*b + b*c) for a in range(2) for b in range(2) for c in range(2)])/np.sqrt(8)
rs, prior = rules(chain, "route")
print("   Chain (A related to B, B related to C). A commits to a route; surviving part kept as it is:")
print("      B-C relationship after each outcome:", np.round([tie2(rho) for p, rho in rs["keep the surviving part as it is"]], 3))
apart = np.kron(np.array([1, 1])/np.sqrt(2), rev)       # A independent of a related pair B-C
print("   A independent of a related pair B-C. A commits to a route.")
rs, prior = rules(apart, "route")
for name in ["keep the surviving part as it is", "also settle or scramble B's routes"]:
    ok = np.allclose(sum(p*rho for p, rho in rs[name]), prior)
    print(f"      {name:36s} B and C together, unconditioned, unchanged: {ok}")
