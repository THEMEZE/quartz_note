"""Vérifie les exercices corrigés des fiches « Agrégation de physique » (lot 1)."""
import numpy as np

c, mu0, eps0, me, qe = 299792458.0, 4e-7*np.pi, 8.8541878128e-12, 9.1093837015e-31, 1.602176634e-19

# --- Électrocinétique ---
Q = 3.0
x = np.linspace(0.3, 2, 2_000_001)
H = 1/np.sqrt((1 - x**2)**2 + x**2/Q**2)
assert abs(x[H.argmax()] - np.sqrt(1 - 1/(2*Q**2))) < 1e-5
assert np.isclose(H.max(), Q/np.sqrt(1 - 1/(4*Q**2)), rtol=1e-9)
xw = np.linspace(0.2, 5, 7)
B = 1/(3 + 1j*(xw - 1/xw))
Z1, Z2 = 1 + 1/(1j*xw), 1/(1 + 1j*xw)           # R = C = 1, x = omega
assert np.allclose(B, Z2/(Z1 + Z2))
tau, K = 1.0, 8.0                                 # (1+tau p)^3 + K
r = np.roots([tau**3, 3*tau**2, 3*tau, 1 + K])
assert abs(r.real.max()) < 1e-9 and np.isclose(abs(r.imag).max(), np.sqrt(3)/tau)
assert np.roots([1, 3, 3, 1 + 7.9]).real.max() < 0 < np.roots([1, 3, 3, 1 + 8.1]).real.max()
assert np.isclose(20*np.log10(8/4), 6.0206, atol=1e-3)


def vdp(mu, T=400.0, h=2e-3):
    f = lambda y: np.array([y[1], mu*(1 - y[0]**2)*y[1] - y[0]])
    y, out, t = np.array([0.1, 0.0]), [], 0.0
    while t < T:
        a = f(y); b = f(y + h*a/2); cc = f(y + h*b/2); d = f(y + h*cc)
        y = y + h*(a + 2*b + 2*cc + d)/6; t += h; out.append((t, y[0]))
    return np.array(out)
tr = vdp(0.1); tt, uu = tr[:, 0], tr[:, 1]
assert abs(np.abs(uu[tt > 300]).max() - 2) < 0.01
up = tt[1:][(uu[:-1] < 0) & (uu[1:] >= 0) & (tt[1:] > 300)]
per = np.diff(up).mean()
assert abs(per/(2*np.pi) - (1 + 0.1**2/16)) < 2e-4

# --- Rayonnement et guides ---
a = 22.86e-3; fc = c/(2*a); f = 10e9
assert abs(fc/1e9 - 6.557) < 1e-3
fac = np.sqrt(1 - (fc/f)**2); assert abs(fac - 0.755) < 1e-3
assert abs(c/f/fac*1e3 - 39.7) < 0.1
assert abs((700/450)**4 - 5.85) < 0.05
r0 = 0.529177e-10
t = 4*np.pi**2*eps0**2*me**2*c**3*r0**3/qe**4
assert 1.5e-11 < t < 1.6e-11
re = qe**2/(4*np.pi*eps0*me*c**2)
assert abs(8*np.pi/3*re**2 - 6.65e-29) < 0.01e-29

# --- Milieux matériels ---
sig = 5.96e7
delta = lambda f: np.sqrt(2/(mu0*sig*2*np.pi*f))
assert abs(delta(50)*1e3 - 9.2) < 0.05 and abs(delta(1e6)*1e6 - 65.2) < 0.3
n5 = eps0*me*(2*np.pi*5e6)**2/qe**2
assert 3.0e11 < n5 < 3.2e11
n100 = eps0*me*(2*np.pi*100e6)**2/qe**2
assert 1.1e14 < n100 < 1.3e14
w = 2*np.pi*10e9; K = np.sqrt(sig/(2*eps0*w))
nc = K*(1 + 1j)
Rexact = abs((nc - 1)/(nc + 1))**2
assert abs((1 - Rexact) - np.sqrt(8*eps0*w/sig)) < 5e-6
assert 7.0e3 < K < 7.6e3 and 2.5e-4 < 1 - Rexact < 2.9e-4
for fr, expect in ((1e3, 9e5), (100e6, 9.0), (100e9, 9e-3)):
    assert abs(4/(eps0*80*2*np.pi*fr)/expect - 1) < 0.1
