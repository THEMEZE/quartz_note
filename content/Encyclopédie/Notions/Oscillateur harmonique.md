---
title: "Oscillateur harmonique"
type: notion
domaine: "Mécanique classique"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/QFT 02 Oscillateur et phonons|QFT 02 Oscillateur et phonons]]"
paths:
  - "[[Parcours J]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Oscillateur harmonique

> [!abstract] Le modèle universel près d'un équilibre stable
> **Mécanique classique** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/QFT 02 Oscillateur et phonons|QFT 02 Oscillateur et phonons]]

Près d'un minimum, $V(x)\approx V_0+\tfrac12kx^2$ avec $k=V''(x_0)>0$, d'où $m\ddot x+\gamma\dot x+kx=F(t)$.

## 1. Libre
$\omega_0=\sqrt{k/m}$, $x=A\cos(\omega_0t+\varphi)$ si $\gamma=0$. Avec $z=\omega_0x+i\dot x$ : $\dot z=-i\omega_0z$, une rotation dans le plan de phase.

## 2. Forcé sinusoïdal
Avec $F=F_0e^{i\omega t}$, le régime permanent ($\gamma>0$) est $Xe^{i\omega t}$ :
$$X(\omega)=\frac{F_0/m}{\omega_0^2-\omega^2+i\omega\gamma/m}.$$
Le déphasage passe de $0$ à $-\pi$, et vaut $-\pi/2$ à $\omega_0$. Détails : [[Oscillateurs]].

## 3. Le même objet ailleurs
| Domaine | Variable | Lien |
|---|---|---|
| Circuit LC | charge | $\omega_0=1/\sqrt{LC}$ |
| Molécule | élongation | [[Vibrations moléculaires]] |
| Quantique | $a,a^\dagger$ | $E_n=\hbar\omega_0(n+\frac12)$ |
| Champ | modes de Fourier | [[Transformée de Fourier (fiche)\|Transformée de Fourier]] |

[[Labo — Équations différentielles]] · [[Schémas numériques pour les EDO]]

## Pour continuer

- [[Vibrations moléculaires]]

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
- [[Parcours M]] — Mathématiques et chimie
