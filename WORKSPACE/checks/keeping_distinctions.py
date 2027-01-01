"""Exchange 90. Preservation of distinctions: GPT's two counterexamples, what the
stronger principle adds, and the eraser as a test.
Run: python3 -I keeping_distinctions.py"""
import numpy as np, itertools
np.set_printoptions(precision=4, suppress=True)

print("A. The contracting world: two alternatives, pattern = odds p, p' = 1/4 + p/2")
p1, p2 = 1.0, 0.0
print("   step   p1       p2       difference")
for n in range(0, 11):
    if n in (0, 1, 2, 3, 5, 10): print(f"   {n:3d}   {p1:.5f}  {p2:.5f}  {p1-p2:.5f}")
    p1, p2 = .25 + p1 / 2, .25 + p2 / 2
print("   different at every step; total odds 1 throughout; earlier odds = 2p' - 1/2.")
print("   the inverse applied to permitted patterns p'=0, 0.1, 0.9, 1:", [round(2*q-.5, 2) for q in (0, .1, .9, 1)], "-> not odds.")
print("   As a rule on shares it is [[3/4,1/4],[1/4,3/4]]: ordinary spreading of chance.")
print("   Best odds of telling p1 from p2 in one trial = 1/2 + |p1-p2|/2:",
      [round(.5 + .5 * .5**n, 4) for n in (0, 1, 2, 5, 10)], "at steps 0,1,2,5,10")

print("\nB. Three alternatives turning at relative rates 0, 1, sqrt(2)")
w = np.array([0.0, 1.0, np.sqrt(2)])
def dist(t): return np.abs(np.exp(1j * w * t) - 1).max()
ts = np.linspace(1e-6, 4000, 4_000_001)
d = np.abs(np.exp(1j * np.outer(ts, w[1:])) - 1).max(axis=1)
print("   greatest change of any relative angle from the start, least value found up to time T:")
for T in (10, 100, 1000, 4000):
    m = ts <= T; i = np.argmin(np.where(ts[m] > 1, d[m], 9))
    print(f"     T={T:5d}: least {d[m][i]:.5f} at t={ts[m][i]:.3f}")
print("   exact return needs t = 2*pi*k and sqrt(2)*t = 2*pi*j: sqrt(2) = j/k, impossible.")
print("   So: nearly, again and again, and never exactly.")

print("\nC. Which of the seven properties each world has")
rows = [("contracting world", "yes", "no", "yes", "no", "no", "no", "no"),
        ("three rates", "yes", "yes", "yes", "yes", "no", "yes", "yes"),
        ("adding one, from zero", "yes", "yes", "yes", "no", "no", "no", "no"),
        ("re-arrangement of 4", "yes", "yes", "yes", "yes", "yes", "yes", "yes")]
print("   world                   differ  degree  recover  inverse  exact  nearly  two-way")
for r in rows: print("   %-22s  %-6s  %-6s  %-7s  %-7s  %-5s  %-6s  %s" % r)

print("\nD. Ordinary chances over 2 alternatives: which rules on shares keep the degree of telling apart?")
g = np.linspace(0, 1, 101); keep = []
for a, b in itertools.product(g, g):             # p' = a*p + b*(1-p)
    if abs(abs(a - b) - 1) < 1e-9: keep.append((round(a, 2), round(b, 2)))
print("   of 10201 rules, those with |p1'-p2'| = |p1-p2| for all pairs:", keep)
print("   Only 'leave' and 'swap'.  No gradual spreading keeps it.")

print("\nE. The eraser, in the signed form (an illustration; it uses the form we are trying to obtain)")
s = 1 / np.sqrt(2)
D = np.array([[s, s], [s, -s]]); R = D.T
def run(strength, undo=False):
    th = strength * np.pi / 2                    # marker turned by th if route b
    psi = np.zeros((2, 2)); psi[:, 0] = D @ np.array([1., 0])      # thing x marker, marker starts at 0
    M = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    psi[1] = M @ psi[1]
    if undo: psi[1] = M.T @ psi[1]
    out = R @ psi
    return (out**2).sum(axis=1), out
for name, st in (("no marker", 0), ("faint marker (0.3)", .3), ("faint marker (0.6)", .6), ("perfect marker", 1)):
    o, _ = run(st); print(f"   {name:20s}: odds at entrances 1, 2 = {o[0]:.3f}, {o[1]:.3f}")
o, _ = run(1, undo=True); print(f"   perfect marker, then undone: {o[0]:.3f}, {o[1]:.3f}")
o, out = run(1)
for nm, q in (("marker asked 'which route'", np.eye(2)), ("marker asked the crosswise question", np.array([[s, s], [s, -s]]))):
    print(f"   {nm}:")
    for k in (0, 1):
        amp = out @ q[k]; pr = (amp**2).sum()
        print(f"     answer {k+1} (odds {pr:.2f}): thing at entrances 1, 2 = {amp[0]**2/pr:.3f}, {amp[1]**2/pr:.3f}")
print("   unsorted, either question:", o.round(3))
