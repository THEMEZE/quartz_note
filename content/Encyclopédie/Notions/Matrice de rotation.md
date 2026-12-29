---
title: "Matrice de rotation"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Groupe spécial orthogonal]]"
  - "[[Exponentielle de matrice]]"
related: []
sources:
  - "[[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)|III - Mécanique du point au solide (nD)]]"
paths:
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Matrice de rotation

> [!abstract] Formule de Rodrigues
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Groupe spécial orthogonal]] (n2)
- [[Exponentielle de matrice]] (n2)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)|III - Mécanique du point au solide (nD)]]

Convention **active** : $R$ tourne les vecteurs, base fixe, sens direct autour de $n$ unitaire.
>[!tip]+ Rodrigues. $R(n,\theta)=e^{\theta K}=I+\sin\theta\,K+(1-\cos\theta)K^2$, avec $K=[n]_\times$.
>*Démonstration.* $K^2=nn^T-I$, donc $K^3=-K$. La série se regroupe en $I+(\theta-\theta^3/3!+\dots)K+(\theta^2/2!-\theta^4/4!+\dots)K^2$. $\square$
## Extraire axe et angle
$\mathrm{tr}R=1+2\cos\theta$ et, si $\sin\theta\ne0$, $K=(R-R^T)/(2\sin\theta)$.
## Composition
Non commutative : $R_xR_z\ne R_zR_x$.
![[rotation.gif]]
## Liens
[[Labo — Rotations]] · [[Quaternions et rotations]] · [[Rotation en mécanique classique]]

## Pour continuer

- [[Quaternions et rotations]]
- [[Labo — Rotations]]
- [[Rotation en mécanique classique]]

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
