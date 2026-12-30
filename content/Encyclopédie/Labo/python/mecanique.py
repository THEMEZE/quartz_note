"""Vérifie les fiches de mécanique classique."""
import numpy as np


def rk4(F, y, h, n):
    out = [y]
    for _ in range(n):
        a = F(y); b = F(y + h*a/2); c = F(y + h*b/2); d = F(y + h*c)
        y = y + h*(a + 2*b + 2*c + d)/6
        out.append(y)
    return np.array(out)


# Kepler (mu = k = 1) : conique et retour après une période
r0, v0 = 1.0, 1.2
F = lambda y: np.concatenate([y[2:], -y[:2]/np.linalg.norm(y[:2])**3])
E, L = v0**2/2 - 1/r0, r0*v0
p, e, a = L**2, np.sqrt(1 + 2*E*L**2), -1/(2*E)
T = 2*np.pi*a**1.5
y = rk4(F, np.array([r0, 0, 0, v0]), T/20000, 20000)
r = np.hypot(y[:, 0], y[:, 1]); th = np.arctan2(y[:, 1], y[:, 0])
assert np.allclose(r, p/(1 + e*np.cos(th)), rtol=1e-8)
assert np.allclose(y[-1], y[0], atol=1e-8)

# axe intermédiaire instable, les deux autres stables
I = np.array([1.0, 2.0, 3.0])
G = lambda w: np.array([(I[1]-I[2])*w[1]*w[2]/I[0], (I[2]-I[0])*w[2]*w[0]/I[1],
                        (I[0]-I[1])*w[0]*w[1]/I[2]])
for axe in range(3):
    w0 = np.full(3, 1e-4); w0[axe] = 1
    w = rk4(G, w0, 0.01, 6000)
    ecart = np.abs(np.delete(w, axe, 1)).max()
    assert (ecart > 0.5) if axe == 1 else (ecart < 1e-2)

# chute libre : déviation vers l'est
om, g, lat, h = 7.292e-5, 9.81, np.radians(48), 100
t = np.sqrt(2*h/g)
est = om*g*t**3*np.cos(lat)/3
assert 0.014 < est < 0.016
foucault = 23.934/np.sin(np.radians(48.85))
assert 31 < foucault < 32.5
print(f"Kepler, axe intermédiaire, déviation {100*est:.2f} cm, Foucault {foucault:.1f} h : OK")
