"""Vérifie la chaîne Variation -> IA, dont un PINN entraîné."""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(0)

# descente : bornes convexe et fortement convexe
lam = np.linspace(1, 100, 20); x0 = rng.standard_normal(20); x = x0.copy()
for k in range(1, 401):
    x -= lam*x/100
    assert x @ x <= (1-1/100)**k * (x0 @ x0) + 1e-12
    assert 0.5*lam @ x**2 <= 100*(x0 @ x0)/(2*k) + 1e-12

# interpolation ReLU
f = lambda t: np.sin(5*t) + t*t
n = 50; xk = np.linspace(0, 1, n+1); s = np.diff(f(xk))*n
t = np.linspace(0, 1, 2001)
g = f(0) + s[0]*np.maximum(t, 0) + sum((s[k]-s[k-1])*np.maximum(t-xk[k], 0) for k in range(1, n))
assert np.allclose(g, np.interp(t, xk, f(xk))) and np.max(np.abs(g-f(t))) < 0.01

# PINN : -u'' = pi^2 sin(pi x), u(0)=u(1)=0
X = np.linspace(0, 1, 60)
def u(p, x):
    a, w, b = p.reshape(3, -1)
    h = np.tanh(np.outer(x, w) + b)
    return h @ a, (-2*h*(1-h*h)*w*w) @ a
def res(p):
    r = -u(p, X)[1] - np.pi**2*np.sin(np.pi*X)
    return np.concatenate([r/np.sqrt(len(X)), 10*u(p, np.array([0., 1.]))[0]])
best = min((least_squares(res, rng.standard_normal(24)*2, max_nfev=3000) for _ in range(5)), key=lambda s: s.cost)
err = np.max(np.abs(u(best.x, t)[0] - np.sin(np.pi*t)))
print("erreur max du PINN :", err)
assert err < 1e-3
