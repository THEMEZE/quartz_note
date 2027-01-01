---
title: "Référentiels et forces d'inertie"
type: chapitre
domaine: "Mécanique classique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanique du point]]"
related:
  - "[[Tenseur]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 03 - M0 - Caractère non galiléen du référentiel terrestre|L.P. 03 - M0 - Caractère non galiléen du référentiel te]]"
  - "[[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]"
paths:
  - "[[Parcours H]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Référentiels et forces d'inertie

> [!abstract] Théorème de transport, forces d'inertie
> **Mécanique classique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Mécanique du point]] (n1)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 03 - M0 - Caractère non galiléen du référentiel terrestre|L.P. 03 - M0 - Caractère non galiléen du référentiel te]]
- [[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]

## 1. Formule de transport
>[!tip]+ $\Big(\dfrac{d\vec U}{dt}\Big)_R=\Big(\dfrac{d\vec U}{dt}\Big)_{R'}+\vec\omega\times\vec U$.
>*Démonstration.* $\vec U=\sum U'_i\vec e'_i$, et $\dot{\vec e}'_i=\vec\omega\times\vec e'_i$. $\square$

## 2. Composition des accélérations
En appliquant deux fois : $\vec a_R=\vec a_{R'}+\vec a_e+2\vec\omega\times\vec v_{R'}$, avec
$$\vec a_e=\vec a_{O'}+\dot{\vec\omega}\times\vec r'+\vec\omega\times(\vec\omega\times\vec r').$$

## 3. Forces d'inertie
Dans $R'$ : $m\vec a_{R'}=\vec F-m\vec a_e-2m\vec\omega\times\vec v_{R'}$. La force de Coriolis ne travaille pas dans $R'$.

## 4. Effets terrestres (latitude $\lambda$)
- Centrifuge : incluse dans la pesanteur apparente.
- Chute libre : déviation vers l'est $\simeq\tfrac13\omega gt^3\cos\lambda$ (premier ordre en $\omega$), environ $1{,}5$ cm pour $100$ m à $48°$.
- Pendule de Foucault : le plan tourne en $T_{sid}/|\sin\lambda|$, environ $32$ h à Paris.

[[Rotation en mécanique classique]] · [[Relativité générale]] (principe d'équivalence)

## Pour continuer

- (fin de branche)

## Notions liées

- [[Tenseur]]

## Parcours

- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
- [[Parcours N]] — Physique pour l'agrégation
