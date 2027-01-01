"""Exchange 64. Small checks for the discussion of commitment, history and time, and for the first
consolidation (order independence, no signalling, history-independence, what commitment preserves).
Patterns are arrows (complex amplitudes); ideal commitment as derived in results 163-174. Needs numpy."""
import numpy as np
rng = np.random.default_rng(64)
def runitary(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))); return q*(np.diag(r)/abs(np.diag(r)))
d = 3; U = runitary(d); B1 = runitary(d); B2 = runitary(d)
P1 = [np.outer(B1[:, i], B1[:, i].conj()) for i in range(d)]; P2 = [np.outer(B2[:, i], B2[:, i].conj()) for i in range(d)]
def seq(rho, first, mid, second): return np.array([[np.trace(Pb @ mid @ Pa @ rho @ Pa @ mid.conj().T @ Pb).real for Pb in second] for Pa in first])
print("A1. Is there a direction in the commitment rule itself?")
print("    Experiment F: commit to question 1, let the pattern change (U), commit to question 2.  Odds of (a, b).")
print("    Experiment R: commit to question 2, undo the change (U reversed), commit to question 1.  Odds of (b, a).")
for name, rho in (("nothing settled beforehand (every alternative equally open)", np.eye(d)/d), ("a fact beforehand (pattern definite at the start)", np.diag([1.0, 0, 0]).astype(complex))):
    F = seq(rho, P1, U, P2); Rv = seq(rho, P2, U.conj().T, P1).T
    print(f"    {name}:  greatest difference between F and R odds = {np.abs(F - Rv).max():.4f}")

print()
print("A2. Can two different histories arrive at the same present?")
ket = lambda *a: np.array(a, dtype=complex)/np.linalg.norm(a)
z0, z1 = ket(1, 0), ket(0, 1); xp, xm = ket(1, 1), ket(1, -1)
def ensemble(state, bases):                           # commit each member to the given question; return outcome odds and resulting patterns
    out = {}
    for i, a in enumerate(bases[0]):
        for j, b in enumerate(bases[1]):
            v = np.kron(a, b); p = abs(np.vdot(v, state))**2; out[(i, j)] = (p, v)
    return out
hA, hB = np.kron(z0, z0), np.kron(z1, z1)             # object and its responder after fact A, after fact B
print("    Object and responder after fact A: (0, 'saw 0'); after fact B: (1, 'saw 1').")
print(f"    overlap of the two presents now: {abs(np.vdot(hA, hB)):.3f}  (0 = perfectly distinguishable)")
eA, eB = ensemble(hA, ((xp, xm), (xp, xm))), ensemble(hB, ((xp, xm), (xp, xm)))
print("    Then each is asked a question whose answer was fully open (the crosswise question).")
print("    new outcomes     odds after history A    odds after history B    same resulting pattern?")
for k in eA: print(f"      {k}   {eA[k][0]:18.3f} {eB[k][0]:22.3f} {str(np.allclose(eA[k][1], eB[k][1])):>22s}")
eA2, eB2 = ensemble(hA, ((xp, xm), (z0, z1))), ensemble(hB, ((xp, xm), (z0, z1)))
print("    If only the object is asked and the responder is left alone: odds after A", [float(round(eA2[k][0], 2)) for k in eA2], " after B", [float(round(eB2[k][0], 2)) for k in eB2])
print("    After the crosswise question, the original question is open again: odds of 0 and 1 on asking it once more:", round(abs(np.vdot(z0, xp))**2, 2), round(abs(np.vdot(z1, xp))**2, 2))

print()
print("A3. Is the number of past commitments carried by the present?")
rho = np.diag([0.3, 0.7]).astype(complex); Pz = [np.outer(z0, z0.conj()), np.outer(z1, z1.conj())]
once = [Pz[i] @ rho @ Pz[i] for i in range(2)]; twice = [Pz[i] @ o @ Pz[i] for i, o in enumerate(once)]
print(f"    the same question asked once, and asked twice (same answer both times): greatest difference in the resulting pattern = {max(np.abs(a - b).max() for a, b in zip(once, twice)):.1e}")

print()
print("B. Consolidation: which principles imply which. A linked pair, both asked the same question.")
pair = (np.kron(z0, z0)*np.sqrt(0.7) + np.kron(z1, z1)*np.sqrt(0.3))
def joint(rule, first):                               # odds of (a, b) when 'first' commits first, under a rule for the second outcome
    J = np.zeros((2, 2))
    for a in range(2):
        pa = 0.7 if a == 0 else 0.3
        for b in range(2):
            lud = 1.0 if b == a else 0.0               # derived rule: the partner's answer agrees
            pb = rule(lud, first)
            if first == "A": J[a, b] = pa*pb
            else: J[b, a] = pa*pb
    return J
rules = {"derived rule (results 163-174)": lambda lud, first: lud,
         "rival 1: whoever commits second gets the opposite answer if A was first": lambda lud, first: (1 - lud) if first == "A" else lud}
print("    rule                                                                     joint odds, A first          joint odds, B first        B's own odds (A first, B first)")
for name, r in rules.items():
    JA, JB = joint(r, "A"), joint(r, "B")
    print(f"    {name:72s} {np.round(JA.ravel(), 2)}   {np.round(JB.ravel(), 2)}   {np.round(JA.sum(axis=0), 2)} {np.round(JB.sum(axis=0), 2)}")
print("    rival 1 breaks order independence and ALSO changes B's own odds, so it signals.")
sym = np.kron(z0, z0)/np.sqrt(2) + np.kron(z1, z1)/np.sqrt(2)
print("    rival 2, on an evenly linked pair: second committer gets the opposite answer if A was first.")
JA = np.array([[0, 0.5], [0.5, 0]]); JB = np.array([[0.5, 0], [0, 0.5]])
print(f"      joint A first {JA.ravel()}, joint B first {JB.ravel()};  B's own odds {JA.sum(axis=0)} and {JB.sum(axis=0)};  A's own odds {JA.sum(axis=1)} and {JB.sum(axis=1)}")
print("      -> no signalling here, yet order dependence.")
print("    rival 2b, any linked pair: if B commits first, A's answer is drawn afresh from A's own odds (no agreement).")
JA = np.array([[0.7, 0], [0, 0.3]]); JB = np.outer([0.7, 0.3], [0.7, 0.3])
print(f"      joint A first {JA.ravel()}, joint B first {np.round(JB.ravel(), 2)};  B's own odds {JA.sum(axis=0)} and {np.round(JB.sum(axis=0), 2)};  A's own odds {JA.sum(axis=1)} and {np.round(JB.sum(axis=1), 2)}")
print("      -> no signalling for any pair, yet order dependence. No signalling does not give order independence.")
V = np.array([[1, -1], [1, 1]])/np.sqrt(2)
print("    rival 3: the derived rule, followed by a fixed scrambling of whichever member just committed.")
print(f"      joint odds unchanged in either order (the scrambling comes after the local answer). Asked again at once, the same answer recurs with odds {abs(V[0,0])**2:.2f}, not 1.")
print("      -> order independence, no signalling and history-independence all hold; 'a certain answer changes nothing' fails.")
