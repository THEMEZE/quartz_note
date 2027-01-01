---
title: "Entropie"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique]]"
  - "[[Probabilités]]"
related:
  - "[[Thermodynamique de l'information]]"
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Entropie

> [!abstract] Second principe, irréversibilité
> **Thermodynamique et physique statistique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique]] (n1)
- [[Probabilités]] (n2)

$p$ loi sur un ensemble fini à $n$ états, $S(p)=-k_B\sum p_i\ln p_i$.

## 1. Bornes
>[!tip]+ $0\le S\le k_B\ln n$, maximum atteint seulement par la loi uniforme.
>*Démonstration.* $\ln x\le x-1$ donne $D(p\|q)=\sum p_i\ln(p_i/q_i)\ge0$, nul ssi $p=q$. Avec $q=1/n$ : $D=\ln n-S/k_B$. $\square$

## 2. Sous-additivité
>[!tip]+ $S(X,Y)\le S(X)+S(Y)$, égalité ssi indépendance.
>*Démonstration.* La différence vaut $k_B\,D(p_{XY}\|p_Xp_Y)$. $\square$

## 3. Trois visages
Clausius $dS=\delta Q_{rev}/T$ ; Boltzmann $S=k_B\ln\Omega$ ; Gibbs ci-dessus. L'équivalence avec Clausius se vérifie dans l'ensemble canonique : $dS=dU/T+P\,dV/T$ ([[Ensembles statistiques]]).

## 4. Le paradoxe de l'irréversibilité
L'entropie de Gibbs de la densité exacte est **constante** sous la dynamique hamiltonienne ([[Théorème de Liouville]]). La croissance observée concerne une entropie « à gros grains » (ou réduite à certaines variables) et des conditions initiales particulières.

## 5. Exemples
- Détente de Joule d'un gaz parfait : $\Delta S=nR\ln(V_2/V_1)$.
- Mélange de deux gaz parfaits différents, initialement à mêmes $T$ et $P$ : $\Delta S=-R\sum n_i\ln x_i$. Pour des gaz identiques dans les mêmes conditions, $\Delta S=0$ : d'où le $N!$ (paradoxe de Gibbs).

[[Thermodynamique de l'information]] · suite : [[Physique statistique classique]]

## Pour continuer

- [[Physique statistique classique]]
- [[Thermodynamique de l'information]]
- [[Thermodynamique chimique et équilibres]]

## Notions liées

- [[Thermodynamique de l'information]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
