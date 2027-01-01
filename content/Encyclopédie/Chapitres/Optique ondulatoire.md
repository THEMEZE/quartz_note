---
title: "Optique ondulatoire"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Physique des ondes]]"
  - "[[Optique géométrique]]"
related: []
sources: []
paths:
  - "[[Parcours C]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Optique ondulatoire

> [!abstract] Diffraction, interférences, polarisation
> **Ondes, optique et électromagnétisme** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Physique des ondes]] (n2)
- [[Optique géométrique]] (n1)

## 1. Interférences
Deux ondes cohérentes de même polarisation : $I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$.
>[!example]- Young
>Fentes distantes de $a$, écran à $D\gg a$ : différence de marche $\simeq ax/D$, interfrange $\lambda D/a$.

## 2. Réseau de $N$ traits
$\varphi=\dfrac{2\pi a}{\lambda}(\sin\theta-\sin i)$. La somme géométrique $\sum_{n=0}^{N-1}e^{in\varphi}$ donne
$$I=I_1\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}.$$
Maxima principaux en $a(\sin\theta-\sin i)=m\lambda$, d'intensité $N^2I_1$. Pouvoir de résolution : $\lambda/\Delta\lambda=|m|N$.

## 3. Diffraction de Fraunhofer
Loin de l'écran (ou au foyer d'une lentille), l'amplitude est la [[Transformée de Fourier (fiche)|Transformée de Fourier]] de la transmittance. Fente de largeur $a$ :
$$\int_{-a/2}^{a/2}e^{-2\pi i\nu x}dx=a\,\frac{\sin\pi\nu a}{\pi\nu a},\qquad\nu=\frac{\sin\theta}\lambda.$$
Premier zéro : $\sin\theta=\lambda/a$. Plus la fente est étroite, plus la tache est large ([[Inégalité de Heisenberg]]).

## 4. Résolution
Ouverture circulaire : critère de Rayleigh $\theta\simeq1{,}22\,\lambda/D$ (zéro d'une fonction de Bessel, admis).

## 5. Polarisation
Malus : $I=I_0\cos^2\alpha$ (projection de l'amplitude).

Suite : [[Optique électromagnétique]] · [[Spectroscopie infrarouge FTIR]]

## Pour continuer

- [[Optique électromagnétique]]
- [[Optique de Fourier et cohérence]]

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours N]] — Physique pour l'agrégation
