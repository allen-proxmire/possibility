"""Exchange 91. What it means for possibility to remain available.
GPT's two counterexamples, and the simplest 'where' arithmetic.
Run: python3 -I availability.py"""
import numpy as np, itertools
np.set_printoptions(precision=4, suppress=True)

print("A. Three patterns A, B, C; afterwards any ONE yes-or-no question, answered perfectly.")
subsets = [s for r in range(4) for s in itertools.combinations("ABC", r)]
best = 0
for yes in subsets:                                 # the question: 'is it in yes?'
    for gy, gn in itertools.product("ABC", repeat=2):   # guess after yes / after no
        win = sum(1/3 for x in "ABC" if (gy if x in yes else gn) == x)
        best = max(best, win)
print("   best odds of naming which of the three, equal prior odds:", round(best, 4), "(before the change: 1)")
print("   every pair told apart perfectly: A|B by 'is it A?', A|C by 'is it A?', B|C by 'is it B?'")
rng = np.random.default_rng(0); worst = 0
for _ in range(2000):
    m1, m2 = rng.dirichlet(np.ones(3)), rng.dirichlet(np.ones(3))
    before = 0.5 + 0.25 * np.abs(m1 - m2).sum()                     # best with a full three-way examination
    after = max(0.5 + 0.5 * abs(sum(m1[i] - m2[i] for i in range(3) if "ABC"[i] in yes)) for yes in subsets)
    worst = max(worst, before - after)
print("   2000 random pairs of mixtures: greatest loss in telling two mixtures apart:", round(worst, 12))
print("   So every two-way comparison is kept and the three-way one is not.")

print("\nB. Arrows in a ball of unlimited dimension (cut off at 60 for the check).")
n = 60
def shift(x): y = np.zeros_like(x); y[1:] = x[:-1]; return y
x, y = rng.normal(size=n), rng.normal(size=n); x[40:] = 0; y[40:] = 0
x /= 2 * np.linalg.norm(x); y /= 3 * np.linalg.norm(y); u = np.zeros(n); u[:40] = rng.normal(size=40); u /= np.linalg.norm(u)
print("   lengths before/after:", round(np.linalg.norm(x), 6), round(np.linalg.norm(shift(x)), 6),
      "; x.y before/after:", round(x @ y, 6), round(shift(x) @ shift(y), 6))
print("   a question u on x, and the shifted question on the shifted x:", round((1 + u @ x) / 2, 6), round((1 + shift(u) @ shift(x)) / 2, 6))
e = np.zeros(n); e[0] = 1; z = e.copy(); d = []
for k in range(12): z = shift(z); d.append(np.linalg.norm(z - e))
print("   arrow along the first axis: distance from its start after 1..12 steps:", np.round(d, 4))
print("   any pattern with a non-zero first component comes from nothing: after a step the first component is", shift(e)[0])
print("   perfectly told apart needs u.x = 1 and u.y = -1, so x = u, y = -u: two at a time, never three.")
print("   In a ball of limited dimension the same kind of change is a turning, and returns nearly:")
th = 1.0; Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); v = np.array([1., 0]); w = v.copy(); m = []
for k in range(1, 2001):
    w = Rm @ w; m.append(np.linalg.norm(w - v))
print("   turning by 1 each step: least distance from the start within 10, 100, 2000 steps:",
      round(min(m[:10]), 4), round(min(m[:100]), 4), round(min(m[:2000]), 5))

print("\nC. Where: two things leave one place at speed v each way (limit speed 1).")
print("   A distinction carried only in their relationship can be brought out where influence from both can arrive.")
print("   Earliest meeting of influences sent at time t: at the middle, at time t(1+v).")
print("   Endless future: a meeting place exists for every t.  If there is a last time T:")
for v in (0.1, 0.5, 0.9, 1.0):
    print(f"     v={v}: a meeting place exists only while t <= T/(1+v) = {1/(1+v):.3f} T")
print("   After that no procedure anywhere has odds that depend on the relationship.")
