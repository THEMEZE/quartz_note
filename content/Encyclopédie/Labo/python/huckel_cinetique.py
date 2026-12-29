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
