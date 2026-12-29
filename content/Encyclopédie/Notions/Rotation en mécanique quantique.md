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

## Cadre
Une rotation agit sur les états par $U(n,\theta)=e^{-i\theta\,n\cdot J/\hbar}$, avec $[J_x,J_y]=i\hbar J_z$ (et permutations).
## Spectre (algèbre seule)
Avec $J_\pm=J_x\pm iJ_y$ : $[J_z,J_\pm]=\pm\hbar J_\pm$ et $J_\mp J_\pm=J^2-J_z^2\mp\hbar J_z$. Dans une représentation irréductible de dimension finie, les normes $\|J_\pm\psi\|^2\ge0$ et la terminaison de l'échelle imposent
$$J^2=\hbar^2j(j+1),\quad J_z=\hbar m,\quad m=-j,\dots,j,\quad 2j\in\mathbb N.$$
Moment orbital : $j$ entier (fonctions univaluées). Spin : demi-entier permis.
>[!example]- Spin 1/2
>$J=\hbar\sigma/2$, et $U(n,2\pi)=-I$ (observable en interférométrie de neutrons).
## Liens
[[Algèbre de Lie]] · [[Groupe ponctuel]] · [[Théorème de Noether]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
