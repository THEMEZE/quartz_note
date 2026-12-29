"""Vérifie les formules de la chaîne de Fourier."""
import numpy as np
from scipy.integrate import quad
from scipy.special import sici

assert abs(2/np.pi*sici(np.pi)[0] - 1.17898) < 1e-5          # Gibbs
a = 1.7
for xi in (0, .3, 1.2):                                       # e^{-a|x|}
    v = 2*quad(lambda x: np.exp(-a*x)*np.cos(2*np.pi*x*xi), 0, 60, limit=500)[0]
    assert np.isclose(v, 2*a/(a*a + 4*np.pi**2*xi**2))
s, x = 0.6, 0.23                                              # Poisson
n = np.arange(-40, 41)
left = np.exp(-np.pi*(x+n)**2/s**2).sum()
right = (s*np.exp(-np.pi*s*s*n**2)*np.exp(2j*np.pi*n*x)).sum()
assert np.isclose(left, right.real)
# chaleur : noyau contre schéma explicite
D, t0, t1 = 1.0, 0.05, 0.15
g = np.linspace(-8, 8, 801); dx = g[1]-g[0]
G = lambda t: np.exp(-g**2/(4*D*t))/np.sqrt(4*np.pi*D*t)
u = G(t0); K = int(np.ceil((t1-t0)/(0.4*dx*dx/D))); r = D*(t1-t0)/K/dx**2
for _ in range(K):
    u[1:-1] += r*(u[2:] - 2*u[1:-1] + u[:-2])
assert np.max(np.abs(u - G(t1))) < 2e-4                 # erreur en O(dx^2) : 1.1e-4 ici
print("Toutes les vérifications passent.")
