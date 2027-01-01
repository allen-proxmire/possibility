"""Exchange 68.
A. Two equally likely alternatives, one readier to produce a response. Reversible interaction; nothing commits.
B. Waiting: can a waiting law exist entirely within patterned possibility? Divisibility, memory and constant
   conditions kept apart.
C. The record-dependent mechanism of result 400, examined as a complete arrangement.
Needs numpy."""
import numpy as np
print("A. Alternatives 0 and 1, equal odds. Responder starts 'ready'. The interaction moves it toward 'responded'")
print("   with odds 0.2 if the alternative is 0 and 0.6 if it is 1. Reversible. Nothing commits.")
q = np.array([0.2, 0.6]); c, s = np.sqrt(1 - q), np.sqrt(q)
psi = np.zeros((2, 2)); psi[:, 0] = c/np.sqrt(2); psi[:, 1] = s/np.sqrt(2)          # psi[alternative, responder state]
print(f"   whole pattern, odds of each alternative (responder not looked at): {np.round((psi**2).sum(axis=1), 3)}")
part = psi[:, 0]; print(f"   the part in which no response has occurred: size {np.sum(part**2):.3f} of the whole; within it, alternatives in proportion {np.round(part**2/np.sum(part**2), 3)}")
back = np.zeros((2, 2))
for i in range(2): back[i] = np.array([[c[i], s[i]], [-s[i], c[i]]]) @ psi[i]    # the interaction run backward
print(f"   the whole interaction run backward: pattern is (equal alternatives, responder ready) with odds {np.sum((back[:, 0]/np.sqrt(0.5)*np.sqrt(0.5))**2) and (back[:,0] @ np.array([1,1])/np.sqrt(2))**2:.6f}")
fact = np.zeros((2, 2)); fact[:, 0] = part/np.linalg.norm(part)                    # if 'no response yet' were a fact
fb = np.zeros((2, 2))
for i in range(2): fb[i] = np.array([[c[i], s[i]], [-s[i], c[i]]]) @ fact[i]
print(f"   if instead 'no response yet' had become a FACT, and the interaction is then run backward: odds of (equal alternatives, responder ready) = {(fb[:, 0] @ np.array([1, 1])/np.sqrt(2))**2:.3f};  responder found 'responded' with odds {np.sum(fb[:, 1]**2):.3f}")

print()
print("B. One alternative and its responder. 'Survival' = odds that no response has occurred by time T = 2.")
T = 2.0
def band(M=801, W=25.0, gamma=1.0):
    e = np.linspace(-W, W, M); g = np.sqrt(gamma/(2*np.pi*(M/(2*W)))); H = np.zeros((M+1, M+1)); H[0, 1:] = g; H[1:, 0] = g; H[np.arange(1, M+1), np.arange(1, M+1)] = e
    w, V = np.linalg.eigh(H); return lambda t: (V[0]*np.exp(-1j*w*t)) @ V[0].conj()
amp = {"responder with one 'responded' state (keeps a memory)": lambda t: np.cos(1.1*t), "responder with very many 'responded' states": band()}
print("   responder                                                 survival at T, reversible throughout    [amplitude at T/2] squared, squared    survival with 'not yet' SETTLED n times (n = 2, 8, 32, 128, 512)")
for name, a in amp.items():
    row = [abs(a(T/n))**(2*n) for n in (2, 8, 32, 128, 512)]
    print(f"   {name:56s} {abs(a(T))**2:14.4f} {abs(a(T/2)**2)**2:36.4f}               " + "  ".join(f"{x:.4f}" for x in row))
print(f"   (a waiting law with rate 1 would give {np.exp(-T):.4f}.)")
print("   The same two halves, run reversibly one after the other, always give the whole: that is only the fact that the change for time T is the change for T/2 done twice.")

print()
print("C. The mechanism of result 400 as a complete arrangement: object O and the further carrier K.")
p = 0.3
# basis: |+,k0>, |R,kR>, |L,kL>;  Psi = sqrt(1-p)|+,k0> + sqrt(p/2)(|R,kR> + |L,kL>)
Psi = np.array([np.sqrt(1 - p), np.sqrt(p/2), np.sqrt(p/2)]); rho0 = np.outer(Psi, Psi)
D = rho0.copy(); D[1, 2] = D[2, 1] = 0                                           # the route, with its record, has become a fact
test = np.array([0, 1, 1])/np.sqrt(2)                                            # joint question: 'are O and K in the linked pattern (R,kR)+(L,kL)?'
print("   degree of record g (partner's choice)    O's own odds on the routes    joint question to O and K together: odds of 'yes'")
for g in (1.0, 0.707, 0.0):
    rho = (1 - g)*rho0 + g*D
    print(f"   {g:8.3f} {'':30s} {rho[1,1] + (1-p)/2:.3f}, {rho[2,2] + (1-p)/2:.3f} {test @ rho @ test:36.3f}")
print("   O alone shows nothing. O and K examined together show the partner's choice.")
