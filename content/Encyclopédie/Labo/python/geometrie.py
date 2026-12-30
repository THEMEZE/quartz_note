"""Vérifie les fiches de géométrie différentielle."""
import sympy as sp

r, th, ph, x, y, t = sp.symbols("r theta phi x y t", positive=True)

# laplacien : la formule générale redonne les sphériques
q = [r, th, ph]
g = sp.diag(1, r**2, r**2*sp.sin(th)**2)
f = sp.Function("f")(*q)
rg = r**2*sp.sin(th)
gen = sum(sp.diff(rg*g.inv()[i, i]*f.diff(q[i]), q[i]) for i in range(3))/rg
sph = (sp.diff(r**2*f.diff(r), r)/r**2 + sp.diff(sp.sin(th)*f.diff(th), th)/(r**2*sp.sin(th))
       + f.diff(ph, 2)/(r**2*sp.sin(th)**2))
assert sp.simplify(gen - sph) == 0

# forme angulaire : fermée, intégrale 2 pi
P, Q = -y/(x**2 + y**2), x/(x**2 + y**2)
assert sp.simplify(Q.diff(x) - P.diff(y)) == 0
s = {x: sp.cos(t), y: sp.sin(t)}
assert sp.integrate(sp.simplify(P.subs(s)*(-sp.sin(t)) + Q.subs(s)*sp.cos(t)), (t, 0, 2*sp.pi)) == 2*sp.pi

# lemme de Poincaré : primitive d'une 1-forme fermée polynomiale
w = [2*x*y + 3*x**2, x**2 + 4*y**3]
assert w[0].diff(y) == w[1].diff(x)
prim = sp.integrate((w[0].subs({x: t*x, y: t*y}, simultaneous=True)*x
                     + w[1].subs({x: t*x, y: t*y}, simultaneous=True)*y), (t, 0, 1))
assert sp.simplify(prim.diff(x) - w[0]) == 0 and sp.simplify(prim.diff(y) - w[1]) == 0

# Jacobi pour le crochet de Lie
def br(X, Y):
    return [sum(X[j]*Y[i].diff(v) - Y[j]*X[i].diff(v) for j, v in enumerate((x, y)))
            for i in range(2)]
A, B, C = [x*y, sp.sin(x)], [y**2, x], [sp.exp(y), x*y]
J = [a + b + c for a, b, c in zip(br(A, br(B, C)), br(B, br(C, A)), br(C, br(A, B)))]
assert all(sp.simplify(c) == 0 for c in J)
print("laplacien, forme angulaire, Poincaré, Jacobi : OK")
