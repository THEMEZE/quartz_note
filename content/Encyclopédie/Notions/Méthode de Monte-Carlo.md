---
title: "Méthode de Monte-Carlo"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Probabilités]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/IA 01 Algebre et probabilites|IA 01 Algebre et probabilites]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Méthode de Monte-Carlo

> [!abstract] Intégrer en tirant au hasard
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Probabilités]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/IA 01 Algebre et probabilites|IA 01 Algebre et probabilites]]

## 1. Estimateur
$I=E[f(X)]$, $\hat I_N=\frac1N\sum f(X_i)$, $X_i$ i.i.d. Il est sans biais ; si $\mathrm{Var}f=\sigma^2<\infty$, l'erreur type est $\sigma/\sqrt N$, **quelle que soit la dimension** ([[Probabilités]]). La constante $\sigma$, elle, peut en dépendre fortement.

## 2. Échantillonnage préférentiel
Tirer selon $q>0$ là où $fp\ne0$ : $I=E_q\big[f\,p/q\big]$. Pour $f\ge0$, $I>0$, le choix $q\propto fp$ annule la variance (idéal, car il suppose $I$ connu).

## 3. Metropolis
Proposition symétrique $Q(x,y)$, acceptation $a=\min(1,\pi(y)/\pi(x))$.
>[!tip]+ $\pi$ est invariante.
>*Démonstration.* Pour $x\ne y$, $\pi(x)Q(x,y)a(x,y)=Q(x,y)\min(\pi(x),\pi(y))$ est symétrique : équilibre détaillé. En sommant sur $x$, $\pi P=\pi$. $\square$

La convergence vers $\pi$ demande en plus irréductibilité et apériodicité (cas fini). Avec $\pi\propto e^{-\beta E}$ : [[Softmax et distribution de Boltzmann|Boltzmann]].

## 4. En pratique
Les tirages successifs sont corrélés : prévoir une mise en température et estimer l'erreur par blocs. Près d'un point critique, la corrélation explose ([[Transitions de phase]]).

[[Physique statistique classique]] · [[Python — Atlas scientifique]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
