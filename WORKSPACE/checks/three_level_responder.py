"""Exchange 43. A three-level responder (construction reported by Allen as GPT's;
rebuilt here from its stated properties). Object O: lower pattern S, higher A,
energies -D/2, +D/2; place 1 = (S + A)/sqrt2, place 2 = (S - A)/sqrt2.
Responder R: levels 0, 1, 2 with energies 0, D, 2D. Total-energy sectors:
{S0}, {A0, S1}, {A1, S2}, {A2}. Units D = 1. Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
def ket(o, n):                       # o: 0 = S, 1 = A ; n = responder level
    v = np.zeros(6); v[3*o + n] = 1.0; return v
S0, S1, S2, A0, A1, A2 = ket(0, 0), ket(0, 1), ket(0, 2), ket(1, 0), ket(1, 1), ket(1, 2)
fp = [(A0 + S1)*s, (A1 + S2)*s]; fm = [(A0 - S1)*s, (A1 - S2)*s]
K1 = np.outer(S1, fp[0]) + np.outer(A1, fp[1])            # 'found at place 1'
K2 = np.outer(S1, -fm[0]) + np.outer(A1, fm[1])           # 'found at place 2'
K0 = np.outer(S0, S0) + np.outer(A2, A2)                  # no answer
H = np.diag([-0.5 + 0, -0.5 + 1, -0.5 + 2, 0.5 + 0, 0.5 + 1, 0.5 + 2])
P_sector = [np.diag((np.abs(np.diag(H) - e) < 1e-9)*1.0) for e in (-0.5, 0.5, 1.5, 2.5)]
print("outcomes exhaust the odds:", np.allclose(K0.T @ K0 + K1.T @ K1 + K2.T @ K2, np.eye(6)))
print("each outcome keeps every total-energy sector to itself:", all(np.allclose(P @ K, K @ P) for K in (K0, K1, K2) for P in P_sector))

place = {1: np.array([s, s]), 2: np.array([s, -s])}
def run(rho):
    """rho: 6x6 description. Returns for each outcome: odds, O's odds of being at place 1 / place 2 afterwards, average energy."""
    out = {}
    for name, K in (("no answer", K0), ("found at 1", K1), ("found at 2", K2)):
        r = K @ rho @ K.conj().T; p = float(np.trace(r).real)
        if p < 1e-14: out[name] = (0.0, np.nan, np.nan, np.nan); continue
        r = r/p; rO = r.reshape(2, 3, 2, 3).trace(axis1=1, axis2=3)
        out[name] = (p, float((place[1] @ rO @ place[1]).real), float((place[2] @ rO @ place[2]).real), float(np.trace(r @ H).real))
    return out
def show(title, rho):
    print(title); e0 = float(np.trace(rho @ H).real)
    for name, (p, a1, a2, e) in run(rho).items():
        print(f"   {name:11s} odds {p:.4f}   afterwards at place 1: {a1:.4f}  at place 2: {a2:.4f}   average energy {e:+.3f} (before {e0:+.3f})")
dm = lambda v: np.outer(v, v.conj())
coh = np.ones(3)/np.sqrt(3)                               # levels 0,1,2 alike: related
objs = {"S (lower pattern)": np.array([1., 0]), "wholly at place 1": np.array([s, s]), "wholly at place 2": np.array([s, -s])}

print()
print("A. Responder with its three levels related (all alike).")
for name, o in objs.items(): show(f"  object {name}:", dm(np.kron(o, coh)))

print()
print("B. Same uncertainty of energy, no relation between the levels (level 0, 1 or 2, odds 1/3 each).")
mix = np.eye(3)/3
for name, o in objs.items(): show(f"  object {name}:", np.kron(dm(o), mix))

print()
print("C. Relation between the levels weakened by a factor c. Object wholly at place 2: odds of 'found at 1' (an empty place),")
print("   and, object in S, how surely it is at the place announced:")
for cfac in [1.0, 0.9, 0.5, 0.0]:
    rR = cfac*dm(coh) + (1 - cfac)*mix
    e = run(np.kron(dm(objs["wholly at place 2"]), rR))["found at 1"][0]
    f = run(np.kron(dm(objs["S (lower pattern)"]), rR))["found at 1"][1]
    print(f"   c = {cfac:.1f}:  empty place {e:.4f}   at the place announced {f:.4f}")

print()
print("D. The levels related, but out of step with the object by an angle t per level. Object wholly at place 2: odds of 'found at 1':")
for t in [0, 0.3, np.pi/2, np.pi]:
    r = np.exp(1j*t*np.arange(3))/np.sqrt(3)
    print(f"   t = {t:.3f}:  {run(dm(np.kron(objs['wholly at place 2'], r)))['found at 1'][0]:.4f}")

print()
print("E. Used a second time. After a success the responder is at level 1 exactly.")
show("  object wholly at place 2, responder at level 1:", dm(np.kron(objs["wholly at place 2"], np.array([0, 1., 0]))))

print()
print("F. Is failure a fact? The interaction is undone with no reading taken; odds of getting the starting pattern back.")
for name, o in objs.items():
    psi = np.kron(o, coh); p = [float((K @ psi) @ (K @ psi)) for K in (K0, K1, K2)]
    print(f"   object {name:18s} outcome odds {np.round(p, 4)}:  nothing became actual {1.0:.4f};"
          f"  'answered or not' settled, place open {p[0]**2 + (p[1] + p[2])**2:.4f};  everything settled {sum(x*x for x in p):.4f}")
