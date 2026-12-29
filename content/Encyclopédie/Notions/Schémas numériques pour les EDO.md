---
title: "Schémas numériques pour les EDO"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Calcul 01 Flottants et Python scientifique|Calcul 01 Flottants et Python scientifique]]"
paths:
  - "[[Parcours J]]"
tags:
  - encyclopedie
  - notion
---

# Schémas numériques pour les EDO

> [!abstract] Euler, RK4, Verlet : ordre et structure
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Calcul 01 Flottants et Python scientifique|Calcul 01 Flottants et Python scientifique]]

## 1. Schémas
| Schéma | Pas | Ordre global |
|---|---|---|
| Euler explicite | $y_{n+1}=y_n+hf(y_n)$ | 1 |
| Euler implicite | $y_{n+1}=y_n+hf(y_{n+1})$ | 1 |
| RK4 | quatre évaluations de $f$ | 4 |
| Störmer–Verlet ($\ddot q=a(q)$) | $v_{n+\frac12}=v_n+\frac h2a_n$, $q_{n+1}=q_n+hv_{n+\frac12}$, $v_{n+1}=v_{n+\frac12}+\frac h2a_{n+1}$ | 2 |

## 2. Convergence d'Euler
>[!tip]+ Si $f$ est $L$-lipschitzienne ($L>0$) et $\|\ddot y\|\le M$ sur $[0,T]$, l'erreur est au plus $\dfrac{hM}{2L}\big(e^{LT}-1\big)$.
>*Démonstration.* Taylor donne $e_{n+1}\le(1+hL)e_n+h^2M/2$, avec $e_0=0$. On somme la série géométrique et $(1+hL)^n\le e^{nhL}$. $\square$

## 3. Stabilité
Sur $\dot y=\lambda y$, $\mathrm{Re}\,\lambda<0$ : l'explicite reste borné ssi $|1+h\lambda|\le1$ ; l'implicite l'est pour tout $h>0$. D'où son usage pour les systèmes raides ([[Cinétique chimique]]).

## 4. Oscillateur : ce que devient l'énergie
>[!tip]+ Euler explicite multiplie $q^2+p^2$ par $1+h^2$ à chaque pas ($\dot q=p$, $\dot p=-q$).
>*Démonstration.* $(q+hp)^2+(p-hq)^2=(1+h^2)(q^2+p^2)$. $\square$

Verlet est **symplectique** ([[Théorème de Liouville]]). Pour $a=-\omega^2q$, il conserve exactement $v^2+\omega^2\big(1-\tfrac{h^2\omega^2}4\big)q^2$ : pour $h\omega<2$, l'énergie oscille sans dériver.

[[Python — Atlas scientifique]] · [[Labo — Équations différentielles]]

## Pour continuer

- [[Labo — Équations différentielles]]

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
