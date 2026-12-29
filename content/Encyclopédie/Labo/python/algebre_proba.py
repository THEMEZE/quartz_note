"""Vérifie la chaîne Algèbre linéaire -> Monte-Carlo."""
import numpy as np

rng = np.random.default_rng(3)

# SVD reconstruite à partir de A†A
A = rng.normal(size=(5, 3))
val, V = np.linalg.eigh(A.T @ A)
s = np.sqrt(val); U = A @ V / s
assert np.allclose(U.T @ U, np.eye(3)) and np.allclose(U @ np.diag(s) @ V.T, A)

# det exp A = exp tr A (série tronquée)
M = rng.normal(size=(4, 4))/2
E, T = np.eye(4), np.eye(4)
for k in range(1, 60):
    T = T @ M/k
    E = E + T
assert np.isclose(np.linalg.det(E), np.exp(np.trace(M)))

# Bayes
assert abs(0.0099/(0.0099 + 0.05*0.99) - 1/6) < 1e-12

# Metropolis : la matrice de transition exacte laisse pi invariante
e = rng.normal(size=6); pi = np.exp(-e); pi /= pi.sum()
P = np.zeros((6, 6))
for x in range(6):
    for y in ((x - 1) % 6, (x + 1) % 6):
        P[x, y] = 0.5*min(1, pi[y]/pi[x])
    P[x, x] = 1 - P[x].sum()
assert np.allclose(pi @ P, pi)
assert np.allclose(np.linalg.matrix_power(P, 2000)[0], pi)
print("SVD, det exp, Bayes, Metropolis : OK")
