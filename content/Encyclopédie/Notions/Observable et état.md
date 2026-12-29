---
title: "Observable et état"
type: notion
domaine: "Mécanique quantique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Espace de Hilbert]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - notion
---

# Observable et état

> [!abstract] États purs/mixtes, observables autoadjointes, mesure
> **Mécanique quantique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Espace de Hilbert]] (n3)

## 1. État
Opérateur densité : $\rho\ge0$, $\mathrm{tr}\,\rho=1$. Pur : $\rho=|\psi\rangle\langle\psi|$.
>[!tip]+ $\mathrm{tr}\,\rho^2\le1$, avec égalité ssi l'état est pur.
>*Démonstration.* Les valeurs propres $p_i\in[0,1]$ somment à 1, donc $\sum p_i^2\le\sum p_i=1$ ; égalité ssi un seul $p_i$ vaut 1. $\square$

## 2. Observable et mesure
$A=A^\dagger=\sum a\,P_a$ (spectre discret). Probabilité de $a$ : $\mathrm{tr}(\rho P_a)$ ; moyenne $\langle A\rangle=\mathrm{tr}(\rho A)$. Après le résultat $a$ (mesure projective) : $P_a\rho P_a/\mathrm{tr}(\rho P_a)$.

## 3. Inégalité de Robertson
>[!tip]+ $\Delta A\,\Delta B\ge\tfrac12|\langle[A,B]\rangle|$ (état pur, dans les domaines requis).
>*Démonstration.* Soit $f=(A-\langle A\rangle)\psi$, $g=(B-\langle B\rangle)\psi$. Alors $\Delta A\,\Delta B=\|f\|\|g\|\ge|\langle f,g\rangle|\ge|\mathrm{Im}\langle f,g\rangle|=\tfrac12|\langle[A,B]\rangle|$. $\square$

Cas $x,p$ : [[Inégalité de Heisenberg]].

## 4. Qubit
$\rho=\tfrac12(1+\vec r\cdot\vec\sigma)$, $|\vec r|\le1$ : la boule de Bloch. Les états purs forment la sphère ([[Matrice de rotation]]).

## 5. Sous-système
$\rho_A=\mathrm{tr}_B\,\rho_{AB}$. Pour $(|00\rangle+|11\rangle)/\sqrt2$, l'état global est pur mais $\rho_A=1/2$ : intrication ([[Information quantique]]).

Suite : [[Formalisme quantique]]

## Pour continuer

- [[Formalisme quantique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
