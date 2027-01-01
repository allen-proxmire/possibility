"""Exchange 79. Three independent alternatives arrive where only two independent conditions are available.
Counted honestly: every condition of every thing involved is included.
Needs numpy."""
import numpy as np
rng = np.random.default_rng(79)
e = np.eye(3)                                            # the three arriving alternatives
A, B = np.eye(2)                                         # the two conditions available for continuation
ang = 0.7
V = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])      # how alternatives 1 and 2 are carried into the two conditions
K_A = V @ e[:2]                                          # answer 'among 1 and 2': those two carried on, relationship kept
K_B = np.outer(B, e[2])                                  # answer '3': carried on into condition B
M = K_A + K_B                                            # the same carrying-on with nothing settled first
print("1. Reversible continuation of all three into two conditions: is there a rule that keeps every distinction?")
print("   the greatest number of mutually distinguishable conditions in a space of two is 2. Three cannot be kept apart. (Counting.)")
print()
print("2. Carrying on with nothing settled first (the rule M). Total odds afterwards, for five arriving patterns (should be 1):")
for _ in range(5):
    v = rng.normal(size=3) + 1j*rng.normal(size=3); v /= np.linalg.norm(v); print(f"     {np.linalg.norm(M @ v)**2:.3f}", end="")
print("\n   -> odds are not conserved. This rule is not available to possibility alone.")
print()
print("3. A commitment first ('among 1 and 2', or '3'), then the same carrying-on. The two answers exhaust the odds:")
print("   K_A'K_A + K_B'K_B = identity on the three alternatives:", np.allclose(K_A.T @ K_A + K_B.T @ K_B, np.eye(3)))
for _ in range(3):
    v = rng.normal(size=3) + 1j*rng.normal(size=3); v /= np.linalg.norm(v); pA, pB = np.linalg.norm(K_A @ v)**2, np.linalg.norm(K_B @ v)**2
    print(f"     odds of 'among 1 and 2' {pA:.3f}, of '3' {pB:.3f}, total {pA + pB:.3f}")
print("   Given 'among 1 and 2', the relationship between alternatives 1 and 2 is carried on intact (likeness of the carried pattern to V applied to the kept part = 1).")
print()
print("4. Counting conditions across all cases.")
print("   (a) no commitment, a further thing takes up which branch: conditions needed = 2 (continuation) x 2 (further thing), of which 3 independent are used. Needs room for 3.")
print("   (b) commitment, and a responder keeps a record of the answer: joint conditions (2 for 'among 1 and 2') + (1 for '3') = 3. Needs room for 3.")
print("   (c) commitment, and nothing keeps the answer: every case ends somewhere in the 2 conditions. Needs room for 2.")
ov = abs(V[:, 0] @ B), abs(V[:, 1] @ B)
print(f"   In (c) the answer is not recoverable afterwards: the condition left by '3' overlaps what is left by alternatives 1 and 2 (likeness {ov[0]:.2f} and {ov[1]:.2f}).")
print()
print("5. Copies against independent distinctions. One two-way distinction copied onto n carriers:")
for n in (1, 3, 10): print(f"     n = {n:2d}: carriers fully taken up: {n};  joint conditions in use: 2 of {2**n}")
