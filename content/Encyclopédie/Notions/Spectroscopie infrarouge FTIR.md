---
title: "Spectroscopie infrarouge FTIR"
type: notion
domaine: "Chimie et molécules"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
  - "[[Vibrations moléculaires]]"
related: []
sources: []
paths:
  - "[[Parcours K]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Spectroscopie infrarouge FTIR

> [!abstract] La transformée de Fourier dans l'instrument
> **Chimie et molécules** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)
- [[Vibrations moléculaires]] (n3)

## 1. Interféromètre de Michelson
Une composante de nombre d'onde $\tilde\nu$ interfère avec elle-même, déphasée de $2\pi\tilde\nu\delta$. Les fréquences différentes s'ajoutent en intensité :
$$I(\delta)=\int_0^\infty S(\tilde\nu)\,[1+\cos(2\pi\tilde\nu\delta)]\,d\tilde\nu$$
(à une constante près, séparatrice idéale). La partie variable est la transformée en cosinus de $S$ : on l'inverse ([[Transformée de Fourier (fiche)|Transformée de Fourier]]).

## 2. Résolution
Une course limitée à $|\delta|\le\delta_{max}$ multiplie par une porte, donc convolue le spectre par un sinus cardinal : résolution $\sim1/\delta_{max}$. L'**apodisation** réduit les rebonds au prix d'une raie élargie ([[Convolution]]).

## 3. Échantillonnage
Pas $\Delta\delta$ : pas de repliement si $\tilde\nu_{max}<1/(2\Delta\delta)$. Le calcul se fait par [[Transformée de Fourier discrète et FFT|FFT]].

## 4. Absorbance
$A=-\log_{10}(I/I_0)$, avec $I_0$ le spectre de référence. Beer–Lambert : $A=\varepsilon\,\ell\,c$ (solution diluée, lumière monochromatique).

## 5. Intérêt
Toutes les fréquences sont mesurées en même temps (avantage de Fellgett, quand le bruit vient du détecteur).

[[Vibrations moléculaires]]

## Pour continuer

- [[Spectroscopies et analyse structurale]]

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
- [[Parcours M]] — Mathématiques et chimie
