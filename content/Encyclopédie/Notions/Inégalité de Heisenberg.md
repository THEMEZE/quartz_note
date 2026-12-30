---
title: "Inégalité de Heisenberg"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
  - "[[Espace de Hilbert]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 05 Fourier et mecanique quantique|Maths 05 Fourier et mecanique quantique]]"
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Inégalité de Heisenberg

> [!abstract] Un signal ne peut être concentré en temps et en fréquence
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)
- [[Espace de Hilbert]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 05 Fourier et mecanique quantique|Maths 05 Fourier et mecanique quantique]]

## 1. Énoncé
>[!tip]+ Pour $f\in\mathcal S(\mathbb R)$, $\|f\|_2=1$ : $\ \|xf\|_2\,\|\xi\hat f\|_2\ge\dfrac1{4\pi}$.
>*Démonstration.* $1=\int|f|^2=-\int x\,(|f|^2)'=-2\,\mathrm{Re}\int x\bar ff'\le2\|xf\|\,\|f'\|$, et $\|f'\|=2\pi\|\xi\hat f\|$ (Plancherel). $\square$

## 2. Cas d'égalité
Il faut $f'=-\lambda xf$ avec $\lambda>0$ : les gaussiennes centrées. Translations et modulations déplacent les centres.

## 3. Lectures
- Quantique : $p=h\xi$ donne $\Delta x\,\Delta p\ge\hbar/2$ ([[Observable et état]]).
- Signal : $\Delta t\,\Delta\nu\ge1/4\pi$.

[[Transformée de Fourier (fiche)|Transformée de Fourier]] · [[Analyse de Fourier]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
