---
title: "Symétrie et invariance"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Groupe spécial orthogonal]]"
related: []
sources: []
paths:
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Symétrie et invariance

> [!abstract] Une même idée en physique, chimie et IA
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Groupe spécial orthogonal]] (n2)

## 1. Définitions
Un groupe $G$ agit sur $X$ et $Y$. $f:X\to Y$ est **invariante** si $f(g\cdot x)=f(x)$, **équivariante** si $f(g\cdot x)=g\cdot f(x)$.

## 2. Traductions
| Domaine | Symétrie | Conséquence |
|---|---|---|
| Mécanique | action invariante | [[Théorème de Noether]] |
| Quantique | $[H,U_g]=0$ | les sous-espaces propres sont stables |
| Chimie | [[Groupe ponctuel]] | règles de sélection |
| IA | translation d'image | [[Convolution]] équivariante |

La ligne quantique : $H\psi=E\psi$ entraîne $H(U_g\psi)=U_gH\psi=E\,U_g\psi$. C'est l'origine des dégénérescences.

## 3. Équivariance = convolution
>[!tip]+ Une application linéaire de $\mathbb C^{\mathbb Z/N}$ commutant aux translations est une convolution circulaire.
>*Démonstration.* $f=\sum_kf_k\,T^k\delta_0$, donc $Af=\sum_kf_k\,T^k(A\delta_0)=(A\delta_0)*f$. $\square$

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours M]] — Mathématiques et chimie
