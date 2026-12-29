$q=w+xi+yj+zk$ avec $i^2=j^2=k^2=ijk=-1$. Les quaternions unitaires forment $S^3\cong SU(2)$ via $i,j,k\leftrightarrow -i\sigma_1,-i\sigma_2,-i\sigma_3$.
## Rotation
$q=\cos\frac\theta2+\sin\frac\theta2\,(n_xi+n_yj+n_zk)$ agit par $v\mapsto qvq^{-1}$. $q$ et $-q$ donnent la même rotation.
## Pourquoi en informatique
4 nombres au lieu de 9, renormalisation triviale, pas de blocage de cardan, interpolation (slerp) à vitesse constante.
## Python
```python
from scipy.spatial.transform import Rotation as R
r = R.from_rotvec([0, 0, 1.5707963267948966])
r.apply([1, 0, 0])   # ≈ [0, 1, 0]
r.as_quat()          # convention SciPy : (x, y, z, w)
```
## Liens
[[SU(2) et SO(3)]] · [[Labo — Rotations]]
