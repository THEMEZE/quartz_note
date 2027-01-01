"""Vérifie les valeurs numériques citées dans les fiches du parcours Agrégation de chimie."""
import numpy as np
from scipy.optimize import brentq
R=8.314462618;F=96485.33212;NA=6.02214076e23;T=298.15
# thermo
K=np.exp(-(57200-T*175.9)/(R*T)); a=np.sqrt(K/(K+4)); assert abs(K-.147)<.001 and abs(a-.188)<.001
K2=K*np.exp(-57200/R*(1/323.15-1/T)); assert abs(K2-.875)<.005 and abs(np.sqrt(K2/(K2+4))-.424)<.002
assert abs(np.sqrt(K/(K+40))-.0605)<.001
assert abs((566-221)/.352-980)<1
assert abs(np.exp(-(178300-1000*160.5)/(R*1000))-.118)<.001 and abs(178300/160.5-1111)<1
assert abs(178300/(160.5+R*np.log(1/4e-4))-790)<2
assert abs(np.exp(-(-92200-T*-198.7)/(R*T))/5.9e5-1)<.02 and abs(np.exp(-(-92200-700*-198.7)/(R*700))-3.17e-4)<1e-5
# acides
Ka=10**-4.76; h=(-Ka+np.sqrt(Ka**2+4*Ka*.1))/2; assert abs(-np.log10(h)-2.88)<.01
assert abs(7+.5*(4.76+np.log10(.05))-8.73)<.01 and abs(4.76+np.log10(.04/.06)-4.58)<.01 and abs(4.76+np.log10(3/7)-4.39)<.01
assert abs(-np.log10((1e-8+np.sqrt(1e-16+4e-14))/2)-6.98)<.01
assert abs(.5*(2.15+7.2)-4.675)<1e-9 and abs(.5*(7.2+12.35)-9.775)<1e-9
h=np.sqrt(10**-6.35*3.3e-2*4.2e-4); assert abs(-np.log10(h)-5.60)<.01
assert abs(np.log(10)/4-.576)<1e-3
# précipitation
assert abs(10**-4.875-1.33e-5)<1e-7 and abs(10**-9.75/.1-1.78e-9)<1e-11
Kc=10**(-9.75+7.2); x=np.sqrt(Kc); assert abs(x/(1+2*x)-.048)<.001
assert abs(14+np.log10((10**-38/.01)**(1/3))-2.0)<1e-9 and abs(14+np.log10((10**-38/1e-6)**(1/3))-3.33)<.01 and abs(14+np.log10((1e-15/.01)**.5)-7.5)<1e-9
assert abs(1e-12/10**-9.75-5.6e-3)<1e-4 and abs((.77-.36)/.059-6.95)<.02
# redox
assert abs(.059/2*np.log10(.01/.1)+1.10-1.07)<.001 and abs(-2*F*1.10/1000+212)<.5
assert abs(2*.34-.16-.52)<1e-9 and abs(10**(.36/.059)-1.26e6)<2e4
assert abs(20*.1/(5*.02)-20)<1e-9 and abs((5*1.51+.77)/6-1.387)<1e-3 and abs(1.51-.0944*7-.85)<.01
assert abs(.77+.059*(4-21)+.23)<.005 and abs(1.23-.059*7-.817)<.005 and abs(.059*3-.177)<1e-9
# électrochimie
assert abs(np.log(10)*R*T/(.5*F)-.118)<.001 and abs(.1183*2-.237)<.001 and abs(.1183*8-.946)<.001
il=4*F*2e-9*.26/100e-6; assert abs(il-2.007)<.01
rate=il/1e4*55.85/(2*F); assert abs(rate*3.156e7/7.87*10-2.33)<.02
x=brentq(lambda x:(-0.60+0.06*(x+6))-(-0.177-0.12*(x+9)),-10,0); assert abs(10**x-2.24e-6)<2e-8 and abs(-.6+.06*(x+6)+.579)<1e-3
assert abs(2.2e-6*55.85/(2*F)*3.156e7/7.87*10-.026)<.002
assert abs(1*20*3.156e7*65.4/(2*F)/1000-214)<1
# cinétique
assert abs(np.log(2)/20-.0347)<1e-4 and abs(R*np.log(2)/(1/300-1/310)/1000-53.6)<.1
assert abs(np.log(5)/.08-20.1)<.05 and abs(5**-.25-.669)<1e-3
S=np.array([.5,1,2,5,10.]);assert np.allclose(100*S/(2+S),[20,33.33,50,71.43,83.33],atol=.01)
# binaires
assert abs(.5*12.7+.5*3.8-8.25)<1e-9 and abs(.5*12.7/8.25-.770)<1e-3
assert abs(np.log(99**2)/np.log(3.3)-7.7)<.05
assert abs(101.325*np.exp(-40700/R*(1/363.15-1/373.15))-70.6)<.1
w=lambda x:x*78/(x*78+(1-x)*92); assert abs((w(.4)-w(.3))/(w(.6)-w(.3))-.3225)<1e-3
# solide
assert abs(-411-107-122-496+349+787)<1e-9
e=1.602176634e-19;eps=8.8541878128e-12
assert abs(-NA*1.7476*e**2/(4*np.pi*eps*282e-12)*(1-1/8)/1000+753.4)<.5
assert abs(4*58.44/(NA*(5.64e-8)**3)-2.16)<.01 and abs(4*4/3*np.pi*(102**3+181**3)/564**3-.653)<.001
assert abs(np.sqrt(3)-1-.732)<1e-3 and abs((2.14/12.011)/(97.86/55.845)-.1017)<1e-3
# Hückel
def ev(n,ring=False):
    A=np.zeros((n,n))
    for i in range(n-1):A[i,i+1]=A[i+1,i]=1
    if ring:A[0,-1]=A[-1,0]=1
    return np.sort(np.linalg.eigvalsh(A))[::-1]
