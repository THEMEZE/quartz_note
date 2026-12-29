"""Vérifie les fiches schémas numériques, FFT et softmax."""
import numpy as np

# Euler : borne d'erreur sur y' = y (L = 1, M = e sur [0, 1])
h = 0.01
assert abs((1 + h)**100 - np.e) <= h*np.e/2*(np.e - 1)

# Verlet : invariant modifié exactement conservé
w, h, q, v = 2.0, 0.3, 1.0, 0.4
I = lambda q, v: v*v + w*w*(1 - (h*w)**2/4)*q*q
I0 = I(q, v)
for _ in range(10000):
    vm = v - h/2*w*w*q
    q += h*vm
    v = vm - h/2*w*w*q
assert np.isclose(I(q, v), I0)

# FFT : convolution circulaire et Parseval
rng = np.random.default_rng(4)
x, y = rng.normal(size=16), rng.normal(size=16)
z = [sum(x[m]*y[(n - m) % 16] for m in range(16)) for n in range(16)]
assert np.allclose(np.fft.fft(z), np.fft.fft(x)*np.fft.fft(y))
assert np.isclose(np.sum(x*x), np.sum(np.abs(np.fft.fft(x))**2)/16)

# entropie croisée : gradient p - y (différences finies)
z, t = rng.normal(size=5), np.eye(5)[2]
L = lambda z: np.log(np.exp(z).sum()) - t @ z
p = np.exp(z)/np.exp(z).sum()
g = [(L(z + 1e-6*e) - L(z - 1e-6*e))/2e-6 for e in np.eye(5)]
assert np.allclose(g, p - t, atol=1e-8)
assert np.linalg.eigvalsh(np.diag(p) - np.outer(p, p)).min() > -1e-12
print("Euler, Verlet, FFT, softmax : OK")
