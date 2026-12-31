"""Exchange 44. Does settling where need settling when?
Object O (patterns S lower, A higher), responders R1, R2 (levels 0,1,2), as in
three_level_responder.py. A pattern 'at phase t' is that pattern left to turn
for a time t: S gains exp(+i t/2), A gains exp(-i t/2), level n gains exp(-i n t).
Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
def ops():
    def ket(o, n):
        v = np.zeros(6); v[3*o + n] = 1.0; return v
    S0, S1, S2, A0, A1, A2 = ket(0, 0), ket(0, 1), ket(0, 2), ket(1, 0), ket(1, 1), ket(1, 2)
    fp = [(A0 + S1)*s, (A1 + S2)*s]; fm = [(A0 - S1)*s, (A1 - S2)*s]
    K1 = np.outer(S1, fp[0]) + np.outer(A1, fp[1]); K2 = np.outer(S1, -fm[0]) + np.outer(A1, fm[1])
    K0 = np.outer(S0, S0) + np.outer(A2, A2)
    return K0, K1, K2, fp, fm
K0, K1, K2, fp, fm = ops()
dm = lambda v: np.outer(v, v.conj())
def O_at(place, t):
    a = np.array([s, s if place == 1 else -s], dtype=complex)
    return a*np.array([np.exp(1j*t/2), np.exp(-1j*t/2)])
def R_at(t): return np.exp(-1j*np.arange(3)*t)/np.sqrt(3)
ths = np.linspace(0, 2*np.pi, 360, endpoint=False)
def answers(rho):
    return [float(np.trace(K @ rho @ K.conj().T).real) for K in (K0, K1, K2)]
def partO(rho): return rho.reshape(2, 3, 2, 3).trace(axis1=1, axis2=3)
def partR(rho): return rho.reshape(2, 3, 2, 3).trace(axis1=0, axis2=2)

print("Answers are listed as: no answer, found at 1, found at 2.")
print()
print("1. Object at place 1, responder in step with it; both at a definite phase t = 0:")
print("  ", np.round(answers(dm(np.kron(O_at(1, 0), R_at(0)))), 4))
print("   the same with both advanced together by t = 1.3:", np.round(answers(dm(np.kron(O_at(1, 1.3), R_at(1.3)))), 4))
print("   object advanced by a half turn, responder not:   ", np.round(answers(dm(np.kron(O_at(1, np.pi), R_at(0)))), 4))

print()
print("2. The common phase not definite at all: every t equally, object and responder always in step.")
rho = sum(dm(np.kron(O_at(1, t), R_at(t))) for t in ths)/len(ths)
print("   answers:", np.round(answers(rho), 4))
print("   object alone, as (lower, higher) with their relation:", np.round(partO(rho), 4).tolist())
print("   responder alone has a relation between its levels:", not np.allclose(partR(rho), np.diag(np.diag(partR(rho)))))
H = np.diag([-0.5, 0.5, 1.5, 0.5, 1.5, 2.5])
print("   the joint pattern does not change with time (commutes with total energy):", np.allclose(rho @ H, H @ rho))

print()
print("3. A single joint pattern of one definite total energy: (higher, level 0) and (lower, level 1), agreeing.")
print("   answers:", np.round(answers(dm(fp[0])), 4), "   opposing instead:", np.round(answers(dm(fm[0])), 4))
print("   object alone:", np.round(partO(dm(fp[0])), 4).tolist(), "  (no relation between its lower and higher patterns)")

print()
print("4. A second responder. Three things: O, R1, R2. R1 answers first; then R2 is asked.")
def lift1(K): return np.kron(K, np.eye(3))                     # acts on (O, R1), leaves R2
def embed_OR2(K):
    K4 = K.reshape(2, 3, 2, 3)                                  # (o', n2', o, n2)
    out = np.zeros((2, 3, 3, 2, 3, 3), dtype=complex)           # (o', n1', n2', o, n1, n2)
    for n1 in range(3): out[:, n1, :, :, n1, :] = K4
    return out.reshape(18, 18)
def second(rho3):
    after = lift1(K1) @ rho3 @ lift1(K1).conj().T; p1 = np.trace(after).real; after = after/p1
    res = [float(np.trace(embed_OR2(K) @ after @ embed_OR2(K).conj().T).real) for K in (K0, K1, K2)]
    rO = after.reshape(2, 9, 2, 9).trace(axis1=1, axis2=3)
    return p1, res, rO
three = lambda t, t2: np.kron(np.kron(O_at(1, t), R_at(t)), R_at(t2))
cases = {"all three in step, common phase not definite": sum(dm(three(t, t)) for t in ths)/len(ths),
         "R2 unrelated to the other two (its own phase, any value)": sum(dm(three(t, u)) for t in ths[::12] for u in ths[::12])/900,
         "R2 in step with them but a half turn off": sum(dm(three(t, t + np.pi)) for t in ths)/len(ths),
         "all at one definite phase (a shared clock)": dm(three(0, 0))}
for name, rho3 in cases.items():
    p1, res, rO = second(rho3)
    print(f"   {name:58s} R1 says 'at 1' with odds {p1:.4f}; then R2: {np.round(res, 4)}")
p1, res, rO = second(cases["all three in step, common phase not definite"])
print("   After R1's answer, in the first case, the object alone:", np.round(rO.real, 4).tolist())
