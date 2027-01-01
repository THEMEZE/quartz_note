---
title: "Moment cinétique et spin"
type: chapitre
domaine: "Mécanique quantique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Dynamique quantique]]"
  - "[[Algèbre de Lie]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Moment cinétique et spin

> [!abstract] so(3), su(2), addition des moments
> **Mécanique quantique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Dynamique quantique]] (n3)
- [[Algèbre de Lie]] (n3)

Conventions : $[J_a,J_b]=i\hbar\,\varepsilon_{abc}J_c$, phases de Condon–Shortley. $J_\pm=J_x\pm iJ_y$.

## 1. Spectre
>[!tip]+ Les représentations irréductibles unitaires de dimension finie sont indexées par $j\in\tfrac12\mathbb N$ : $J^2=\hbar^2j(j+1)$, $J_z=\hbar m$, $m=-j,\dots,j$.
>*Démonstration.* $[J_z,J_\pm]=\pm\hbar J_\pm$ et $J^2=J_-J_++J_z^2+\hbar J_z$. Soit $|\chi\rangle$ de valeur propre maximale $\hbar j$ pour $J_z$ : $J_+\chi=0$, donc $J^2\chi=\hbar^2j(j+1)\chi$, et $J^2$ commute à $J_-$. Pour $\chi_k=J_-^k\chi$, on a $J_+J_-=J^2-J_z^2+\hbar J_z$, d'où
>$$\|J_-\chi_k\|^2=\hbar^2(k+1)(2j-k)\,\|\chi_k\|^2.$$
>La dimension étant finie, un $\chi_k$ non nul est annulé par $J_-$ : $k=2j\in\mathbb N$. Les $\chi_k$ engendrent un sous-espace stable, donc tout l'espace. $\square$

$$J_\pm|j,m\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle.$$

## 2. Orbital contre spin
$L=r\times p$ n'admet que $\ell$ entier : $L_z=-i\hbar\partial_\phi$ et l'univaluation imposent $m\in\mathbb Z$. Les harmoniques sphériques $Y_\ell^m$ forment une base de $L^2(S^2)$. Le spin n'a pas de fonction d'onde sur $S^2$.

## 3. Addition
$j_1\otimes j_2=\bigoplus_{J=|j_1-j_2|}^{j_1+j_2}J$ (dimensions : $\sum(2J+1)=(2j_1+1)(2j_2+1)$).
>[!example]- $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$
>$$|\tfrac32,\tfrac12\rangle=\sqrt{\tfrac23}\,|0,\uparrow\rangle+\sqrt{\tfrac13}\,|1,\downarrow\rangle,\qquad|\tfrac12,\tfrac12\rangle=\sqrt{\tfrac23}\,|1,\downarrow\rangle-\sqrt{\tfrac13}\,|0,\uparrow\rangle.$$
>Le premier s'obtient en appliquant $J_-$ à $|1,\uparrow\rangle$, le second par orthogonalité.

## 4. Spin–orbite
$L\cdot S=\tfrac12(J^2-L^2-S^2)$ est diagonal dans la base $|J,M\rangle$ : écart de structure fine.

## 5. Molécules : le rotateur rigide linéaire
Modèle : $H=L^2/2I$, $E_J=\dfrac{\hbar^2}{2I}J(J+1)$, dégénérescence $2J+1$. Avec un moment dipolaire permanent, $\Delta J=\pm1$ : raies d'absorption régulièrement espacées de $\hbar^2/I$, qui donnent $I$, donc, pour une molécule diatomique, la longueur de liaison via $I=\mu r^2$.

## Liens
[[Rotation en mécanique quantique]] · [[Vibrations moléculaires]] · [[Symétrie cachée SO(n+1)]]

## Pour continuer

- [[Atome d'hydrogène, structure fine et effet Zeeman]]
- [[Systèmes à deux niveaux et résonance]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
