---
title: "Champs classiques"
type: chapitre
domaine: "Théories des champs"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Trajectoires, chemins et champs]]"
  - "[[Électromagnétisme]]"
related:
  - "[[Calcul tensoriel]]"
sources:
  - "[[Physique/Champs (scalaire, spinoriel, jauge)|Champs (scalaire, spinoriel, jauge)]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
tags:
  - encyclopedie
  - chapitre
---

# Champs classiques

> [!abstract] Scalaire, spineur, jauge
> **Théories des champs** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Trajectoires, chemins et champs]] (n1)
- [[Électromagnétisme]] (n3)

## Contenu déjà rédigé

- [[Physique/Champs (scalaire, spinoriel, jauge)|Champs (scalaire, spinoriel, jauge)]]

Unités $\hbar=c=1$.

## 1. Types (représentations du groupe de Lorentz)
| Champ | Spin | Équation libre |
|---|---|---|
| scalaire | 0 | Klein–Gordon $(\Box-m^2)\phi=0$, $\Box=\partial_\mu\partial^\mu$ en $-+++$ |
| spinoriel | ½ | Dirac $(i\gamma^\mu\partial_\mu-m)\psi=0$, en $+---$ |
| vectoriel | 1 | Maxwell / Proca |

## 2. Relation de dispersion
Une onde $e^{i(\vec p\cdot\vec x-Et)}$ résout Klein–Gordon ssi $E^2=p^2+m^2$.

## 3. Dirac « racine carrée » de Klein–Gordon
>[!tip]+ Si $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$ ($+---$), toute solution de Dirac vérifie Klein–Gordon composante par composante.
>*Démonstration.* $(i\gamma^\nu\partial_\nu+m)(i\gamma^\mu\partial_\mu-m)=-\tfrac12\{\gamma^\mu,\gamma^\nu\}\partial_\mu\partial_\nu-m^2=-(\partial^2+m^2)$. $\square$

En dimension 4, les $\gamma$ sont des matrices $4\times4$ au minimum (admis).

[[Théorie lagrangienne des champs]] · [[SU(2) et SO(3)]]

## Pour continuer

- [[Théorie lagrangienne des champs]]

## Notions liées

- [[Calcul tensoriel]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
