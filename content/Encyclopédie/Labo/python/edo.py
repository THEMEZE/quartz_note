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
