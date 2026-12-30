---
title: "Espace de Hilbert"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
  - "[[Analyse]]"
related:
  - "[[Formalisme quantique]]"
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours D]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Espace de Hilbert

> [!abstract] Espace préhilbertien complet, projecteurs, bases
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)
- [[Analyse]] (n1)

Espace préhilbertien complet. Convention physique : $\langle x,y\rangle$ est linéaire en $y$.

## 1. Cauchy–Schwarz
>[!tip]+ $|\langle x,y\rangle|\le\|x\|\,\|y\|$.
>*Démonstration.* Pour $x\ne0$, développer $0\le\|y-\frac{\langle x,y\rangle}{\|x\|^2}x\|^2=\|y\|^2-\frac{|\langle x,y\rangle|^2}{\|x\|^2}$. $\square$

## 2. Projection
>[!tip]+ Si $F$ est un sous-espace fermé, tout $x$ s'écrit de façon unique $x=p+n$, $p\in F$, $n\in F^\perp$.
>*Démonstration.* Une suite de $F$ minimisant $\|x-y\|$ est de Cauchy (identité du parallélogramme) ; sa limite $p$ est dans $F$, et l'optimalité donne $x-p\perp F$. Unicité : $F\cap F^\perp=\{0\}$. $\square$

## 3. Riesz
>[!tip]+ Toute forme linéaire continue s'écrit $\ell(x)=\langle v,x\rangle$, avec un unique $v$.
>*Démonstration.* Si $\ell\ne0$, prendre $n\in(\ker\ell)^\perp$ avec $\ell(n)=1$. Alors $x-\ell(x)n\in\ker\ell$, d'où $\langle n,x\rangle=\ell(x)\|n\|^2$ et $v=n/\|n\|^2$. $\square$

C'est la correspondance $|v\rangle\leftrightarrow\langle v|$ de Dirac.

## 4. Bases
Dans un Hilbert séparable, il existe une base orthonormée au plus dénombrable $(e_n)$ et $\|x\|^2=\sum|\langle e_n,x\rangle|^2$ (Parseval). Exemples : $\ell^2$, $L^2$ avec les exponentielles de Fourier ([[Séries de Fourier]]).

## 5. Théorème spectral (dimension finie)
>[!tip]+ Un opérateur auto-adjoint a une base orthonormée de vecteurs propres, à valeurs propres réelles.
>*Démonstration.* Sur $\mathbb C$, il existe $Av=\lambda v$ ; $\lambda\|v\|^2=\langle v,Av\rangle$ est réel. $v^\perp$ est stable par $A$ ; récurrence. $\square$

En dimension infinie (admis), le spectre peut être continu et la somme devient une intégrale ([[Analyse fonctionnelle]]).

Suite : [[Observable et état]]

## Pour continuer

- [[Analyse fonctionnelle]]
- [[Inégalité de Heisenberg]]
- [[Observable et état]]
- [[Formalisme quantique]]
- [[Rotation en mécanique quantique]]
- [[Orbitales moléculaires (Hückel)]]

## Notions liées

- [[Formalisme quantique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
- [[Parcours F]] — Mathématiques et physique théorique avancée
