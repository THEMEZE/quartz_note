"""Exemples chiffrés de la chaîne Analyse -> Analyse fonctionnelle."""
import numpy as np

# point fixe de Banach : x = cos x
x = 1.0
for _ in range(100):
    x = np.cos(x)
assert abs(x - np.cos(x)) < 1e-12

# Gronwall : écart entre deux solutions de y' = sin y (L = 1)
def rk4(y, T=3.0, n=3000):
    h = T/n
    for _ in range(n):
        a = np.sin(y); b = np.sin(y + h*a/2); c = np.sin(y + h*b/2); d = np.sin(y + h*c)
        y += h*(a + 2*b + 2*c + d)/6
    return y
assert abs(rk4(0.5) - rk4(0.51)) <= 0.01*np.exp(3.0)

# série de Neumann
rng = np.random.default_rng(2)
A = rng.normal(size=(5, 5)); lam = 1.5*np.linalg.norm(A, 2)
S = -sum(np.linalg.matrix_power(A/lam, n) for n in range(120))/lam
assert np.allclose(S @ (A - lam*np.eye(5)), np.eye(5))

# multiplication par x : quasi-vecteurs propres
x = np.linspace(0, 1, 200001)
for eps in (0.1, 0.01):
    f = (abs(x - 0.3) < eps).astype(float)
    assert np.linalg.norm((x - 0.3)*f)/np.linalg.norm(f) <= eps
print("point fixe, Gronwall, Neumann, spectre continu : OK")
