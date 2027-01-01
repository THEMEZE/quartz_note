---
title: "Optique de Fourier et cohérence"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Optique ondulatoire]]"
  - "[[Transformée de Fourier (fiche)|Transformée de Fourier]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Optique de Fourier et cohérence

> [!abstract] Abbe, filtrage, Van Cittert-Zernike, cohérence
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Optique ondulatoire]] (n2)
- [[Transformée de Fourier (fiche)|Transformée de Fourier]] (n2)

**Concours :** composition de physique, leçons « Diffraction de Fraunhofer », « Interférométrie », « Microscopies optiques ». Programme : diffraction, interférences, cohérence, optique de Fourier.

## 1. Cours : diffraction et filtrage
Une transmittance $t(x)$ éclairée en onde plane donne, dans le plan focal image d'une lentille ($f$), l'amplitude $A(X)\propto\hat t(X/\lambda f)$ : une [[Transformée de Fourier (fiche)|Transformée de Fourier]] (fréquence spatiale $u=X/\lambda f=\sin\theta/\lambda$). Le montage « 4f » inverse l'opération : **filtrer le plan de Fourier** modifie l'image (passe-bas, strioscopie, **contraste de phase**).
Théorie d'Abbe : une structure de pas $p$ n'est résolue que si l'objectif capte au moins les ordres $0,\pm1$ : $p>\lambda/NA$.

## 2. Cours : cohérence
**Temporelle.** Wiener–Khinchin : le spectre est la transformée de Fourier de la fonction d'autocorrélation du champ. Le contraste d'un Michelson est $V(\delta)=|\gamma(\delta/c)|$ ; la longueur de cohérence est $\ell_c\sim\lambda^2/\Delta\lambda$.
**Spatiale.** Van Cittert–Zernike : le contraste en deux points à distance $b$ est le module de la transformée de Fourier de l'intensité de la source. Pour une source fente d'ouverture angulaire $\theta$ : $V=|\mathrm{sinc}(\pi\theta b/\lambda)|$ ; pour un disque, premier zéro en $b=1{,}22\lambda/\theta$.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : Young et source étendue**
>Fentes d'Young distantes de $a=1$ mm, source fente de largeur $s$ à $D=1$ m, $\lambda=0{,}55$ µm. Pour quelle largeur $s$ les franges disparaissent-elles pour la première fois ?

>[!success]- Solution
>$\theta=s/D$, $b=a$ : $V=|\mathrm{sinc}(\pi sa/\lambda D)|=0$ pour $sa/\lambda D=1$, soit $s=\lambda D/a=0{,}55$ mm. Pour $s=0{,}28$ mm, $V=2/\pi\approx0{,}64$.

>[!question]+ **Ex. 2 — ★★ astucieux : le diamètre de Bételgeuse**
>Michelson et Pease (1920) observent la disparition des franges à $b=3{,}07$ m ($\lambda\approx570$ nm). Déduire le diamètre angulaire.

>[!success]- Solution
>Disque uniforme : $\theta=1{,}22\lambda/b=2{,}27\times10^{-7}$ rad $=0{,}047''$. À la distance d'environ $550$ années-lumière, cela donne un rayon stellaire de l'ordre de $10^3$ rayons solaires. On mesure ainsi la taille d'un objet que l'on ne peut pas résoudre à l'œil, en jouant uniquement sur la **cohérence spatiale**.

>[!question]+ **Ex. 3 — ★★★ problème : filtrage d'une grille (Abbe)**
>Grille $t(x)=\tfrac12+\tfrac12\cos(2\pi x/p)$. Décrire l'image donnée par un 4f si l'on garde (a) tous les ordres, (b) l'ordre 0 seul, (c) les ordres $0$ et $+1$.

>[!success]- Solution
>Amplitudes dans le plan de Fourier : $\tfrac12$ (ordre 0), $\tfrac14$ (ordres $\pm1$). (a) image identique à l'objet. (b) $I=\tfrac14$ uniforme : contraste nul. (c) $I=\big|\tfrac12+\tfrac14e^{i\kappa x}\big|^2=\tfrac5{16}+\tfrac14\cos\kappa x$ : même période mais contraste $V=0{,}8$. Garder $0$ et $\pm1$ donne la période exacte ; sans l'ordre $\pm1$, aucune information sur $p$.

>[!question]+ **Ex. 4 — ★★★ docteur : contraste de phase (Zernike)**
>Objet de phase pur $t=e^{i\phi(x)}$, $\phi=\phi_0\cos\kappa x$, $\phi_0\ll1$. Comparer l'image sans filtre et avec une lame déphasant l'ordre 0 de $\pi/2$.

>[!success]- Solution
>$t\simeq1+i\phi_0\cos\kappa x$. Sans filtre, $I=1+\phi_0^2\cos^2\kappa x$ : invisible au premier ordre (objet transparent). Avec lame, l'ordre 0 devient $i$ : $A=i(1+\phi_0\cos\kappa x)$, donc $I\simeq1+2\phi_0\cos\kappa x$, **linéaire** en $\phi$. Le contraste atteint $2\phi_0$ : on voit la phase. C'est le principe du microscope à contraste de phase (Zernike, prix Nobel 1953).

## 4. Pièges et attendus
- Distinguer cohérence temporelle (largeur spectrale) et spatiale (taille de source).
- Toujours préciser le plan : objet, plan de Fourier (spots), image.

[[Optique ondulatoire]] · [[Transformée de Fourier (fiche)|Transformée de Fourier]] · [[Spectroscopie infrarouge FTIR]] · [[Inégalité de Heisenberg]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
