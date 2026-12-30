---
title: "Théorie lagrangienne des champs"
type: chapitre
domaine: "Théories des champs"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Champs classiques]]"
  - "[[Mécanique lagrangienne]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
tags:
  - encyclopedie
  - chapitre
---

# Théorie lagrangienne des champs

> [!abstract] Densité lagrangienne, Euler–Lagrange des champs
> **Théories des champs** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Champs classiques]] (n3)
- [[Mécanique lagrangienne]] (n3)

## 1. Action
$S=\int\mathcal L(\phi,\partial\phi,x)\,d^4x$.

## 2. Euler–Lagrange
>[!tip]+ $\partial_\mu\dfrac{\partial\mathcal L}{\partial(\partial_\mu\phi)}-\dfrac{\partial\mathcal L}{\partial\phi}=0.$
>*Démonstration.* $\delta S=\int\Big(\frac{\partial\mathcal L}{\partial\phi}\delta\phi+\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}\partial_\mu\delta\phi\Big)$ ; intégrer par parties (variations nulles au bord), puis lemme fondamental ([[Calcul des variations]]). $\square$

Ajouter une divergence $\partial_\mu K^\mu$ à $\mathcal L$ ne change pas les équations.

## 3. Scalaire libre ($-+++$)
$\mathcal L=-\tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2$ donne $(\Box-m^2)\phi=0$.

## 4. Hamiltonien
$\pi=\dot\phi$ et $\mathcal H=\tfrac12\pi^2+\tfrac12|\nabla\phi|^2+\tfrac12m^2\phi^2\ge0$. Un champ libre est une collection d'[[Oscillateur harmonique|oscillateurs]], un par mode de Fourier.

[[Théorème de Noether pour les champs]] · [[Tenseur énergie-impulsion]]

## Pour continuer

- [[Théorème de Noether pour les champs]]
- [[Champs électromagnétiques]]
- [[Théorie quantique des champs]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
