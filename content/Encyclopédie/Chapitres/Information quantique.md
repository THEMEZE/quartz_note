---
title: "Information quantique"
type: chapitre
domaine: "Mécanique quantique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Formalisme quantique]]"
related: []
sources: []
paths:
  - "[[Parcours C]]"
tags:
  - encyclopedie
  - chapitre
---

# Information quantique

> [!abstract] Qubits, intrication, canaux
> **Mécanique quantique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Formalisme quantique]] (n3)

## 1. Qubit
$\alpha|0\rangle+\beta|1\rangle$, sphère de Bloch ; les portes à un qubit sont des rotations $SU(2)$, à une phase près.

## 2. Intrication
État pur non factorisable ; paire de Bell $(|00\rangle+|11\rangle)/\sqrt2$. CHSH : $|S|\le2$ (local), $\le2\sqrt2$ (quantique, [[Formalisme quantique]]).

## 3. Non-clonage
>[!tip]+ Aucune unitaire ne clone tous les états.
>*Démonstration.* Si elle clone $\psi$ et $\phi$, la conservation du produit scalaire donne $\langle\psi|\phi\rangle=\langle\psi|\phi\rangle^2$ : les états sont égaux ou orthogonaux. $\square$

## 4. Téléportation
Avec une paire de Bell partagée, une mesure de Bell par Alice (2 bits classiques transmis) suivie d'une correction de Pauli par Bob reproduit l'état. Pas de signal plus rapide que la lumière : sans les 2 bits, Bob voit $\rho=I/2$.

## 5. Canaux
$\rho\to\sum K_i\rho K_i^\dagger$, $\sum K_i^\dagger K_i=I$.

[[SU(2) et SO(3)]] · [[Transformée de Fourier discrète et FFT]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
