---
title: "Descente de gradient"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/IA 02 Optimisation et regression|IA 02 Optimisation et regression]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Descente de gradient

> [!abstract] Minimiser en suivant un flot
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/IA 02 Optimisation et regression|IA 02 Optimisation et regression]]

Références : [[IA 02 Optimisation et regression]]. $\theta_{k+1}=\theta_k-\eta\nabla f(\theta_k)$. $f$ est **$L$-lisse** si $\nabla f$ est $L$-lipschitzienne, **$\mu$-fortement convexe** si $f(y)\ge f(x)+\nabla f(x)^\top(y-x)+\frac\mu2\|y-x\|^2$.

## 1. Lemme de descente
>[!tip]+ $f(y)\le f(x)+\nabla f(x)^\top(y-x)+\frac L2\|y-x\|^2$. Donc, pour $\eta\le1/L$ : $f(\theta_{k+1})\le f(\theta_k)-\frac\eta2\|g_k\|^2$.
>*Démonstration.* Intégrer $\nabla f(x+t(y-x))-\nabla f(x)$, de norme au plus $Lt\|y-x\|$. $\square$

## 2. Cas convexe ($L$-lisse, minimum atteint en $\theta^\star$, $0<\eta\le1/L$)
>[!tip]+ $f(\theta_k)-f^\star\le\dfrac{\|\theta_0-\theta^\star\|^2}{2\eta k}$.
>*Démonstration.* Lemme et convexité : $f(\theta_{i+1})-f^\star\le\frac1{2\eta}\big(\|\theta_i-\theta^\star\|^2-\|\theta_{i+1}-\theta^\star\|^2\big)$. Sommer, et utiliser la décroissance de $f(\theta_i)$. $\square$

## 3. Cas fortement convexe, $\eta=1/L$
>[!tip]+ $\|\theta_k-\theta^\star\|^2\le(1-\mu/L)^k\|\theta_0-\theta^\star\|^2$.
>*Démonstration.* Développer $\|\theta_i-\eta g_i-\theta^\star\|^2$, minorer $g_i^\top(\theta_i-\theta^\star)$ par la forte convexité, puis utiliser $f(\theta_i)-f^\star\ge\|g_i\|^2/2L$. $\square$

## 4. Quadratique : analyse exacte
$f=\frac12\theta^\top H\theta$, $H$ de plus petite valeur propre $\mu>0$ et de plus grande $L$ : chaque mode est multiplié par $1-\eta\lambda$. Convergence (pour tout $\theta_0$, avec $\eta>0$) ssi $\eta<2/L$ ; pas optimal $2/(\mu+L)$, facteur $\frac{\kappa-1}{\kappa+1}$ avec $\kappa=L/\mu$.

## 5. Lien avec les EDO
C'est le schéma d'Euler de $\dot\theta=-\nabla f$, et la condition $\eta<2/L$ est sa stabilité ([[Schémas numériques pour les EDO]], [[Stabilité des équilibres]]).

[[Labo — Descente de gradient]] · suite : [[Rétropropagation]]

## Pour continuer

- [[Rétropropagation]]
- [[Labo — Descente de gradient]]

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
