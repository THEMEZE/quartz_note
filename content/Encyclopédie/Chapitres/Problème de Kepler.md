---
title: "Problème de Kepler"
type: chapitre
domaine: "Mécanique classique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Lois de conservation en dynamique]]"
  - "[[Gravitation classique]]"
related:
  - "[[Vecteur de Runge–Lenz–Laplace]]"
sources:
  - "[[Physique/Mécanique du Solide/V - Théorème de Varignon généralisé et théorie des moments (nD)|V - Théorème de Varignon généralisé et théorie des mome]]"
paths:
  - "[[Parcours G]]"
  - "[[Parcours H]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Problème de Kepler

> [!abstract] Coniques, hodographe
> **Mécanique classique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Lois de conservation en dynamique]] (n2)
- [[Gravitation classique]] (n2)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/V - Théorème de Varignon généralisé et théorie des moments (nD)|V - Théorème de Varignon généralisé et théorie des mome]]

## 1. Réduction
Deux corps → particule de masse réduite $\mu$ dans $V=-k/r$ ($k>0$). $\vec L$ constant : mouvement plan, $r^2\dot\theta=L/\mu$ ($L\ne0$).

## 2. Binet
>[!tip]+ Avec $u=1/r$ : $u''+u=\mu k/L^2$.
>*Démonstration.* $\dot r=-\frac L\mu u'$ et $\ddot r=-\frac{L^2}{\mu^2}u^2u''$. On reporte dans $\mu(\ddot r-r\dot\theta^2)=-k/r^2$. $\square$

D'où
$$r=\frac{p}{1+e\cos\theta},\qquad p=\frac{L^2}{\mu k},\qquad e=\sqrt{1+\frac{2EL^2}{\mu k^2}}.$$
$E<0$ : ellipse ($e<1$) ; $E=0$ : parabole ; $E>0$ : hyperbole.

## 3. Lois de Kepler
- Aires : $\dot{\mathcal A}=L/2\mu$.
- Périodes : $T^2=4\pi^2\mu a^3/k$.
>*Démonstration.* $T=\pi ab/\dot{\mathcal A}$ avec $b^2=ap$. $\square$

Pour la gravitation, $\mu/k=1/G(m_1+m_2)$ : la « constante » dépend un peu de la planète.

[[Vecteur de Runge–Lenz–Laplace]] · [[Précession de Mercure]]

## Pour continuer

- [[Vecteur de Runge–Lenz–Laplace]]
- [[Précession de Mercure]]

## Notions liées

- [[Vecteur de Runge–Lenz–Laplace]]

## Parcours

- [[Parcours G]] — Le fil de Noether
- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
- [[Parcours N]] — Physique pour l'agrégation
