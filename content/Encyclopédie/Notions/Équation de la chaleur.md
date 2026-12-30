---
title: "Équation de la chaleur"
type: notion
domaine: "Thermodynamique et physique statistique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
  - "[[Séries de Fourier]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Calcul 02 Equation de la chaleur et schemas|Calcul 02 Equation de la chaleur et schemas]]"
paths:
  - "[[Parcours J]]"
  - "[[Parcours K]]"
tags:
  - encyclopedie
  - notion
---

# Équation de la chaleur

> [!abstract] Diffusion résolue par Fourier
> **Thermodynamique et physique statistique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)
- [[Séries de Fourier]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Calcul 02 Equation de la chaleur et schemas|Calcul 02 Equation de la chaleur et schemas]]

Références : [[Calcul 02 Equation de la chaleur et schemas]]. $\partial_tu=D\,\partial_x^2u$, $D>0$.

## 1. Sur la droite
Par [[Transformée de Fourier (fiche)|Transformée de Fourier]] : $\partial_t\hat u=-4\pi^2D\xi^2\hat u$, donc $\hat u=e^{-4\pi^2D\xi^2t}\hat u_0$ et
$$u=G_t*u_0,\qquad G_t(x)=\frac{e^{-x^2/4Dt}}{\sqrt{4\pi Dt}}.$$
>[!tip]+ Si $u_0$ est continue bornée, $u(x,t)\to u_0(x)$ quand $t\to0^+$.
>*Démonstration.* $G_t\ge0$, $\int G_t=1$, et la masse hors de $[-\delta,\delta]$ tend vers 0. Découper $\int G_t(y)\,[u_0(x-y)-u_0(x)]\,dy$. $\square$

Conséquences : lissage instantané ($u\in C^\infty$ pour $t>0$), vitesse de propagation infinie, irréversibilité.

## 2. Principe du maximum
>[!tip]+ Sur $[0,L]\times[0,T]$, une solution atteint son maximum au temps initial ou au bord.
>*Démonstration.* Soit $v=u-\epsilon t$ : $\partial_tv-D\partial_x^2v=-\epsilon<0$. En un maximum intérieur (ou en $t=T$), $\partial_tv\ge0$ et $\partial_x^2v\le0$ : contradiction. Faire $\epsilon\to0$. $\square$

## 3. Sur un segment
Avec $u=0$ aux bords :
$$u=\sum_{n\ge1}b_ne^{-D(n\pi/L)^2t}\sin\frac{n\pi x}L.$$
Temps caractéristique du mode $n$ : $L^2/(Dn^2\pi^2)$. Unicité : $\frac d{dt}\int u^2=-2D\int(\partial_xu)^2\le0$.

## 4. Schéma explicite
$u_j^{k+1}=u_j^k+r(u_{j+1}^k-2u_j^k+u_{j-1}^k)$, $r=D\Delta t/\Delta x^2$. Un mode $e^{ij\theta}$ est multiplié par $1-4r\sin^2\frac\theta2$ : stabilité (von Neumann) ssi $r\le\tfrac12$.

![[chaleur.gif]]

## 5. Cousin quantique
$t\to it$ donne Schrödinger libre : mêmes modes, mais $|e^{-i\omega t}|=1$ : les modes ne sont pas amortis, les normes $H^s$ se conservent et l'évolution est réversible.

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
- [[Parcours K]] — Fourier, de la corde à la molécule
