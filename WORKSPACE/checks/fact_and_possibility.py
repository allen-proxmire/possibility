"""Exchange 69.
A. GPT's figure: recovery of the original pattern with and without a commitment (answer unknown), in the
   responder example of result 410; and the same with an unexamined third thing in place of a commitment.
B. No return is not memorylessness: the accounting corrected.
C. How far the influence of an uncommitted possibility goes: a chain of responders.
D. What excluding alternatives does that nothing else does: a symmetric pattern.
Needs numpy."""
import numpy as np
q = np.array([0.2, 0.6]); c, s = np.sqrt(1 - q), np.sqrt(q)
start = np.array([1, 1])/np.sqrt(2)
def forward(v):                                           # v[alternative, responder(ready, responded)]
    out = np.zeros_like(v)
    for i in range(2): out[i] = np.array([[c[i], -s[i]], [s[i], c[i]]]) @ v[i]
    return out
def backward(v):
    out = np.zeros_like(v)
    for i in range(2): out[i] = np.array([[c[i], s[i]], [-s[i], c[i]]]) @ v[i]
    return out
v0 = np.zeros((2, 2)); v0[:, 0] = start; v = forward(v0)
rec = lambda w: (backward(w)[:, 0] @ start)**2
print("A. Odds of recovering (even alternatives, responder ready) when the interaction is run backward:")
print(f"   nothing committed:                                      {rec(v):.4f}")
tot = 0
for k, name in ((0, "no response"), (1, "responded")):
    part = np.zeros((2, 2)); part[:, k] = v[:, k]; w = np.sum(part**2); r = rec(part/np.sqrt(w)); tot += w*r
    print(f"   'whether it responded' committed, answer '{name}' (odds {w:.2f}): recovery {r:.4f}")
print(f"   committed, answer unknown:                              {tot:.4f}     (GPT: 52%)")
print(f"   no commitment, but a third thing K holds a complete record of whether it responded, and K is left out: {tot:.4f}")
print(f"   the same with K included and its record undone first:   {rec(v):.4f}")

print()
print("B. Survival (no response) with nothing ever returning, alternatives 0 and 1 with response odds 0.2 and 0.6 per interval:")
for n in (1, 2, 3):
    print(f"   after {n} interval(s): {0.5*0.8**n + 0.5*0.4**n:.4f}     a memoryless law starting from 0.6 would give {0.6**n:.4f}     within the surviving part, alternatives stand {0.8**n/(0.8**n+0.4**n):.3f} : {0.4**n/(0.8**n+0.4**n):.3f}")
print("   each alternative by itself: 0.8, 0.64, 0.512 and 0.4, 0.16, 0.064. Each is memoryless. The whole is not.")
print(f"   alternatives equally ready (0.4 and 0.4): {0.6:.2f}, {0.36:.2f}, {0.216:.3f}; surviving part stays 0.5 : 0.5")

print()
print("C. A chain: the first responder's condition is copied by a second, that by a third, and so on. All reversible.")
for n in (1, 3, 6):
    # joint pattern: alternatives x (chain all 'ready' | chain all 'responded'); copying is exact, so two chain states
    print(f"   chain of {n}: every member holds a complete record of whether the first responded; recovery on running everything backward {rec(v):.4f};"
          f" if ANY one member's condition is committed (answer unknown): {tot:.4f}")
print("   Within the part where the chain says 'responded', each member stands exactly as it would had the response been a fact.")

print()
print("D. Six places in a ring, a pattern spread evenly, and a change that treats all places alike (reversible).")
H = np.zeros((6, 6))
for i in range(6): H[i, (i+1) % 6] = H[(i+1) % 6, i] = 1
w_, V = np.linalg.eigh(H); U = lambda t: (V*np.exp(-1j*w_*t)) @ V.conj().T
even = np.ones(6)/np.sqrt(6)
print("   odds at the six places after times 0.7 and 3.1, nothing committed:", np.round(abs(U(0.7)@even)**2, 3), np.round(abs(U(3.1)@even)**2, 3))
one = np.zeros(6); one[2] = 1
print("   after a commitment to place 3, then times 0.7 and 3.1:             ", np.round(abs(U(0.7)@one)**2, 3), np.round(abs(U(3.1)@one)**2, 3))
