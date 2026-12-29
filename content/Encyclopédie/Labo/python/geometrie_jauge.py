"""Vérifie les formules de la chaîne Connexion -> Yang-Mills."""
import numpy as np, sympy as sp

x = sp.symbols("x0:3")
def mat(seed):
    r = np.random.default_rng(seed)
    return sp.Matrix(2, 2, lambda i, j: sum(int(r.integers(-3, 4)) * m for m in (1, x[0], x[1], x[2], x[0]*x[1])))
A = [mat(s) for s in (1, 2, 3)]
F = lambda A, m, n: A[n].diff(x[m]) - A[m].diff(x[n]) + A[m]*A[n] - A[n]*A[m]
D = lambda m, X: X.diff(x[m]) + A[m]*X - X*A[m]

# Bianchi
assert sp.expand(D(0, F(A,1,2)) + D(1, F(A,2,0)) + D(2, F(A,0,1))) == sp.zeros(2)
# covariance de jauge : F' = g^-1 F g
g = sp.Matrix([[1, x[0]*x[1]], [x[2], 1 + x[0]*x[1]*x[2]]])
gi = g.inv()
B = [gi*A[m]*g + gi*g.diff(x[m]) for m in range(3)]
pt = {x[0]: sp.Rational(1,3), x[1]: sp.Rational(2,5), x[2]: sp.Rational(3,7)}
assert (F(B,0,1) - gi*F(A,0,1)*g).subs(pt).applyfunc(sp.simplify) == sp.zeros(2)
print("Bianchi et covariance : OK")

# sphère : courbure de Gauss 1 ; Hopf : c1 = -1
th = sp.symbols("theta")
assert sp.simplify(sp.diff(-sp.cos(th), th) / sp.sin(th)) == 1
AN = sp.I*(1 - sp.cos(th))/2
c1 = sp.I/(2*sp.pi) * sp.integrate(sp.diff(AN, th), (th, 0, sp.pi)) * 2*sp.pi
assert sp.simplify(c1) == -1
print("sphère et Hopf : OK")

# instanton BPST : auto-dualité et action
s = [np.array(m, complex) for m in ([[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]])]
e = [-1j*s[0], -1j*s[1], -1j*s[2], np.eye(2)]          # x = (x1,x2,x3,x4)
rho = 1.3
def Ainst(p):
    X = sum(p[m]*e[m] for m in range(4))
    out = []
    for m in range(4):
        q = X.conj().T @ e[m]
        out.append((q - q.conj().T)/2 / (p @ p + rho**2))
    return out
def Finst(p, h=1e-5):
    d = []
    for m in range(4):
        v = np.zeros(4); v[m] = h
        d.append([(a-b)/(2*h) for a, b in zip(Ainst(p+v), Ainst(p-v))])
    a = Ainst(p)
    return {(m,n): d[m][n]-d[n][m] + a[m]@a[n]-a[n]@a[m] for m in range(4) for n in range(4)}
f = Finst(np.array([.3, -.7, .5, .2]))
sign = None
for (m,n), (r_, s_) in [((0,1),(2,3)), ((0,2),(3,1)), ((0,3),(1,2))]:
    k = 1 if np.allclose(f[m,n], f[r_,s_], atol=1e-6) else -1
    assert np.allclose(f[m,n], k*f[r_,s_], atol=1e-6)
    assert sign in (None, k); sign = k
dens = lambda r: -0.5*sum(np.trace(M@M) for M in Finst(np.array([r,0,0,0.])).values()).real
u, w = np.polynomial.legendre.leggauss(80)
t = (u+1)/2; r = rho*t/(1-t); dr = rho/(1-t)**2 * w/2
S = sum(2*np.pi**2 * ri**3 * dens(ri) * d for ri, d in zip(r, dr))   # S en unités 1/g^2
print("auto-dualité : signe", sign, "; S g^2 / 8 pi^2 =", round(S/(8*np.pi**2), 5))
assert abs(S/(8*np.pi**2) - 1) < 1e-3
