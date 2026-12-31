"""Results 68-73: what follows from requiring the radial pull to be the same for fallers of different speeds.

Run from anywhere:  python3 -I WORKSPACE/checks/speed_independence.py
Standard library only. Output of the last run is in speed_independence_output.txt.
"""
import math
# Units GM = c = 1.  turning^2 = A dt^2 - B dr^2 - r^2 (angles)^2 ; r is the circumference radius; u = 1/r.
# A radial free faller keeps E = A dt/dtau fixed.  (dr/dtau)^2 = (E^2 - A)/(A B).
def accel_formula(A,B,E,r,h=1e-5):
    W=lambda x:(E*E-A(x))/(A(x)*B(x))
    return 0.5*(W(r+h)-W(r-h))/(2*h)
def accel_integrated(A,B,E,r0,r1,n=200000):
    # follow the faller in its own time from r0 down to r1 and measure the change of dr/dtau directly
    W=lambda x:(E*E-A(x))/(A(x)*B(x))
    # own-time step via dr; acceleration = d(v)/dtau with v = -sqrt(W)
    h=1e-4
    v1=-math.sqrt(W(r1+h)); v2=-math.sqrt(W(r1-h))
    dtau=(2*h)/(0.5*(abs(v1)+abs(v2)))
    return (v2-v1)/dtau
E_of=lambda vinf:1/math.sqrt(1-vinf*vinf)
r=10.0
print("== Radial pull at r = 10, by each faller's own clock and the circumference radius ==")
print(" space gains      from rest far away   arriving at 0.6c    arriving at 0.9c")
for k,label in ((0.5,"half"),(1.0,"equal"),(2.0,"twice")):
    A=lambda x:1-2/x; B=lambda x,k=k:(1-2/x)**(-k)
    a=[accel_formula(A,B,E_of(v),r) for v in (0.0,0.6,0.9)]
    b=[accel_integrated(A,B,E_of(v),0,r) for v in (0.0,0.6,0.9)]
    print("  %-6s        %10.6f         %10.6f         %10.6f      (checked by following the fall: %.6f %.6f %.6f)"%(label,*a,*b))
print(" Newton at r = 10: %.6f"%(-1/r**2))

print("\n== With 'equal', for other forms of the slowing (no inverse-square law assumed) ==")
forms=(("sqrt(1-2u)",lambda x:1-2/x),("1-u",lambda x:(1-1/x)**2),("exp(-u)",lambda x:math.exp(-2/x)),("an arbitrary one",lambda x:1-2/x+0.7/x**2-3/x**3))
print(" slowing              pull, from rest   pull, arriving 0.9c   falling space: ring ratio near / far")
for name,A in forms:
    B=lambda x,A=A:1/A(x)
    a0=accel_formula(A,B,1.0,r); a9=accel_formula(A,B,E_of(0.9),r)
    def ratio(E,x):
        dt_dr=math.sqrt(E*E-A(x))/(A(x)*E)      # slice of the family's common time, with B = 1/A
        return math.sqrt(-A(x)*dt_dr**2+B(x))
    print("  %-18s %10.6f       %10.6f          %.6f / %.6f"%(name,a0,a9,ratio(1.0,r),ratio(1.0,1e6)))

print("\n== Breaking it 1: the rocket (uniform pull g = 0.1, no mass) ==")
g=0.1; x=2.0
A=lambda s:(1+g*s)**2; B=lambda s:1.0
print(" using a held thing's own rods for height: pull on a thing at rest %.6f ; on one passing at 0.9c %.6f"%(accel_formula(A,B,A(x)**0.5*1.0,x),accel_formula(A,B,A(x)**0.5*E_of(0.9),x)))
A2=lambda s:1+2*g*s; B2=lambda s:1/(1+2*g*s)
rho=x+g*x*x/2
print(" using the label rho (rho = x + g x^2/2):  pull on a thing at rest %.6f ; on one passing at 0.9c %.6f"%(accel_formula(A2,B2,A2(rho)**0.5*1.0,rho),accel_formula(A2,B2,A2(rho)**0.5*E_of(0.9),rho)))
print(" (in the rocket there are no rings, so nothing says which label is the right one)")

print("\n== Breaking it 2: whose clock and which radius (around the mass, 'equal', sqrt(1-2u)) ==")
A=lambda x:1-2/x; B=lambda x:1/(1-2/x)
def far_clock_accel(E,r,h=1e-5):
    # d2r/dt2 with the far clock: dr/dt = (dr/dtau)/(dt/dtau) = -sqrt((E^2-A)/(AB)) * A/E
    V=lambda x:-math.sqrt((E*E-A(x))/(A(x)*B(x)))*A(x)/E
    return (V(r-h)-V(r+h))/(2*h)*V(r)*(-1)
print(" own clock, circumference radius: from rest %.6f ; at 0.9c %.6f"%(accel_formula(A,B,1.0,r),accel_formula(A,B,E_of(0.9),r)))
print(" far-off clock instead:           from rest %.6f ; at 0.9c %.6f"%(far_clock_accel(1.0,r),far_clock_accel(E_of(0.9),r)))

print("\n== Breaking it 3: inside matter (weak field, uniform density) ==")
print(" there (A B) changes with depth, so the pull depends on speed. Extra pull on a faster faller,")
for v in (0.001,0.1,0.6):
    E=E_of(v); print("   arriving speed %.3f c: pull is larger by a fraction of about %.2e"%(v,3*(E*E-1)))
