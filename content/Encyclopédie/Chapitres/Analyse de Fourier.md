---
title: "Analyse de Fourier"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related:
  - "[[Physique des ondes]]"
sources:
  - "[[Physique/IOGS/iogs-onip/index|index]]"
paths:
  - "[[Parcours A]]"
tags:
  - encyclopedie
  - chapitre
---

# Analyse de Fourier

> [!abstract] Séries, transformées, spectres, FFT
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Physique/IOGS/iogs-onip/index|index]]

## 1. Une idée
Décomposer une fonction sur les exponentielles, fonctions propres des translations et de la dérivation : $\partial_xe^{2\pi i\xi x}=2\pi i\xi\,e^{2\pi i\xi x}$. Une équation linéaire à coefficients constants devient algébrique.

## 2. Quatre cadres
| Signal | Spectre | Outil |
|---|---|---|
| périodique | discret | [[Séries de Fourier]] |
| sur $\mathbb R$ | continu | [[Transformée de Fourier (fiche)\|Transformée de Fourier]] |
| échantillons finis | discret périodique | [[Transformée de Fourier discrète et FFT]] |
| généralisé | distribution | [[Distributions tempérées]] |

## 3. Dictionnaire
Régularité ↔ décroissance du spectre ; périodiser ↔ échantillonner ; [[Convolution]] ↔ produit ; étroit ↔ large ([[Inégalité de Heisenberg]]).

## 4. Applications
[[Équation de la chaleur]] · [[Spectroscopie infrarouge FTIR]] · [[Optique ondulatoire]] · [[Orbitales moléculaires (Hückel)]] · [[Labo — Fourier]]

## Pour continuer

- [[Analyse fonctionnelle]]
- [[Physique des ondes]]

## Notions liées

- [[Physique des ondes]]

## Parcours

- [[Parcours A]] — Physique générale
