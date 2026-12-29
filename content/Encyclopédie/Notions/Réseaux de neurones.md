---
title: "Réseaux de neurones"
type: notion
domaine: "Informatique et IA"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Rétropropagation]]"
  - "[[Probabilités]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/IA 04 Theorie de l apprentissage|IA 04 Theorie de l apprentissage]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Réseaux de neurones

> [!abstract] Composition d'applications affines et non linéaires
> **Informatique et IA** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Rétropropagation]] (n3)
- [[Probabilités]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/IA 04 Theorie de l apprentissage|IA 04 Theorie de l apprentissage]]

$f_\theta=\varphi_N\circ A_N\circ\dots\circ\varphi_1\circ A_1$, $A_l(a)=W_la+b_l$. Sans non-linéarité, la composée reste affine.
## Approximation
Une couche cachée de largeur libre, avec activation continue non polynomiale, approche uniformément toute fonction continue sur un compact (Leshno et al., 1993). Ce résultat ne dit rien de l'apprentissage ni de la généralisation.
## Liens
[[Softmax et distribution de Boltzmann]] · [[Convolution]] · [[Réseaux informés par la physique (PINN)]]

## Pour continuer

- [[Réseaux informés par la physique (PINN)]]

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
