---
title: "Stabilité des équilibres"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Système différentiel linéaire]]"
related: []
sources: []
paths:
  - "[[Parcours J]]"
tags:
  - encyclopedie
  - notion
---

# Stabilité des équilibres

> [!abstract] Linéarisation et fonction de Lyapunov
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Système différentiel linéaire]] (n2)

Équilibre : $f(y^*)=0$, $A=Df(y^*)$.
>[!tip]+ Si toutes les valeurs propres de $A$ ont $\mathrm{Re}\,\lambda<0$, $y^*$ est asymptotiquement stable ; s'il en existe une avec $\mathrm{Re}\,\lambda>0$, il est instable. (Admis.) Avec $\mathrm{Re}\,\lambda=0$, on ne conclut pas.
## Lyapunov
Si $V$ a un minimum strict en $y^*$ et $\dot V=\nabla V\cdot f\le0$, alors $y^*$ est stable (un petit sous-niveau de $V$ est positivement invariant).
>[!example]- Pendule amorti
>$\ddot\theta+\gamma\dot\theta+\omega_0^2\sin\theta=0$, $E=\tfrac12\dot\theta^2+\omega_0^2(1-\cos\theta)$, $\dot E=-\gamma\dot\theta^2\le0$.
## Liens
[[Rotation en mécanique classique]] · [[Descente de gradient]] ($V=L$)

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
