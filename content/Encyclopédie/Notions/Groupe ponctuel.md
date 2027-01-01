---
title: "Groupe ponctuel"
type: notion
domaine: "Chimie et molécules"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Groupe spécial orthogonal]]"
related: []
sources: []
paths:
  - "[[Parcours I]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Groupe ponctuel

> [!abstract] La symétrie des molécules
> **Chimie et molécules** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Groupe spécial orthogonal]] (n2)

## 1. Définition
Sous-groupe de $O(3)$ laissant la molécule globalement invariante : identité, axes $C_n$, plans $\sigma$, inversion $i$, axes impropres $S_n$. Fini sauf pour les molécules linéaires ([[Groupe spécial orthogonal]]).

## 2. Représentations et caractères
Une représentation associe à chaque opération $g$ une matrice $D(g)$, compatible avec la composition. Son caractère est $\chi(g)=\mathrm{tr}\,D(g)$. Orthogonalité des caractères irréductibles (admise) : $\frac1{|G|}\sum_g\chi_i(g)^*\chi_j(g)=\delta_{ij}$. D'où la formule de réduction
$$n_i=\frac1{|G|}\sum_g\chi_i(g)^*\chi(g).$$

## 3. Exemple : l'eau, $C_{2v}$
Molécule dans le plan $yz$, axe $C_2=z$.

| | $E$ | $C_2$ | $\sigma_v(xz)$ | $\sigma_v'(yz)$ | fonctions |
|---|---|---|---|---|---|
| $A_1$ | 1 | 1 | 1 | 1 | $z$ |
| $A_2$ | 1 | 1 | −1 | −1 | $R_z$ |
| $B_1$ | 1 | −1 | 1 | −1 | $x, R_y$ |
| $B_2$ | 1 | −1 | −1 | 1 | $y, R_x$ |

>[!example]- Vibrations de H₂O
>Seuls les atomes non déplacés contribuent à la trace : $\chi_{3N}=(9,-1,1,3)$, soit $3A_1+A_2+2B_1+3B_2$. On retire translations $(A_1,B_1,B_2)$ et rotations $(A_2,B_1,B_2)$ : $\Gamma_{vib}=2A_1+B_2$.

## 4. Règle de sélection
Une intégrale $\int f$ sur la molécule est nulle si $f$ ne contient pas la représentation totalement symétrique. C'est ce qui décide des bandes actives.

[[Vibrations moléculaires]] · [[Orbitales moléculaires (Hückel)]] · [[Symétrie et invariance]]

## Pour continuer

- [[Vibrations moléculaires]]
- [[Orbitales moléculaires (Hückel)]]
- [[Cristallographie et diffraction]]
- [[Stéréochimie]]

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
- [[Parcours M]] — Mathématiques et chimie
