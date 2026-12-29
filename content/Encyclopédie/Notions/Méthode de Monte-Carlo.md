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

$I=E[f(X)]$, $\hat I_N=\frac1N\sum f(X_i)$, $X_i$ i.i.d. Si $\mathrm{Var}f=\sigma^2<\infty$, alors $\mathrm{Var}\,\hat I_N=\sigma^2/N$ : erreur type $\sigma/\sqrt N$, quelle que soit la dimension.
## Metropolis
Proposition symétrique, acceptation $\min(1,e^{-\beta\Delta E})$ : l'équilibre détaillé donne [[Softmax et distribution de Boltzmann|Boltzmann]] comme loi invariante (la convergence demande aussi irréductibilité et apériodicité).
## Liens
[[Physique statistique classique]] · [[Python — Atlas scientifique]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
