"""Exchange 55. A web of light-like threads in one space dimension, seen by an
observer moving relative to it. In the web's own rest the two families of
threads are equally dense (rho each). For an observer moving with factor lam
the right-going family has density rho/lam and the left-going rho*lam; the
density of crossings (their product) is unchanged. At each crossing the two
threads mix by an angle th. Everything the observer uses is made of threads:
distance = light time along threads; clock = a pattern going back and forth.
Units c = 1. Needs numpy."""
import numpy as np
rng = np.random.default_rng(55)
rho, th, T = 20.0, 0.15, 3.0
c, s = np.cos(th), np.sin(th)

def run(lam, d=1.5):
    """One web. A pattern leaves one place, half on the right-going thread through it, half on the left-going one.
    Returns: odds still on the first right-going thread at distance d, the same for the left, mean position at time T, total odds."""
    rR, rL = rho/lam, rho*lam
    span = 2*T                                         # u and v each run from 0 to 2T after the emission at u = v = 0
    u = np.concatenate([[0.0], np.sort(rng.uniform(0, span, rng.poisson(rR*span)))])   # right-going threads: u = t - x fixed
    v = np.concatenate([[0.0], np.sort(rng.uniform(0, span, rng.poisson(rL*span)))])   # left-going threads:  v = t + x fixed
    aR = np.zeros(len(u), dtype=complex); aL = np.zeros(len(v), dtype=complex)
    aR[0] = aL[0] = np.sqrt(0.5)
    first_R = first_L = None
    # crossings in time order; crossing (i, j) is at time (u_i + v_j)/2. Skip (0, 0), the emission itself.
    I, J = np.meshgrid(np.arange(len(u)), np.arange(len(v)), indexing="ij")
    tt = (u[I] + v[J])/2; keep = (tt < T) & ~((I == 0) & (J == 0))
    order = np.argsort(tt[keep], kind="stable"); Ik, Jk, tk = I[keep][order], J[keep][order], tt[keep][order]
    for i, j, t in zip(Ik, Jk, tk):
        if first_R is None and i == 0 and (v[j] - 0)/2 > d: first_R = abs(aR[0])**2      # thread 0 has reached x = +d
        if first_L is None and j == 0 and (u[i] - 0)/2 > d: first_L = abs(aL[0])**2
        a, b = aR[i], aL[j]
        aR[i], aL[j] = c*a + 1j*s*b, 1j*s*a + c*b
    if first_R is None: first_R = abs(aR[0])**2
    if first_L is None: first_L = abs(aL[0])**2
    xR = T - u; xL = v - T                             # where each thread is at time T
    tot = np.sum(np.abs(aR)**2) + np.sum(np.abs(aL)**2)
    mean_x = (np.sum(np.abs(aR)**2*xR) + np.sum(np.abs(aL)**2*xL))/tot
    return first_R, first_L, mean_x, tot

print("Observer's own reckoning. A pattern is released at one place, equally to the right and to the left.")
print("  motion relative   earliest possible arrival at 1.5:   predicted exp(-2 d sin^2(th) x density)    mean position    total")
print("  to the web (lam)       to the right     to the left        right        left                    at time 3        odds")
for lam in [1.0, 1.5, 2.0, 0.5]:
    res = np.array([run(lam) for _ in range(150)])
    pR, pL = 0.5*np.exp(-2*1.5*s*s*rho*lam), 0.5*np.exp(-2*1.5*s*s*rho/lam)
    se = res.std(axis=0)/np.sqrt(len(res))
    print(f"      {lam:4.1f}            {res[:,0].mean():.4f}          {res[:,1].mean():.4f}           {pR:.4f}       {pL:.4f}          {res[:,2].mean():+.3f} (+/- {se[2]:.3f})     {res[:,3].mean():.6f}")

print()
print("What the observer's instruments are made of, in its own reckoning (lam = 2):")
lam = 2.0
print(f"   crossings per unit time met by something going right: {2*rho*lam:.0f};  going left: {2*rho/lam:.0f}")
print(f"   crossings per unit of space-time: {rho/lam*rho*lam*2:.0f}  (the same for every lam)")
print(f"   rate of a back-and-forth clock, 2 sin(th) sqrt(product of densities): {2*s*np.sqrt(rho/lam*rho*lam):.4f}  (the same for every lam)")
