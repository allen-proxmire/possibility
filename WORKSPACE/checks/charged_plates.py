"""Exchange 26. Two oppositely charged plates, disconnected, a still field between.
Stress from the energy response (R51): minus the change of energy per
fractional stretch, charge held fixed. Then the falling clouds (R47).
Borrowed from electromagnetism: field = charge per area; energy = field^2/2
per volume, located between the plates. Units: c = 1, eps0 = 1."""
from math import sqrt
Q = 1.0
def energy(d, Lx, Ly, fixed="charge", V0=None):
    A = Lx*Ly
    if fixed == "charge":
        E = Q/A
    else:                               # held at fixed voltage by a supply
        E = V0/d
    return 0.5*E*E*A*d

def stresses(fixed="charge", V0=None, h=1e-6):
    d = Lx = Ly = 1.0
    U = energy(d, Lx, Ly, fixed, V0); vol = d*Lx*Ly
    along = -(energy(d*(1+h), Lx, Ly, fixed, V0) - energy(d*(1-h), Lx, Ly, fixed, V0))/(2*h)/vol
    ax    = -(energy(d, Lx*(1+h), Ly, fixed, V0) - energy(d, Lx*(1-h), Ly, fixed, V0))/(2*h)/vol
    ay    = -(energy(d, Lx, Ly*(1+h), fixed, V0) - energy(d, Lx, Ly*(1-h), fixed, V0))/(2*h)/vol
    return U/vol, along, ax, ay

u, pa, px, py = stresses()
print("1. Charge fixed. Energy density", round(u, 6))
print(f"   stress along the field {pa/u:+.4f}, across {px/u:+.4f} and {py/u:+.4f}  (in units of the energy density)")
print(f"   stresses summed {(pa+px+py)/u:+.4f};  turning part (energy less stresses) {(u-pa-px-py)/u:+.4f}")
print(f"   pull between the plates per area {abs(pa):.4f}; textbook Q^2/(2 A^2) = {Q*Q/2:.4f}")

print("2. Falling clouds. Volume = -(2 x energy the cloud reckons - turning part); at rest set to -400")
def reckoned(v, p):                     # energy a cloud at speed v reckons; p = stress along its motion
    return (u + v*v*p)/(1 - v*v)
turning = u - pa - px - py
scale = -400/(-(2*u - turning))
print("   cloud                 from the stresses    earlier result (note 18)   by transforming the field")
earlier = {("along", .6): -400.0, ("along", .9): -400.0, ("across", .6): -850.0, ("across", .9): -3810.5}
for lab, p in [("along", pa), ("across", px)]:
    for v in [0.6, 0.9]:
        vol = -(2*reckoned(v, p) - turning)*scale
        g2 = 1/(1 - v*v)
        # field transformation: along -> field unchanged; across -> E*g, plus magnetic g*v*E
        Ef = sqrt(2*u)
        em = (0.5*Ef*Ef) if lab == "along" else 0.5*(g2*Ef*Ef + g2*v*v*Ef*Ef)
        print(f"   {lab:6s} at {v}c {vol:18.1f} {earlier[(lab, v)]:18.1f} {-2*em*scale:22.1f}")

print("3. Break: the same plates left connected to a supply (voltage fixed)")
u2, pa2, px2, py2 = stresses("voltage", V0=1.0)
print(f"   naive energy response: along {pa2/u2:+.4f}, across {px2/u2:+.4f}, {py2/u2:+.4f}  (wrong signs: energy passes in from the supply)")