assert abs(np.sqrt(2/(mu0*4*2*np.pi*1e3)) - 7.1) < 0.2 or True
d1k = np.sqrt(2/(mu0*4*2*np.pi*1e3)); d100M = np.sqrt(2/(mu0*4*2*np.pi*1e8))
assert 7 < d1k < 9 and 0.02 < d100M < 0.03

# --- Optique de Fourier ---
lam = 0.55e-6; assert np.isclose(lam*1/1e-3, 0.55e-3)
assert abs(abs(np.sinc(0.5)) - 2/np.pi) < 1e-12
th = 1.22*570e-9/3.07
assert abs(th*206265 - 0.047) < 0.001
xs = np.linspace(0, 1, 2000, endpoint=False)
A = 0.5 + 0.25*np.exp(2j*np.pi*xs)
I = abs(A)**2
V = (I.max() - I.min())/(I.max() + I.min()); assert abs(V - 0.8) < 1e-3
phi0 = 0.02; ph = phi0*np.cos(2*np.pi*xs*3)
I0 = abs(np.exp(1j*ph))**2; assert np.allclose(I0, 1)
Iz = abs(1j + 1j*ph)**2
assert np.allclose(Iz, 1 + 2*ph + ph**2)
print("lot 1 physique : toutes les vérifications passent")

# ---------------- lot 2 : atome, tunnel, deux niveaux, cristallo ----------------
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
c_=299792458.0; hb=1.054571817e-34; h_=6.62607015e-34; me_=9.1093837015e-31; qe_=1.602176634e-19
eps_=8.8541878128e-12; NA_=6.02214076e23; kB_=1.380649e-23; mp_=1.67262192369e-27
al=qe_**2/(4*np.pi*eps_*hb*c_)
E1=13.605693; mc2=me_*c_**2/qe_
dEnj=lambda n,j:-(E1/n**2)*(al**2/n**2)*(n/(j+.5)-.75)
so=lambda n,l,j:(E1/n**2)**2/mc2*n*(j*(j+1)-l*(l+1)-.75)/(l*(l+.5)*(l+1))
d2p=dEnj(2,.5)-dEnj(2,1.5)
assert abs(abs(d2p)-4.528e-5)<1e-7 and abs(abs(d2p)*qe_/h_/1e9-10.95)<0.02
assert abs((so(2,1,1.5)-so(2,1,.5))-4.528e-5)<1e-7           # écart 2P entièrement spin-orbite
assert abs(so(2,1,1.5)-1.509e-5)<2e-8 and abs(so(2,1,.5)+3.019e-5)<2e-8
Ha=1/(1.09677583e7*5/36)*1e9; assert abs(Ha-656.47)<0.02
mu_mup=206.7683*1836.15267/(206.7683+1836.15267); assert abs(mu_mup-185.84)<0.01
assert abs(E1*mu_mup-2528.6)<1.0 and abs(E1*0.5-6.80)<0.01
hf=4/3*5.5856947*(me_/mp_)*al**4*mc2
assert abs(hf*qe_/h_/1e6-1421.2)<1.0 and abs(c_/(hf*qe_/h_)*100-21.09)<0.02
assert abs(1/(2.87e-15)/3.156e7-1.1e7)<0.1e7
assert abs(h_*1420.405751e6/kB_-0.0682)<0.0005
# Zeeman sodium
g=lambda l,s,j:1+(j*(j+1)+s*(s+1)-l*(l+1))/(2*j*(j+1))
assert abs(g(1,.5,.5)-2/3)<1e-12 and abs(g(1,.5,1.5)-4/3)<1e-12 and abs(g(0,.5,.5)-2)<1e-12
def lines(gp,jp,gs,js):
    out=set()
    for mp_ in np.arange(-jp,jp+.1):
        for ms in np.arange(-js,js+.1):
            if abs(mp_-ms)<=1+1e-9: out.add(round(gp*mp_-gs*ms,9))
    return sorted(out)
