---
title: "Rotation en mécanique quantique"
type: notion
domaine: "Mécanique quantique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[SU(2) et SO(3)]]"
  - "[[Espace de Hilbert]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 08 Groupes et algebres de Lie|Maths 08 Groupes et algebres de Lie]]"
paths:
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Rotation en mécanique quantique

> [!abstract] Moment cinétique et spin comme représentations
> **Mécanique quantique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[SU(2) et SO(3)]] (n3)
- [[Espace de Hilbert]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 08 Groupes et algebres de Lie|Maths 08 Groupes et algebres de Lie]]

## 1. Cadre
Une rotation agit sur les états par $U(n,\theta)=e^{-i\theta\,n\cdot J/\hbar}$, avec $[J_x,J_y]=i\hbar J_z$ (et permutations). Ci-dessous $\hbar=1$.

## 2. Spectre par l'algèbre seule
$J_\pm=J_x\pm iJ_y$ : $[J_z,J_\pm]=\pm J_\pm$ et $J_\mp J_\pm=J^2-J_z(J_z\pm1)$.
>[!tip]+ En dimension finie irréductible : $J^2=j(j+1)$, $m=-j,\dots,j$, $2j\in\mathbb N$.
>*Démonstration.* Soit $m_{max}=j$ : $J_+\psi=0$ donne $J^2=j(j+1)$. En descendant, $\|J_-\psi_m\|^2=j(j+1)-m(m-1)\ge0$ ; la chaîne s'arrête à $m_{min}$ où cette quantité s'annule, soit $m_{min}=-j$. Donc $2j$ est entier. Les vecteurs de la chaîne engendrent un sous-espace stable par $J_z,J_\pm$ : par irréductibilité, c'est tout l'espace. $\square$

Moment orbital : $j$ entier (fonctions univaluées). Spin : demi-entier permis.

## 3. Spin ½
$J=\sigma/2$, et $U(n,2\pi)=-I$, observé en interférométrie de neutrons.

[[Algèbre de Lie]] · [[Groupe ponctuel]] · [[Théorème de Noether]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
