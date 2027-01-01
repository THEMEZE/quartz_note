---
title: "Ensembles statistiques"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Physique statistique classique]]"
  - "[[Théorème de Liouville]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours D]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Ensembles statistiques

> [!abstract] Micro-canonique, canonique, grand-canonique
> **Thermodynamique et physique statistique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Physique statistique classique]] (n3)
- [[Théorème de Liouville]] (n3)

| Ensemble | Fixés | Poids | Potentiel |
|---|---|---|---|
| microcanonique | $E,V,N$ | uniforme sur la couche | $S=k\ln\Omega$ |
| canonique | $T,V,N$ | $e^{-\beta E}$ | $F=-kT\ln Z$ |
| grand-canonique | $T,V,\mu$ | $e^{-\beta(E-\mu N)}$ | $J=-kT\ln\Xi$ |

## 1. Fluctuations
En dérivant $\ln Z$ et $\ln\Xi$ :
$$\mathrm{Var}E=k_BT^2C_V,\qquad\mathrm{Var}N=k_BT\,\frac{\partial\langle N\rangle}{\partial\mu}.$$
Une variance est positive : $C_V\ge0$ dans l'ensemble canonique.

## 2. Justification
[[Théorème de Liouville]] rend stationnaire toute fonction de $H$ ; l'égalité des moyennes temporelles et d'ensemble est une **hypothèse** (ergodicité).

## 3. Équivalence
Aux grands $N$, hors transitions de phase et interactions à longue portée.

[[Physique statistique classique]] · [[Softmax et distribution de Boltzmann]]

## Pour continuer

- [[Transitions de phase]]
- [[Statistique quantique]]
- [[Magnétisme de la matière]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
- [[Parcours N]] — Physique pour l'agrégation
