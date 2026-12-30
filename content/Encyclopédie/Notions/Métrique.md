---
title: "Métrique"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related:
  - "[[Variété différentielle]]"
sources:
  - "[[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
  - "[[Parcours E]]"
tags:
  - encyclopedie
  - notion
---

# Métrique

> [!abstract] Produit scalaire ponctuel : longueurs, angles, volumes
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]

## 1. Définition
$g_p$ : forme bilinéaire symétrique non dégénérée sur $T_pM$, lisse en $p$. **Riemannienne** si définie positive, **lorentzienne** de signature $(-,+,+,+)$. Toute variété différentielle admet une métrique riemannienne (partition de l'unité) ; une métrique lorentzienne n'existe pas toujours.

## 2. Ce qu'elle permet
- $ds^2=g_{\mu\nu}dx^\mu dx^\nu$ ; longueur $\int\sqrt{g(\dot x,\dot x)}\,dt$ (riemannien).
- Monter et descendre les indices : $V_\mu=g_{\mu\nu}V^\nu$, avec $g^{\mu\lambda}g_{\lambda\nu}=\delta^\mu_\nu$.
- Volume $\sqrt{|\det g|}\,d^nx$, invariant par changement de carte orientée : $\sqrt{|g|}$ et $d^nx$ se transforment par des jacobiens inverses.

## 3. Exemples
| Espace | $ds^2$ |
|---|---|
| plan, polaires | $dr^2+r^2d\theta^2$ |
| sphère de rayon $R$ | $R^2(d\theta^2+\sin^2\theta\,d\phi^2)$ |
| demi-plan de Poincaré | $(dx^2+dy^2)/y^2$ |

Mécanique : $T=\tfrac12g_{ij}(q)\dot q^i\dot q^j$ ([[Mécanique lagrangienne]]).

## 4. Attention
Des composantes non constantes ne signifient pas espace courbe (les polaires sont plates) : le critère est la [[Courbure]].

[[Tenseur]] · [[Géodésique]] · [[Relativité restreinte]]

## Pour continuer

- [[Tenseur]]
- [[Mécanique lagrangienne]]
- [[Géodésique]]

## Notions liées

- [[Variété différentielle]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
- [[Parcours E]] — De la géométrie à la relativité générale
