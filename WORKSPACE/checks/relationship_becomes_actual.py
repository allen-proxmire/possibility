"""Exchange 100. A third thing that responds only to whether two others agree or differ.
GPT's example, checked.  Signed form of the pair rules.
Run: python3 -I relationship_becomes_actual.py"""
import numpy as np
np.set_printoptions(precision=3, suppress=True)
s = 1 / np.sqrt(2)
def rel_pure(v):                                   # relationship between A and B for a definite joint pattern (borrowed measure)
    sv = np.linalg.svd(v.reshape(2, 2), compute_uv=False) ** 2; sv = sv[sv > 1e-15]
    return float(-(sv * np.log2(sv)).sum())
def rel_mixed(rho):                                # for unsorted cases: a borrowed test that is zero exactly when A and B are unrelated (two alternatives each)
    pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    ev = np.linalg.eigvalsh(pt); return float(-ev[ev < 0].sum() * 2)
plus = s * np.array([1., 1]); ab = np.kron(plus, plus)            # A and B independent, each open evenly
print("A and B independent, each open evenly between its two alternatives")
print("  relationship between A and B:", round(rel_pure(ab), 3))
# C responds only to agree/differ: joint pattern of A,B,C
abc = np.zeros((4, 2)); 
for a in (0, 1):
    for b in (0, 1): abc[2 * a + b, a ^ b] = ab[2 * a + b]
print("C has responded (agree -> c0, differ -> c1); nothing committed")
rho_ab = abc @ abc.T
print("  A and B, C left out of account: relationship", round(rel_mixed(rho_ab), 3))
rho_ac = np.einsum('abc,dbe->acde', abc.reshape(2, 2, 2), abc.reshape(2, 2, 2)).reshape(4, 4)
print("  A and C, B left out of account: relationship", round(rel_mixed(rho_ac), 3), " (C tells nothing about A alone)")
pa = [float((abc.reshape(2, 2, 2)[a] ** 2).sum()) for a in (0, 1)]
print("  A alone:", pa, "; C alone:", [float((abc[:, c] ** 2).sum()) for c in (0, 1)])
print("C commits")
for c, nm in ((0, "agree"), (1, "differ")):
    v = abc[:, c]; p = float(v @ v); v = v / np.sqrt(p)
    a_alone = [float((v.reshape(2, 2)[a] ** 2).sum()) for a in (0, 1)]
    print(f"  answer '{nm}' (odds {p:.2f}): A-B pattern {v.round(3)}, relationship {rel_pure(v):.3f}; A alone {a_alone}")
mix = sum(np.outer(abc[:, c], abc[:, c]) for c in (0, 1))
print("  cases not sorted by the answer: relationship", round(rel_mixed(mix), 3))
print("the same by a reversible interaction between A and B directly (A's alternative switched if B is on 1, from A on 0 and B open):")
v = s * np.array([1., 0, 0, 1]); print("  relationship", round(rel_pure(v), 3), "; nothing committed; can be undone")

print("\nA coarse responder and interference")
print("three routes, a responder that answers alike to A and B (strength of its distinction between A and B = d):")
psi = np.ones(3) / np.sqrt(3)
for d in (0.0, 0.1, 0.5, 1.0):
    # responder conditions for routes A,B,C: A -> r0, B -> cos r0 + sin r1 (angle d*pi/2), C -> r2
    th = d * np.pi / 2
    R = np.array([[1, 0, 0], [np.cos(th), np.sin(th), 0], [0, 0, 1.]])
    rho = np.array([[psi[i] * psi[j] * (R[i] @ R[j]) for j in range(3)] for i in range(3)])
    print(f"  d = {d:.1f}: A-B relationship left {rho[0, 1] / (psi[0] * psi[1]):.3f} ; A-C left {rho[0, 2] / (psi[0] * psi[2]):.3f}")
