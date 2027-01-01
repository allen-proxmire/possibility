"""Checks for inertia_and_opposites.md.  Units c = hbar = 1."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(29)
def inertia(H,h=1e-3):                          # inverse inertia times rest energy, branch by branch, one direction; 1 = inertia is rest energy
    e0=np.linalg.eigvalsh(H(0.)); e=(np.linalg.eigvalsh(H(h))+np.linalg.eigvalsh(H(-h))-2*e0)/h**2; return e0,e*e0
print("1. three rest energies 3, 1.5, -1 with couplings T12=t, T13=2/3-8t/3, T23=5/6+5t/3: inertia right for all, top speed")
for t in (0,.1,.25):
    a=np.zeros((3,3)); a[0,1]=a[1,0]=t**.5; a[0,2]=a[2,0]=max(2/3-8*t/3,0)**.5; a[1,2]=a[2,1]=(5/6+5*t/3)**.5
    e,r=inertia(lambda k:np.diag([3,1.5,-1])+k*a); print("   t=%.2f: inverse inertia x rest energy "%t,np.round(r,4)," top speed %.4f"%abs(np.linalg.eigvalsh(a)).max(),"  tr a^2 = %.3f"%np.trace(a@a))
print("2. smallest top speed found for given rest energies (inertia right for all); pairs need 1")
def least(E):
    E=np.array(E,float); N=len(E); D=E[:,None]-E[None,:]; same=abs(D)<1e-9; iu=np.triu_indices(N)
    def X(w): Y=np.zeros((N,N),complex); Y[iu]=w[:len(iu[0])]+1j*w[len(iu[0]):]; Y=(Y+Y.conj().T)/2; Y[same]=0; return Y
    def miss(Y): R=np.where(same,0,1/np.where(same,1,D)); C=2*E[:,None]*np.einsum('il,lj,il->ij',Y,Y,R)-np.eye(N); return (abs(C[same])**2).sum()
    best=9
    for _ in range(12):
        w=rng.normal(size=2*len(iu[0])); 
        for mu in (1e1,1e3,1e5,1e6): w=minimize(lambda w:mu*miss(X(w))+(np.linalg.eigvalsh(X(w))**8).sum()**.25/N**.25*1. ,w,method="BFGS").x
        if miss(X(w))<1e-9: best=min(best,abs(np.linalg.eigvalsh(X(w))).max())
    return best
for E in ((1,-1),(1,-1,2,-2),(3,1.5,-1),(1,2,-1.2,-1.5),(1,1,-2/3,-2)): print("  ",[round(x,3) for x in E]," sum 1/m = %+.3f   %s"%(sum(1/x for x in E),(lambda v:"least top speed %.4f"%v if v<9 else "no couplings found at any speed")(least(E))))
print("3. a spinless field with mass as a first-order system (rate of change, three slopes, m x field): five components")
m=.7
def KG(k):
    H=np.zeros((5,5),complex); H[0,1:4]=k; H[1:4,0]=k; H[0,4]=-1j*m; H[4,0]=1j*m; return H
for q in (0,.5,3): k=q*np.array([.6,0,.8]); print("   |k|=%.1f: energies"%q,np.round(np.linalg.eigvalsh(KG(k)),4),"  sqrt(m^2+k^2) = %.4f"%np.hypot(m,q))
a=KG(np.array([.6,0,.8]))-KG(np.zeros(3)); M=KG(np.zeros(3)); w,U=np.linalg.eigh(M); T=abs(U.conj().T@a@U)**2
print("   top speed %.3f; +m to -m: %.3f, +m to rest energy 0: %.3f; |aM+Ma| = %.3f"%(abs(np.linalg.eigvalsh(a)).max(),T[0,4],T[4,1:4].sum(),np.linalg.norm(a@M+M@a)))
print("4. one state at m and three at rest energy 0, three directions, coupled with strength 1/2: no opposite")
def L(k): H=np.zeros((4,4)); H[0,0]=m; H[0,1:]=H[1:,0]=k/2**.5; return H
e,r=inertia(lambda q:L(q*np.array([.6,0,.8]))); print("   rest energies",np.round(e,3)," inverse inertia x rest energy of the one at m: %.4f"%r[-1],"  top speed %.4f"%abs(np.linalg.eigvalsh(L(np.array([.6,0,.8]))-L(np.zeros(3)))).max())
print("5. a stack of two Dirac equations (masses 1 and 2): a^2 = 1 and aM+Ma = 0 to %.0e"%(lambda a,M:max(np.linalg.norm(a@a-np.eye(8)),np.linalg.norm(a@M+M@a)))(*(lambda S:(np.kron(np.eye(2),np.kron(S[0],S[2])),np.kron(np.diag([1.,2]),np.kron(S[2],np.eye(2)))))([np.array([[0,1],[1,0]]),0,np.diag([1.,-1])])))
