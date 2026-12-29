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

## Définition
Application multilinéaire $T:(E^*)^p\times E^q\to\mathbb K$ ; composantes $T^{i_1\dots i_p}{}_{j_1\dots j_q}$.
## Loi de transformation
Chaque indice haut se transforme avec $\partial x'/\partial x$, chaque indice bas avec $\partial x/\partial x'$. Une égalité tensorielle vraie dans une carte l'est dans toutes.
## Opérations
Produit $\otimes$, contraction (un haut et un bas), symétrisation $T_{(\mu\nu)}$, antisymétrisation $T_{[\mu\nu]}$.
>[!example]- Exemples physiques
>Inertie $I_{ij}$, contraintes $\sigma_{ij}$, métrique $g_{\mu\nu}$, Faraday $F_{\mu\nu}$.
## Attention
$\Gamma^\lambda{}_{\mu\nu}$ n'est **pas** un tenseur ([[Connexion]]). En IA, « tenseur » désigne souvent un simple tableau multidimensionnel.

## Pour continuer

- [[Connexion]]
- [[Calcul tensoriel]]
- [[Électrodynamique relativiste]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