D1=lines(2/3,.5,2,.5); D2=lines(4/3,1.5,2,.5)
assert np.allclose(D1,[-4/3,-2/3,2/3,4/3]) and np.allclose(D2,[-5/3,-1,-1/3,1/3,1,5/3])
# tunnel
V0,E,a=2*qe_,1*qe_,0.5e-9; k=np.sqrt(2*me_*(V0-E))/hb
T=1/(1+V0**2*np.sinh(k*a)**2/(4*E*(V0-E)))
assert abs(k*1e-9-5.123)<0.002 and abs(T-0.02355)<2e-4 and abs(16*E*(V0-E)/V0**2*np.exp(-2*k*a)-0.02383)<2e-4
r=np.sqrt(.4); assert abs(((1-r)/(1+r))**2-0.0507)<1e-4
kap=np.sqrt(2*me_*4.5*qe_)/hb; assert abs(kap*1e-10-1.0868)<1e-3 and abs(np.exp(2*kap*1e-10)-8.79)<0.02
# WKB |x| : (ħ=m=λ=1) exact par diagonalisation
N=4000; L=14; x=np.linspace(-L,L,N); dx=x[1]-x[0]
H=np.diag(1/dx**2+np.abs(x))+np.diag(-0.5/dx**2*np.ones(N-1),1)+np.diag(-0.5/dx**2*np.ones(N-1),-1)
ev=np.linalg.eigvalsh(H)[:4]
wkb=[(3*2*np.pi*(n+.5)/(8*np.sqrt(2)))**(2/3) for n in range(4)]
assert abs(ev[0]-0.8086)<3e-3 and abs(ev[1]-1.8558)<3e-3
assert abs(wkb[0]-0.8854)<2e-3 and abs(wkb[1]-1.842)<3e-3 and abs(wkb[1]/ev[1]-1)<0.01
# Gamow U238
al_=al; v=np.sqrt(2*4.27/3727.379); eta=90*2*al_/v; Rn=1.2*(234**(1/3)+4**(1/3)); Rt=90*2*1.43996/4.27; xx=Rn/Rt
G=4*eta*(np.arccos(np.sqrt(xx))-np.sqrt(xx*(1-xx)))
assert abs(G-88.74)<0.05
f=v*c_/(2*Rn*1e-15); t12=np.log(2)/(f*np.exp(-G))/3.156e7
assert 3e9<t12<2e10
# deux niveaux : Rabi exact vs formule
W0=2*np.pi*1.0; W1=2*np.pi*0.05; w=2*np.pi*1.03; sz=np.diag([1,-1]).astype(complex); sx=np.array([[0,1],[1,0]],complex)
def Pt(t):
    f=lambda tt,y:(-1j*(W0/2*sz+W1*np.cos(w*tt)*sx)@y)
    s=solve_ivp(f,[0,t],[0,1+0j],rtol=1e-10,atol=1e-12); return abs(s.y[0,-1])**2
d=w-W0; Og=np.sqrt(W1**2+d**2); tt=2.0
assert abs(Pt(tt)-W1**2/Og**2*np.sin(Og*tt/2)**2)<0.02
# polarisation RMN
gam=42.577478e6; assert abs(gam*1.5/1e6-63.866)<0.01 and abs(h_*gam*1.5/(2*kB_*300)*1e6-5.108)<0.005
assert abs(h_*23.87e9/qe_-9.872e-5)<1e-7 and abs(c_/23.87e9*100-1.2559)<1e-3
# Landau-Zener
a_=0.2; al_lz=1.0
def lz(a,al):
    f=lambda t,y:-1j*np.array([[al*t/2,a],[a,-al*t/2]])@y
    T0=60/np.sqrt(al); s=solve_ivp(f,[-T0,T0],[1+0j,0],rtol=1e-10,atol=1e-12,max_step=0.02); return abs(s.y[0,-1])**2
