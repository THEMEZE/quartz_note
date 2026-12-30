---
title: "Variété différentielle"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Topologie]]"
  - "[[Analyse]]"
related:
  - "[[Fibré principal]]"
sources: []
paths:
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Variété différentielle

> [!abstract] Espace localement euclidien muni de cartes lisses
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Topologie]] (n3)
- [[Analyse]] (n1)

## 1. Définition
Espace topologique séparé, à base dénombrable, muni de cartes $\varphi_i:U_i\to\mathbb R^n$ dont les changements $\varphi_j\circ\varphi_i^{-1}$ sont lisses ([[Topologie]]).

## 2. Exemple : la sphère $S^n$
Deux projections stéréographiques, depuis les pôles nord et sud, la recouvrent. Sur l'intersection, le changement de carte est $u\mapsto u/|u|^2$, lisse pour $u\ne0$. Une seule carte est impossible : $S^n$ est compacte, pas un ouvert non vide de $\mathbb R^n$.

Autres exemples : tore, $SO(3)$, espace des configurations d'un solide $\mathbb R^3\times SO(3)$.

## 3. Vecteurs tangents
Dérivations en $p$ : $X(fg)=X(f)g(p)+f(p)X(g)$. Base locale $\partial_\mu$ (lemme de Hadamard, admis), et $X'^\mu=\dfrac{\partial x'^\mu}{\partial x^\nu}X^\nu$.

## 4. Crochet de Lie
>[!tip]+ $[X,Y]=XY-YX$ est un champ de vecteurs, de composantes $X^\mu\partial_\mu Y^\nu-Y^\mu\partial_\mu X^\nu$.
>*Démonstration.* Dans $X(Y^\nu\partial_\nu f)-Y(X^\nu\partial_\nu f)$, les termes en $X^\mu Y^\nu\partial_\mu\partial_\nu f$ se compensent (Schwarz). $\square$

Il vérifie Jacobi : les champs forment une [[Algèbre de Lie]].

[[Forme différentielle]] · [[Groupe de Lie]] · [[Fibré principal]]

## Pour continuer

- [[Connexion]]
- [[Groupe de Lie]]
- [[Fibré principal]]

## Notions liées

- [[Fibré principal]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
