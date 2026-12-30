"""Vérifie les calculs des fiches champs et haute énergie."""
from fractions import Fraction as F
from itertools import product
from math import comb
import numpy as np

# Clifford en représentation de Dirac
s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
Z = np.zeros((2, 2))
g = [np.block([[np.eye(2), Z], [Z, -np.eye(2)]])] + [np.block([[Z, k], [-k, Z]]) for k in s]
eta = np.diag([1, -1, -1, -1])
for m, n in product(range(4), repeat=2):
    assert np.allclose(g[m] @ g[n] + g[n] @ g[m], 2*eta[m, n]*np.eye(4))

# anomalies d'une génération : (multiplicité, Y, chiralité)
gen = [(6, F(1, 6), 1), (2, F(-1, 2), 1), (3, F(2, 3), -1), (3, F(-1, 3), -1), (1, F(-1), -1)]
assert sum(c*m*y for m, y, c in gen) == 0 and sum(c*m*y**3 for m, y, c in gen) == 0

# décimation d'Ising
for K in (0.1, 0.7, 2.0):
    Kp = np.log(np.cosh(2*K))/2
    C = 2*np.exp(Kp)
    for s1, s2 in product((-1, 1), repeat=2):
        assert np.isclose(2*np.cosh(K*(s1 + s2)), C*np.exp(Kp*s1*s2))
    assert Kp < K

# fermions (Jordan-Wigner, 3 modes)
a, sz, I = np.array([[0, 1], [0, 0]]), np.diag([1, -1]), np.eye(2)
c = [np.kron(np.kron(a, I), I), np.kron(np.kron(sz, a), I), np.kron(np.kron(sz, sz), a)]
for i, j in product(range(3), repeat=2):
    assert np.allclose(c[i] @ c[j].T + c[j].T @ c[i], (i == j)*np.eye(8))
    assert np.allclose(c[i] @ c[j] + c[j] @ c[i], 0)

# supersymétrie : A†A et AA† ont le même spectre non nul
A = np.random.default_rng(5).normal(size=(4, 6))
e1, e2 = np.linalg.eigvalsh(A.T @ A), np.linalg.eigvalsh(A @ A.T)
assert np.allclose(e1[2:], e2) and np.allclose(e1[:2], 0)

# oscillateur : intégrale de chemin euclidienne discrétisée (hbar = m = w = 1)
beta, N = 2.0, 2000
h = beta/N
M = (2/h + h)*np.eye(N) - (np.roll(np.eye(N), 1, 0) + np.roll(np.eye(N), -1, 0))/h
Zd = np.exp(-0.5*(np.linalg.slogdet(M)[1] + N*np.log(h)))
assert abs(Zd*2*np.sinh(beta/2) - 1) < 1e-4

# supergravité 11D et trou noir solaire
assert 9*10//2 - 1 + comb(9, 3) == 16*9 - 16 == 128
G, c0, hb, kB, Ms = 6.674e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.989e30
T = hb*c0**3/(8*np.pi*G*Ms*kB)
S = c0**3*4*np.pi*(2*G*Ms/c0**2)**2/(4*G*hb)
assert 6.0e-8 < T < 6.3e-8 and 1e77 < S < 1.1e77
print(f"Clifford, anomalies, Ising, fermions, SUSY, Z, trou noir (T = {T:.2e} K) : OK")
