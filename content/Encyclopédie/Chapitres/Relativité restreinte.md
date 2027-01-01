---
title: "Relativité restreinte"
type: chapitre
domaine: "Relativité et gravitation"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanique du point]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related:
  - "[[Mécanique relativiste]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 06 - M3 - Cinématique relativiste & expérience de Michelson-Morle|L.P. 06 - M3 - Cinématique relativiste & expérience de ]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 07 - M0 - Dynamique relativiste|L.P. 07 - M0 - Dynamique relativiste]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
  - "[[Parcours E]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Relativité restreinte

> [!abstract] Lorentz, espace-temps, quadrivecteurs
> **Relativité et gravitation** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Mécanique du point]] (n1)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 06 - M3 - Cinématique relativiste & expérience de Michelson-Morle|L.P. 06 - M3 - Cinématique relativiste & expérience de ]]
- [[Aggregation Physique-Chimie/LP/L.P. 07 - M0 - Dynamique relativiste|L.P. 07 - M0 - Dynamique relativiste]]

Signature $-+++$, $x^\mu=(ct,x,y,z)$.

## 1. Postulats
Les lois ont la même forme dans tous les référentiels inertiels ; la vitesse $c$ y est la même.

## 2. Transformation de Lorentz ($1+1$ dimensions)
On admet que le changement de référentiel est linéaire et conserve $-c^2t^2+x^2$ (conséquence des postulats, avec l'homogénéité et l'isotropie).
>[!tip]+ Les transformations qui conservent l'orientation spatiale et le sens du temps sont les boosts $ct'=\mathrm{ch}\varphi\,ct-\mathrm{sh}\varphi\,x,\quad x'=-\mathrm{sh}\varphi\,ct+\mathrm{ch}\varphi\,x.$
>*Démonstration.* Il faut $\Lambda^T\eta\Lambda=\eta$. La première colonne $(a,b)$ vérifie $a^2-b^2=1$, $a>0$ : $a=\mathrm{ch}\varphi$, $b=-\mathrm{sh}\varphi$. La seconde, orthogonale et de norme $1$ pour $\eta$, est $(-\mathrm{sh}\varphi,\mathrm{ch}\varphi)$ (déterminant $1$). $\square$

L'origine mobile $x'=0$ donne $\beta=v/c=\mathrm{th}\varphi$, $\gamma=\mathrm{ch}\varphi$. Les **rapidités** s'ajoutent, d'où $\beta_{12}=\dfrac{\beta_1+\beta_2}{1+\beta_1\beta_2}$ (vitesses colinéaires). C'est un [[Groupe de Lie]] à un paramètre.

## 3. Temps propre
$d\tau^2=-ds^2/c^2$, soit $d\tau=dt/\gamma$.
>[!tip]+ Entre deux événements de genre temps, la ligne droite **maximise** le temps propre.
>*Démonstration.* Dans le référentiel où ils ont lieu au même point, $\tau=\int\sqrt{1-v^2/c^2}\,dt\le\Delta t$, égalité ssi $v=0$. $\square$

C'est le « paradoxe » des jumeaux : les deux lignes d'univers ne sont pas équivalentes.

## 4. Exemple : muons
Durée de vie propre $\approx2{,}2\ \mu$s. À $v=0{,}995c$, $\gamma\approx10$ : le trajet moyen passe d'environ $0{,}66$ km à $6{,}6$ km.

Suite : [[Mécanique relativiste]] · [[Géodésique]]

## Pour continuer

- [[Mécanique relativiste]]
- [[Électrodynamique relativiste]]
- [[Relativité générale]]
- [[Théorie quantique des champs]]

## Notions liées

- [[Mécanique relativiste]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours N]] — Physique pour l'agrégation
