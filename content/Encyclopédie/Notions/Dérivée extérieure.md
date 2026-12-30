---
title: "Dérivée extérieure"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Forme différentielle]]"
related:
  - "[[Théories de jauge]]"
sources:
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/Quelques Notation pour théorie de jauge|Quelques Notation pour théorie de jauge]]"
paths:
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Dérivée extérieure

> [!abstract] d, d²=0, Stokes
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Forme différentielle]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/Quelques Notation pour théorie de jauge|Quelques Notation pour théorie de jauge]]

## 1. Définition
Unique famille $d:\Omega^k\to\Omega^{k+1}$ linéaire, égale à la différentielle sur les fonctions, vérifiant $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^k\alpha\wedge d\beta$ et $d^2=0$. En coordonnées : $d(f\,dx^I)=df\wedge dx^I$.

## 2. $d^2=0$
>[!tip]+ *Démonstration.* $d^2(f\,dx^I)=\partial_\mu\partial_\nu f\,dx^\mu\wedge dx^\nu\wedge dx^I=0$ : contraction d'un symétrique avec un antisymétrique. $\square$

## 3. Formule sans coordonnées (1-formes)
$d\omega(X,Y)=X\,\omega(Y)-Y\,\omega(X)-\omega([X,Y])$.

## 4. Dans $\mathbb R^3$
$d$ sur les 0, 1, 2-formes donne grad, rot, div ; donc $\mathrm{rot\,grad}=0$ et $\mathrm{div\,rot}=0$.

## 5. Électromagnétisme
$F=dA$ entraîne $dF=0$ (deux équations de Maxwell), et $A\to A+d\chi$ ne change pas $F$ ([[Électrodynamique relativiste]]).

Suite : [[Cohomologie]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Théories de jauge]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
