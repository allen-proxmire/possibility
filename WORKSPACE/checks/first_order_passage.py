"""Exchange 120. Independent checks for note 108: when a limit on signals
forces first-order passage, and a clock read locally along a moving route.
Own implementation; nothing taken from GPT's script."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, least_squares
rng = np.random.default_rng(120)
np.set_printoptions(precision=6, suppress=True)
sx = np.array([[0, 1.], [1., 0]]); sz = np.diag([1., -1.]); I2 = np.eye(2)
M3 = np.diag([3., 1.5, -1.])
A3 = np.array([[0, 0, np.sqrt(2/3)], [0, 0, np.sqrt(5/6)], [np.sqrt(2/3), np.sqrt(5/6), 0]])

print("PART 1. The two-route arrangement, and what one route can and cannot show")
n = 12
def haar(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))
    return q*(np.diag(r)/abs(np.diag(r)))
worst = 0
for _ in range(200):
    U = haar(n); S = np.zeros(n); S[:4] = 1; B = np.zeros(n); B[8:] = 1
    PS, PB = np.diag(S), np.diag(B)
    psi = rng.normal(size=n) + 1j*rng.normal(size=n); psi /= np.linalg.norm(psi)
    r1 = U @ ((np.eye(n) - 2*PS) @ psi)/np.sqrt(2); r2 = U @ psi/np.sqrt(2)
    diff = PB @ (r1 - r2)/np.sqrt(2)
    worst = max(worst, abs(np.linalg.norm(diff)**2 - np.linalg.norm(PB @ U @ PS @ psi)**2))
print(f"  difference-output odds in B equal |P_B U P_S psi|^2: worst error {worst:.1e} (200 random cases)")
# one route, sign masks only, wholesale transport: no signal although P_B U P_S is not zero
perm = np.roll(np.arange(n), 8); U = np.eye(n)[perm]          # moves places 0..3 to 8..11
S = np.zeros(n); S[:4] = 1; B = np.zeros(n); B[8:] = 1; PS, PB = np.diag(S), np.diag(B)
sig = 0
for _ in range(200):
    psi = rng.normal(size=n) + 1j*rng.normal(size=n); psi /= np.linalg.norm(psi)
    mask = np.diag(np.where(S == 1, np.exp(1j*rng.uniform(0, 6.28, n)), 1))
    sig = max(sig, abs(np.linalg.norm(PB @ U @ mask @ psi)**2 - np.linalg.norm(PB @ U @ psi)**2))
print(f"  one route, phase masks on S, U a wholesale transport S->B: |P_B U P_S| = {np.linalg.norm(PB@U@PS,2):.3f}, "
      f"largest change of odds in B = {sig:.1e}")
psi = np.zeros(n); psi[:4] = .5
print(f"  same U, choice 'release in S or not': odds in B {np.linalg.norm(PB@U@psi)**2:.3f} against 0")
# one route, every local unitary on S: odds in B unchanged only if P_B U P_S = 0 or everything in S lands in B
U = haar(n); Q = U.conj().T @ PB @ U
W = np.eye(n, dtype=complex); W[:4, :4] = haar(4)
psi = rng.normal(size=n) + 1j*rng.normal(size=n); psi /= np.linalg.norm(psi)
print(f"  generic U, one local unitary on S: change of odds in B = {abs(np.vdot(W@psi, Q@W@psi) - np.vdot(psi, Q@psi)).real:.3f}")

print("\nPART 2. Strict reach and the second difference")
def sd(Hf, k, q, t):
    return np.linalg.norm(expm(-1j*t*Hf(k+q)) + expm(-1j*t*Hf(k-q)) - 2*expm(-1j*t*Hf(k)), 2)
models = {
 "paired  M + kA (c=1)":        (lambda k: sx + k*sz, 1.0),
 "three rates (|A|=1.2247)":    (lambda k: M3 + k*A3, np.sqrt(1.5)),
 "upper half only sqrt(1+k^2)": (lambda k: np.array([[np.sqrt(1+k*k)]]), 1.0),
 "cos k":                       (lambda k: np.array([[np.cos(k)]]), 1.0),
 "k^2/2":                       (lambda k: np.array([[k*k/2]]), None),
 "damped, not reversible":      (lambda k: k*sz - 0.7j*(I2 - sx), 1.0),
}
print("  largest ratio (second difference)/(27 c^2 t^2 q^2) over k in [-3,3], q in (0,2], and how it scales with t")
for name, (Hf, c) in models.items():
    out = []
    for t in (0.1, 0.01, 0.001):
        w = max(sd(Hf, k, q, t)/(q*q) for k in np.linspace(-3, 3, 13) for q in (0.25, 1., 2.))
        out.append(w)
    cc = c if c else 1.0
    print(f"  {name:30s} sup/(q^2): t=.1 {out[0]:.2e}  t=.01 {out[1]:.2e}  t=.001 {out[2]:.2e}"
          f"   ratio to bound at t=.001: {out[2]/(27*cc*cc*1e-6):.3g}   growth ~ t^{np.log10(out[0]/out[2])/2:.2f}")
# direct propagation on a line
N = 2**15; Lbox = 400.; x = (np.arange(N) - N//2)*Lbox/N; k = 2*np.pi*np.fft.fftfreq(N, Lbox/N)
def bump(y, a): 
    o = np.zeros_like(y); m = abs(y) < a; o[m] = np.exp(1 - 1/(1 - (y[m]/a)**2)); return o
def outside(Hf, w, t, c):
    f = np.fft.fft(bump(x, 1.0))
    Hk = np.array([Hf(kk) for kk in k])
    if np.allclose(Hk, np.swapaxes(Hk.conj(), 1, 2)):
        e, V = np.linalg.eigh(Hk)
        comp = np.einsum('kab,kb,kcb,c->ka', V, np.exp(-1j*t*e), V.conj(), w)
    else:
        comp = np.array([expm(-1j*t*h) @ w for h in Hk])
    psi = np.fft.ifft(comp*f[:, None], axis=0)
    p = np.sum(abs(psi)**2, axis=1)
    return p[abs(x) > 1.0 + c*t + 0.05].sum()/p.sum(), p.sum()
t = 20.
w2 = np.array([1., 0]); w3 = np.array([1., 0, 0])
for name, Hf, w, c in [("paired, reach taken as 1", lambda q: sx + q*sz, w2, 1.0),
                       ("three rates, reach taken as 1", lambda q: M3 + q*A3, w3, 1.0),
                       ("three rates, reach taken as |A|", lambda q: M3 + q*A3, w3, np.sqrt(1.5)),
                       ("upper half only, reach 1", lambda q: np.array([[np.sqrt(1+q*q)]]), np.array([1.]), 1.0),
                       ("damped, reach 1", lambda q: q*sz - 0.7j*(I2 - sx), w2, 1.0)]:
    o, tot = outside(Hf, w, t, c)
    print(f"  after t=20 from a strictly bounded start: share found beyond the reach  {o:.2e}   ({name})")

print("\n  A stepped wave: each step is a strict shift, yet the passing is not first order")
for mt in (0.05, 0.3, 1.0):
    tau = 1.; m = mt/tau
    E = lambda q: np.arccos(np.cos(m*tau)*np.cos(q*tau))/tau
    h = 1e-3; curv = (E(h) + E(-h) - 2*E(0))/h**2
    print(f"    m*step = {mt:4.2f}: rest rate {E(0):.4f}, inertia 1/E'' = {1/curv:.4f}, tan(m step)/step = {np.tan(m*tau)/tau:.4f},"
          f" ratio to rest rate {1/curv/m:.4f}")

print("\nPART 3. A clock read locally along a moving route")
def setup(M, A):
    Nn = len(M)
    def br(i, q):
        e, V = np.linalg.eigh(M + q*A); z = V[:, i]
        return e[i], z, z @ A @ z
    def kstat(i, v): return brentq(lambda q: br(i, q)[2] - v, -0.69, 0.69)
    return br, kstat
def signal(M, A, emit, det, v, ts, tilt=0.0, nk=40001):
    q = np.linspace(-0.7, 0.7, nk)[1:-1]; dq = q[1]-q[0]
    e, V = np.linalg.eigh(M[None] + q[:, None, None]*A[None])
    prof = np.exp(1 - 1/(1 - (q/0.7)**2))
    b = np.einsum('a,kai->ki', det.conj(), V)*np.einsum('kai,a->ki', V.conj(), emit)*prof[:, None]
    b = b*np.exp(-1j*tilt*e)             # a readout taken on a tilted 'at once': fixed, branch-dependent
    ph = e - v*q[:, None]
    return np.array([np.sum(b*np.exp(-1j*t*ph))*dq for t in ts])
for name, M, A in [("paired", np.diag([1., -1.]), sx), ("three rates", M3, A3)]:
    br, kstat = setup(M, A); Nn = len(M)
    emit = np.ones(Nn)/np.sqrt(Nn)
    for v in (0., 0.1):
        ks = [kstat(i, v) for i in range(Nn)]; Ls = np.array([br(i, ks[i])[0] - v*ks[i] for i in range(Nn)])
        # leading amplitude
        C = []
        for i in range(Nn):
            h = 1e-4; d = (br(i, ks[i]+h)[0] + br(i, ks[i]-h)[0] - 2*br(i, ks[i])[0])/h**2
            z = br(i, ks[i])[1]
            C.append((emit@z)**2*np.exp(1 - 1/(1 - (ks[i]/0.7)**2))*np.sqrt(2*np.pi/abs(d))*np.exp(-1j*np.pi/4*np.sign(d)))
        errs = []
        for t in (200, 2000, 10000):
            a = signal(M, A, emit, emit, v, [t])[0]*np.sqrt(t)
            errs.append(abs(a - np.dot(C, np.exp(-1j*t*Ls)))/np.sum(np.abs(C)))
        print(f"  {name:11s} v={v}: error against leading form at t=200, 2000, 10000: {errs[0]:.5f} {errs[1]:.6f} {errs[2]:.6f}")
        # frequencies recovered from the signal alone, with a different detector channel and a tilted readout
        det = rng.normal(size=Nn) + 1j*rng.normal(size=Nn); det /= np.linalg.norm(det)
        ts = np.linspace(3000, 9000, 1500)
        for tilt in (0.0, 2.5):
            a = signal(M, A, emit, det, v, ts, tilt=tilt)*np.sqrt(ts)
            def res(p):
                om = p[:Nn]; c = p[Nn:2*Nn] + 1j*p[2*Nn:]
                r = a - (np.exp(-1j*np.outer(ts, om)) @ c)
                return np.concatenate([r.real, r.imag])
            om0 = Ls + 2e-5*rng.normal(size=Nn)
            c0 = np.linalg.lstsq(np.exp(-1j*np.outer(ts, om0)), a, rcond=None)[0]
            sol = least_squares(res, np.concatenate([om0, c0.real, c0.imag]), xtol=1e-15, ftol=1e-15, gtol=1e-15)
            om = sol.x[:Nn]
            if Nn == 3:
                print(f"      other channel, tilt {tilt}: fitted beat ratio {(om[0]-om[2])/(om[1]-om[2]):.9f}"
                      f"   from L: {(Ls[0]-Ls[2])/(Ls[1]-Ls[2]):.9f}   weights {np.abs(sol.x[Nn:2*Nn]+1j*sol.x[2*Nn:])}")
            else:
                print(f"      other channel, tilt {tilt}: fitted beat {om[1]-om[0]:.9f}   from L: {Ls[1]-Ls[0]:.9f}"
                      f"   2*sqrt(1-v^2) = {2*np.sqrt(1-v*v):.9f}")
        ov = [abs(br(i, ks[i])[1] @ br(j, ks[j])[1]) for i in range(Nn) for j in range(i+1, Nn)]
        print(f"      a detector that sums odds over inner states keeps cross terms of size {np.round(ov, 5)}")
        kap = np.linalg.norm(A, 2)**2
        ovm = [abs(br(i, ks[i])[1] @ (np.eye(Nn) - v*A/kap) @ br(j, ks[j])[1]) for i in range(Nn) for j in range(i+1, Nn)]
        print(f"      the same sum as a carried detector would take it, psi^+(1 - vA/kappa)psi: cross terms {np.round(ovm, 5)}")

print("\nPART 4. Note 107's single excursion: shares on each rest level, and span")
e0, V0 = np.linalg.eigh(M3)
for start in range(3):
    best = np.zeros(3); vecs = []
    for q in (0.3, 0.8, 1.7):
        for tau in (0.5, 1.3, 2.9):
            out = V0.conj().T @ expm(-1j*tau*(M3 + q*A3)) @ V0[:, start]
            vecs.append(out); best = np.maximum(best, abs(out)**2)
    out = V0.conj().T @ expm(-1j*1.3*(M3 + 0.8*A3)) @ V0[:, start]
    print(f"  from rest level {e0[start]:+.1f}: shares after one excursion (q=.8, wait 1.3) {abs(out)**2}; "
          f"span of single excursions has dimension {np.linalg.matrix_rank(np.array(vecs), tol=1e-9)}")
print("\nAll checks completed.")
