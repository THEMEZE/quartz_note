---
title: "Magnétostatique"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Électrostatique]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
tags:
  - encyclopedie
  - chapitre
---

# Magnétostatique

> [!abstract] Biot–Savart, Ampère, induction
> **Ondes, optique et électromagnétisme** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Électrostatique]] (n2)

## 1. Équations
$\nabla\cdot\vec B=0$, $\nabla\times\vec B=\mu_0\vec j$ avec $\nabla\cdot\vec j=0$ (courants stationnaires).

## 2. Potentiel vecteur et Biot–Savart
$\vec B=\nabla\times\vec A$, $\vec A$ défini à $\nabla\chi$ près. En jauge de Coulomb $\nabla\cdot\vec A=0$ : $\Delta\vec A=-\mu_0\vec j$, donc
$$\vec A=\frac{\mu_0}{4\pi}\int\frac{\vec j(\vec r')\,d^3r'}{|\vec r-\vec r'|},\qquad\vec B=\frac{\mu_0I}{4\pi}\oint\frac{d\vec l\times\vec u}{r^2}\ \text{(circuit filiforme)}.$$

## 3. Exemples
- Fil infini (Ampère) : $B=\mu_0I/2\pi r$.
- Solénoïde long : $B=\mu_0nI$ à l'intérieur.
- Spire de rayon $R$, sur l'axe : $B=\dfrac{\mu_0IR^2}{2(R^2+z^2)^{3/2}}$.
>[!example]- Démonstration pour la spire
>Chaque élément est à la distance $d=\sqrt{R^2+z^2}$ ; par symétrie seule la composante axiale survit, de facteur $R/d$ : $B=\dfrac{\mu_0I}{4\pi}\dfrac{2\pi R}{d^2}\dfrac Rd$.

## 4. Loin des sources
Dipôle $\vec m=I\vec S$ : $B$ décroît en $1/r^3$. Il n'y a pas de terme monopolaire.

## 5. Induction (hors régime statique)
Faraday : $e=-d\Phi/dt$.

Suite : [[Électromagnétisme]] · [[Théories de jauge]]

## Pour continuer

- [[Électromagnétisme]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
