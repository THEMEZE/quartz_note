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

$\theta_{k+1}=\theta_k-\eta\nabla L(\theta_k)$ : schéma d'Euler du flot $\dot\theta=-\nabla L$.
>[!tip]+ Si $\nabla L$ est $M$-lipschitzien et $0<\eta\le1/M$, alors $L(\theta_{k+1})\le L(\theta_k)-\frac\eta2\|\nabla L(\theta_k)\|^2$.
>*Démonstration.* La borne quadratique $L(y)\le L(x)+\nabla L(x)\cdot(y-x)+\frac M2|y-x|^2$, avec $y=x-\eta\nabla L(x)$, donne une décroissance $\eta(1-M\eta/2)|\nabla L|^2\ge\frac\eta2|\nabla L|^2$. $\square$
## Cas quadratique
$L=\frac12\theta^TH\theta$, $H>0$ : convergence ssi $0<\eta<2/\lambda_{max}$.
## Liens
[[Stabilité des équilibres]] · [[Rétropropagation]] · [[Labo — Descente de gradient]]

## Pour continuer

- [[Rétropropagation]]
- [[Labo — Descente de gradient]]

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
