---
title: "Transformée de Fourier"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
  - "[[Séries de Fourier]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 03 Transformee de Fourier L1 L2|Maths 03 Transformee de Fourier L1 L2]]"
  - "[[Unified Science Fondamentale/Corpus/Maths 04 Distributions peigne et Poisson|Maths 04 Distributions peigne et Poisson]]"
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Transformée de Fourier

> [!abstract] Diagonaliser les translations et la dérivation
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)
- [[Séries de Fourier]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 03 Transformee de Fourier L1 L2|Maths 03 Transformee de Fourier L1 L2]]
- [[Unified Science Fondamentale/Corpus/Maths 04 Distributions peigne et Poisson|Maths 04 Distributions peigne et Poisson]]

> [!note] Note de référence existante : [[Transformée de Fourier]]

**Convention** : $\hat f(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}dx$, soit $(\alpha,\gamma)=(1,2\pi)$ dans le tableau de [[Maths 03 Transformee de Fourier L1 L2]] (unitaire). $\mathcal S$ : fonctions lisses à décroissance rapide.

## 1. Sur $L^1$
$\hat f$ est continue, $\|\hat f\|_\infty\le\|f\|_1$, et $\hat f(\xi)\to0$ (Riemann–Lebesgue).

## 2. Dérivation
$\widehat{f'}=2\pi i\xi\hat f$ et $(\hat f)'=\widehat{-2\pi ixf}$. Donc $\mathcal S$ est stable.

## 3. La gaussienne
>[!tip]+ $g(x)=e^{-\pi x^2}$ vérifie $\hat g=g$.
>*Démonstration.* $g'=-2\pi xg$. Par les règles précédentes, $\hat g'=-2\pi\xi\hat g$, et $\hat g(0)=\int g=1$. $\square$

## 4. Inversion
>[!tip]+ Pour $f\in\mathcal S$ : $f(x)=\int\hat f(\xi)e^{2\pi ix\xi}d\xi$.
>*Démonstration.* Fubini donne $\int\hat f(\xi)g(\varepsilon\xi)e^{2\pi ix\xi}d\xi=\int f(x+\varepsilon y)\,g(y)\,dy$. Faire $\varepsilon\to0$ (convergence dominée). $\square$

## 5. Plancherel
>[!tip]+ $\|\hat f\|_2=\|f\|_2$.
>*Démonstration.* Sur $\mathcal S$ : $\int\hat f\,\overline{\hat f}=\int f(x)\overline{\int\hat f(\xi)e^{2\pi ix\xi}d\xi}\,dx=\int|f|^2$. Puis prolongement par densité à $L^2$. $\square$

Ensuite $\mathcal F^2f(x)=f(-x)$, donc $\mathcal F^4=I$ : le spectre est dans $\{1,-i,-1,i\}$.

## 6. Table
| $f$ | $\hat f$ |
|---|---|
| $\mathbf 1_{[-a,a]}$ | $\sin(2\pi a\xi)/\pi\xi$ |
| $e^{-a\lvert x\rvert}$ | $\dfrac{2a}{a^2+4\pi^2\xi^2}$ |
| $e^{-\pi x^2/s^2}$ | $s\,e^{-\pi s^2\xi^2}$ |

[[Convolution]] · [[Inégalité de Heisenberg]] · suite : [[Distributions tempérées]]

## Pour continuer

- [[Inégalité de Heisenberg]]
- [[Distributions tempérées]]
- [[Spectroscopie infrarouge FTIR]]
- [[Transformée de Fourier discrète et FFT]]
- [[Optique de Fourier et cohérence]]
- [[Cristallographie et diffraction]]

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