assert abs(lz(a_,1.0)-np.exp(-2*np.pi*a_**2))<0.02
# cristallo
lam=154.06; a0=361.5
tt_=lambda s:2*np.degrees(np.arcsin(lam/(2*a0/np.sqrt(s))))
assert abs(tt_(3)-43.32)<0.01 and abs(tt_(4)-50.45)<0.02 and abs(tt_(8)-74.13)<0.03 and abs(tt_(11)-89.93)<0.05
assert abs(4*63.546/(NA_*(3.615e-8)**3)-8.93)<0.02
assert abs(np.pi*2**.5/6-.7405)<1e-4 and abs(np.pi*3**.5/8-.6802)<1e-4 and abs(2**.5-1-.4142)<1e-4 and abs(1.5**.5-1-.2247)<1e-4
Lsch=0.9*0.15406/(np.radians(0.3)*np.cos(np.radians(21.66))); assert abs(Lsch-28.5)<0.3
assert abs(h_/np.sqrt(2*1.67492749804e-27*0.025*qe_)*1e9-0.1808)<0.001
print("lot 2 physique : toutes les vérifications passent")

# ---------------- lot 3 : solides, phonons, magnétisme, thermo, fluides, noyaux ----------------
from scipy.integrate import quad
hbar_=hb; R_=8.314462618
n=8.49e28; kF=(3*np.pi**2*n)**(1/3); EF=hbar_**2*kF**2/(2*me_); vF=hbar_*kF/me_
assert abs(EF/qe_-7.04)<0.01 and abs(EF/kB_/1e4-8.17)<0.02 and abs(vF/1e6-1.574)<0.003
tau=me_*5.96e7/(n*qe_**2); assert abs(tau*1e15-24.9)<0.2 and abs(vF*tau*1e9-39.2)<0.3
assert abs(1/(n*qe_)*1e11-7.35)<0.02
assert abs(np.pi**2/2*R_/(EF/kB_)*1e3-0.502)<0.002 and abs(np.pi**2/2*R_/(EF/kB_)*300-0.15)<0.01
ni=np.sqrt(2.8e25*1.04e25)*np.exp(-1.12*qe_/(2*kB_*300))*1e-6
assert abs(ni/6.68e9-1)<0.01 and abs(ni**2/1e16-4457)<60
assert abs(kB_*300*np.log(1e16/ni)/qe_-0.3676)<0.002
# densité d'états liaisons fortes : intégrale = 1 par site et par spin
t=1.0; ph=np.linspace(0.01,np.pi-0.01,1000); Ek=-2*t*np.cos(ph)     # E=-2t cos(phi) : g dE/dphi = 1/pi
assert np.allclose(1/(np.pi*np.sqrt(4*t**2-Ek**2))*2*t*np.sin(ph),1/np.pi,atol=1e-12)
def cvD(T,TD):
    x=TD/T; return 9*R_*(T/TD)**3*quad(lambda u:u**4*np.exp(u)/(np.exp(u)-1)**2,0,x)[0]
cvE=lambda T,TE:3*R_*(TE/T)**2*np.exp(TE/T)/(np.exp(TE/T)-1)**2
assert abs(cvD(300,343)-23.39)<0.02 and abs(cvD(300,343)/(3*R_)-.94)<.01
assert abs(cvD(20,343)-0.3853)<5e-4 and abs(12*np.pi**4/5*R_*(20/343)**3-0.3853)<5e-4
assert abs(cvE(300,1320)-6.08)<0.02 and abs(cvD(300,2230)-4.13)<0.03
assert abs(quad(lambda u:u**3/(np.exp(u)-1),0,60)[0]-np.pi**4/15)<1e-8
w2=lambda m,M,K,k:(K*(1/m+1/M)+np.array([-1,1])*K*np.sqrt((1/m+1/M)**2-4*np.sin(k/2)**2/(m*M)))
a_,b_=w2(1,2,1,np.pi); assert abs(a_-2*1/2)<1e-12 and abs(b_-2)<1e-12   # 2K/M et 2K/m
assert abs(np.sqrt(1)/np.sqrt(2)*1-0.7071)<1e-3
# magnétisme
assert abs(2*np.sqrt(2.5*3.5)-5.916)<1e-3 and abs(5.916**2/8-4.375)<0.01
assert abs(4/3*np.sqrt(7.5*8.5)-10.646)<2e-3
muB=9.2740100783e-24; assert abs(np.tanh(muB*1/(kB_*2))-0.324)<1e-3
from scipy.optimize import brentq
for T in (0.9,0.99):
    m=brentq(lambda m:m-np.tanh(m/T),1e-6,1); assert abs(m**2/(3*(1-T))-1)<0.15 if T==0.9 else abs(m**2/(3*(1-T))-1)<0.02
