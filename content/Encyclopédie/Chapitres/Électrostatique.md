---
title: "Électrostatique"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
tags:
  - encyclopedie
  - chapitre
---

# Électrostatique

> [!abstract] Gauss, potentiel, Poisson
> **Ondes, optique et électromagnétisme** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## 1. Équations
$\nabla\cdot\vec E=\rho/\varepsilon_0$, $\nabla\times\vec E=0$, donc $\vec E=-\nabla V$ (domaine simplement connexe) et $\Delta V=-\rho/\varepsilon_0$.

## 2. Solution dans tout l'espace
Pour $\rho$ à support borné : $V(\vec r)=\dfrac1{4\pi\varepsilon_0}\displaystyle\int\frac{\rho(\vec r')\,d^3r'}{|\vec r-\vec r'|}$, car $\Delta(1/r)=-4\pi\delta$ ([[Distributions tempérées]]).

## 3. Gauss
$\oint\vec E\cdot d\vec S=Q_{int}/\varepsilon_0$. Boule uniforme de rayon $R$ : $E\propto r$ dedans, $E=Q/4\pi\varepsilon_0r^2$ dehors. Plan infini : $E=\sigma/2\varepsilon_0$.

## 4. Unicité
>[!tip]+ Sur un domaine **borné**, le problème de Dirichlet a au plus une solution. De même à l'extérieur d'un bord, si l'on impose $V\to0$ à l'infini.
>*Démonstration.* La différence $w$ de deux solutions est harmonique, nulle au bord (et à l'infini) : par le principe du maximum, $w=0$. $\square$

C'est ce qui justifie la méthode des images : charge devant un plan conducteur infini à la masse $\Rightarrow$ charge opposée symétrique.

## 5. Développement multipolaire
Pour $r$ grand : $V=\dfrac1{4\pi\varepsilon_0}\Big(\dfrac Qr+\dfrac{\vec p\cdot\hat r}{r^2}+O(r^{-3})\Big)$, $\vec p=\int\vec r'\rho\,d^3r'$.

## 6. Énergie
$U=\dfrac{\varepsilon_0}2\int E^2$. Condensateur plan : $C=\varepsilon_0S/e$ (effets de bord négligés).

Suite : [[Magnétostatique]] · [[Gravitation classique]]

## Pour continuer

- [[Magnétostatique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
