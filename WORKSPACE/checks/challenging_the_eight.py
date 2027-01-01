"""Exchange 70. Checks for the challenge to results 426 and 427.
A. Two routes producing an actual arrival: contributing against being required.
B. Separateness: relationships created and removed by reversible change alone.
C. Symmetry: exactly when possibility keeps it.
D. Direction: relatedness spreading from an unrelated start, and the same run backward.
Needs numpy."""
import numpy as np, functools
rng = np.random.default_rng(70)
kron = lambda *v: functools.reduce(np.kron, v)
print("A. Two routes R and L recombined at a device with exits 1 and 2. Odds of an arrival at exit 1 for four earlier patterns:")
mix = np.array([[1, 1], [1, -1]])/np.sqrt(2)
for name, v in (("route R only", [1, 0]), ("route L only", [0, 1]), ("both, in step", [1/np.sqrt(2), 1/np.sqrt(2)]), ("both, opposed", [1/np.sqrt(2), -1/np.sqrt(2)])):
    print(f"   {name:16s} {abs(mix[0] @ np.array(v))**2:.2f}")
print("   An actual arrival at exit 1 requires only that the pattern was not 'both, opposed'. It requires neither route.")
print("   With the pattern 'both, in step': contribution to exit 1 from R = 0.5, from L = 0.5 (sizes 0.707 x 0.707 each); they add to 1.")

print()
print("B. How far a thing is from having a pattern of its own: 0 = has one, 0.5 = wholly bound up in a relationship (two alternatives).")
def own(state, keep, n):
    psi = state.reshape([2]*n); psi = np.moveaxis(psi, keep, 0).reshape(2, -1); rho = psi @ psi.conj().T
    return 1 - np.trace(rho @ rho).real
z0, z1 = np.array([1, 0], complex), np.array([0, 1], complex); plus = (z0 + z1)/np.sqrt(2)
CX = lambda c, t, n: sum(kron(*[(np.outer(b, b.conj()) if i == c else (np.array([[0, 1], [1, 0]]) if (i == t and k == 1) else np.eye(2))) for i in range(n)]) for k, b in enumerate((z0, z1)))
SW = lambda a, b, n: CX(a, b, n) @ CX(b, a, n) @ CX(a, b, n)
s = kron(plus, z0, z0); print(f"   start, A B C unrelated:                       A {own(s,0,3):.2f}  B {own(s,1,3):.2f}  C {own(s,2,3):.2f}")
s1 = CX(0, 1, 3) @ s; print(f"   A interacts with B (reversible):              A {own(s1,0,3):.2f}  B {own(s1,1,3):.2f}  C {own(s1,2,3):.2f}")
s2 = CX(0, 1, 3) @ s1; print(f"   the same interaction run backward:            A {own(s2,0,3):.2f}  B {own(s2,1,3):.2f}  C {own(s2,2,3):.2f}")
s3 = SW(1, 2, 3) @ s1; print(f"   instead, B hands its relationship on to C:    A {own(s3,0,3):.2f}  B {own(s3,1,3):.2f}  C {own(s3,2,3):.2f}")
U = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
s4 = kron(U, np.eye(2), np.eye(2)) @ s1; print(f"   any reversible change applied to A alone:     A {own(s4,0,3):.2f}  B {own(s4,1,3):.2f}  C {own(s4,2,3):.2f}")
s5 = kron(z0, z0, z0); print(f"   a commitment at B (either answer):            A {own(s5,0,3):.2f}  B {own(s5,1,3):.2f}  C {own(s5,2,3):.2f}")

print()
print("C. Six places in a ring; the rule of change treats all places alike. Odds at the six places after time 3.1, nothing committed:")
H = np.zeros((6, 6))
for i in range(6): H[i, (i+1) % 6] = H[(i+1) % 6, i] = 1
w_, V = np.linalg.eigh(H); Ut = (V*np.exp(-1j*w_*3.1)) @ V.conj().T
for name, v in (("even pattern", np.ones(6)), ("pattern slightly uneven at the start (one place 10% larger)", np.array([1.1, 1, 1, 1, 1, 1.0])), ("pattern wholly at one place at the start", np.eye(6)[2])):
    v = v/np.linalg.norm(v); print(f"   {name:60s}", np.round(abs(Ut @ v)**2, 3))
H2 = H.copy(); H2[0, 0] = 0.8; w2, V2 = np.linalg.eigh(H2); U2 = (V2*np.exp(-1j*w2*3.1)) @ V2.conj().T
print(f"   {'even pattern, but the rule favours one place':60s}", np.round(abs(U2 @ (np.ones(6)/np.sqrt(6)))**2, 3))

print()
print("D. A thing meets n fresh responders in turn, each taking a faint record (likeness 0.9 between its two conditions). Nothing commits.")
print("   n responders met:          ", "  ".join(f"{n:5d}" for n in (0, 1, 3, 10, 30)))
print("   thing's distance from a pattern of its own:", "  ".join(f"{(1 - (1 + 0.9**(2*n))/2):.3f}" for n in (0, 1, 3, 10, 30)))
print("   Run backward from the end, the same numbers are passed through in the opposite order, back to 0.")
