---
title: "Transformée de Fourier discrète et FFT"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
related: []
sources: []
paths:
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Transformée de Fourier discrète et FFT

> [!abstract] L'algorithme en N log N
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)

## 1. Définition (convention NumPy)
$X_k=\sum_{n=0}^{N-1}x_ne^{-2\pi ikn/N}$.
>[!tip]+ Inverse : $x_n=\frac1N\sum_kX_ke^{2\pi ikn/N}$.
>*Démonstration.* $\sum_ke^{2\pi ik(n-m)/N}$ vaut $N$ si $n=m$, $0$ sinon (somme géométrique). $\square$

Parseval : $\sum|x_n|^2=\frac1N\sum|X_k|^2$.

## 2. Convolution circulaire
>[!tip]+ Si $z_n=\sum_mx_my_{n-m}$ (indices modulo $N$), alors $Z_k=X_kY_k$.
>*Démonstration.* Poser $j=n-m$ : la double somme se factorise. $\square$

Pour une convolution ordinaire, compléter de zéros jusqu'à au moins $N_x+N_y-1$.

## 3. Cooley–Tukey ($N$ pair)
Avec $E$, $O$ les TFD des indices pairs et impairs et $w=e^{-2\pi ik/N}$ : $X_k=E_k+wO_k$, $X_{k+N/2}=E_k-wO_k$. Pour $N=2^p$ : $T(N)=2T(N/2)+O(N)=O(N\log N)$, au lieu de $N^2$.

## 4. Échantillonnage
**Shannon** : un signal à spectre nul hors de $]-B,B[$ est déterminé par ses échantillons à la fréquence $f_e\ge2B$ ([[Distributions tempérées]]). Sinon : repliement. Observer une durée finie mélange les fréquences voisines (fuite spectrale) : résolution $\sim1/$durée.

[[Python — Atlas scientifique]] · [[Spectroscopie infrarouge FTIR]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
