"""Exchange 56. Instruments built inside the web of light-like threads.
Permitted: threads of two families; at each crossing the two threads mix by th.
Added where stated: (A) a detector at the observer's place that registers and
absorbs what comes back; (B) a mirror: one crossing with complete mixing.
The observer's place is x = 0 in its own reckoning; right family density
rho/lam, left family rho*lam. Units c = 1. Needs numpy."""
import numpy as np
rng = np.random.default_rng(56)
rho, th = 20.0, 0.15
c, s = np.cos(th), np.sin(th)

# ---------- 1. the clock, measured
def clock(lam, C=8.0, T=1.2, grid=121):
    rR, rL = rho/lam, rho*lam
    u = rng.uniform(0, C, max(2, rng.poisson(rR*C))); v = rng.uniform(0, C, max(2, rng.poisson(rL*C)))
    I, J = np.meshgrid(np.arange(len(u)), np.arange(len(v)), indexing="ij")
    tt = ((u[I] + v[J]) % C)/2; keep = tt < T
    order = np.argsort(tt[keep]); Ik, Jk, tk = I[keep][order], J[keep][order], tt[keep][order]
    aR = np.ones(len(u), dtype=complex)/np.sqrt(len(u)); aL = np.zeros(len(v), dtype=complex)
    ts = np.linspace(0, T, grid); out = np.zeros(grid); g = 0
    for i, j, t in zip(Ik, Jk, tk):
        while g < grid and ts[g] <= t: out[g] = np.sum(np.abs(aR)**2); g += 1
        a, b = aR[i], aL[j]; aR[i], aL[j] = c*a + 1j*s*b, 1j*s*a + c*b
    while g < grid: out[g] = np.sum(np.abs(aR)**2); g += 1
    return ts, out
print("1. A clock made in the web: a pattern spread evenly over the right-going threads, at rest in the observer's reckoning.")
print("   The share of it going right swings to the left family and back. Measured in the simulation:")
print("   lam    time of first swing to the left    share going right then    time back    share going right then    assumed formula's half-period")
for lam in [1.0, 1.5, 2.0]:
    runs = np.array([clock(lam)[1] for _ in range(40)]); ts = clock(lam)[0]; m = runs.mean(axis=0)
    i1 = np.argmin(m[:80]); i2 = i1 + np.argmax(m[i1:min(len(m), 3*i1 + 5)])
    print(f"   {lam:3.1f} {ts[i1]:20.3f} {m[i1]:26.3f} {ts[i2]:16.3f} {m[i2]:20.3f} {np.pi/(2*2*s*rho):28.3f}")

# ---------- 2, 3. echoes at the observer's own place
def echo(lam, start, T=3.0, mirror_at=None):
    rR, rL = rho/lam, rho*lam; span = 2*T
    u = np.concatenate([[0.0], np.sort(rng.uniform(0, span, rng.poisson(rR*span)))])
    v = np.concatenate([[0.0], np.sort(rng.uniform(0, span, rng.poisson(rL*span)))])
    aR = np.zeros(len(u), dtype=complex); aL = np.zeros(len(v), dtype=complex)
    if start == "right": aR[0] = 1.0
    else: aL[0] = 1.0
    I, J = np.meshgrid(np.arange(len(u)), np.arange(len(v)), indexing="ij")
    tt = (u[I] + v[J])/2; keep = (tt < T) & ~((I == 0) & (J == 0))
    ev = [(t, 0, i, j) for t, i, j in zip(tt[keep], I[keep], J[keep])]
    # detector (A): a returning thread reaches x = 0 at time v_j (left-going) or u_i (right-going)
    if start == "right": ev += [(v[j], 1, -1, j) for j in range(1, len(v)) if v[j] < T]
    else: ev += [(u[i], 1, i, -1) for i in range(1, len(u)) if u[i] < T]
    ev.sort()
    mir = None
    if mirror_at is not None:                       # mirror (B): the first crossing on the outgoing thread beyond distance mirror_at
        if start == "right":
            cand = [j for j in range(1, len(v)) if v[j]/2 >= mirror_at]; mir = (0, cand[0]) if cand else None
        else:
            cand = [i for i in range(1, len(u)) if u[i]/2 >= mirror_at]; mir = (cand[0], 0) if cand else None
    total, direct, early = 0.0, 0.0, 0.0
    for t, kind, i, j in ev:
        if kind == 0:
            a, b = aR[i], aL[j]
            if mir == (i, j): aR[i], aL[j] = 1j*b, 1j*a
            else: aR[i], aL[j] = c*a + 1j*s*b, 1j*s*a + c*b
        else:
            if j >= 0:
                p = abs(aL[j])**2; aL[j] = 0
                if mir and j == mir[1]: direct += p
            else:
                p = abs(aR[i])**2; aR[i] = 0
                if mir and i == mir[0]: direct += p
            total += p
            if t < 1.0: early += p
    return total, direct, early
print()
print("2. Echo from the web itself (no mirror). The observer releases a pattern one way; a detector at its own place (added rule A)")
print("   registers what has come back within a time 1.0, and within 3.0:")
print("   lam     released right: back by 1.0, by 3.0        released left: back by 1.0, by 3.0        right / left (by 1.0)")
for lam in [1.0, 1.5, 2.0]:
    R = np.array([echo(lam, "right") for _ in range(120)]); Lf = np.array([echo(lam, "left") for _ in range(120)])
    print(f"   {lam:3.1f} {R[:,2].mean():22.4f} {R[:,0].mean():8.4f} {Lf[:,2].mean():26.4f} {Lf[:,0].mean():8.4f} {R[:,2].mean()/Lf[:,2].mean():22.2f}")

print()
print("3. Echo from a mirror (added rule B) set 1.0 away by the observer's own light time. Strength of the direct return:")
print("   lam     mirror to the right    mirror to the left     predicted exp(-2 d sin^2(th) (rho*lam + rho/lam))")
for lam in [1.0, 1.5, 2.0]:
    R = np.array([echo(lam, "right", mirror_at=1.0) for _ in range(150)]); Lf = np.array([echo(lam, "left", mirror_at=1.0) for _ in range(150)])
    print(f"   {lam:3.1f} {R[:,1].mean():18.4f} {Lf[:,1].mean():22.4f} {np.exp(-2*1.0*s*s*rho*(lam + 1/lam)):28.4f}")
