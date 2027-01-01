---
title: "Lois de conservation en dynamique"
type: chapitre
domaine: "Mécanique classique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Systèmes de points]]"
related:
  - "[[Théorème de Noether]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 05 - M2 - Lois de conservation en dynamique|L.P. 05 - M2 - Lois de conservation en dynamique]]"
paths:
  - "[[Parcours G]]"
  - "[[Parcours H]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Lois de conservation en dynamique

> [!abstract] P, L, énergie, Bernoulli
> **Mécanique classique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Systèmes de points]] (n2)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 05 - M2 - Lois de conservation en dynamique|L.P. 05 - M2 - Lois de conservation en dynamique]]

## 1. Tableau
| Grandeur | Condition | Symétrie |
|---|---|---|
| $\vec P$ | $\vec F^{ext}=0$ | translation |
| $\vec L_O$ | $\vec M_O^{ext}=0$ | rotation |
| $E$ | forces dérivant d'un potentiel indépendant de $t$ | temps |

Le lien général est le [[Théorème de Noether]].

## 2. Choc élastique frontal (cible au repos)
>[!tip]+ $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $\quad v_2'=\dfrac{2m_1}{m_1+m_2}v_1$.
>*Démonstration.* $m_1(v_1-v_1')=m_2v_2'$ et $m_1(v_1^2-v_1'^2)=m_2v_2'^2$ ; en divisant (choc effectif), $v_1+v_1'=v_2'$. $\square$

## 3. Bernoulli
>[!tip]+ Fluide parfait, écoulement stationnaire incompressible : $P+\tfrac12\rho v^2+\rho gz$ est constant **le long d'une ligne de courant**.
>*Démonstration.* $\vec v\cdot\nabla\vec v=\nabla(v^2/2)+(\nabla\times\vec v)\times\vec v$. On projette l'équation d'Euler sur $\vec v$ : le dernier terme disparaît. $\square$

Si de plus $\rho$ est uniforme et $\nabla\times\vec v=0$, la constante est la même dans tout le domaine (connexe).

[[Mécanique des fluides]]

## Pour continuer

- [[Problème de Kepler]]

## Notions liées

- [[Théorème de Noether]]

## Parcours

- [[Parcours G]] — Le fil de Noether
- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
- [[Parcours N]] — Physique pour l'agrégation
