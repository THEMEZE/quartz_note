---
title: "Convolution"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources: []
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Convolution

> [!abstract] Filtres linéaires invariants
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

$(f*g)(x)=\int f(y)g(x-y)\,dy$, pour $f,g\in L^1$ ; alors $\|f*g\|_1\le\|f\|_1\|g\|_1$.
>[!tip]+ $\widehat{f*g}=\hat f\hat g$.
>*Démonstration.* Fubini puis changement de variable $z=x-y$ : l'exponentielle se factorise. $\square$
## Partout
Filtre électronique (réponse impulsionnelle), flou d'image, somme de variables aléatoires indépendantes (densités), couche convolutive (en pratique une corrélation).
## Liens
[[Symétrie et invariance]] · [[Réseaux de neurones]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
