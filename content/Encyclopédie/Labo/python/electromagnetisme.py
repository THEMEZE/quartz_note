"""Vérifie la chaîne Électrostatique -> Électrodynamique relativiste."""
import numpy as np

mu0, c = 4e-7*np.pi, 299792458.0

# Biot-Savart numérique d'une spire contre la formule sur l'axe
I, R, z, n = 2.0, 0.3, 0.5, 2000
th = 2*np.pi*np.arange(n)/n
pos = R*np.stack([np.cos(th), np.sin(th), 0*th], 1)
dl = R*np.stack([-np.sin(th), np.cos(th), 0*th], 1)*2*np.pi/n
d = np.array([0, 0, z]) - pos
B = mu0*I/(4*np.pi)*np.sum(np.cross(dl, d)/np.linalg.norm(d, axis=1)[:, None]**3, 0)
assert np.allclose(B, [0, 0, mu0*I*R**2/(2*(R**2 + z**2)**1.5)], atol=1e-12)

# boost du tenseur de Faraday contre les formules de transformation
rng = np.random.default_rng(1)
E, Bf = rng.normal(size=3)*c, rng.normal(size=3)
beta = 0.6; g = 1/np.sqrt(1 - beta**2); v = beta*c


def faraday_haut(E, B):
    Ex, Ey, Ez = E/c; Bx, By, Bz = B
    return np.array([[0, Ex, Ey, Ez], [-Ex, 0, Bz, -By],
                     [-Ey, -Bz, 0, Bx], [-Ez, By, -Bx, 0]])


L = np.array([[g, -g*beta, 0, 0], [-g*beta, g, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
E2 = np.array([E[0], g*(E[1] - v*Bf[2]), g*(E[2] + v*Bf[1])])
B2 = np.array([Bf[0], g*(Bf[1] + v*E[2]/c**2), g*(Bf[2] - v*E[1]/c**2)])
assert np.allclose(L @ faraday_haut(E, Bf) @ L.T, faraday_haut(E2, B2))
assert np.isclose(E@E - c**2*Bf@Bf, E2@E2 - c**2*B2@B2)
assert np.isclose(E@Bf, E2@B2)
print("spire, boost et invariants : OK")