b=ev(4); assert abs(2*(b[0]+b[1])-4.472)<1e-3 and abs(2*(b[0]+b[1])-4-.472)<1e-3 and abs(b[1]-b[2]-1.236)<1e-3
bz=ev(6,True); assert abs(2*bz[0]+4*bz[1]-8)<1e-9
cb=ev(4,True); assert abs(2*cb[0]+2*cb[1]-4)<1e-9 and abs(cb[1])<1e-9 and abs(cb[2])<1e-9
# complexes
assert np.allclose([np.sqrt(n*(n+2)) for n in range(1,6)],[1.73,2.83,3.87,4.90,5.92],atol=.01)
assert abs(6.62607015e-34*299792458/500e-9*NA/1000-239.3)<.2
# organique / stéréo
assert abs(R*T*np.log(7.5)/1000-5.0)<.02 and abs(R*T*np.log(57)/1000-10.0)<.05 and abs(R*T*np.log(99)/1000-11.4)<.02
assert abs(np.exp(5000/(R*195))-22)<1 and abs(R*T*np.log(199)/1000-13.1)<.05 and abs(np.exp(7300/(R*T))-19)<.1
# spectro, dosage
assert abs(7.1/60-.118)<1e-3 and abs(7.1/400-.0178)<1e-3 and abs(.45/11100-4.05e-5)<1e-7 and abs((2*8+2-8)/2-5)<1e-9
ur=np.sqrt((.02/np.sqrt(3)/10)**2+(.03/np.sqrt(3)/12)**2+(1e-4/.1)**2); assert abs(ur-.0021)<1e-4 and abs(.12*ur-2.5e-4)<1e-5
x=np.array([12.02,11.98,12.00,12.03,11.97]); s=x.std(ddof=1); assert abs(s-.0255)<1e-4 and abs(2.776*s/np.sqrt(5)-.0317)<1e-3
uc=np.sqrt((s/np.sqrt(5))**2+(.03/np.sqrt(3))**2); assert abs(uc-.0208)<5e-4 and abs(abs(12-12.05)/np.sqrt(uc**2+.02**2)-1.73)<.03
c=np.array([0,2,4,6,8,10])*1e-5;A=np.array([.002,.225,.447,.668,.887,1.112]); bb,aa=np.polyfit(c,A,1); sr=np.sqrt(((A-aa-bb*c)**2).sum()/4)
c0=(.45-aa)/bb; u0=sr/bb*np.sqrt(1+1/6+(c0-c.mean())**2/((c-c.mean())**2).sum())
assert abs(bb-11081)<5 and abs(aa-.00276)<2e-4 and abs(sr-1.45e-3)<2e-5 and abs(c0-4.04e-5)<1e-7 and abs(u0/c0-.0035)<2e-4 and abs(3*sr/bb-3.9e-7)<1e-8
assert abs(-(349.8-50.1)+299.7)<1e-9 and abs(50.1+198.6-248.7)<1e-9
# synthèse verte
assert abs(180.16/(138.12+102.09)-.75)<1e-3 and abs(.9**10-.35)<.005 and abs(.9**4-.656)<1e-3
# atomistique
assert abs(8*.85+2-8.8)<1e-9 and abs(6*.35+8*.85+2-10.9)<1e-9 and abs(8*.85+10-16.8)<1e-9
assert abs(1239.84/(13.6*4*.75)-30.4)<.05 and abs(13.6*9-122.4)<1e-9 and abs(1239.84/(13.6*(.25-1/9))-656)<1
mu=1.602e-19*127.4e-12/3.336e-30; assert abs(mu-6.12)<.02 and abs(1.08/mu-.176)<.001
assert abs(1239.84/2.4-517)<1
# calorimétrie
assert abs(R*np.log(2)-5.76)<.01 and abs(293*10**.4-736)<1 and abs(10**1.4-25.1)<.05 and abs(2.5*R*(736-293)/1000-9.2)<.05
assert abs(1-10**-.4-.60)<.005 and abs(313/40-7.8)<.05
m=np.log(317.15/353.15); assert abs(4.18*(200*m+300*np.log(317.15/293.15))-8.8)<.1
assert abs(4420/15.8-279.7)<.05 and abs((330*4.18*25-50*334)/(330*4.18+50*4.18)-11.2)<.05
assert abs(2.257e6/(373.15*1.673)-3615)<5 and abs(334e3/(273.15*-9.1e-5)/1e6+13.4)<.05
assert abs(2*R*np.log(2)-11.5)<.05 and abs(1000*(1/300-1/400)-.833)<1e-3
print("chimie : toutes les vérifications passent")
