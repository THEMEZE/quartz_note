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
