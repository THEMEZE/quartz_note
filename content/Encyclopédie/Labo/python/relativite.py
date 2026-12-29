"""Vérifie la chaîne Relativité restreinte -> Équations d'Einstein."""
import numpy as np
import sympy as sp


def courbure(g, x):
    n, gi = len(x), g.inv()
    G = [[[sp.simplify(sum(gi[l, s]*(sp.diff(g[s, v], x[u]) + sp.diff(g[s, u], x[v])
           - sp.diff(g[u, v], x[s])) for s in range(n))/2) for v in range(n)]
          for u in range(n)] for l in range(n)]

    def R(r, s, m, v):
        return (sp.diff(G[r][v][s], x[m]) - sp.diff(G[r][m][s], x[v])
                + sum(G[r][m][l]*G[l][v][s] - G[r][v][l]*G[l][m][s] for l in range(n)))
    Riem = {(r, s, m, v): sp.simplify(R(r, s, m, v)) for r in range(n)
            for s in range(n) for m in range(n) for v in range(n)}
    Ric = sp.Matrix(n, n, lambda s, v: sp.simplify(sum(Riem[r, s, r, v] for r in range(n))))
    return Riem, Ric


t, r, th, ph, rs, x, y, z = sp.symbols("t r theta phi r_s x y z", positive=True)
f = 1 - rs/r
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
Riem, Ric = courbure(g, [t, r, th, ph])
assert Ric == sp.zeros(4)
gi = g.inv()  # métrique diagonale
K = sum((g[a, a]*Riem[a, b, c, d])**2*gi[a, a]*gi[b, b]*gi[c, c]*gi[d, d]
        for a, b, c, d in Riem)
assert sp.simplify(K - 12*rs**2/r**6) == 0
print("Schwarzschild : Ricci = 0, Kretschmann = 12 r_s^2/r^6")

a = sp.Function("a")(t)  # unités c = 1
_, Ric = courbure(sp.diag(-1, a**2, a**2, a**2), [t, x, y, z])
Rs = -Ric[0, 0] + 3*Ric[1, 1]/a**2
assert sp.simplify(Ric[0, 0] + Rs/2 - 3*(a.diff(t)/a)**2) == 0
print("FLRW plat : G_00 = 3 H^2")


def periastre(eps, e=0.2, h=1e-3):
    """u'' + u = 1 + eps u^2 (p = 1) : angle entre deux périastres (RK4)."""
    F = lambda s: np.array([s[1], 1 - s[0] + eps*s[0]**2])
    s, phi = np.array([1 + e, 0.0]), 0.0
    while True:
        k1 = F(s); k2 = F(s + h/2*k1); k3 = F(s + h/2*k2); k4 = F(s + h*k3)
        new = s + h/6*(k1 + 2*k2 + 2*k3 + k4)
        if phi > 4 and s[1] > 0 >= new[1]:
            return phi + h*s[1]/(s[1] - new[1])
        s, phi = new, phi + h


eps = 1e-3  # eps = 3GM/(c^2 p), avance attendue : 2 pi eps au premier ordre
avance = periastre(eps) - 2*np.pi
assert abs(avance/(2*np.pi*eps) - 1) < 0.01

GM, c = 1.32712440e20, 2.99792458e8
a_m, e, T_j = 5.7909e10, 0.205630, 87.969
merc = 6*np.pi*GM/(c**2*a_m*(1 - e**2))*36525/T_j*180/np.pi*3600
defl = 4*GM/(c**2*6.957e8)*180/np.pi*3600
print(f"Mercure : {merc:.2f} ''/siècle ; déflexion solaire : {defl:.3f} ''")
assert abs(merc - 42.98) < 0.05 and abs(defl - 1.751) < 0.002
