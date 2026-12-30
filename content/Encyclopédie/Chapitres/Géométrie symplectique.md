---
title: "Géométrie symplectique"
type: chapitre
domaine: "Mécanique classique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanique hamiltonienne]]"
  - "[[Forme différentielle]]"
related:
  - "[[Quantification]]"
sources: []
paths:
  - "[[Parcours B]]"
tags:
  - encyclopedie
  - chapitre
---

# Géométrie symplectique

> [!abstract] Forme symplectique, flots hamiltoniens
> **Mécanique classique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Mécanique hamiltonienne]] (n3)
- [[Forme différentielle]] (n3)

## 1. Définition
$(M,\omega)$ : 2-forme fermée non dégénérée.
>[!tip]+ La dimension est paire.
>*Démonstration.* La matrice $A$ de $\omega_p$ est antisymétrique et inversible ; $\det A=\det(-A^T)=(-1)^n\det A$ impose $n$ pair. $\square$

Sur $T^*Q$ : $\omega=dq^i\wedge dp_i=-d(p_i\,dq^i)$.

## 2. Flot hamiltonien
$\iota_{X_H}\omega=dH$ donne $\dot q=\partial_pH$, $\dot p=-\partial_qH$. [[Crochet de Poisson]] : $\{f,g\}=\omega(X_f,X_g)$. L'énergie se conserve : $X_HH=\{H,H\}=0$.

## 3. Invariance
>[!tip]+ Le flot préserve $\omega$.
>*Démonstration.* $\mathcal L_{X_H}\omega=d\,\iota_{X_H}\omega+\iota_{X_H}d\omega=d(dH)+0=0$ (Cartan, [[Géométrie différentielle]]). $\square$

Donc $\omega^n$ est conservée : [[Théorème de Liouville]].

## 4. Darboux (admis)
Localement, toute forme symplectique s'écrit $dq^i\wedge dp_i$ : contrairement à la métrique, **aucun invariant local**.

[[Schémas numériques pour les EDO]] · [[Quantification]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Quantification]]

## Parcours

- [[Parcours B]] — De la mécanique classique à la théorie des champs
