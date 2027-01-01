"""Exchange 65.
A. GPT's third case, and whether the consequences of a commitment's OCCURRENCE can disappear.
B. Result 361 reconsidered: prior facts, or boundary conditions?
Patterns are arrows; ideal commitment as in results 163-174. Needs numpy."""
import numpy as np
rng = np.random.default_rng(65)
k = lambda *a: np.array(a, dtype=complex)/np.linalg.norm(a)
z0, z1, xp, xm = k(1, 0), k(0, 1), k(1, 1), k(1, -1)
kron = lambda *v: np.asarray(__import__("functools").reduce(np.kron, v))
link = (kron(z0, z0) + kron(z1, z1))/np.sqrt(2)
def agree(state): return sum(abs(np.vdot(kron(a, a), state))**2 for a in (xp, xm))
print("A1. Crosswise answers of the two members agree with odds:")
print(f"    linked pattern, no earlier commitment: {agree(link):.2f};   after commitment to 00: {agree(kron(z0, z0)):.2f};   after commitment to 11: {agree(kron(z1, z1)):.2f}")

print()
print("A2. Three systems: the pair, and the responder R0 that took part in the commitment (ready state r; 'saw 0', 'saw 1').")
r, s0, s1 = np.eye(3)[0].astype(complex), np.eye(3)[1].astype(complex), np.eye(3)[2].astype(complex)
N = kron(link, r); C0 = kron(z0, z0, s0); C1 = kron(z1, z1, s1)
print(f"    overlaps now:  no-commitment with 'committed 00': {abs(np.vdot(N, C0)):.2f};  with 'committed 11': {abs(np.vdot(N, C1)):.2f};  00 with 11: {abs(np.vdot(C0, C1)):.2f}")
print("    Any change that can be run backward keeps these overlaps (it keeps every overlap). So no such change brings any two of the three together.")
W = np.linalg.qr(rng.normal(size=(12, 12)) + 1j*rng.normal(size=(12, 12)))[0]
print(f"    check with an arbitrary reversible change: overlaps after = {abs(np.vdot(W@N, W@C0)):.2f}, {abs(np.vdot(W@N, W@C1)):.2f}, {abs(np.vdot(W@C0, W@C1)):.2f}")

print()
print("A3. Further commitments. Ask R0 'are you in the pattern f = (r + saw0 + saw1)/sqrt3?' and ask the pair 'are you the linked pattern?'")
f = (r + s0 + s1)/np.sqrt(3); Pf = np.outer(f, f.conj()); Pl = np.outer(link, link.conj()); Q = np.kron(Pl, Pf)
for name, st in (("no earlier commitment", N), ("committed 00", C0), ("committed 11", C1)):
    out = Q @ st; p = np.vdot(out, out).real
    print(f"    {name:22s}: odds that both say yes = {p:.4f};  resulting pattern equals (linked, f): {np.allclose(out/np.sqrt(p), kron(link, f)) or np.allclose(abs(np.vdot(out/np.sqrt(p), kron(link, f))), 1)}")
print("    When both say yes the whole present (pair, R0, and the two askers each holding 'yes') is the same in all three histories.")
print("    Asking the pair alone: odds of 'yes, linked' are", f"{abs(np.vdot(link, link))**2:.2f} with no earlier commitment, {abs(np.vdot(link, kron(z0, z0)))**2:.2f} after 00, {abs(np.vdot(link, kron(z1, z1)))**2:.2f} after 11.")

print()
print("A4. Restoring the linked pattern with certainty, using the asker's answer.")
phm = (kron(z0, z0) - kron(z1, z1))/np.sqrt(2); Zfix = np.kron(np.eye(2), np.diag([1, -1]))
for name, st in (("no earlier commitment", link), ("committed 00", kron(z0, z0)), ("committed 11", kron(z1, z1))):
    pp, pm = abs(np.vdot(link, st))**2, abs(np.vdot(phm, st))**2
    print(f"    {name:22s}: asker's answer 'plus' {pp:.2f}, 'minus' {pm:.2f};  after a half turn on one member when 'minus', the pair is linked: {np.allclose(abs(np.vdot(Zfix@phm, link)), 1)}")
print("    The pair is restored every time. The asker now holds an answer that was certain without the earlier commitment and is 50/50 with it.")

print()
print("B. Forward and reverse odds, with the conditions at the two ends stated.")
d = 3
def runitary(d):
    q, rr = np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))); return q*(np.diag(rr)/abs(np.diag(rr)))
U, B1, B2 = runitary(d), runitary(d), runitary(d); psi = runitary(d)[:, 0]
P1 = [np.outer(B1[:, i], B1[:, i].conj()) for i in range(d)]; P2 = [np.outer(B2[:, i], B2[:, i].conj()) for i in range(d)]; Ppsi = np.outer(psi, psi.conj())
F = np.array([[np.trace(Pb @ U @ Pa @ Ppsi @ Pa @ U.conj().T @ Pb).real for Pb in P2] for Pa in P1])            # definite start, open end
R_same = np.array([[np.trace(Pa @ U.conj().T @ Pb @ Ppsi @ Pb @ U @ Pa).real for Pb in P2] for Pa in P1])       # reverse order, SAME definite start
R_swap = np.array([[np.trace(Ppsi @ Pa @ U.conj().T @ Pb @ (np.eye(d)/d) @ Pb @ U @ Pa @ Ppsi).real for Pb in P2] for Pa in P1]); R_swap /= R_swap.sum()
print(f"    forward: definite pattern at the start, nothing required at the end.")
print(f"    reverse with the same definite pattern again at ITS start:                    greatest difference {np.abs(F - R_same).max():.4f}")
print(f"    reverse with nothing settled at its start and the definite pattern REQUIRED at its end: greatest difference {np.abs(F - R_swap).max():.4f}")
a, b = B1[:, 0], B2[:, 1]
print(f"    simplest case: prepare a, change, ask b: {abs(np.vdot(b, U@a))**2:.4f};   prepare b, undo the change, ask a: {abs(np.vdot(a, U.conj().T@b))**2:.4f}")
