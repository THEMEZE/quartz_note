---
title: "Champs électromagnétiques"
type: chapitre
domaine: "Théories des champs"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Théorie lagrangienne des champs]]"
  - "[[Électrodynamique relativiste]]"
related:
  - "[[Forme différentielle]]"
sources: []
paths:
  - "[[Parcours B]]"
  - "[[Parcours G]]"
tags:
  - encyclopedie
  - chapitre
---

# Champs électromagnétiques

> [!abstract] À rédiger
> **Théories des champs** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Théorie lagrangienne des champs]] (n4)
- [[Électrodynamique relativiste]] (n3)

Unités de Heaviside–Lorentz, $c=1$, $-+++$.

## 1. Formes
$A=A_\mu dx^\mu$, $F=dA$, donc $dF=0$ (Maxwell homogènes). $A\to A+d\chi$ laisse $F$ inchangé.

## 2. Action
$$S=\int\Big(-\tfrac14F_{\mu\nu}F^{\mu\nu}+A_\mu J^\mu\Big)d^4x.$$
Euler–Lagrange : $\partial_\mu F^{\mu\nu}=-J^\nu$.
>[!tip]+ L'action est invariante de jauge (au bord près) ssi $\partial_\mu J^\mu=0$.
>*Démonstration.* $\delta S=\int J^\mu\partial_\mu\chi=-\int\chi\,\partial_\mu J^\mu$ pour tout $\chi$ à support compact. $\square$

## 3. Degrés de liberté
$A_0$ n'a pas de dérivée temporelle (contrainte), et la jauge retire encore un degré : **deux** polarisations.

## 4. Géométrie
$A$ est une [[Connexion]] $U(1)$ (à un facteur $iq$ près), $F$ sa [[Courbure]].

[[Électrodynamique relativiste]] · [[Théories de jauge]]

## Pour continuer

- [[Théories de jauge]]

## Notions liées

- [[Forme différentielle]]

## Parcours

- [[Parcours B]] — De la mécanique classique à la théorie des champs
- [[Parcours G]] — Le fil de Noether
