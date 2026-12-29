"""Vérifie la chaîne Fondements -> Formalisme quantique."""
import numpy as np

rng = np.random.default_rng(0)

# Robertson sur des observables et états aléatoires
for _ in range(500):
    A, B = (m + m.conj().T for m in (rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
                                     for _ in range(2)))
    psi = rng.normal(size=4) + 1j*rng.normal(size=4)
    psi /= np.linalg.norm(psi)
    moy = lambda M: np.vdot(psi, M @ psi)
    ecart = lambda M: np.sqrt(moy(M @ M).real - moy(M).real**2)
    assert ecart(A)*ecart(B) >= abs(moy(A @ B - B @ A))/2 - 1e-9

# puits infini (hbar = m = L = 1) par différences finies
n = 800; h = 1/(n + 1)
H = (np.diag(np.full(n, 2.0)) - np.diag(np.ones(n-1), 1) - np.diag(np.ones(n-1), -1))/(2*h*h)
E = np.linalg.eigvalsh(H)[:4]
assert np.allclose(E, np.arange(1, 5)**2*np.pi**2/2, rtol=1e-4)

# oscillateur tronqué : H = (p^2 + x^2)/2 redonne n + 1/2
N = 60
a = np.diag(np.sqrt(np.arange(1, N)), 1)
x, p = (a + a.T)/np.sqrt(2), 1j*(a.T - a)/np.sqrt(2)
assert np.allclose(np.linalg.eigvalsh((p @ p + x @ x)/2)[:10], np.arange(10) + 0.5)

# CHSH : la borne 2 racine de 2 est atteinte
Z, X = np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])
B0, B1 = (Z + X)/np.sqrt(2), (Z - X)/np.sqrt(2)
S = np.kron(Z, B0 + B1) + np.kron(X, B0 - B1)
phi = np.array([1, 0, 0, 1])/np.sqrt(2)
assert np.isclose(phi @ S @ phi, 2*np.sqrt(2))
assert np.isclose(np.linalg.norm(S, 2), 2*np.sqrt(2))
print("Robertson, puits, oscillateur, CHSH =", round(float(phi @ S @ phi), 4), ": OK")
