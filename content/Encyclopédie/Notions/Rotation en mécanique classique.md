---
title: "Rotation en mécanique classique"
type: notion
domaine: "Mécanique classique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Matrice de rotation]]"
  - "[[Mécanique du point]]"
related: []
sources:
  - "[[Physique/Mecanique_Symetries_Geometrie/03_Mecanique_et_torseurs/04_Solide_rigide_inertie|04_Solide_rigide_inertie]]"
paths:
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Rotation en mécanique classique

> [!abstract] Vecteur rotation, moment cinétique, inertie
> **Mécanique classique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Matrice de rotation]] (n2)
- [[Mécanique du point]] (n1)

## Contenu déjà rédigé

- [[Physique/Mecanique_Symetries_Geometrie/03_Mecanique_et_torseurs/04_Solide_rigide_inertie|04_Solide_rigide_inertie]]

## 1. Cinématique
$R(t)\in SO(3)$ : en dérivant $RR^T=I$, $\dot RR^T$ est antisymétrique, donc égale à $[\omega]_\times$. D'où $\dot r=\omega\times r$ pour un point lié. En dimension $n$, $\Omega=\dot RR^T\in\mathfrak{so}(n)$ ; le « vecteur » est propre à $n=3$.

## 2. Dynamique
$L_O=\sum m\,r\times\dot r=I_O\omega$ avec $I_O=\sum m(|r|^2I-rr^T)$, et $\dot L_O=M_O^{ext}$ ($O$ point fixe du solide, référentiel galiléen). En général $L$ n'est pas colinéaire à $\omega$.

## 3. Équations d'Euler (axes principaux liés au solide)
$$I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=M_1\quad\text{(et permutations circulaires).}$$
Sans couple, deux invariants : $\sum I_i\omega_i^2$ (énergie) et $\sum I_i^2\omega_i^2$ ($|L|^2$).

## 4. Axe intermédiaire
Près de $(0,\Omega,0)$ avec $I_1<I_2<I_3$ : $\ddot\omega_1=\dfrac{(I_2-I_3)(I_1-I_2)}{I_1I_3}\Omega^2\omega_1$, coefficient positif : **instable**.

[[Théorème de Noether]] · [[Stabilité des équilibres]] · [[Rotation en mécanique quantique]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
