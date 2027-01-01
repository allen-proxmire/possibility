"""Exchange 71. Does a commitment restructure subsequent possibility? Each case is compared with the same
arrangement with no commitment, and with no interaction at all.
A. Narrowing earlier alternatives can open later ones.
B. A relationship between two things that never met.
C. A succession of commitments on a featureless start: marks left by arrivals alter where later things can go.
Needs numpy."""
import numpy as np, functools
rng = np.random.default_rng(71)
kron = lambda *v: functools.reduce(np.kron, v)
print("A. Two routes in step, recombined; exits 1 and 2. Odds of an arrival at exit 2:")
print("   no interaction on the way:                                     0.00")
print("   a responder takes a complete record of the route; no commitment: 0.50   (responder not looked at)")
print("   the route is committed (either answer):                         0.50")
print("   -> an exit with no odds acquires odds. The interaction alone does it. The commitment adds nothing to these odds.")

print()
print("B. A is linked to C1, B is linked to C2. A and B have never met. Then C1 and C2 are asked one joint question with four answers.")
z0, z1 = np.array([1, 0], complex), np.array([0, 1], complex)
link = (kron(z0, z0) + kron(z1, z1))/np.sqrt(2)
psi = kron(link, link).reshape(2, 2, 2, 2)                       # order A, C1, B, C2
psi = np.transpose(psi, (0, 2, 1, 3)).reshape(4, 4)              # rows: A,B ; columns: C1,C2
bell = [(kron(z0, z0) + kron(z1, z1))/np.sqrt(2), (kron(z0, z0) - kron(z1, z1))/np.sqrt(2), (kron(z0, z1) + kron(z1, z0))/np.sqrt(2), (kron(z0, z1) - kron(z1, z0))/np.sqrt(2)]
def relatedness(rho):                                            # 0 = A and B unrelated, 1 = A and B wholly bound to each other (and to nothing else)
    return max(np.real(np.vdot(b, rho @ b)) for b in bell)*4/3 - 1/3
rhoAB = psi @ psi.conj().T
print(f"   before anything is asked:                      A-B relatedness {relatedness(rhoAB):.2f}")
tot = np.zeros((4, 4), complex)
for k, b in enumerate(bell):
    v = psi @ b.conj(); p = np.vdot(v, v).real; r = np.outer(v, v.conj())/p; tot += p*r
    print(f"   C1, C2 committed, answer {k+1} (odds {p:.2f}):            A-B relatedness {relatedness(r):.2f}")
print(f"   C1, C2 committed, answer not used to sort:     A-B relatedness {relatedness(tot):.2f}")
print(f"   C1 and C2 interact reversibly, nothing committed, C's not looked at: A-B relatedness {relatedness(rhoAB):.2f}")
print("   -> given the answer, A and B are wholly related though they never met. Without a commitment that relationship exists only relative to each part of the C's.")

print()
print("C. Twelve places in a ring, all alike. Each arriving thing starts spread evenly, changes for a fixed time under one fixed rule")
print("   (passing between neighbours; turning a little faster at a place for every mark already there), then arrives at one place and leaves a mark.")
N, t, v = 12, 1.5, 0.9
H0 = np.zeros((N, N))
for i in range(N): H0[i, (i+1) % N] = H0[(i+1) % N, i] = 1
even = np.ones(N)/np.sqrt(N)
def odds(marks):
    w, V = np.linalg.eigh(H0 + np.diag(v*marks)); return abs((V*np.exp(-1j*w*t)) @ (V.T @ even))**2
def uneven(p): return 1 + np.sum(p*np.log(p + 1e-300))/np.log(N)          # 0 = even over all places, 1 = certain of one place
runs, steps = 400, 40; U = np.zeros(steps); avg = np.zeros((steps, N)); rep = np.zeros(steps); bits = np.zeros(steps)
for r in range(runs):
    marks = np.zeros(N); b = 0.0
    for n in range(steps):
        p = odds(marks); U[n] += uneven(p); avg[n] += np.roll(p, 0); rep[n] += p @ (marks/marks.sum()) if marks.sum() else 1/N
        j = rng.choice(N, p=p/p.sum()); b += -np.log2(p[j]/p.sum()); bits[n] += b; marks[j] += 1
U /= runs; avg /= runs; rep /= runs; bits /= runs
print("   arrival number:                                         " + "  ".join(f"{n+1:5d}" for n in (0, 1, 2, 4, 9, 19, 39)))
print("   unevenness of its odds, given the marks (0 even, 1 certain): " + "  ".join(f"{U[n]:5.3f}" for n in (0, 1, 2, 4, 9, 19, 39)))
print("   its odds with the marks NOT used (averaged over histories), greatest departure from 1/12: " + "  ".join(f"{np.abs(avg[n] - 1/N).max():5.3f}" for n in (0, 1, 2, 4, 9, 19, 39)))
print("   odds of arriving where an earlier mark is, against 0.083 if marks made no difference: " + "  ".join(f"{rep[n]:5.3f}" for n in (0, 1, 2, 4, 9, 19, 39)))
print("   what must be said to give the particular history so far (yes/no questions): " + "  ".join(f"{bits[n]:5.1f}" for n in (0, 1, 2, 4, 9, 19, 39)))
print("   The rule and the start never change. They take the same few lines to state throughout.")
