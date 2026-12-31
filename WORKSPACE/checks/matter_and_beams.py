"""Exchange 23. Cold matter at rest versus two equal opposed light beams,
same energy density, zero net momentum. Initial fractional volume
acceleration of a freely falling cloud, in units of 4*pi*G*(energy density).

Established rule used for the check (the volume form of Einstein's equation):
   volume acceleration = -8 pi G ( T_uu + T/2 ),   T = trace of the content.
Rival rule tried: energy only,  -4 pi G T_uu.
Units: c = 1. Needs numpy."""
import numpy as np
eta = np.diag([-1.0, 1, 1, 1])

def content(parts):
    """parts: list of (energy density, velocity 3-vector). Each part is a
    stream of things all moving alike: T^{mu nu} = e * n^mu n^nu, n=(1,v)."""
    T = np.zeros((4, 4))
    for e, v in parts:
        n = np.array([1.0, *v])
        T += e * np.outer(n, n)
    return T

def cloud(v):
    v = np.array(v, float); g = 1/np.sqrt(1 - v @ v)
    return g*np.array([1.0, *v])

def reckon(T, u):
    ul = eta @ u
    Tuu = ul @ T @ ul                 # energy density the cloud reckons
    tr = np.trace(eta @ T)            # -(turning part); same for every cloud
    mom = -(T @ ul)                   # energy-momentum flow as cloud sees it
    return Tuu, tr, mom

def volume(T, u):                     # in units of 4 pi G
    Tuu, tr, _ = reckon(T, u)
    return -(2*Tuu + tr)

matter = content([(1.0, (0, 0, 0))])
beams  = content([(0.5, (0, 0, 1)), (0.5, (0, 0, -1))])
gas    = lambda v: content([(1/6, d) for d in
          [(v,0,0),(-v,0,0),(0,v,0),(0,-v,0),(0,0,v),(0,0,-v)]])

print("Both arrangements: energy density", matter[0,0], beams[0,0],
      "; net momentum", matter[0,1:], beams[0,1:])
print()
print("cloud                  energy it reckons   turning part   volume   energy-only rule")
for name, T in [("cold matter", matter), ("two beams", beams)]:
    for lab, v in [("at rest", (0,0,0)), ("0.6c along beams", (0,0,.6)),
                   ("0.6c across beams", (.6,0,0)), ("0.9c along beams", (0,0,.9)),
                   ("0.9c across beams", (.9,0,0))]:
        u = cloud(v); Tuu, tr, _ = reckon(T, u)
        print(f"{name:12s} {lab:18s} {Tuu:10.4f} {-tr:14.4f} {volume(T,u):10.4f} {-Tuu:10.4f}")
    print()

print("Budget: a gas of things all at speed v, equal in all directions, cloud at rest")
print(" v     turning share 1-v^2   travel share v^2   volume   1 + travel share")
for v in [0, .1, .5, .8, .95, .999, 1.0]:
    T = gas(v); u = cloud((0,0,0))
    print(f"{v:5.3f} {1-v*v:14.4f} {v*v:18.4f} {volume(T,u):10.4f} {1+v*v:12.4f}")
print()

# Break attempt: is the 'turning part' really the same for every cloud?
rng = np.random.default_rng(1); worst = 0
for _ in range(2000):
    parts = [(rng.random(), (lambda w: w/np.linalg.norm(w)*rng.random())(rng.normal(size=3)))
             for _ in range(4)]
    T = content(parts)
    trs = [reckon(T, cloud((lambda w: w/np.linalg.norm(w)*0.95*rng.random())(rng.normal(size=3))))[1]
           for _ in range(3)]
    direct = -sum(e*(1 - np.dot(v, v)) for e, v in parts)   # sum of e*(turning share)
    worst = max(worst, max(abs(t - direct) for t in trs))
print("Turning part = sum of energy x turning share, same for every cloud; worst error", f"{worst:.1e}")
