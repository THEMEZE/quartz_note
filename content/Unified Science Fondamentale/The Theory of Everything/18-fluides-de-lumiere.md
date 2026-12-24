---
title: "Fluides quantiques de lumière"
tags: [Science, photonique, topologie]
---

# 1. Modèle

Cavités couplées, Bose–Hubbard :
$$H=\sum_i\omega_c\,a_i^\dagger a_i-J\sum_{\langle ij\rangle}(a_i^\dagger a_j+\text{h.c.})+\frac U2\sum_ia_i^{\dagger2}a_i^2.$$
Avec pertes et pompe : $i\hbar\,\dot\psi=(H-i\hbar\kappa/2)\psi+F$ (champ moyen).

> [!info]- Masse effective
> Dans une microcavité d’indice $n$, $E(k_\parallel)\approx\hbar\omega_c+\dfrac{\hbar^2k_\parallel^2}{2m}$ avec $m=\hbar\omega_c\,n^2/c^2$. En couplage fort avec un exciton, on obtient deux branches de **polaritons** ; la part excitonique donne les interactions.

> [!info]- Mesure des bandes
> $k_\parallel=(\omega/c)\sin\theta$ : une image résolue en angle donne directement $E(k)$.

# 2. Géométrie des bandes

$$A=i\langle u_k|d\,u_k\rangle,\qquad\Omega=dA,\qquad C=\frac1{2\pi}\int_{BZ}\Omega\in\mathbb Z.$$
C’est la même structure que [[09-geometrie-cohomologie]] §3 : connexion, courbure, classe de Chern. Pour des bandes dégénérées, $\Omega=dA-iA\wedge A$ (non abélien).

> [!example]- Cône de Dirac massif
> $H=k_x\sigma_x+k_y\sigma_y+m\sigma_z$ : $\Omega_{xy}=\dfrac{m}{2(k^2+m^2)^{3/2}}$, $C=\tfrac12\mathrm{sign}(m)$ (pour l’état $u_-$, le signe dépend des conventions). Demi-entier car le plan n’est pas compact ; sur un réseau les cônes viennent par paires.

> [!success] Modèle de réseau topologique (Qi–Wu–Zhang)
> $\mathbf d=(\sin k_x,\ \sin k_y,\ m+\cos k_x+\cos k_y)$ : $|C|=1$ pour $0<|m|<2$, $C=0$ pour $|m|>2$.

```python
import numpy as np

def chern(m, N=60):
    k = -np.pi + 2*np.pi*np.arange(N)/N
    u = np.zeros((N, N, 2), complex)
    for i, x in enumerate(k):
        for j, y in enumerate(k):
            dz = m + np.cos(x) + np.cos(y)
            off = np.sin(x) - 1j*np.sin(y)
            H = np.array([[dz, off], [np.conj(off), -dz]])
            u[i, j] = np.linalg.eigh(H)[1][:, 0]
    F = 0.0
    for i in range(N):
        for j in range(N):          # indices periodiques : tore complet
            a, b = u[i, j], u[(i+1) % N, j]
            c, d = u[(i+1) % N, (j+1) % N], u[i, (j+1) % N]
            F += np.angle(np.vdot(a, b)*np.vdot(b, c)*np.vdot(c, d)*np.vdot(d, a))
    return F/(2*np.pi)

for m in (-3, -1, 1, 3):
    print(m, round(chern(m), 6))    # 0, -1, +1, 0
```

# 3. Correspondance bulk–bord

$C\neq0$ implique des modes de bord chiraux, robustes au désordre tant que le gap tient. Les pertes photoniques subsistent : « robuste » ne veut pas dire « sans absorption ».
