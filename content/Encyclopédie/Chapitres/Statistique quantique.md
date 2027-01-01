---
title: "Statistique quantique"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Ensembles statistiques]]"
  - "[[Formalisme quantique]]"
related: []
sources: []
paths:
  - "[[Parcours D]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Statistique quantique

> [!abstract] Bose–Einstein, Fermi–Dirac
> **Thermodynamique et physique statistique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Ensembles statistiques]] (n3)
- [[Formalisme quantique]] (n3)

## 1. Occupations (particules sans interaction)
$$n(\varepsilon)=\frac{1}{e^{\beta(\varepsilon-\mu)}\mp1}\quad(-\text{ bosons},\ +\text{ fermions}).$$
>[!tip]+ *Démonstration.* Par mode, $\Xi=\sum_ne^{-\beta(\varepsilon-\mu)n}$ avec $n\in\mathbb N$ (et $\mu<\varepsilon$) ou $n\in\{0,1\}$ ; puis $\langle n\rangle=kT\,\partial_\mu\ln\Xi$. $\square$

Limite $n(\varepsilon)\ll1$ : Boltzmann.

## 2. Fermions de spin ½ à $T=0$
Les états jusqu'à $k_F$ sont pleins : $n=2\cdot\dfrac{4\pi k_F^3/3}{(2\pi)^3}$, d'où $E_F=\dfrac{\hbar^2}{2m}(3\pi^2n)^{2/3}$.

## 3. Bose–Einstein (gaz homogène 3D, bosons sans spin)
La densité des états excités est bornée par sa valeur en $\mu=0$ ; au-delà, le fondamental se peuple macroscopiquement : seuil $n\lambda_T^3=\zeta(3/2)\approx2{,}612$.

## 4. Photons
$\mu=0$ : $u(\nu)=\dfrac{8\pi h\nu^3}{c^3}\dfrac1{e^{h\nu/k_BT}-1}$ (Planck).

[[Seconde quantification]] · [[Ensembles statistiques]]

## Pour continuer

- [[Phonons et capacités thermiques]]
- [[Électrons dans les solides]]

## Parcours

- [[Parcours D]] — De la thermodynamique aux gaz quantiques
- [[Parcours N]] — Physique pour l'agrégation
