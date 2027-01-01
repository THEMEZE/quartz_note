---
title: "Mécanique du point"
type: chapitre
domaine: "Mécanique classique"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Trajectoires, chemins et champs]]"
  - "[[Équations différentielles]]"
related:
  - "[[Lois de conservation en dynamique]]"
sources:
  - "[[Physique/IPSA/ipsa-mecanique-point/index|index]]"
  - "[[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)|III - Mécanique du point au solide (nD)]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
  - "[[Parcours H]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Mécanique du point

> [!abstract] Cinématique, lois de Newton, Frenet
> **Mécanique classique** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Trajectoires, chemins et champs]] (n1)
- [[Équations différentielles]] (n1)

## Contenu déjà rédigé

- [[Physique/IPSA/ipsa-mecanique-point/index|index]]
- [[Physique/Mécanique du Solide/III - Mécanique du point au solide (nD)|III - Mécanique du point au solide (nD)]]

## 1. Cinématique
$\vec v=\dot{\vec r}$, $\vec a=\dot{\vec v}$. Frenet : $\vec a=\dot v\,\vec T+\dfrac{v^2}{\rho}\vec N$.
>*Démonstration.* $\vec v=v\vec T$, et $d\vec T/ds=\vec N/\rho$ avec $ds=v\,dt$. $\square$

## 2. Lois de Newton
En référentiel galiléen : $\dot{\vec p}=\vec F$, $\vec p=m\vec v$ (mouvement rectiligne uniforme si $\vec F=0$) ; actions réciproques opposées.

## 3. Théorèmes
- $\dot E_c=\vec F\cdot\vec v$ (masse constante).
- Si $\vec F=-\nabla V(\vec r)$, alors $\frac d{dt}\big(\tfrac12mv^2+V\big)=\vec F\cdot\vec v+\nabla V\cdot\vec v=0$.
- $\dot{\vec L}_O=\vec r\times\vec F$, car $\dot{\vec r}\times\vec p=0$.

## 4. Lecture d'un potentiel à une dimension
Le mouvement reste dans $\{V\le E\}$. Près d'un minimum non dégénéré, c'est un [[Oscillateur harmonique]].

## 5. Exemple : frottement linéaire
$m\dot v=mg-\gamma v$, $v(0)=0$ : $v(t)=\dfrac{mg}{\gamma}\big(1-e^{-\gamma t/m}\big)$, vitesse limite $mg/\gamma$.

[[Systèmes de points]] · [[Mécanique lagrangienne]]

## Pour continuer

- [[Référentiels et forces d'inertie]]
- [[Systèmes de points]]
- [[Gravitation classique]]
- [[Mécanique lagrangienne]]
- [[Mécanique des fluides]]
- [[Rotation en mécanique classique]]
- [[Fondements de la mécanique quantique]]
- [[Relativité restreinte]]

## Notions liées

- [[Lois de conservation en dynamique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
- [[Parcours N]] — Physique pour l'agrégation
