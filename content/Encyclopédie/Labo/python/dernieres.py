"""Contrôles numériques du dernier lot de fiches."""
import numpy as np
from math import factorial

# spin j : matrices construites par l'échelle
for j in (0.5, 1, 1.5, 3):
    m = np.arange(j, -j - 1, -1)
    Jp = np.diag(np.sqrt(j*(j+1) - m[1:]*(m[1:]+1)), 1)
    Jx, Jy, Jz = (Jp + Jp.T)/2, (Jp - Jp.T)/2j, np.diag(m)
    assert np.allclose(Jx@Jy - Jy@Jx, 1j*Jz)
    assert np.allclose(Jx@Jx + Jy@Jy + Jz@Jz, j*(j+1)*np.eye(len(m)))

# soliton NLS : résidu par différences finies
t, h = np.linspace(-5, 5, 101), 1e-4
A = lambda z, t: np.exp(0.5j*z)/np.cosh(t)
res = (1j*(A(h, t) - A(-h, t))/(2*h) + 0.5*(A(0, t+h) - 2*A(0, t) + A(0, t-h))/h**2
       + abs(A(0, t))**2*A(0, t))
assert np.abs(res).max() < 1e-6

# g2 : cohérent, thermique, Fock
n = np.arange(60)
g2 = lambda p: (p*n*(n-1)).sum()/(p*n).sum()**2
poisson = np.array([np.exp(-3)*3.0**k/factorial(int(k)) for k in n])
therm = 0.5**(n + 1.0)
assert np.isclose(g2(poisson), 1) and np.isclose(g2(therm), 2)
assert np.isclose(g2((n == 4)*1.0), 0.75)

# seuil antiproton et maximum de Wien du Soleil
assert abs(6*0.938272 - 5.63) < 0.01 and abs(2.898e-3/5800*1e9 - 500) < 1
print("spin, soliton, g2, seuil, Wien : OK")
