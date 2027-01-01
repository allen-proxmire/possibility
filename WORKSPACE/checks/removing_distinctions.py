"""Exchange 66. A fixed procedure that removes every present physical distinction between three histories,
every new answer record included, with no selection of outcomes.
GPT's note did not reach this session; this is a construction rebuilt from Allen's description of it.
Histories: N = linked pair (00 + 11)/sqrt2 with the responder R0 ready;  C0 = pair 00, R0 'saw 0';  C1 = pair 11, R0 'saw 1'.
Procedure (the same whatever the history): ask member 1 the question Y, member 2 the question X, R0 the three-way
question F. Y and X are both crosswise to the original question, and crosswise to each other.
Ideal commitment as in results 163-174. Needs numpy."""
import numpy as np, itertools, functools
k = lambda *a: np.array(a, dtype=complex)/np.linalg.norm(a)
kron = lambda *v: functools.reduce(np.kron, v)
z0, z1 = k(1, 0), k(0, 1); X = [k(1, 1), k(1, -1)]; Y = [k(1, 1j), k(1, -1j)]
w = np.exp(2j*np.pi/3); F = [k(1, 1, 1), k(1, w, w*w), k(1, w*w, w)]
r, s0, s1 = np.eye(3).astype(complex)
H = {"no earlier commitment": kron((kron(z0, z0) + kron(z1, z1))/np.sqrt(2), r), "committed 00": kron(z0, z0, s0), "committed 11": kron(z1, z1, s1)}
print("Odds of each triple of new answers (member 1, member 2, R0), twelve in all:")
tab = {}
for name, st in H.items():
    tab[name] = np.array([abs(np.vdot(kron(Y[i], X[j], F[l]), st))**2 for i, j, l in itertools.product(range(2), range(2), range(3))])
    print(f"  {name:22s}", np.round(tab[name], 4))
names = list(H)
print("Greatest difference in odds between any two histories:", f"{max(np.abs(tab[a] - tab[b]).max() for a in names for b in names):.1e}")
print("After each triple of answers the pattern of pair and R0 is the definite one named by the answers, the same in every history.")
print("The askers' records are the answers themselves, so their odds are the table above: identical.")
print()
print("So the whole present after the procedure, as a list of possible presents with their odds, is the same for all three histories.")
print()
print("What the same procedure does NOT do: return a predetermined state.")
print("  Every answer is open (odds 1/12 each). The present afterwards is one of twelve, by chance, in every history.")
print()
print("Comparison with asking X of both members (the procedure of result 373): odds that the two answers agree")
for name, st in H.items():
    p = sum(abs(np.vdot(kron(X[i], X[i], F[l]), st))**2 for i in range(2) for l in range(3))
    print(f"  {name:22s} {p:.2f}")
print("Asking X of both leaves the occurrence visible; asking Y of one and X of the other does not.")
