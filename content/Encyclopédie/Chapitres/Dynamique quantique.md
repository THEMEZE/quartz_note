---
title: "Dynamique quantique"
type: chapitre
domaine: "Mécanique quantique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Formalisme quantique]]"
  - "[[Équations différentielles]]"
related:
  - "[[Intégrale de chemin]]"
sources:
  - "[[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)#9. Noether pour les champs : Schrödinger, électrodynamique quantique|III - Mécanique du point au solide (nD)#9. Noether pour les champs : S]]"
paths:
  - "[[Parcours C]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Dynamique quantique

> [!abstract] Équation de Schrödinger, évolution unitaire
> **Mécanique quantique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Formalisme quantique]] (n3)
- [[Équations différentielles]] (n1)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)#9. Noether pour les champs : Schrödinger, électrodynamique quantique|III - Mécanique du point au solide (nD)#9. Noether pour les champs : S]]

## 1. Schrödinger
$i\hbar\partial_t|\psi\rangle=H|\psi\rangle$, $U(t)=e^{-iHt/\hbar}$ ($H$ indépendant de $t$).

## 2. Heisenberg
$A_H=U^\dagger AU$. En dérivant : $\dot A_H=\frac i\hbar[H,A_H]+(\partial_tA)_H$, analogue de $\dot f=\{f,H\}+\partial_tf$.

## 3. Ehrenfest
Pour $H=p^2/2m+V(x)$ (domaines convenables) : $[H,x]=-i\hbar p/m$ et $[H,p]=i\hbar V'$, d'où
$$m\frac{d\langle x\rangle}{dt}=\langle p\rangle,\qquad\frac{d\langle p\rangle}{dt}=-\langle V'(x)\rangle.$$
Attention : $\langle V'(x)\rangle\ne V'(\langle x\rangle)$ en général.

## 4. Étalement d'un paquet gaussien libre
$\sigma(t)=\sigma_0\sqrt{1+\big(\hbar t/2m\sigma_0^2\big)^2}$.

## 5. Courant
$\partial_t|\psi|^2+\nabla\cdot j=0$, $j=\frac{\hbar}{m}\mathrm{Im}(\bar\psi\nabla\psi)$.

[[Exponentielle de matrice]] · [[Intégrale de chemin]]

## Pour continuer

- [[Fluides quantiques de lumière]]
- [[Moment cinétique et spin]]
- [[Intégrale de chemin]]
- [[Quantification]]
- [[Systèmes à deux niveaux et résonance]]

## Notions liées

- [[Intégrale de chemin]]

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
