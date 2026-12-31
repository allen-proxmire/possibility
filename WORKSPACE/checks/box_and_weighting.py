"""Exchange 24. The weighting left open.
A cloud at rest: volume acceleration = -4 pi G (energy density + w * sum of
the three stresses). w = 0: energy alone. w = 1: established physics.
Part 1: a box of light with its walls. Does it fix w?
Part 2: a lump of cold matter whose density varies from place to place.
        Is there a consistent geometry for every falling cloud?
Units: c = 1, G = 1. Needs numpy."""
import numpy as np
trap = lambda y, x: float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)

print("PART 1. Box of light: light inside radius 1, wall from 1 to 1.2")
r = np.linspace(1e-6, 2.0, 400001)
p_light, rho_wall = 1.0, 5.0
# radial stress falls smoothly from the light's pressure to zero across the wall
s = np.clip((r - 1.0) / 0.2, 0, 1)
pr = p_light * (1 - s*s*(3 - 2*s))
dpr = np.gradient(pr, r)
pt = pr + 0.5 * r * dpr              # sideways stress required by balance of forces
rho = np.where(r < 1.0, 3*p_light, 0) + np.where((r >= 1.0) & (r <= 1.2), rho_wall, 0)
vol = 4*np.pi*r*r
E_light = trap(np.where(r < 1, 3*p_light, 0)*vol, r)
E_wall = trap(np.where((r >= 1) & (r <= 1.2), rho_wall, 0)*vol, r)
stress_light = trap(np.where(r < 1, pr + 2*pt, 0)*vol, r)
stress_wall = trap(np.where(r >= 1, pr + 2*pt, 0)*vol, r)
print(f"  energy of light {E_light:.4f}, of wall {E_wall:.4f}, total {E_light+E_wall:.4f}")
print(f"  stresses added up: light {stress_light:+.4f}, wall {stress_wall:+.4f}, total {stress_light+stress_wall:+.5f}")
print(f"  most negative sideways stress in the wall: {pt.min():.3f} (light's pressure = 1)")
print("  w     pull far outside / total energy    cloud inside / light's energy density")
for w in [0, 0.5, 1, 2]:
    far = trap((rho + w*(pr + 2*pt))*vol, r) / (E_light + E_wall)
    print(f"  {w:<4}  {far:10.5f} {1 + w:32.3f}")

print()
print("PART 2. A lump of cold matter, density exp(-r^2). Weighting w left open.")
# Geometry: turning slowed by phi, distances stretched by psi (weak, static).
# Each falling cloud's volume acceleration, from the geometry alone:
#   at rest:                 -lap(phi)
#   speed v, direction n:    -g^2 [ lap(phi) + v^2 ( lap(psi) + n.Hess(psi-phi).n ) ]
# From the content with weighting w (cold matter, nothing flowing):
#   at rest: -4 pi rho ;  moving: -4 pi rho g^2 [ 1 + v^2 w ]   (any direction)
r = np.linspace(1e-4, 6, 60001); rho = np.exp(-r*r)
def solve(src):                       # lap(f) = src, regular at centre
    m = np.concatenate([[0], np.cumsum((src[1:]*r[1:]**2 + src[:-1]*r[:-1]**2)*np.diff(r)/2)])
    return m / r**2                   # f'(r)
print("  w     radial cloud: geometry vs content     sideways cloud: geometry vs content   (r = 1, v = 0.6, units 4 pi rho)")
i = np.searchsorted(r, 1.0); v = 0.6; g2 = 1/(1 - v*v)
for w in [0, 0.5, 1, 2]:
    k = w                           # content: moving cloud gets 1 + v^2 w, any direction
    dphi = solve(4*np.pi*rho)
    # psi fixed by clouds averaged over directions: lap(psi)+lap(psi-phi)/3 = 4 pi rho k
    dpsi = solve(4*np.pi*rho*(3*k + 1)/4)
    dD = dpsi - dphi
    Drr = np.gradient(dD, r); Dtt = dD / r           # Hessian of psi-phi: radial, sideways
    lap_psi = 4*np.pi*rho*(3*k + 1)/4
    geo_rad = -g2*(4*np.pi*rho[i] + v*v*(lap_psi[i] + Drr[i])) / (4*np.pi*rho[i])
    geo_side = -g2*(4*np.pi*rho[i] + v*v*(lap_psi[i] + Dtt[i])) / (4*np.pi*rho[i])
    con = -g2*(1 + v*v*k)
    print(f"  {w:<4}  {geo_rad:9.4f} {con:9.4f}   mismatch {geo_rad-con:+.4f}     {geo_side:9.4f} {con:9.4f}   mismatch {geo_side-con:+.4f}")
print("  Same test, density the same everywhere (rho = 1):")
rho = np.ones_like(r)
for w in [0, 0.5, 1, 2]:
    k = w
    dD = solve(4*np.pi*rho*(3*k + 1)/4) - solve(4*np.pi*rho)
    print(f"  w={w:<4} mismatch radial-sideways {np.gradient(dD, r)[i] - dD[i]/r[i]:+.2e}")
print("  Stretching compared with slowing for the lump at r = 1 (psi'/phi'):")
rho = np.exp(-r*r)
for w in [0, 0.5, 1, 2]:
    k = w
    print(f"  w={w:<4} {solve(4*np.pi*rho*(3*k+1)/4)[i]/solve(4*np.pi*rho)[i]:.4f}")
