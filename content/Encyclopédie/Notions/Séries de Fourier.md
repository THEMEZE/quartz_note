---
title: "Séries de Fourier"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 03 Transformee de Fourier L1 L2|Maths 03 Transformee de Fourier L1 L2]]"
  - "[[Unified Science Fondamentale/Épicycles et séries de Fourier|Épicycles et séries de Fourier]]"
  - "[[Unified Science Fondamentale/Corde de Melde etude complete|Corde de Melde etude complete]]"
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Séries de Fourier

> [!abstract] Base orthonormée des fonctions périodiques
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 03 Transformee de Fourier L1 L2|Maths 03 Transformee de Fourier L1 L2]]
- [[Unified Science Fondamentale/Épicycles et séries de Fourier|Épicycles et séries de Fourier]]
- [[Unified Science Fondamentale/Corde de Melde etude complete|Corde de Melde etude complete]]

Références : [[Maths 03 Transformee de Fourier L1 L2]], [[Épicycles et séries de Fourier]]. Période $2\pi$, $e_n(x)=e^{inx}$,
$$c_n(f)=\frac1{2\pi}\int_0^{2\pi}f(x)e^{-inx}dx,\qquad S_Nf=\sum_{|n|\le N}c_ne_n.$$

## 1. Bessel
$S_Nf$ est la projection orthogonale de $f\in L^2$ sur $\mathrm{Vect}(e_{-N},\dots,e_N)$ pour $\langle f,g\rangle=\frac1{2\pi}\int\bar fg$. Donc $\sum|c_n|^2\le\|f\|^2$.

## 2. Fejér
>[!tip]+ Si $f$ est continue périodique, les moyennes $\sigma_N=\frac1N\sum_{k<N}S_kf$ convergent uniformément vers $f$.
>*Démonstration.* $\sigma_Nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-t)K_N(t)\,dt$ avec $K_N(t)=\frac1N\Big(\frac{\sin Nt/2}{\sin t/2}\Big)^2\ge0$, de moyenne 1, et $K_N\to0$ uniformément hors de tout voisinage de $0$. Découper l'intégrale de $f(x-t)-f(x)$ et utiliser la continuité uniforme. $\square$

## 3. Parseval
>[!tip]+ $(e_n)$ est une base hilbertienne : $\|f\|^2=\sum|c_n|^2$.
>*Démonstration.* Fejér donne la densité des polynômes trigonométriques dans les fonctions continues, elles-mêmes denses dans $L^2$. $\square$

## 4. Convergence uniforme
>[!tip]+ Si $f$ est $C^1$ périodique, $S_Nf\to f$ uniformément.
>*Démonstration.* $c_n(f')=in\,c_n(f)$, donc par Cauchy–Schwarz $\sum_{n\ne0}|c_n|\le\big(\sum n^{-2}\big)^{1/2}\|f'\|<\infty$. La série converge normalement, et sa somme a les mêmes coefficients que $f$. $\square$

## 5. Gibbs
Pour le signal carré $\pm1$, le maximum de $S_Nf$ tend vers $\frac2\pi\int_0^\pi\frac{\sin t}t\,dt\approx1{,}179$ : dépassement d'environ 9 % du saut, qui ne disparaît pas.

## 6. Exemple
$\mathrm{sgn}(\sin x)=\frac4\pi\sum_{k\ge0}\frac{\sin(2k+1)x}{2k+1}$ ; Parseval donne $\sum(2k+1)^{-2}=\pi^2/8$.

![[fourier.gif]]

[[Labo — Fourier]] · suite : [[Transformée de Fourier (fiche)|Transformée de Fourier]]

## Pour continuer

- [[Transformée de Fourier (fiche)|Transformée de Fourier]]
- [[Labo — Fourier]]
- [[Équation de la chaleur]]

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
