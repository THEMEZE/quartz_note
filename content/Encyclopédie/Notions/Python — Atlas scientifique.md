---
title: "Python — Atlas scientifique"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - notion
---

# Python — Atlas scientifique

> [!abstract] Cinq programmes testés
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)

Cinq programmes autonomes (NumPy, SciPy), avec leurs contrôles `assert`.

## rotations.py
Théorie : [[Matrice de rotation]]

```python
"""Rodrigues, orthogonalité, quaternions, non-commutativité."""
import numpy as np
from scipy.linalg import expm
from scipy.spatial.transform import Rotation

def hat(n):
    a, b, c = n
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]], float)

def rodrigues(n, t):
    n = np.asarray(n, float) / np.linalg.norm(n)
    K = hat(n)
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K

if __name__ == "__main__":
    n, t = np.array([3, 4, 10]) / np.sqrt(125), 0.7
    R = rodrigues(n, t)
    assert np.allclose(R.T @ R, np.eye(3)) and np.isclose(np.linalg.det(R), 1)
    assert np.allclose(R, expm(t * hat(n)))
    assert np.allclose(R, Rotation.from_rotvec(t * n).as_matrix())
    assert np.isclose(np.trace(R), 1 + 2 * np.cos(t))
    A, B = rodrigues([1, 0, 0], np.pi / 2), rodrigues([0, 0, 1], np.pi / 2)
    print("R_x R_z = R_z R_x ?", np.allclose(A @ B, B @ A))
    print("OK")
```

## edo.py
Théorie : [[Schémas numériques pour les EDO]]

```python
"""Ordre de convergence mesuré : Euler, Verlet, RK4 sur q'' = -q."""
import numpy as np

def euler(q, p, h): return q + h * p, p - h * q
def verlet(q, p, h):
    m = p - h / 2 * q
    Q = q + h * m
    return Q, m - h / 2 * Q
def rk4(q, p, h):
    f = lambda y: np.array([y[1], -y[0]])
    y = np.array([q, p]); k1 = f(y); k2 = f(y + h/2*k1); k3 = f(y + h/2*k2); k4 = f(y + h*k3)
    return tuple(y + h/6*(k1 + 2*k2 + 2*k3 + k4))

def erreur(schema, n, T=2.0):
    q, p, h = 1.0, 0.0, T / n
    for _ in range(n):
        q, p = schema(q, p, h)
    return np.hypot(q - np.cos(T), p + np.sin(T))

if __name__ == "__main__":
    for s, ordre in [(euler, 1), (verlet, 2), (rk4, 4)]:
        mesure = np.log2(erreur(s, 200) / erreur(s, 400))
        print(f"{s.__name__:7s} ordre mesuré {mesure:.3f}")
        assert abs(mesure - ordre) < 0.1
```

## fourier_fft.py
Théorie : [[Transformée de Fourier discrète et FFT]]

```python
"""FFT récursive de Cooley-Tukey (N puissance de 2), comparée à NumPy."""
import numpy as np

def fft(x):
    N = len(x)
    if N == 1:
        return np.asarray(x, complex)
    E, O = fft(x[0::2]), fft(x[1::2])
    wO = np.exp(-2j * np.pi * np.arange(N // 2) / N) * O
    return np.concatenate([E + wO, E - wO])

if __name__ == "__main__":
    t = np.arange(1024) / 1024
    x = np.sin(2*np.pi*50*t) + 0.5*np.sin(2*np.pi*120*t)
    X = fft(x)
    assert np.allclose(X, np.fft.fft(x))
    print("pics (Hz):", np.sort(np.argsort(np.abs(X[:512]))[-2:]))
```

## huckel_cinetique.py
Théorie : [[Orbitales moléculaires (Hückel)]] · [[Cinétique chimique]]

```python
"""Chimie : Hückel pour le benzène et cinétique A -> B -> C."""
import numpy as np
from scipy.integrate import solve_ivp

# Hückel (alpha = 0, beta = -1)
S = np.roll(np.eye(6), 1, axis=0)
E = np.linalg.eigvalsh(-(S + S.T))
assert np.allclose(E, [-2, -1, -1, 1, 1, 2])
print("niveaux (en |beta|) :", np.round(E, 3))

# Cinétique
k1, k2 = 1.0, 3.0
sol = solve_ivp(lambda t, y: [-k1*y[0], k1*y[0] - k2*y[1], k2*y[1]],
                (0, 5), [1, 0, 0], rtol=1e-10, atol=1e-12, dense_output=True)
tmax = np.log(k2/k1) / (k2 - k1)
b = k1/(k2-k1) * (np.exp(-k1*tmax) - np.exp(-k2*tmax))
assert np.isclose(sol.sol(tmax)[1], b, rtol=1e-7)
print(f"t_max = {tmax:.4f}, b_max = {b:.4f}")
```

## retropropagation.py
Théorie : [[Rétropropagation]]

```python
"""Réseau 2-8-1 sur XOR, rétropropagation à la main, gradient vérifié."""
import numpy as np
rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float).T
y = np.array([[0, 1, 1, 0]], float)
P = [rng.standard_normal((8, 2)), np.zeros((8, 1)), rng.standard_normal((1, 8)), np.zeros((1, 1))]

def perte_grad(P):
    W1, b1, W2, b2 = P
    a1 = np.tanh(W1 @ X + b1)
    out = W2 @ a1 + b2
    L = 0.5 * np.mean((out - y) ** 2)
    d2 = (out - y) / X.shape[1]
    d1 = (W2.T @ d2) * (1 - a1**2)
    return L, [d1 @ X.T, d1.sum(1, keepdims=True), d2 @ a1.T, d2.sum(1, keepdims=True)]

# contrôle par différences finies
_, G = perte_grad(P)
eps = 1e-6
P[0][0, 0] += eps; Lp = perte_grad(P)[0]
P[0][0, 0] -= 2*eps; Lm = perte_grad(P)[0]
P[0][0, 0] += eps
assert np.isclose((Lp - Lm) / (2*eps), G[0][0, 0], rtol=1e-5)

for _ in range(5000):
    L, G = perte_grad(P)
    P = [p - 0.1*g for p, g in zip(P, G)]
print("perte finale :", L)
assert L < 1e-3
```

## Pour continuer

- (fin de branche)
