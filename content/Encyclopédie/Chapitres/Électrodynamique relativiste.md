---
title: "Électrodynamique relativiste"
type: chapitre
domaine: "Relativité et gravitation"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Relativité restreinte]]"
  - "[[Électromagnétisme]]"
  - "[[Tenseur]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Électrodynamique relativiste

> [!abstract] Tenseur de Faraday, covariance de Maxwell
> **Relativité et gravitation** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Relativité restreinte]] (n2)
- [[Électromagnétisme]] (n3)
- [[Tenseur]] (n3)

Signature $-+++$, $x^0=ct$.

## 1. Tenseur de Faraday
$A^\mu=(\phi/c,\vec A)$, $J^\mu=(c\rho,\vec j)$, $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, soit $F_{0i}=-E_i/c$, $F_{ij}=\varepsilon_{ijk}B_k$.

## 2. Maxwell
$$\partial_\mu F^{\mu\nu}=-\mu_0J^\nu,\qquad\partial_{[\lambda}F_{\mu\nu]}=0.$$
La seconde est automatique ($dF=ddA=0$, [[Forme différentielle]]). La première implique $\partial_\nu J^\nu=0$ car $F$ est antisymétrique.

## 3. Action
$S=\dfrac1c\displaystyle\int\Big(-\frac1{4\mu_0}F_{\mu\nu}F^{\mu\nu}+A_\mu J^\mu\Big)d^4x$.
>[!tip]+ Sa stationnarité donne la première équation.
>*Démonstration.* $\delta S=\frac1c\int\big(-\mu_0^{-1}F^{\mu\nu}\partial_\mu\delta A_\nu+J^\nu\delta A_\nu\big)$ ; intégrer par parties (variations nulles au bord). $\square$

## 4. Changement de référentiel
Boost de vitesse $v$ selon $x$ :
$$E'_x=E_x,\quad E'_y=\gamma(E_y-vB_z),\quad E'_z=\gamma(E_z+vB_y),$$
$$B'_x=B_x,\quad B'_y=\gamma(B_y+vE_z/c^2),\quad B'_z=\gamma(B_z-vE_y/c^2).$$
$E$ et $B$ se mélangent ; $E^2-c^2B^2$ et $E\cdot B$ sont invariants.

## 5. Force
$dp^\mu/d\tau=qF^\mu{}_\nu u^\nu$ redonne $d\vec p/dt=q(\vec E+\vec v\times\vec B)$.

Suite : [[Champs électromagnétiques]] · [[Théories de jauge]]

## Pour continuer

- [[Champs électromagnétiques]]
