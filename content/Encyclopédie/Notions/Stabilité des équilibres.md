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

Équilibre : $f(y^*)=0$, $A=Df(y^*)$ ($f$ de classe $C^1$).

## 1. Linéarisation
>[!tip]+ Si toutes les valeurs propres de $A$ ont $\mathrm{Re}\,\lambda<0$, $y^*$ est asymptotiquement stable.
>*Démonstration.* $\|e^{tA}\|\le Ce^{-\alpha t}$. Avec $x=y-y^*$, $\dot x=Ax+g(x)$, $\|g(x)\|\le\varepsilon\|x\|$ près de $0$. La variation de la constante et Grönwall donnent $\|x(t)\|\le C\|x(0)\|e^{-(\alpha-C\varepsilon)t}$ ; on prend $C\varepsilon<\alpha$. La borne sur $g$ vaut tant que $\|x\|<r$ ; si $C\ge1$ et $C\|x(0)\|<r$, la solution ne peut donc pas sortir de cette boule : elle est globale et tend vers $0$. $\square$

S'il existe $\mathrm{Re}\,\lambda>0$, instabilité (admis). Si $\max\mathrm{Re}\,\lambda=0$, on ne conclut pas : $\dot x=\pm x^3$.

## 2. Lyapunov
Si $V$ a un minimum strict en $y^*$ et $\dot V=\nabla V\cdot f\le0$, alors $y^*$ est stable (un petit sous-niveau de $V$ est positivement invariant).

>[!example]- Pendule amorti
>$\ddot\theta+\gamma\dot\theta+\omega_0^2\sin\theta=0$, $E=\tfrac12\dot\theta^2+\omega_0^2(1-\cos\theta)$, $\dot E=-\gamma\dot\theta^2\le0$.

[[Équations différentielles]] · [[Descente de gradient]] ($V=L$)

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
