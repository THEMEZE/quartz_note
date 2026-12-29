"""Vérifie les formules de la chaîne Groupe de Lie -> moment cinétique."""
import numpy as np
from scipy.linalg import expm

def spin(j):
    m = np.arange(j, -j - 1, -1)
    Jp = np.diag(np.sqrt(j*(j+1) - m[1:]*(m[1:]+1)), 1)
    return (Jp + Jp.T)/2, (Jp - Jp.T)/2j, np.diag(m)

for j in (0.5, 1, 1.5, 2):
    x, y, z = spin(j)
    assert np.allclose(x@y - y@x, 1j*z)
    assert np.allclose(x@x + y@y + z@z, j*(j+1)*np.eye(int(2*j+1)))

# revêtement SU(2) -> SO(3)
s = [2*M for M in spin(0.5)]
n, t = np.array([1, 2, 2])/3, 1.1
U = expm(-1j*t/2*sum(a*S for a, S in zip(n, s)))
R = np.array([[np.trace(a @ U @ b @ U.conj().T).real/2 for b in s] for a in s])
K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
assert np.allclose(R, np.eye(3) + np.sin(t)*K + (1-np.cos(t))*K@K)

# 1 x 1/2
a, b = spin(1), spin(0.5)
J = [np.kron(p, np.eye(2)) + np.kron(np.eye(3), q) for p, q in zip(a, b)]
J2 = sum(M@M for M in J)
e = lambda m1, up: np.kron(np.eye(3)[1-m1], np.eye(2)[0 if up else 1])
for v, j in [(np.sqrt(2/3)*e(0, True) + np.sqrt(1/3)*e(1, False), 1.5),
             (np.sqrt(2/3)*e(1, False) - np.sqrt(1/3)*e(0, True), 0.5)]:
    assert np.allclose(J2@v, j*(j+1)*v) and np.allclose(J[2]@v, 0.5*v)
print("Toutes les vérifications passent.")
