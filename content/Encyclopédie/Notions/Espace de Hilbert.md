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

## Définition
Espace préhilbertien complet ; produit scalaire linéaire à droite (convention physique).
>[!tip]+ Projection. Soit $F$ un sous-espace fermé. Tout $x$ s'écrit de façon unique $x=p+n$, $p\in F$, $n\in F^\perp$.
>*Démonstration.* Une suite minimisant $\|x-y\|$, $y\in F$, est de Cauchy par l'identité du parallélogramme ; sa limite $p$ est dans $F$ et l'optimalité donne $x-p\perp F$. $\square$
## Riesz
Toute forme linéaire continue s'écrit $\ell(x)=\langle v,x\rangle$ pour un unique $v$ : c'est $|\psi\rangle\leftrightarrow\langle\psi|$.
## Bases
Hilbert séparable : base orthonormée dénombrable, $\|x\|^2=\sum|\langle e_n,x\rangle|^2$.
## Liens
[[Séries de Fourier]] · [[Observable et état]] · [[Analyse fonctionnelle]]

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
