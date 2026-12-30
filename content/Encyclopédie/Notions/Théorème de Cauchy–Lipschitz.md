---
title: "Théorème de Cauchy–Lipschitz"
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
  - "[[Parcours J]]"
tags:
  - encyclopedie
  - notion
---

# Théorème de Cauchy–Lipschitz

> [!abstract] Existence et unicité locales
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## 1. Énoncé et preuve
>[!tip]+ Si $f$ est continue et localement lipschitzienne en $y$, il existe une unique solution locale de $\dot y=f(t,y)$, $y(t_0)=y_0$.
>*Démonstration.* Sur un cylindre $[t_0-a,t_0+a]\times\bar B(y_0,r)$ avec $|f|\le M$ et constante $k$, soit $T(y)(t)=y_0+\int_{t_0}^tf(s,y(s))ds$. Pour $h<\min(a,r/M,1/k)$, $T$ stabilise les fonctions continues à valeurs dans la boule et $\|Ty-Tz\|_\infty\le kh\|y-z\|_\infty$ avec $kh<1$. Le point fixe de Banach ([[Analyse]]) dans cet espace complet conclut. $\square$

## 2. Prolongement
Les solutions se recollent en une solution maximale. Si elle n'est pas globale, elle sort de tout compact du domaine.

## 3. Les hypothèses comptent
- Non-unicité : $\dot y=3y^{2/3}$, $y(0)=0$ admet $y=0$ et $y=t^3$.
- Explosion : $\dot y=y^2$, $y(0)=1$ donne $y=1/(1-t)$, pour $t<1$.

[[Équations différentielles]] · déterminisme en [[Mécanique hamiltonienne]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
