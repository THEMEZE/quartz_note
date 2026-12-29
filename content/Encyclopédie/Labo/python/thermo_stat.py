"""Vérifie la chaîne Thermodynamique -> Transitions de phase."""
import itertools
import numpy as np

h, kB, NA = 6.62607015e-34, 1.380649e-23, 6.02214076e23
T, P, m = 298.15, 1e5, 39.948e-3/NA
lam = h/np.sqrt(2*np.pi*m*kB*T)
S = NA*kB*(np.log(kB*T/P/lam**3) + 2.5)
print("Sackur-Tetrode, argon :", round(S, 2), "J/K/mol")
assert abs(S - 154.8) < 0.1

# Ising 1D : matrice de transfert contre énumération
J, H, b, N = 1.0, 0.3, 0.7, 10
Z = sum(np.exp(b*(J*np.dot(s, np.roll(s, 1)) + H*sum(s)))
        for s in itertools.product([-1, 1], repeat=N))
root = np.sqrt(np.exp(2*b*J)*np.sinh(b*H)**2 + np.exp(-2*b*J))
l = [np.exp(b*J)*np.cosh(b*H) + k*root for k in (1, -1)]
assert np.isclose(Z, l[0]**N + l[1]**N)

# champ moyen : m^2 ~ 3(1 - T/Tc)
t = 0.999; mm = 0.5
for _ in range(100000):
    mm = np.tanh(mm/t)
assert abs(mm**2/(3*(1-t)) - 1) < 0.01
print("Onsager kTc/J =", round(2/np.log(1+np.sqrt(2)), 3))
