---
title: "Formalisme quantique"
type: chapitre
domaine: "Mécanique quantique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Fondements de la mécanique quantique]]"
  - "[[Espace de Hilbert]]"
  - "[[Observable et état]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Formalisme quantique

> [!abstract] Postulats, commutateurs, spectres
> **Mécanique quantique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Fondements de la mécanique quantique]] (n2)
- [[Espace de Hilbert]] (n3)
- [[Observable et état]] (n3)

## 1. Postulats
1. États sur un [[Espace de Hilbert]] ([[Observable et état]]).
2. Observables auto-adjointes, règle de Born.
3. Évolution unitaire $U(t)=e^{-iHt/\hbar}$ pour $H$ fixe (théorème de Stone, admis ; [[Dynamique quantique]]).
4. Systèmes composés : produit tensoriel.
5. Particules identiques : états symétriques (bosons) ou antisymétriques (fermions).

## 2. $[x,p]=i\hbar$ exige la dimension infinie
>[!tip]+ Aucune paire de matrices finies ne vérifie $[X,P]=i\hbar I$.
>*Démonstration.* La trace du membre de gauche est nulle, celle du droit vaut $i\hbar n$. $\square$

## 3. Observables compatibles
En dimension finie, $[A,B]=0$ ssi $A$ et $B$ ont une base propre commune. *Sens direct :* $B$ stabilise chaque espace propre de $A$, où on le diagonalise.

## 4. Oscillateur harmonique par l'algèbre
$a=\sqrt{\tfrac{m\omega}{2\hbar}}\big(x+\tfrac{ip}{m\omega}\big)$, $[a,a^\dagger]=1$, $H=\hbar\omega(N+\tfrac12)$, $N=a^\dagger a$.
>[!tip]+ Le spectre discret de $N$ est $\mathbb N$ (vecteurs propres dans les domaines requis).
>*Démonstration.* Si $N\psi=\lambda\psi$, alors $\lambda\|\psi\|^2=\|a\psi\|^2\ge0$, et $a\psi$ est propre pour $\lambda-1$ (ou nul). Pour que la descente ne donne pas de valeur négative, $\lambda$ est entier. $a\psi_0=0$ a une solution gaussienne ; $a^\dagger$ construit les autres. $\square$

D'où $E_n=\hbar\omega(n+\tfrac12)$ ([[Oscillateur harmonique]]).

## 5. Inégalité de Bell (CHSH)
Observables de carré $1$, $A_i$ chez Alice, $B_j$ chez Bob ; $S=A_0(B_0+B_1)+A_1(B_0-B_1)$. Une théorie locale à variables cachées donne $|\langle S\rangle|\le2$.
>[!tip]+ Tsirelson : en mécanique quantique, $|\langle S\rangle|\le2\sqrt2$.
>*Démonstration.* $S^2=4-[A_0,A_1][B_0,B_1]$, de norme $\le8$, et $\langle S\rangle^2\le\langle S^2\rangle$. $\square$

La borne est atteinte par une paire intriquée, ce que l'expérience confirme.

[[Quantification]] · [[Algèbre de Lie]] · [[Information quantique]]

## Pour continuer

- [[Statistique quantique]]
- [[Dynamique quantique]]
- [[Information quantique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
