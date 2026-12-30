---
title: "Tenseur"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
  - "[[Métrique]]"
related: []
sources:
  - "[[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]"
paths:
  - "[[Parcours E]]"
tags:
  - encyclopedie
  - notion
---

# Tenseur

> [!abstract] Objet multilinéaire, loi de transformation
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)
- [[Métrique]] (n2)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]

## 1. Définition
Application multilinéaire $T:(E^*)^p\times E^q\to\mathbb K$ ; composantes $T^{i_1\dots i_p}{}_{j_1\dots j_q}$. L'espace a la dimension $n^{p+q}$.

## 2. Transformation
Chaque indice haut se transforme avec $\partial x'/\partial x$, chaque indice bas avec $\partial x/\partial x'$. Une égalité tensorielle vraie dans une carte l'est dans toutes.

## 3. Critère pratique
>[!tip]+ Une opération sur des champs définit un champ de tenseurs ssi elle est linéaire sur les **fonctions** en chaque argument.
>*Idée.* $C^\infty$-linéarité ⇒ la valeur en $p$ ne dépend que des arguments en $p$.

Ainsi $[X,Y]$ n'est pas tensoriel : $[fX,Y]=f[X,Y]-(Yf)X$. La [[Connexion]] non plus, mais la différence de deux connexions l'est.

## 4. Opérations
Produit $\otimes$, contraction (un haut, un bas), symétrisation $T_{(\mu\nu)}$, antisymétrisation $T_{[\mu\nu]}$. La contraction d'un symétrique avec un antisymétrique est nulle : $S^{\mu\nu}A_{\mu\nu}=-S^{\mu\nu}A_{\mu\nu}$.

>[!example]- En physique
>Inertie $I_{ij}$, contraintes $\sigma_{ij}$, métrique $g_{\mu\nu}$, Faraday $F_{\mu\nu}$.

En IA, « tenseur » désigne souvent un simple tableau multidimensionnel.

[[Calcul tensoriel]] · [[Algèbre linéaire (fiche)|Algèbre linéaire]]

## Pour continuer

- [[Connexion]]
- [[Calcul tensoriel]]
- [[Électrodynamique relativiste]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
