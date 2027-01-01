---
title: "Électromagnétisme"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Magnétostatique]]"
  - "[[Physique des ondes]]"
related:
  - "[[Forme différentielle]]"
  - "[[Théories de jauge]]"
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Électromagnétisme

> [!abstract] Maxwell, énergie, rayonnement
> **Ondes, optique et électromagnétisme** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Magnétostatique]] (n2)
- [[Physique des ondes]] (n2)

## 1. Maxwell
$$\nabla\cdot E=\tfrac{\rho}{\varepsilon_0},\ \nabla\cdot B=0,\ \nabla\times E=-\partial_tB,\ \nabla\times B=\mu_0j+\mu_0\varepsilon_0\partial_tE.$$
La divergence de la dernière impose $\partial_t\rho+\nabla\cdot j=0$ : c'est la raison du courant de déplacement.

## 2. Potentiels et jauge
$B=\nabla\times A$, $E=-\nabla\phi-\partial_tA$. Invariance : $A\to A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$. En jauge de Lorenz, $\Box A=\mu_0j$ et $\Box\phi=\rho/\varepsilon_0$, avec $\Box=c^{-2}\partial_t^2-\Delta$.

## 3. Ondes
Dans le vide, $\Box E=0$ avec $c=1/\sqrt{\mu_0\varepsilon_0}$.
>[!tip]+ Une onde plane $E=E_0e^{i(k\cdot r-\omega t)}$ vérifie $\omega=c|k|$, $k\cdot E_0=0$ et $B=\hat k\times E/c$.
>*Démonstration.* $\Box E=0$ donne la dispersion ; $\nabla\cdot E=0$ donne $k\cdot E_0=0$ ; Faraday donne $ik\times E=i\omega B$. $\square$

## 4. Bilan d'énergie (Poynting)
>[!tip]+ $\partial_tu+\nabla\cdot S=-j\cdot E$, $u=\frac{\varepsilon_0E^2}2+\frac{B^2}{2\mu_0}$, $S=E\times B/\mu_0$.
>*Démonstration.* $\partial_tu=\varepsilon_0E\cdot\partial_tE+B\cdot\partial_tB/\mu_0=E\cdot(\nabla\times B)/\mu_0-j\cdot E-B\cdot(\nabla\times E)/\mu_0$, et $\nabla\cdot(E\times B)=B\cdot(\nabla\times E)-E\cdot(\nabla\times B)$. $\square$

Suite : [[Électrodynamique relativiste]] · [[Physique des ondes]]

## Pour continuer

- [[Optique électromagnétique]]
- [[Optique quantique]]
- [[Électrodynamique relativiste]]
- [[Champs classiques]]
- [[Rayonnement dipolaire et propagation guidée]]
- [[Milieux matériels, conducteurs et plasmas]]

## Notions liées

- [[Forme différentielle]]
- [[Théories de jauge]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours N]] — Physique pour l'agrégation
