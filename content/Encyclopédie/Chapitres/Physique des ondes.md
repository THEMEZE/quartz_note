---
title: "Physique des ondes"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Oscillateurs]]"
  - "[[Analyse de Fourier]]"
related:
  - "[[Mécanique des fluides]]"
sources:
  - "[[Physique/IPSA/ipsa-physique-ondes/index|index]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Physique des ondes

> [!abstract] Corde, acoustique, interfaces, impédance
> **Ondes, optique et électromagnétisme** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Oscillateurs]] (n1)
- [[Analyse de Fourier]] (n2)

## Contenu déjà rédigé

- [[Physique/IPSA/ipsa-physique-ondes/index|index]]

## 1. Équation de la corde
Petites pentes, tension $T$, masse linéique $\mu$ : $\mu\,\partial_t^2u=T\,\partial_x^2u$, donc $c=\sqrt{T/\mu}$.

## 2. Solution de d'Alembert
>[!tip]+ $u(x,t)=\dfrac{u_0(x-ct)+u_0(x+ct)}2+\dfrac1{2c}\displaystyle\int_{x-ct}^{x+ct}v_0$.
>*Démonstration.* En variables $\xi=x-ct$, $\eta=x+ct$, l'équation devient $\partial_\xi\partial_\eta u=0$, donc $u=f(\xi)+g(\eta)$ ; les conditions initiales fixent $f,g$. $\square$

## 3. Énergie
$E=\int\big(\tfrac\mu2u_t^2+\tfrac T2u_x^2\big)dx$. On a $\dot E=[T\,u_tu_x]$ aux bords : conservée si la corde est fixée.

## 4. Modes propres
Fixée en $0$ et $L$ : $\sin\frac{n\pi x}L\cos(\omega_nt+\varphi_n)$, $f_n=nc/2L$ ([[Séries de Fourier]]).

## 5. Réflexion à une jonction
Impédances $Z_i=\sqrt{T\mu_i}$. La continuité de $u$ donne $1+r=t$ ; celle de la force $T\partial_xu$ donne $Z_1(1-r)=Z_2t$. D'où
$$r=\frac{Z_1-Z_2}{Z_1+Z_2},\quad t=\frac{2Z_1}{Z_1+Z_2},\quad r^2+\frac{Z_2}{Z_1}t^2=1.$$

## 6. Dispersion
$\omega(k)$ non linéaire : vitesse de phase $\omega/k$, vitesse de groupe $d\omega/dk$. Un paquet étroit autour de $k_0$ a son enveloppe transportée à $\omega'(k_0)$ (développement au premier ordre).

## 7. Acoustique
$c^2=(\partial P/\partial\rho)_S$ ; gaz parfait $c=\sqrt{\gamma RT/M}$, environ $340$ m/s dans l'air à 15 °C.

Suite : [[Optique géométrique]] · [[Électromagnétisme]]

## Pour continuer

- [[Optique ondulatoire]]
- [[Électromagnétisme]]
- [[Fondements de la mécanique quantique]]
- [[Rayonnement dipolaire et propagation guidée]]
- [[Milieux matériels, conducteurs et plasmas]]

## Notions liées

- [[Mécanique des fluides]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours N]] — Physique pour l'agrégation
