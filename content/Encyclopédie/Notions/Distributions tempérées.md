---
title: "Distributions tempérées"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
related:
  - "[[Espace de Hilbert]]"
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 04 Distributions peigne et Poisson|Maths 04 Distributions peigne et Poisson]]"
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Distributions tempérées

> [!abstract] Dirac, dérivées faibles, peigne et formule de Poisson
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 04 Distributions peigne et Poisson|Maths 04 Distributions peigne et Poisson]]

Référence : [[Maths 04 Distributions peigne et Poisson]]. Convention de [[Transformée de Fourier (fiche)|Transformée de Fourier]].

## 1. Définition
$T\in\mathcal S'$ : forme linéaire continue sur $\mathcal S$. Opérations par dualité :
$$\langle T',\varphi\rangle=-\langle T,\varphi'\rangle,\qquad\langle\hat T,\varphi\rangle=\langle T,\hat\varphi\rangle.$$

## 2. Exemples calculés
- $H'=\delta$ : $-\int_0^\infty\varphi'=\varphi(0)$.
- $\hat\delta=1$ : $\langle\delta,\hat\varphi\rangle=\hat\varphi(0)=\int\varphi$.
- $\hat 1=\delta$ : $\int\hat\varphi=\varphi(0)$ par inversion.
- $\frac{d^2}{dx^2}\frac{|x|}2=\delta$ : fonction de Green en dimension 1.

## 3. Formule de Poisson
>[!tip]+ Pour $f\in\mathcal S$ : $\sum_{n\in\mathbb Z}f(x+n)=\sum_{m\in\mathbb Z}\hat f(m)\,e^{2\pi imx}$.
>*Démonstration.* Le membre de gauche $F$ est lisse et 1-périodique. Son coefficient de Fourier d'ordre $m$ est $\int_0^1\sum_nf(x+n)e^{-2\pi imx}dx=\hat f(m)$. La série de Fourier de $F$ converge uniformément ([[Séries de Fourier]]). $\square$

En distributions : le peigne $\sum\delta_n$ est sa propre transformée.

## 4. Échantillonnage
Échantillonner à la cadence $f_e$ périodise le spectre de période $f_e$. Si le support de $\hat f$ est dans $]-B,B[$ et $f_e\ge2B$, les copies ne se recouvrent pas, et
$$f(t)=\sum_nf\Big(\frac n{f_e}\Big)\mathrm{sinc}_\pi(f_et-n),\qquad\mathrm{sinc}_\pi u=\frac{\sin\pi u}{\pi u}$$
(convergence dans $L^2$).

[[Transformée de Fourier discrète et FFT]] · suite : [[Équation de la chaleur]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Espace de Hilbert]]

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
