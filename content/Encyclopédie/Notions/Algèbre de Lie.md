---
title: "Algèbre de Lie"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Groupe de Lie]]"
related: []
sources: []
paths:
  - "[[Parcours F]]"
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Algèbre de Lie

> [!abstract] Espace tangent en l'identité, crochet
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Groupe de Lie]] (n3)

Références : [[06_Algebres_de_Lie]]. $G\subset GL_n$ fermé.

## 1. Algèbre d'un groupe
$\mathfrak g=\{X:\ e^{tX}\in G\ \forall t\in\mathbb R\}$.
>[!tip]+ $\mathfrak g$ est un espace vectoriel réel stable par $[X,Y]=XY-YX$.
>*Démonstration.* Stabilité par homothétie : évidente. Somme : formule de Trotter $e^{t(X+Y)}=\lim_n(e^{tX/n}e^{tY/n})^n$, et $G$ est fermé. Crochet : pour $g\in G$, $e^{t\,gYg^{-1}}=ge^{tY}g^{-1}\in G$, donc $e^{sX}Ye^{-sX}\in\mathfrak g$. $\mathfrak g$ étant fermé, sa dérivée en $s=0$, qui vaut $[X,Y]$, est dans $\mathfrak g$. $\square$

## 2. Adjointe
$\mathrm{Ad}_gY=gYg^{-1}$, $\mathrm{ad}_XY=[X,Y]$.
>[!tip]+ $\mathrm{Ad}_{e^X}=e^{\mathrm{ad}_X}$.
>*Démonstration.* $f(t)=e^{tX}Ye^{-tX}$ vérifie $f'=\mathrm{ad}_Xf$, $f(0)=Y$, donc $f(t)=e^{t\,\mathrm{ad}_X}Y$. $\square$

## 3. Jacobi
$\mathrm{ad}_{[X,Y]}=[\mathrm{ad}_X,\mathrm{ad}_Y]$ : c'est l'identité de Jacobi, et $\mathrm{ad}$ est une représentation.

## 4. Forme de Killing et Casimir
$B(X,Y)=\mathrm{tr}(\mathrm{ad}_X\mathrm{ad}_Y)$ est invariante. Si elle est non dégénérée, $C=B^{ab}T_aT_b$ commute à tous les générateurs (dans toute représentation).
>[!example]- $\mathfrak{so}(3)$
>$[T_a,T_b]=\varepsilon_{abc}T_c$ donne $(\mathrm{ad}_{T_a})_{cb}=\varepsilon_{abc}$ et $B_{ab}=-2\delta_{ab}$ : définie négative, groupe compact.

## 5. Isomorphisme fondamental
$\mathfrak{su}(2)\cong\mathfrak{so}(3)\cong(\mathbb R^3,\times)$, avec $T_a=-\tfrac i2\sigma_a\leftrightarrow[e_a]_\times$. Mêmes algèbres, groupes différents : voir [[SU(2) et SO(3)]].

## 6. Représentations en physique
Pour $U$ unitaire, les observables sont $J_a=i\hbar\,dU(T_a)$, auto-adjointes, avec $[J_a,J_b]=i\hbar\,\varepsilon_{abc}J_c$.

## Pour continuer

- [[Algèbre graduée (fiche)|Algèbre graduée]]
- [[Super-algèbre de Lie (fiche)|Super-algèbre de Lie]]
- [[Symétrie cachée SO(n+1)]]
- [[Moment cinétique et spin]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
- [[Parcours I]] — Les rotations, de la géométrie au spin
