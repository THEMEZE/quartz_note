---
title: "8. Pourquoi le Soleil couchant est orange"
tags: [atmosphere, beer-lambert, chapman]
---

## 8.1 Profil de densité
Équilibre hydrostatique $dP=-\rho g\,dz$, gaz parfait $\rho=PM/RT$. Pour $T$ constante :

$$
n(z)=n_0e^{-z/H},\qquad H=\frac{RT}{Mg}\simeq8{,}4\ \text{km à }288\ \text K.
$$

La colonne verticale $\int\rho\,dz=P_0/g$ est **exacte**, quel que soit $T(z)$.

## 8.2 Beer-Lambert
Sur $ds$, le faisceau perd la fraction $n\sigma\,ds$ :

$$
I=I_0\,e^{-\tau},\qquad\tau=\sigma(\lambda)\int n\,ds=\tau_0(\lambda)\,m(z).
$$

Hypothèses : diffusion incohérente, photons diffusés perdus pour le faisceau direct.

## 8.3 Masse d'air : la fonction de Chapman
Terre plane : $m=\sec z$, divergente à l'horizon. Atmosphère sphérique, observateur au sol, visée horizontale : l'altitude à la distance $s$ vaut $h(s)=\sqrt{R^2+s^2}-R\simeq s^2/2R$. Donc

$$
m(90^\circ)=\frac1H\int_0^\infty e^{-s^2/2RH}ds=\boxed{\sqrt{\frac{\pi R}{2H}}}.
$$

L'intégrale va de $0$ à $\infty$ (l'observateur est au point de tangence).

| $H$ (km) | formule | intégrale numérique |
|---|---|---|
| 7,4 | 36,8 | 36,8 |
| 8,0 | 35,4 | 35,4 |
| 8,4 | 34,4 | 34,5 |

La réfraction allonge le trajet : la formule empirique de Kasten et Young donne $m(90^\circ)\simeq37{,}9$ :

$$
m(z)=\left[\cos z+0{,}50572\,(96{,}07995-z)^{-1,6364}\right]^{-1}\quad(z\text{ en degrés}).
$$

Elle donne $m(89^\circ)\simeq26$, alors que $\sec89^\circ=57$.

## 8.4 La couleur
Avec $\tau_0$ du [[07-ciel-bleu|chapitre 7]] et $m=38$ :

| $\lambda$ (nm) | 450 | 520 | 650 |
|---|---|---|---|
| $I/I_0$ | $2{,}3\times10^{-4}$ | $1{,}0\times10^{-2}$ | $0{,}15$ |

![[couleurs_soleil.png]]

La teinte calculée (spectre de Planck, extinction Rayleigh, colorimétrie CIE) passe du blanc chaud au zénith à l'orange soutenu à l'horizon.

## 8.5 Ce que Rayleigh seul ne contient pas
- **Ozone** (bandes de Chappuis, autour de 600 nm) : faible au zénith, sensible en visée rasante ; il contribue au bleu du ciel crépusculaire.
- **Aérosols** (Mie, taille $\sim\lambda$) : $\tau_a\propto\lambda^{-\gamma_a}$ avec $\gamma_a$ entre 0 et 2. Ils rougissent ou ternissent, et donnent les halos blanchâtres.
- **Diffusion multiple** : équation de transfert

$$
\mu\frac{dI_\lambda}{d\tau}=I_\lambda-\frac{\varpi}{4\pi}\int p(\Omega,\Omega')I_\lambda(\Omega')\,d\Omega'\quad(\tau\text{ croissant vers le bas}).
$$

**Suite** : [[09-rayon-vert]]
