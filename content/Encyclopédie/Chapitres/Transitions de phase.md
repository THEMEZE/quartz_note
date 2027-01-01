---
title: "Transitions de phase"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Ensembles statistiques]]"
related: []
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 15 - T2 - Transitions de phase|L.P. 15 - T2 - Transitions de phase]]"
paths:
  - "[[Parcours D]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Transitions de phase

> [!abstract] Paramètre d'ordre, criticalité
> **Thermodynamique et physique statistique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Ensembles statistiques]] (n3)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 15 - T2 - Transitions de phase|L.P. 15 - T2 - Transitions de phase]]

Une transition est une non-analyticité de l'énergie libre par site **à la limite thermodynamique** : un système fini n'en a pas.

## 1. Clapeyron
Coexistence : $g_1(T,P)=g_2(T,P)$. En différentiant : $-s_1dT+v_1dP=-s_2dT+v_2dP$, d'où
$$\frac{dP}{dT}=\frac{\Delta s}{\Delta v}=\frac{L}{T\,\Delta v}.$$

## 2. Ising 1D : pas de transition pour $T>0$
$H=-J\sum s_is_{i+1}-h\sum s_i$, chaîne périodique. $Z=\mathrm{tr}\,T^N$ avec $T_{ss'}=e^{\beta(Jss'+h(s+s')/2)}$, de valeurs propres
$$\lambda_\pm=e^{\beta J}\cosh\beta h\pm\sqrt{e^{2\beta J}\sinh^2\beta h+e^{-2\beta J}}.$$
Donc $f=-k_BT\ln\lambda_+$, analytique pour $T>0$ : aimantation nulle à $h=0$.

## 3. Champ moyen
Chaque spin voit $h+zJm$ ($z$ voisins) : $m=\tanh\beta(h+zJm)$. À $h=0$, une solution non nulle existe ssi $k_BT<k_BT_c=zJ$. Près de $T_c$, $\tanh x\approx x-x^3/3$ donne $m^2\approx3(1-T/T_c)$ : exposant $\beta=\tfrac12$.

## 4. Ce que le champ moyen manque
En 1D il prédit une transition inexistante. En 2D (Onsager, réseau carré, admis) : $k_BT_c=2J/\ln(1+\sqrt2)\approx2{,}269\,J$, au lieu de $4J$, et $\beta=1/8$.

## 5. Landau
$F=F_0+a(T-T_c)m^2+bm^4$ : mêmes exposants de champ moyen. Les fluctuations deviennent négligeables au-dessus de la dimension critique 4 ([[Renormalisation]]).

[[Méthode de Monte-Carlo]] · [[Modèle standard]] (brisure de symétrie)

## Pour continuer

- [[Corps purs et mélanges binaires]]

## Parcours

- [[Parcours D]] — De la thermodynamique aux gaz quantiques
- [[Parcours N]] — Physique pour l'agrégation
