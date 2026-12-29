---
title: "Rétropropagation"
type: notion
domaine: "Informatique et IA"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Descente de gradient]]"
related: []
sources: []
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Rétropropagation

> [!abstract] La règle de la chaîne parcourue à l'envers
> **Informatique et IA** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Descente de gradient]] (n2)

Couches $a_0=x$, $z_l=W_la_{l-1}+b_l$, $a_l=\varphi(z_l)$, perte $\ell(a_N)$. Avec $\delta_l=\partial\ell/\partial z_l$ :
$$\delta_N=\nabla_a\ell\odot\varphi'(z_N),\quad\delta_l=(W_{l+1}^T\delta_{l+1})\odot\varphi'(z_l),$$
$$\partial\ell/\partial W_l=\delta_la_{l-1}^T,\qquad\partial\ell/\partial b_l=\delta_l.$$
Coût : du même ordre qu'une évaluation directe.
## Analogie exacte
$\delta_l$ est un état adjoint, comme le multiplicateur de Lagrange d'un problème de contrôle (dont les contraintes sont les équations des couches), voir [[Calcul des variations]].
## Liens
[[Réseaux de neurones]] · [[Python — Atlas scientifique]]

## Pour continuer

- [[Réseaux de neurones]]

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
