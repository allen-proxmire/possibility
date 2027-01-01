"""Exchange 93. The four linked patterns of a pair (routes agree/disagree x
recombined exits agree/disagree), examined together, apart, apart for good,
and apart with a second linked pair shared beforehand.  One copy throughout.
Uses the pair rules in the signed form.  Run: python3 -I four_linked_patterns.py"""
import numpy as np, itertools
np.set_printoptions(precision=3, suppress=True)
s = 1 / np.sqrt(2)
I2 = np.eye(2); X = np.array([[0, 1.], [1, 0]]); Z = np.diag([1., -1]); H = s * np.array([[1, 1], [1, -1.]])
phi = s * np.array([1., 0, 0, 1])
pat = {"routes agree, exits agree": phi,
       "routes agree, exits differ": np.kron(Z, I2) @ phi,
       "routes differ, exits agree": np.kron(X, I2) @ phi,
       "routes differ, exits differ": np.kron(X @ Z, I2) @ phi}
names = list(pat); P = np.array([pat[n] for n in names])

print("0. The four patterns: odds that the two answers agree")
print("   pattern                        which-route asked of both   recombined-exit asked of both   one of each")
for n in names:
    v = pat[n]
    zz = sum(abs(v[2*a+b])**2 for a in (0, 1) for b in (0, 1) if a == b)
    w = np.kron(H, H) @ v; xx = sum(abs(w[2*a+b])**2 for a in (0, 1) for b in (0, 1) if a == b)
    u = np.kron(I2, H) @ v; zx = sum(abs(u[2*a+b])**2 for a in (0, 1) for b in (0, 1) if a == b)
    one = [sum(abs(v[2*a+b])**2 for b in (0, 1)) for a in (0, 1)]
    print(f"   {n:30s} {zz:.2f}                        {xx:.2f}                            {zx:.2f}     (each alone: {one[0]:.2f}/{one[1]:.2f})")

print("\n1. Together: one joint question with four answers")
print("   odds of each answer for each pattern:\n", np.abs(P @ P.T)**2)
print("   Each pattern gives one answer with certainty, so (R64) asking changes nothing: the pattern is left as it was.")

print("\n2. Apart, local questions, answers compared afterwards")
def best_local(trials=4000, seed=1):
    rng = np.random.default_rng(seed); best = 0; arg = None
    for t in range(trials):
        a = rng.uniform(0, np.pi); A = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        tot = 0
        for i in (0, 1):                                   # first party's answer
            cond = np.array([np.kron(A[i], I2).reshape(2, 4) @ v for v in P])   # 4 conditional arrows at the second
            # second party then asks its best two-answer question: search over an angle
            bb = 0
            for b in np.linspace(0, np.pi, 181):
                B = np.array([[np.cos(b), np.sin(b)], [-np.sin(b), np.cos(b)]])
                pr = np.abs(cond @ B.T)**2                  # pr[k, j]
                bb = max(bb, pr.max(axis=0).sum())
            tot += bb
        if tot / 4 > best: best, arg = tot / 4, a
    return best
print("   best odds of naming the pattern (equal prior odds), first party any question, second adapting:", round(best_local(400), 4))
print("   bound for any such scheme: after the first answer the second holds one of 4 arrows in 2 dimensions: at most 2/4.")
for q, nm in ((np.kron(I2, I2), "both ask which route"), (np.kron(H, H), "both ask recombined exit")):
    print(f"   {nm}: answers agree? ", {n[:13] + n[13:].replace('exits', 'ex.'): int(round(sum(abs((q @ pat[n])[2*a+b])**2 for a in (0, 1) for b in (0, 1) if a == b))) for n in names})
print("   One of the two two-way distinctions is settled. The other is gone: after 'which route' with answers 0,0 the pair is")
v = pat[names[0]]; post = np.zeros(4); post[0] = 1
print("   the same whichever of the two 'routes agree' patterns it was:", [round(abs(post @ pat[n])**2, 2) for n in names[:2]])

print("\n3. Apart for good: the same odds as in 2 hold for the pair of answers; nothing can be compared.")

print("\n4. Apart for good, with a second linked pair shared beforehand")
print("   Each party asks one four-answer joint question of its two members (own member of each pair).")
bell = P                                                   # rows: the four joint answers
tab = {}
for k, n in enumerate(names):
    psi = np.kron(pat[n], phi).reshape(2, 2, 2, 2)         # A, B, A', B'
    psi = psi.transpose(0, 2, 1, 3).reshape(4, 4)          # (A A') x (B B')
    amp = bell @ psi @ bell.T                              # amp[i, j]
    pr = amp**2
    tab[n] = pr
    print(f"   {n:30s} odds of first party's answer: {pr.sum(axis=1)}  second's: {pr.sum(axis=0)}")
print("   which pairs of answers (i, j) can occur, by pattern:")
for n in names: print(f"   {n:30s}", sorted((int(i), int(j)) for i, j in zip(*np.nonzero(tab[n] > 1e-9))))
sets = [set(zip(*np.nonzero(tab[n] > 1e-9))) for n in names]
print("   any pair of answers belonging to two patterns?", any(sets[a] & sets[b] for a in range(4) for b in range(a)))
print("   So the pair of answers fixes the pattern with certainty; each answer alone is even over its four values.")
psi = np.kron(pat[names[0]], phi).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
print("   Without the second pair the parties have one member each: section 2 applies (at most 0.5).")
