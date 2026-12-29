---
title: "Réseaux informés par la physique (PINN)"
type: notion
domaine: "Informatique et IA"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Réseaux de neurones]]"
  - "[[Équations différentielles]]"
related: []
sources: []
paths:
  - "[[Parcours J]]"
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Réseaux informés par la physique (PINN)

> [!abstract] Mettre l'équation dans la fonction de perte
> **Informatique et IA** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Réseaux de neurones]] (n3)
- [[Équations différentielles]] (n1)

Pour $\mathcal N[u]=0$ sur $\Omega$ avec $u=g$ au bord :
$$L(\theta)=\frac1{N_r}\sum|\mathcal N[u_\theta](x_i)|^2+\frac\lambda{N_b}\sum|u_\theta(y_j)-g(y_j)|^2.$$
Les dérivées de $u_\theta$ viennent de la différentiation automatique.
## Limites
Une perte faible ne garantit pas une erreur faible sans estimation de stabilité ; difficultés avec les hautes fréquences et les problèmes raides ; comparer à un [[Schémas numériques pour les EDO|solveur classique]].
## Liens
[[Équation de la chaleur]] · [[Calcul des variations]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
- [[Parcours L]] — De la variation à l'intelligence artificielle
