"""Vérifie les fiches de chimie."""
import numpy as np

# C2v : réduction de chi_3N de l'eau
table = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
assert np.array_equal(table @ [9, -1, 1, 3]/4, [3, 1, 2, 3])

# A -> B -> C : formule contre RK4
k1, k2, h = 1.0, 3.0, 1e-4
F = lambda y: np.array([-k1*y[0], k1*y[0] - k2*y[1]])
y, tm = np.array([1.0, 0.0]), np.log(k2/k1)/(k2 - k1)
n = int(round(tm/h)); h = tm/n
for _ in range(n):
    a = F(y); b = F(y + h*a/2); c = F(y + h*b/2); d = F(y + h*c)
    y = y + h*(a + 2*b + 2*c + d)/6
assert np.isclose(y[1], k1/(k2 - k1)*(np.exp(-k1*tm) - np.exp(-k2*tm)))
assert np.isclose(k1*y[0], k2*y[1])  # maximum de b

# CO : constante de force
u = 1.66053907e-27
mu = 12*15.994915/(12 + 15.994915)*u
k = mu*(2*np.pi*2.99792458e10*2170)**2
assert 1850 < k < 1950
print("CO : k =", round(k), "N/m")

# Hückel : cycle et chaîne
for N in (4, 6, 9):
    Ac = np.roll(np.eye(N), 1, 0) + np.roll(np.eye(N), -1, 0)
    assert np.allclose(np.linalg.eigvalsh(Ac), np.sort(2*np.cos(2*np.pi*np.arange(N)/N)))
    Ao = np.eye(N, k=1) + np.eye(N, k=-1)
    assert np.allclose(np.linalg.eigvalsh(Ao), np.sort(2*np.cos(np.arange(1, N+1)*np.pi/(N+1))))
print("Toutes les vérifications passent.")
