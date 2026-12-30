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

## 1. Définition
$(f*g)(x)=\int f(y)g(x-y)\,dy$. Commutative et associative.
>[!tip]+ Pour $f,g\in L^1$ : $\|f*g\|_1\le\|f\|_1\|g\|_1$.
>*Démonstration.* $\int\!\!\int|f(y)g(x-y)|\,dy\,dx=\|f\|_1\|g\|_1$ (Tonelli). $\square$

## 2. Fourier
>[!tip]+ $\widehat{f*g}=\hat f\hat g$.
>*Démonstration.* Fubini puis $z=x-y$ : l'exponentielle se factorise. $\square$

## 3. Régularisation
Si $g$ est $C^1$ à support compact, $(f*g)'=f*g'$. Avec une suite $\rho_\varepsilon$ concentrée en $0$, $f*\rho_\varepsilon\to f$ dans $L^1$ (admis).

## 4. Partout
Filtre linéaire invariant (réponse impulsionnelle), flou d'image, somme de variables indépendantes (densités), couche convolutive (en pratique une corrélation).

[[Symétrie et invariance]] · [[Réseaux de neurones]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
