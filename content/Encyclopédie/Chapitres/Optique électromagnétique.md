---
title: "Optique électromagnétique"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Électromagnétisme]]"
  - "[[Optique ondulatoire]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Optique électromagnétique

> [!abstract] Milieux matériels, dispersion
> **Ondes, optique et électromagnétisme** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Électromagnétisme]] (n3)
- [[Optique ondulatoire]] (n2)

Convention $e^{-i\omega t}$.

## 1. Milieu linéaire isotrope (non magnétique)
$P=\varepsilon_0\chi(\omega)E$, $n^2(\omega)=1+\chi(\omega)$, $k=n\omega/c$. $\mathrm{Im}\,n>0$ : absorption.

## 2. Drude–Lorentz (modèle)
L'électron lié vérifie $\ddot x+\gamma\dot x+\omega_0^2x=-eE/m$ ([[Oscillateur harmonique]]), d'où
$$\chi=\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega},\quad\omega_p^2=\frac{Ne^2}{m\varepsilon_0}.$$
La causalité impose les relations de Kramers–Kronig (admises).

## 3. Fresnel, incidence normale
Continuité de $E$ et $B$ tangentiels : $1+r=t$ et $n_1(1-r)=n_2t$, donc $r=\dfrac{n_1-n_2}{n_1+n_2}$, $R=|r|^2$. Verre/air : environ 4 %.

## 4. Brewster
$\tan i_B=n_2/n_1$ : la polarisation dans le plan d'incidence n'est pas réfléchie.

[[Optique ondulatoire]] · [[Optique non linéaire et solitons]]

## Pour continuer

- [[Optique non linéaire et solitons]]
