"""Exchange 108. A small change confined to one alternative, repeated: does it reach the opposite?
Linear, continuous, the same whenever applied, keeping the alternative's own odds (sum of squares).
Run: python3 -I change_within_an_alternative.py"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)
def expm(A, t):                     # A antisymmetric: exp(tA) by eigen-decomposition
    w, V = np.linalg.eig(A); return (V @ np.diag(np.exp(w * t)) @ np.linalg.inv(V)).real
def closest_to_opposite(A, v, T=4000, n=400001):
    ts = np.linspace(0, T, n); w, V = np.linalg.eig(A); c = np.linalg.inv(V) @ v
    path = (V[None, :, :] * np.exp(np.outer(ts, w))[:, None, :]) @ c          # exp(tA) v for all t
    d = np.linalg.norm(path.real + v[None, :], axis=1); i = d.argmin(); return d[i], ts[i]
print("1. One real component. Linear changes that keep its size: multiply by +1 or by -1.")
print("   No such change is arbitrarily small and different from 'leave alone'. So it cannot affect combination gradually.")
print("\n2. Two components. Generator of the smallest change: a quarter-turn scaled by a rate w.")
for w in (1.0, 0.37):
    A = np.array([[0, -w], [w, 0.]]); v = np.array([1., 0]); u = np.array([1., 0])   # u: the other alternative's contribution
    print(f"   w = {w}: after a small time 0.01 the combination's odds |v+u|^2 go from 4 to {np.sum((expm(A, .01) @ v + u)**2):.5f};"
          f" own odds stay {np.sum((expm(A, .01) @ v)**2):.5f};")
    print(f"           at time pi/w = {np.pi / w:.4f} the contribution is {expm(A, np.pi / w) @ v}: the exact opposite; combination's odds {np.sum((expm(A, np.pi / w) @ v + u)**2):.1e}")
print("\n3. Four components, two planes turning at rates 1 and sqrt(2) (no common measure).")
A4 = np.zeros((4, 4)); A4[0, 1], A4[1, 0] = -1, 1; A4[2, 3], A4[3, 2] = -np.sqrt(2), np.sqrt(2)
v = np.array([1., 0, 1, 0]) / np.sqrt(2)
for T in (10, 100, 1000, 4000):
    d, t = closest_to_opposite(A4, v, T, 40 * T + 1); print(f"   up to time {T:5d}: closest approach to the opposite {d:.4f} (at t = {t:.2f})")
print("   so complete cancellation is approached and never reached.")
print("   rates 1 and 3 (a common measure):", f"{closest_to_opposite(np.block([[np.array([[0,-1],[1,0.]]), np.zeros((2,2))],[np.zeros((2,2)), np.array([[0,-3],[3,0.]])]]), v, 10, 100001)[0]:.1e}", "-> reached")
print("\n4. Three components, one of them left alone by the change.")
A3 = np.zeros((3, 3)); A3[0, 1], A3[1, 0] = -1, 1
v3 = np.array([1., 0, 1]) / np.sqrt(2); d, t = closest_to_opposite(A3, v3, 100, 100001)
print(f"   closest approach to the opposite: {d:.4f} ; least odds of the combination with an equal partner: {np.min([np.sum((expm(A3, s) @ v3 + v3)**2) for s in np.linspace(0, 7, 701)]):.4f} (4 = full reinforcement, 0 = complete cancellation)")
print("\n5. The same odds from an internal pair of alternatives that mix.")
print("   Two routes, amounts a and b; on each the thing has an internal pair of real alternatives; one route's internal arrow is turned by th.")
a = b = 1 / np.sqrt(2)
for th in (0, np.pi / 3, np.pi / 2, np.pi):
    uA = np.array([1., 0]); uB = np.array([np.cos(th), np.sin(th)]); print(f"   th = {th:.3f}: odds at the reinforcing exit |a uA + b uB|^2 / 2 = {np.sum((a * uA + b * uB)**2) / 2:.3f} ; a^2+b^2+2ab cos(th) over 2 = {(1 + np.cos(th)) / 2:.3f}")
print("   at th = pi/2 the internal arrows are at right angles: asked the internal question, the answer would tell the route.")
print("\n6. Steady passage between two alternatives at rate g = 1: is there a pattern all of whose odds stay as they are?")
g = 1.0; ts = np.linspace(0, 6, 601); A = np.array([[0, -g], [g, 0.]])
best = min(np.ptp([(expm(A, t) @ np.array([np.cos(a), np.sin(a)]))[0]**2 for t in ts]) for a in np.linspace(0, np.pi, 181))
print(f"   two signs, no angle: over every starting pattern, the least swing in the odds of the first alternative is {best:.3f} (none stays)")
H = np.array([[0, g], [g, 0.]]); w, V = np.linalg.eigh(H)
for k in (0, 1):
    sw = np.ptp([abs((V @ np.diag(np.exp(-1j * w * t)) @ V.T @ V[:, k])[0])**2 for t in ts])
    print(f"   with the angle: pattern {np.round(V[:, k], 4)} keeps its odds (swing {sw:.1e}) and turns as a whole at rate {w[k]:+.1f}")
print("   the same passage, described by the patterns that persist under it, is each of them turning, at rates that differ.")
