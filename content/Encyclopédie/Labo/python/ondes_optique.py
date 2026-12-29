"""Vérifie la chaîne Oscillateurs -> Optique ondulatoire."""
import numpy as np

# résonance en amplitude
w0, Q = 2.0, 3.0
w = np.linspace(0.5, 4, 2000001)
X = 1/np.sqrt((w0**2 - w**2)**2 + (w0*w/Q)**2)
assert abs(w[X.argmax()] - w0*np.sqrt(1 - 1/(2*Q**2))) < 1e-5

# chaîne périodique : valeurs propres contre 2 sqrt(k/m) |sin(qa/2)|
N = 50
K = 2*np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
th = 2*np.pi*np.arange(N)/N
assert np.allclose(np.linalg.eigvalsh(K), np.sort(4*np.sin(th/2)**2))

# jonction : bilan d'énergie
Z1, Z2 = 1.3, 4.1
r, t = (Z1 - Z2)/(Z1 + Z2), 2*Z1/(Z1 + Z2)
assert np.isclose(r**2 + Z2/Z1*t**2, 1)

# lentille : B = 0 quand 1/p + 1/p' = 1/f
f, p = 0.2, 0.5
q = 1/(1/f - 1/p)
T = lambda d: np.array([[1, d], [0, 1]])
M = T(q) @ np.array([[1, 0], [-1/f, 1]]) @ T(p)
assert abs(M[0, 1]) < 1e-12 and np.isclose(M[0, 0], -q/p)

# réseau : somme des phaseurs contre la formule
phi, n = np.linspace(0.01, 6, 700), 12
S = np.abs(np.exp(1j*np.outer(phi, np.arange(n))).sum(1))**2
assert np.allclose(S, np.sin(n*phi/2)**2/np.sin(phi/2)**2)

# fente : intégrale numérique contre le sinus cardinal
a, nu = 2.0, 0.8
x = (np.arange(200000) + 0.5)*a/200000 - a/2
assert np.isclose(np.exp(-2j*np.pi*nu*x).sum()*a/200000, a*np.sinc(nu*a))
print("résonance, chaîne, jonction, lentille, réseau, fente : OK")
