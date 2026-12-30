---
title: "Cohomologie"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Topologie]]"
  - "[[Forme différentielle]]"
related:
  - "[[Théories topologiques des champs]]"
sources: []
paths:
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - chapitre
---

# Cohomologie

> [!abstract] De Rham, classes caractéristiques
> **Fondements mathématiques** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Topologie]] (n3)
- [[Forme différentielle]] (n3)

## 1. De Rham
Fermée : $d\omega=0$. Exacte : $\omega=d\eta$. Comme $d^2=0$, on définit $H^k(M)=\ker d_k/\mathrm{Im}\,d_{k-1}$. $\dim H^0$ compte les composantes connexes.

## 2. Lemme de Poincaré
>[!tip]+ Sur un ouvert étoilé, toute forme fermée de degré $\ge1$ est exacte.
>*Démonstration (degré 1).* Étoilé en $0$, poser $f(x)=\int_0^1\omega_i(tx)x^i\,dt$. Avec $\partial_j\omega_i=\partial_i\omega_j$ : $\partial_jf=\int_0^1\frac d{dt}\big(t\,\omega_j(tx)\big)dt=\omega_j(x)$. $\square$

Le cas général utilise le même opérateur d'homotopie (admis).

## 3. Exemple : le cercle
>[!tip]+ $H^1(S^1)\cong\mathbb R$.
>*Démonstration.* $\omega=g(\theta)d\theta$ est exacte ssi elle est la dérivée d'une fonction **périodique**, c'est-à-dire ssi $\int_0^{2\pi}g=0$. L'intégrale est donc l'isomorphisme. $\square$

Sur $\mathbb R^2\setminus\{0\}$, $\dfrac{x\,dy-y\,dx}{x^2+y^2}$ est fermée, d'intégrale $2\pi$, donc non exacte.

## 4. Physique
Aharonov–Bohm : $F=0$ localement mais holonomie non triviale. Charges topologiques $\int\mathrm{tr}(F\wedge F)$ ([[Yang–Mills]]).

[[Topologie]] · [[Théories topologiques des champs]]

## Pour continuer

- [[Théories topologiques des champs]]

## Notions liées

- [[Théories topologiques des champs]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
