---
title: "Optique non linéaire et solitons"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Optique électromagnétique]]"
  - "[[Équations différentielles]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Optique non linéaire et solitons

> [!abstract] Kerr, harmoniques, NLS
> **Ondes, optique et électromagnétisme** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Optique électromagnétique]] (n3)
- [[Équations différentielles]] (n1)

## 1. Polarisation
$P=\varepsilon_0(\chi^{(1)}E+\chi^{(2)}E^2+\chi^{(3)}E^3+\dots)$ (scalaire, instantanée).
- $\chi^{(2)}$, nul si centrosymétrie : $\cos^2\omega t$ contient $2\omega$, second harmonique (efficace si accord de phase $k_{2\omega}=2k_\omega$).
- $\chi^{(3)}$ : effet Kerr, $n=n_0+n_2I$.

## 2. NLS (enveloppe lentement variable)
$$i\partial_zA+\tfrac12\partial_t^2A+|A|^2A=0$$
(forme adimensionnée, dispersion anomale).

## 3. Soliton
>[!tip]+ $A=\mathrm{sech}(t)\,e^{iz/2}$ est solution.
>*Démonstration.* $i\partial_zA=-A/2$ ; $\partial_t^2\mathrm{sech}=\mathrm{sech}-2\,\mathrm{sech}^3$ ; la somme avec $|A|^2A$ est nulle. $\square$

Dispersion et non-linéarité se compensent. La puissance $\int|A|^2dt$ se conserve.

[[Fluides quantiques de lumière]] · [[Schémas numériques pour les EDO]]

## Pour continuer

- [[Fluides quantiques de lumière]]
