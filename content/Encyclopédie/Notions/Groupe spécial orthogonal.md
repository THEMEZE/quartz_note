---
title: "Groupe spécial orthogonal"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related: []
sources:
  - "[[Physique/Mecanique_Symetries_Geometrie/02_Mathematiques_structures/07_Groupes_de_Lie|07_Groupes_de_Lie]]"
paths:
  - "[[Parcours I]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Groupe spécial orthogonal

> [!abstract] Les isométries linéaires directes
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Physique/Mecanique_Symetries_Geometrie/02_Mathematiques_structures/07_Groupes_de_Lie|07_Groupes_de_Lie]]

## Définition
$O(n)=\{R:\ R^TR=I\}$, $SO(n)=\{R\in O(n):\det R=1\}$. $\det R=\pm1$ sur $O(n)$ : deux composantes.
>[!tip]+ Théorème d'Euler. Tout $R\in SO(3)$ fixe un axe.
>*Démonstration.* $\det(R-I)=\det(R^T)\det(R-I)=\det(I-R^T)=\det(I-R)=-\det(R-I)$ en dimension impaire, donc $\det(R-I)=0$. $\square$
## Forme normale
En base orthonormée adaptée, $R$ est diagonale par blocs de rotations planes, plus un $1$ si $n$ est impair.
## Liens
[[Matrice de rotation]] · [[Groupe de Lie]] · [[SU(2) et SO(3)]] · [[Groupe ponctuel]] (sous-groupes finis de $O(3)$)

## Pour continuer

- [[Matrice de rotation]]
- [[SU(2) et SO(3)]]
- [[Symétrie et invariance]]
- [[Groupe ponctuel]]

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
- [[Parcours M]] — Mathématiques et chimie
