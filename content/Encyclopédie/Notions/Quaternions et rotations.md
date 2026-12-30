---
title: "Quaternions et rotations"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Matrice de rotation]]"
related: []
sources: []
paths:
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Quaternions et rotations

> [!abstract] Composer des rotations en robotique et en 3D
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Matrice de rotation]] (n2)

$q=w+xi+yj+zk$ avec $i^2=j^2=k^2=ijk=-1$. Les quaternions unitaires forment $S^3\cong SU(2)$ via $i,j,k\leftrightarrow -i\sigma_1,-i\sigma_2,-i\sigma_3$.

## 1. Rotation
>[!tip]+ $q=\cos\frac\theta2+\sin\frac\theta2\,n$ agit sur les quaternions purs par $v\mapsto qv\bar q$ comme la rotation $(n,\theta)$.
>*Démonstration.* Avec $q=w+u$ : $qv\bar q=(w^2-|u|^2)v+2(u\cdot v)u+2w\,u\times v$, soit $\cos\theta\,v+(1-\cos\theta)(n\cdot v)n+\sin\theta\,n\times v$ (Rodrigues, [[Matrice de rotation]]). $\square$

$q$ et $-q$ donnent la même rotation : revêtement double de $SO(3)$.

## 2. Intérêt en informatique
4 nombres au lieu de 9, renormalisation simple, pas de blocage de cardan, interpolation (slerp) à vitesse angulaire constante.

## 3. Python
```python
from scipy.spatial.transform import Rotation as R
r = R.from_rotvec([0, 0, 1.5707963267948966])
r.apply([1, 0, 0])   # ≈ [0, 1, 0]
r.as_quat()          # convention SciPy : (x, y, z, w)
```
[[SU(2) et SO(3)]] · [[Labo — Rotations]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
