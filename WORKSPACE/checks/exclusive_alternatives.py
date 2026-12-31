"""Exchange 58. Which sets of places are mutually exclusive alternatives?
(1) A chain of places with steady passage: the total of odds over places at one time, and over
    all (place, time) pairs along the way.
(2) Places scattered at random in a region of space and time (taken for granted). A set of places
    none of which can reach another: the last places before a dividing moment. How many of the
    direct relationships from before to after pass THROUGH that set, and how many jump over it?
One space dimension, c = 1. Needs numpy."""
import numpy as np
rng = np.random.default_rng(58)
n = 41; H = np.zeros((n, n))
for i in range(n - 1): H[i, i+1] = H[i+1, i] = 1.0
w, V = np.linalg.eigh(H); a0 = np.zeros(n); a0[n//2] = 1
odds = lambda t: np.abs(V @ (np.exp(-1j*w*t) * (V.T @ a0)))**2
print("1. Chain of 41 places, pattern released at the middle, nothing committing.")
print("   total of odds over all places at time 1.0, 2.0, 3.0:", [round(float(odds(t).sum()), 6) for t in (1.0, 2.0, 3.0)])
for k in (4, 16, 64):
    ts = np.linspace(0, 3, k + 1)[1:]
    print(f"   total of odds over every (place, time) pair with {k:3d} times between 0 and 3: {sum(odds(t).sum() for t in ts):6.1f}")
print("   total of odds of being at the middle place, over 64 times:", round(sum(odds(t)[n//2] for t in np.linspace(0, 3, 65)[1:]), 2))
print()
print("2. Scattered places. 'Before' = places earlier than a dividing moment in one reckoning; the set S = the last of them")
print("   (those from which no other 'before' place can be reached). No member of S can reach another.")
print("   density   places   in S    direct relationships before->after    through S    jumping over S    share jumping")
for N in (300, 800, 1600):
    t, x = rng.uniform(0, 1, N), rng.uniform(0, 3, N)
    R = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None])      # R[i,j]: i can reach j
    Rf = R.astype(np.float32); link = R & ~((Rf @ Rf) > 0)
    mid = (x > 0.75) & (x < 2.25)                                         # keep away from the edges
    before, after = t < 0.5, t >= 0.5
    last = before & ~(R & before[None, :]).any(axis=1)
    cross = link & before[:, None] & after[None, :] & mid[:, None]
    thr = (cross & last[:, None]).sum(); tot = cross.sum()
    print(f"   {N/3:7.0f} {N:8d} {int((last & mid).sum()):6d} {int(tot):28d} {int(thr):16d} {int(tot - thr):15d} {(tot - thr)/tot:16.2f}")