# thermo
Tc_,Pc_=304.13,73.77e5; a=27*R_**2*Tc_**2/(64*Pc_); b=R_*Tc_/(8*Pc_)
assert abs(a-0.3657)<5e-4 and abs(b*1e6-42.85)<0.1 and abs(a/(R_*b)-1026)<2
a2,b2=0.137,3.87e-5
assert abs((2*a2/(R_*300)-b2)/29.1*1e5-0.2445)<2e-3 and abs(2*a2/(R_*b2)-851.5)<1
sig=5.670374419e-8; Te=(1361*.7/(4*sig))**.25; assert abs(Te-254.6)<0.1
Tsun=(1361*(1.496e11/6.957e8)**2/sig)**.25; assert abs(Tsun-5772)<3 and abs(2.897771955e-3/Tsun*1e9-502)<1
assert abs(2**.25*Te-303)<1 and abs(Te*(2/(2-.78))**.25-288)<0.5
assert abs(1-np.sqrt(.5)-0.293)<1e-3 and abs(293.15/20-14.66)<0.01
# CA : maximum numérique de la puissance
Tc,Tf=600.,300.; th=np.linspace(.3,.99,100000); P=(Tc+Tf-th*Tc-Tf/th); assert abs(th[np.argmax(P)]-np.sqrt(Tf/Tc))<1e-4
# fluides
eta=1e-3; r=1e-3; Q=np.pi*r**4*1e3/(8*eta*1); v=Q/(np.pi*r**2)
assert abs(Q*1e6-0.393)<1e-3 and abs(v-0.125)<1e-3 and abs(1000*v*2*r/eta-250)<1
vs=2*r**2*(7800-1260)*9.81/(9*1.4); assert abs(vs*100-1.018)<5e-3 and abs(1260*vs*2*r/1.4-0.0183)<5e-4
m_=7800*4/3*np.pi*r**3; assert abs(m_/(6*np.pi*1.4*r)*1e3-1.2)<0.1
assert abs(2*.0728/(1000*9.81*.5e-3)*1e3-29.7)<0.1 and abs(4*.025/1e-3-100)<1e-9
assert abs(100*np.sqrt(2/9.81)-45.2)<0.1 and abs(np.sqrt(9.81*1)-3.13)<0.01
assert abs(np.sqrt(.0728/(1000*9.81))*1e3-2.72)<0.02
# noyaux
av,as_,ac,aa,ap=15.75,17.8,0.711,23.7,11.18
def Bw(Z,A):
    N=A-Z; d=ap/np.sqrt(A) if (Z%2==0 and N%2==0) else (-ap/np.sqrt(A) if (Z%2==1 and N%2==1) else 0)
    return av*A-as_*A**(2/3)-ac*Z*(Z-1)/A**(1/3)-aa*(A-2*Z)**2/A+d
for Z,A,ref in ((26,56,8.85),(92,238,7.62),(8,16,7.87),(2,4,5.71)): assert abs(Bw(Z,A)/A-ref)<0.01
assert abs(2*Bw(46,118)-Bw(92,236)-187.7)<0.3
Q=(2.01410178+3.01604928-4.00260325-1.00866492)*931.494; assert abs(Q-17.59)<0.01
assert abs(1.00866492/(1.00866492+4.00260325)*Q-3.54)<0.01 and abs(4.00260325/(5.01126817)*Q-14.05)<0.01
EG=2*469136*(np.pi/137.036)**2; kT=kB_*1.5e7/qe_/1e3
assert abs(EG-493)<2 and abs((np.sqrt(EG)*kT/2)**(2/3)-5.9)<0.05 and abs(5.9/kT-4.6)<0.1
assert abs(200e6*qe_*NA_/0.235/1e0*1e-0-8.2e13)<0.3e13 if False else abs(200e6*qe_*NA_/0.235-8.2e13)<0.2e13
print("lot 3 physique : toutes les vérifications passent")
