---
title: "Optique quantique"
type: chapitre
domaine: "Mécanique quantique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Seconde quantification]]"
  - "[[Électromagnétisme]]"
related: []
sources: []
paths:
  - "[[Parcours C]]"
tags:
  - encyclopedie
  - chapitre
---

# Optique quantique

> [!abstract] Photons, états cohérents
> **Mécanique quantique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Seconde quantification]] (n4)
- [[Électromagnétisme]] (n3)

## 1. Champ
Chaque mode est un [[Oscillateur harmonique]] : $H=\sum\hbar\omega_k(a_k^\dagger a_k+\tfrac12)$.

## 2. État cohérent
>[!tip]+ $a|\alpha\rangle=\alpha|\alpha\rangle$ a pour solution $|\alpha\rangle=e^{-|\alpha|^2/2}\sum\dfrac{\alpha^n}{\sqrt{n!}}|n\rangle$.
>*Démonstration.* $c_{n+1}\sqrt{n+1}=\alpha c_n$, puis normalisation. $\square$

Nombre de photons poissonien : moyenne et variance $|\alpha|^2$.

## 3. Corrélation d'ordre 2
$$g^{(2)}(0)=\frac{\langle a^\dagger a^\dagger aa\rangle}{\langle a^\dagger a\rangle^2}=\frac{\langle n(n-1)\rangle}{\langle n\rangle^2}.$$
| État | $g^{(2)}(0)$ |
|---|---|
| cohérent | 1 |
| thermique | 2 |
| Fock $n\ge1$ | $1-1/n$ |

$g^{(2)}<1$ n'a pas d'analogue classique, car une intensité classique vérifie $\langle I^2\rangle\ge\langle I\rangle^2$.

[[Seconde quantification]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
